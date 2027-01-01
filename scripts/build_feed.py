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
WORDS_PATH = ROOT / "data" / "words.json"
OUT_PATH = ROOT / "data" / "widget-feed.json"
DOCS_OUT_PATH = ROOT / "docs" / "widget-feed.json"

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

PROJECT_SHORT_LABEL_MAP = {
    "P1": "Git 매뉴얼·판단근거",
    "P2": "영상/릴스 수직관통",
    "P3": "AI 팀 배석·위젯",
}

PROJECT_SHORT_ACTION_MAP = {
    "P1": "편집용 첫 CLAUDE.md 자막·톤 규칙 고정",
    "P2": "영상 편집 코드/판단 2열 분리 → 1편 렌더링",
    "P3": "P1·P2 돌리며 AI 강약점 1줄씩 기록",
}

CLIP_VISUAL_MAP = {
    "063": (
        "자막 5수치 → CLAUDE.md 복붙",
        ["자간 -7%", "획 1.5px", "줄간격 1.05배", "핵심만 볼드"],
        "이거 숫자 5개만 쏙 빼서 CLAUDE.md에 복붙해 두면 끝이에요! 자간 -7%, 획 1.5px, 줄간격 1.05배만 잡아도 AI 자막 티가 싹 사라져요 ✨",
        "🎨",
        "IG Reels",
    ),
    "056": (
        "지침 안 먹힐 때 2가지 디버깅",
        ["태그 분리", "통과·실패·경계 3종", "34분 스킵OK"],
        "34분 다 보지 마세요! 지침이 안 먹힐 때 통째로 새로 쓰지 말고, 태그로 쪼개고 실패 사례 3개만 놓고 고치는 요령만 챙기면 돼요 😉",
        "🧪",
        "YouTube",
    ),
    "046": (
        "판단 근거 순서 먼저 시키기",
        ["문제 쪼개기", "가설 세우기", "근거 확인"],
        "AI한테 바로 답 달라고 하지 말고 ‘문제 쪼개기 → 가설 → 근거 확인’ 순서를 먼저 밟게 해보세요. 답변 깊이가 확 달라져요!",
        "🧭",
        "Instagram",
    ),
    "032": (
        "AI가 안 헤매는 5폴더 + 스타일 추출",
        ["5개 고정 폴더", "완성본 1편 학습", "수정→규칙화"],
        "영상 폴더를 딱 5개로 나눠두고, 내가 이미 편집한 완성본 1편을 보여주면 AI가 내 스타일 기준서를 알아서 뽑아줘요 📂",
        "📁",
        "Notion",
    ),
    "066": (
        "릴스 11스킬 중 딱 3규칙만 뽑기",
        ["컷→자막→음향", "얼굴 위 금지", "-14 LUFS"],
        "11개 스킬 다 따라 할 필요 없어요! 컷→자막→음향 고정 순서랑 ‘얼굴 위 텍스트 금지 · -14 LUFS’ 딱 3가지만 훔쳐와요 🎬",
        "🎬",
        "Instagram",
    ),
    "059": (
        "밋밋한 편집 → FilmCraft 연동 옵션",
        ["무료 프리미어급", "filmcraft-cli", "HyperFrames 비교"],
        "클로드 단독 편집이 좀 밋밋하다 싶을 때 꺼내 쓸 카드예요! 무료 편집 앱 FilmCraft를 CLI로 조종하게 붙이는 선택지랍니다 🎞️",
        "🎞️",
        "IG Reels",
    ),
    "050": (
        "검수 노동 없애는 마법의 1줄",
        ["직접 실행 확인", "오류 자동 수정", "끝나고 보고"],
        "앞으로 일 시킬 때 끝에 딱 한 마디만 붙여 보세요 — ‘완성 후 직접 실행해 보고 오류까지 고쳐서 보고해 줘!’ 검수 피로가 확 줄어요 ⚡",
        "⚡",
        "Instagram",
    ),
    "024": (
        "자동화가 안 망하는 2열 분리",
        ["고정순서 = 코드", "판단 = AI", "금지실수 먼저"],
        "13단계 다 외우지 말고 핵심만 챙겨요! 무음 컷·자막처럼 똑같은 일은 코드로 고정하고, 훅·톤 판단만 AI한테 맡기면 안 망해요 🛡️",
        "🛡️",
        "Instagram",
    ),
    "004": (
        "2편부터는 계획 파일만 갈아끼우기",
        ["스크립트 1회", "계획 파일 교체", "자동 렌더링"],
        "매번 ‘이 영상 편집해 줘’ 하지 말고, 편집 스크립트 1개만 만들어두면 다음 편부터는 자막·장면 파일만 갈아끼워 자동 렌더링돼요 🔁",
        "🔁",
        "IG Reels",
    ),
    "062": (
        "채팅 안 뒤지고 보드 1개만 보기",
        ["AI 직접 기록", "진행중/완료", "단일 보드"],
        "노션까지 똑같이 만들 필요는 없어요! ‘일 끝낸 AI가 직접 상태를 보드에 적고, 나는 보드 1개만 본다’ 이 원칙 하나만 가져오면 돼요 📋",
        "📋",
        "IG Reels",
    ),
    "044": (
        "기존 AI 팀에 딱 2습관 추가",
        ["5분 드라이런", "주 1회 강약점 리뷰", "기존 구조 유지"],
        "우리 팀 구조랑 이미 똑같아요! 여기에 ‘큰 작업 전 5분 드라이런’이랑 ‘주 1회 AI별 강약점 5분 리뷰’ 딱 2개만 더해볼까요? 🤝",
        "🤝",
        "X",
    ),
    "031": (
        "위젯 실패 안 하는 설계 공식",
        ["전체목록 ✕", "지금 1~3개만", "주기 갱신"],
        "위젯엔 전체 보관함을 줄여 넣지 말고, 지금 돌아가는 일 1~3개만 가볍게 띄우는 게 정답이에요. 우리 위젯 방향이 딱 맞아요 🛰️",
        "🛰️",
        "Threads",
    ),
    "021": (
        "Claude 초안 → Gemini 반론 1마디",
        ["복붙 없음", "빈틈·반론 체크", "CrossCheck 시작"],
        "Level 3~4 교차검토를 제일 쉽게 시작하는 법! Claude 초안에 ‘제미나이 관점에서 빈틈이랑 반론 짚어줘’ 한 마디만 붙여보세요 ⚖️",
        "⚖️",
        "Instagram",
    ),
    "067": (
        "2시간 48분 중 시각·코드 구간 3개만",
        ["00:55 핀터레스트", "01:56 Claude Design", "02:05 이미지→코드"],
        "다 보면 너무 길어요! 이미 아시는 입문 파트는 넘기고, 디자인·영상에 바로 쓸 00:55 · 01:56 · 02:05 딱 3구간만 쏙 골라 봐요 🎯",
        "🎓",
        "YouTube",
    ),
}

