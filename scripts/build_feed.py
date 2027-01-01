#!/usr/bin/env python3
"""Build lightweight Pull-based widget/dashboard feed from PREMISE.md and clips/*.md.

Zero external dependencies (Python 3 stdlib only).
Usage:
    python3 scripts/build_feed.py
"""

from __future__ import annotations

import datetime as dt
import glob
import json
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PREMISE_PATH = ROOT / "PREMISE.md"
CLIPS_DIR = ROOT / "clips"
IDEAS_DIR = ROOT / "ideas"
OUT_PATH = ROOT / "data" / "widget-feed.json"

TTL_DAYS = 14
WIP_CAP_TOTAL = 15
WIP_CAP_PER_PROJECT = 5

PROJECT_ID_MAP = {
    "P1": "P1-level1-manual",
    "P2": "P2-level23-video-pipeline",
    "P3": "P3-level4-ai-team",
}

PROJECT_LEVEL_MAP = {
    "P1": "Level 1",
    "P2": "Level 2→3",
    "P3": "Level 4",
}


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    m = re.match(r"^---\n(.*?)\n---\n?", text, re.S)
    if not m:
        return {}, text
    fm: dict[str, str] = {}
    for line in m.group(1).splitlines():
        if ":" not in line:
            continue
        k, v = line.split(":", 1)
        val = v.strip()
        if (val.startswith('"') and val.endswith('"')) or (
            val.startswith("'") and val.endswith("'")
        ):
            val = val[1:-1]
        fm[k.strip()] = val
    return fm, text[m.end() :]


def extract_one_liner(body: str) -> str:
    m = re.search(r"## 핵심 한 줄\s*\n+([^\n]+)", body)
    return m.group(1).strip() if m else ""


def clean_md(text: str) -> str:
    text = re.sub(r"\[\[([^|\]]+)\|([^\]]+)\]\]", r"\2", text)
    text = re.sub(r"\[\[(\d{3})-[^\]]+\]\]", r"클립 \1", text)
    text = re.sub(r"\*\*(.+?)\*\*", r"\1", text)
    text = text.replace("`", "")
    return re.sub(r"\s+", " ", text).strip()


def parse_premise(path: Path) -> tuple[str, str, list[dict]]:
    text = path.read_text(encoding="utf-8")
    fm, _ = parse_frontmatter(text)
    north_star = fm.get("north_star", "")

    summary_m = re.search(r"> \*\*지금 단계의 기준\*\*: (.+?)(?:\n\n|\Z)", text, re.S)
    premise_summary = (
        clean_md(summary_m.group(1).replace(">", ""))
        if summary_m
        else ""
    )

    projects: list[dict] = []
    sections = re.split(r"\n### ", text)
    for sec in sections[1:]:
        header = sec.splitlines()[0].strip()
        m_hdr = re.match(r"(P\d+)\.\s*`([^`]+)`\s*—\s*(.+)", header)
        if not m_hdr:
            continue
        short_id, slug, label = m_hdr.groups()
        proj_id = PROJECT_ID_MAP.get(short_id, f"{short_id}-{slug}")

        def field(prefix: str) -> str:
            fm_m = re.search(rf"- \*\*{re.escape(prefix)}\*\*:\s*(.+)", sec)
            return clean_md(fm_m.group(1)) if fm_m else ""

        projects.append(
            {
                "id": proj_id,
                "short_id": short_id,
                "level": PROJECT_LEVEL_MAP.get(short_id, ""),
                "slug": slug,
                "name": label.strip(),
                "stage": field("상태"),
                "goal": field("목표 결과물"),
                "next_action": field("지금 바로 할 다음 1액션"),
                "next_queue": field("다음 타자 대기열 (Queue)"),
                "specs": [],
                "active_clips": [],
            }
        )
    return north_star, premise_summary, projects


def is_stale(date_str: str, today: dt.date) -> bool:
    try:
        saved = dt.date.fromisoformat(date_str[:10])
    except ValueError:
        return False
    return (today - saved).days > TTL_DAYS