CLIP_SHORT_MAP = {
    "063": "자막 5수치",
    "056": "eval 디버깅",
    "046": "맥킨지 사고틀",
    "032": "5폴더·스타일",
    "066": "11스킬 순서",
    "059": "FilmCraft 연동",
    "050": "자체검증 한줄",
    "024": "코드 vs 판단",
    "004": "재사용 스크립트",
    "062": "단일 보드 기록",
    "044": "드라이런·리뷰",
    "031": "상태판 위젯",
    "021": "교차검토·반론",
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
                "short_label": PROJECT_SHORT_LABEL_MAP.get(short_id, slug),
                "short_action": PROJECT_SHORT_ACTION_MAP.get(short_id, field("지금 바로 할 다음 1액션")),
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

        short_label = fm.get("short", "") or CLIP_SHORT_MAP.get(num, title[:10].strip())
        vis = CLIP_VISUAL_MAP.get(num)
        default_headline = vis[0] if vis else title[:28].strip()
        default_chips = vis[1] if vis else []
        default_secretary = vis[2] if vis else (extract or one_liner)
        default_icon = vis[3] if vis else "✨"
        default_platform = vis[4] if vis else (fm.get("platform", "web") or "web")

        # Read directly from clip frontmatter first so future clips need zero code edits
        fm_chips_raw = fm.get("chips", "").strip().strip("[]")
        fm_chips = [
            c.strip().strip("'\"")
            for c in fm_chips_raw.split(",")
            if c.strip().strip("'\"")
        ] if fm_chips_raw else []

        vis_headline = fm.get("headline", "") or default_headline
        vis_chips = fm_chips or default_chips
        secretary_tip = fm.get("secretary_tip", "") or default_secretary
        clip_icon = fm.get("icon", "") or default_icon
        platform_label = fm.get("platform_label", "") or default_platform

        yt_m = re.search(r"(?:youtube\.com/watch\?v=|youtu\.be/)([A-Za-z0-9_-]{11})", url)
        thumb_url = fm.get("thumb_url", "") or (
            f"https://i.ytimg.com/vi/{yt_m.group(1)}/hqdefault.jpg" if yt_m else ""
        )

        entry = {
            "id": num,
            "short": short_label,
            "headline": vis_headline,
            "chips": vis_chips,
            "secretary_tip": secretary_tip,
            "icon": clip_icon,
            "platform_label": platform_label,
            "thumb_url": thumb_url,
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
                "url": url,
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
                "short_label": proj["short_label"],
                "name": proj["name"],
                "next_action": proj["next_action"],
                "active_clip_count": len(proj["active_clips"]),
                "top_tip": (
                    {
                        "id": top_clip["id"],
                        "short": top_clip["short"],
                        "title": top_clip["title"],
                        "url": top_clip["url"],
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
                    "body": summary_line,
                    "file": f"ideas/{ip.name}",
                }
            )

    words: list[dict] = []
    if WORDS_PATH.exists():
        try:
            words = json.loads(WORDS_PATH.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            words = []

    payload = {
        "schema_version": "2.4",
        "generated_at": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "north_star": north_star,
        "premise_summary": premise_summary,
        "stats": stats,
        "warnings": warnings,
        "widget_glance": widget_glance,
        "projects": projects,
        "ideas": ideas,
        "words": words,
        "reference_index": sorted(reference_index, key=lambda r: r["id"], reverse=True),
    }

    serialized = json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
    for out_file in (OUT_PATH, DOCS_OUT_PATH):
        out_file.parent.mkdir(parents=True, exist_ok=True)
        out_file.write_text(serialized, encoding="utf-8")

    size_kb = OUT_PATH.stat().st_size / 1024
    print(f"Wrote {OUT_PATH.relative_to(ROOT)} & {DOCS_OUT_PATH.relative_to(ROOT)} ({size_kb:.1f} KB)")
    print("Stats:", json.dumps(stats, ensure_ascii=False))
    if warnings:
        print("Warnings:")
        for w in warnings:
            print(" -", w)


if __name__ == "__main__":
    main()