def main() -> None:
    today = dt.date.today()
    north_star, premise_summary, projects = parse_premise(PREMISE_PATH)
    proj_by_id = {p["id"]: p for p in projects}

    stats = {
        "spec": 0,
        "active": 0,
        "applied": 0,
        "reference": 0,
        "archived": 0,
        "to_watch_legacy": 0,
        "total": 0,
        "wip_cap": WIP_CAP_TOTAL,
    }
    stale_active: list[str] = []
    reference_index: list[dict] = []

    for filepath in sorted(glob.glob(str(CLIPS_DIR / "*.md"))):
        p = Path(filepath)
        num = p.name[:3]
        fm, body = parse_frontmatter(p.read_text(encoding="utf-8"))
        status = fm.get("status", "to_watch")
        project = fm.get("project", "none")
        title = fm.get("title", p.stem)
        date_saved = fm.get("date_saved", "")
        url = fm.get("url", "")
        extract = fm.get("extract", "") or fm.get("action_1line", "")
        skip_check = fm.get("skip_check", "")
        one_liner = extract_one_liner(body)

        stats["total"] += 1
        if status in stats:
            stats[status] += 1
        else:
            stats["to_watch_legacy"] += 1

        entry = {
            "id": num,
            "title": title,
            "date_saved": date_saved,
            "status": status,
            "project": project,
            "extract": extract or one_liner,
            "skip_check": skip_check,
            "one_liner": one_liner,
            "url": url,
            "file": f"clips/{p.name}",
        }

        if status == "spec" and project in proj_by_id:
            proj_by_id[project]["specs"].append(entry)
        elif status == "active":
            stale_flag = is_stale(date_saved, today)
            entry["stale"] = stale_flag
            if stale_flag:
                stale_active.append(num)
            if project in proj_by_id:
                proj_by_id[project]["active_clips"].append(entry)
        elif status == "reference":
            ref_item = {
                "id": num,
                "title": title,
                "date_saved": date_saved,
                "category": fm.get("category", ""),
                "tags": fm.get("tags", ""),
                "file": f"clips/{p.name}",
            }
            if extract:
                ref_item["extract"] = extract
            if skip_check:
                ref_item["skip_check"] = skip_check
            reference_index.append(ref_item)

    # Newest active clips first per project
    for proj in projects:
        proj["active_clips"].sort(key=lambda c: c["id"], reverse=True)
        proj["specs"].sort(key=lambda c: c["id"])

    # Ultra-compact glance array for home-screen / minimal widgets
    widget_glance = []
    for proj in projects:
        top_clip = proj["active_clips"][0] if proj["active_clips"] else None
        widget_glance.append(
            {
                "project_id": proj["id"],
                "short_id": proj["short_id"],
                "level": proj["level"],
                "name": proj["name"],
                "next_action": proj["next_action"],
                "active_clip_count": len(proj["active_clips"]),
                "top_tip": (
                    {
                        "id": top_clip["id"],
                        "title": top_clip["title"],
                        "extract": top_clip["extract"],
                        "skip_check": top_clip["skip_check"],
                    }
                    if top_clip
                    else None
                ),
            }
        )

    warnings: list[str] = []
    if stats["active"] > WIP_CAP_TOTAL:
        warnings.append(
            f"active 클립이 {stats['active']}개로 상한({WIP_CAP_TOTAL}개)을 초과했습니다."
        )
    for proj in projects:
        if len(proj["active_clips"]) > WIP_CAP_PER_PROJECT:
            warnings.append(
                f"{proj['id']} active 클립이 {len(proj['active_clips'])}개로 프로젝트 상한({WIP_CAP_PER_PROJECT}개)을 초과했습니다."
            )
    if stale_active:
        warnings.append(
            f"{TTL_DAYS}일 경과된 active 클립 {len(stale_active)}건({', '.join(stale_active)})은 reference 이동 검토가 필요합니다."
        )

    ideas: list[dict] = []
    if IDEAS_DIR.exists():
        for filepath in sorted(glob.glob(str(IDEAS_DIR / "*.md")), reverse=True):
            ip = Path(filepath)
            ifm, ibody = parse_frontmatter(ip.read_text(encoding="utf-8"))
            summary_line = ""
            for ln in ibody.splitlines():
                s = ln.strip()
                if s and not s.startswith("#"):
                    summary_line = clean_md(s)
                    break
            ideas.append(
                {
                    "id": ip.stem,
                    "title": ifm.get("title", ip.stem),
                    "date": ifm.get("date", ""),
                    "kind": ifm.get("kind", "spark"),
                    "project": ifm.get("project", "ALL"),
                    "summary": summary_line,
                    "file": f"ideas/{ip.name}",
                }
            )

    payload = {
        "schema_version": "2.3",
        "generated_at": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "north_star": north_star,
        "premise_summary": premise_summary,
        "stats": stats,
        "warnings": warnings,
        "widget_glance": widget_glance,
        "projects": projects,
        "ideas": ideas,
        "reference_index": sorted(reference_index, key=lambda r: r["id"], reverse=True),
    }

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    size_kb = OUT_PATH.stat().st_size / 1024
    print(f"Wrote {OUT_PATH.relative_to(ROOT)} ({size_kb:.1f} KB)")
    print("Stats:", json.dumps(stats, ensure_ascii=False))
    if warnings:
        print("Warnings:")
        for w in warnings:
            print(" -", w)


if __name__ == "__main__":
    main()
