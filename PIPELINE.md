---
title: Insight Pipeline v2 — Pull 기반 인사이트 파이프라인 규약
version: 2.0
updated: 2026-12-31
owners: Elara (최종 판단), 나비스/Muse (수집·1차 분류), Claude Duet (브리핑·UI)
---

# Insight Pipeline v2 (Push → Pull 전환)

## 왜 바꿨는가 (v1의 병목)
- **v1의 문제**: 수집 속도(승인 생략·6시간 자동 동기화)만 최적화되고 **폐기·보류 게이트**가 없어서, 27일 만에 67개(`to_watch` 100%)가 쌓였다.
- **UI 과적**: Duet이 카드 1장에 10개 블록(해설·요약·용어·프롬프트·메모)을 채워 넣으면서 스캔이 불가능해졌고, 위젯으로도 압축할 수 없었다.
- **해결 원칙**: 인풋 중심(**Push**)에서 **현재 프로젝트 중심(Pull)**으로 방향을 뒤집는다.

---

## 1. 4단계 상태 모델 (Status & Triage)

모든 클립은 아래 4개 상태 중 하나만 가진다. `to_watch`는 폐지한다.

| `status` | 의미 | 1면/위젯 노출 | 수명(TTL) |
|---|---|---|---|
| `spec` | Elara 본인이 작성한 프로젝트 설계·기준 노트 (`type: note`) | 프로젝트 헤더에 고정 | 프로젝트 종료 시까지 |
| `active` | 현재 `PREMISE.md`의 P1~P3 중 하나에 **이번 주 바로 꽂아 쓸 클립** | **노출 (프로젝트당 최대 5개)** | **14일** 미적용 시 자동 `reference` 이동 |
| `reference` | 좋은 내용이지만 **지금 P1~P3와 직접 관련은 없는** 참고 자료 | **1면 비노출** (검색 전용 창고) | 영구 보관 (검색용) |
| `archived` | 중복·홍보성(`promo`)·FOMO 뉴스·개인 잡담·이미 적용 완료 | **비노출** | 기록 보존 |

> **핵심 규칙**: `active` 전체 개수는 **최대 15개**(프로젝트당 5개)를 넘기지 않는다. 새 클립을 `active`에 넣으려면 기존 것 하나를 `applied`(완료)하거나 `reference`로 밀어낸다.

---

## 2. 1차 게이트: 나비스(Muse) 수집 규칙

나비스는 링크(수동)나 인스타 저장 목록(자동 동기화)을 처리할 때 **반드시 `PREMISE.md`를 먼저 읽고** 아래 규칙으로 저장한다.

1. **중복·노이즈 차단**:
   - 기존 URL(인스타 `/p/`·`/reel/` 코드 포함) 중복이면 저장 생략.
   - 이미 같은 도구/주제 클립이 있으면 새 파일을 늘리지 않고 기존 클립에 1줄 보강하거나 `status: archived`로 표시.
   - 개인·레시피·단순 트렌드 뉴스·리드 마그넷(`promo`)은 **자동으로 `status: archived` 또는 `reference`**로 분류 (절대 `active` 금지).
2. **필수 frontmatter 스키마**:
   ```yaml
   status: active | reference | archived | spec | applied
   project: P1-level1-manual | P2-level23-video-pipeline | P3-level4-ai-team | none
   source: auto | manual
   type: clip | note
   icon: "🎬" # 좌측 카드 이모티콘 1개 (active 필수)
   short: "11스킬 순서" # 뉴로 맵 위성 짧은 라벨 (active 필수)
   extract: "내가 여기서 정확히 뽑아먹을 구체적 혜택·수치·구간 1문장 (active 필수)"
   secretary_tip: "루미 비서 친근한 말투로 Elara에게 건네는 1~2문장 팁 (active 필수)"
   skip_check: "스킵해도 되는 구간 + '제대로 아는지 체크' 질문 1줄 (active 필수)"
   chips: [키워드1, 키워드2, 키워드3] # 선택 (모바일 칩 2~3개)
   thumb_url: "" # 선택 (YouTube는 자동 추출, 인스타 캡쳐 저장 시 docs/thumbs/NNN.jpg 경로)
   ```
   - **명확성 원칙 (애매한 설명 금지)**: “구조화한다 / 이식한다 / 학습시킨다” 같은 추상 표현 대신 **구체적 숫자·순서·문장·구간(타임스탬프)**을 직접 적어, 2초만 읽어도 **“이거 읽으면 바로 이득이네!”**가 느껴지게 쓴다.
   - **3구간 스킵 안전장치**: `PREMISE.md`의 `Skill Baseline`을 기준으로 ① **🟢 뽑아먹기(`extract`)** ② **🟡 제대로 아는지 체크 후 스킵(`skip_check`)** ③ **⚪ 창고 보관(`reference`)**으로 구분한다. 기초 영역은 무조건 스킵시키지 않고 반드시 1줄 자가진단 질문을 붙인다.
3. **자동 동기화 기본값**:
   - 인스타 6시간 자동 동기화로 들어온 클립은 기본값을 **`status: reference`**로 저장한다.
   - `PREMISE.md`의 P1~P3 통과 기준에 명확히 부합할 때만 `status: active` + `project` + `extract` + `skip_check`을 채운다.
4. **메모 분량 제한**:
   - `reference`/`archived` 클립은 `핵심 한 줄` + 3~5줄 요약으로 짧게 끝낸다. 장문 해설을 늘리지 않는다.
5. **내 아이데이션·대전제 형상 분리 (`ideas/`)**:
   - 외부 인스타 클립(`clips/`)에 Elara 본인 생각이 묻히지 않도록, 대전제 형상 변화나 막 떠오른 아이데이션은 `ideas/` 폴더에 별도 저장한다 (`type: premise-shape | spark`).
6. **모르는 단어 아카이빙 원칙 (온디맨드)**:
   - 1면 카드에 용어 칩을 무더기로 깔지 않는다. 원문 확인 중 **실제로 막힌 단어만** 상세 서랍 또는 단어장에 1클릭 저장하고, 이해한 단어는 `졸업 ✓` 처리해 `Skill Baseline`으로 올린다.

---

## 3. 2차 표현: Claude Duet 브리핑 & UI 규약

Duet은 `clips/` 전체 67개를 다 카드화하지 않는다. **GitHub 저장소의 `data/widget-feed.json`(또는 `PREMISE.md` + `status: active` 클립만)**을 읽는다.

### UI 과적 금지 규칙 (Progressive Disclosure)
- **1면(기본 화면)에 보여줄 것 — 딱 5가지**:
  1. 상단: **진행 중인 프로젝트 3개(P1·P2·P3)**와 각각의 **다음 1액션** (및 대전제 뉴로 맵 연결 위치)
  2. 연결 클립 카드 1장 = **① 프로젝트 배지 ② 제목(1줄) + `원문 ↗` 바로 열기 ③ 🎁 내가 뽑아먹을 것(`extract`, 구체적 혜택 1줄) ④ 버튼(`🟡 제대로 아는지 체크` / `뽑아먹음` / `스킵`)**
  - ❌ **1면 금지 요소**: 썸네일 대형 이미지, `지금 볼 것` 장문 해설 박스, 무더기 `모르는 단어` 칩 나열, 프롬프트 제안 박스, 인라인 메모 `<textarea>`
  - ✅ **🟡 제대로 아는지 체크(`skip_check`)**·원본 요약·막힌 단어 저장·프롬프트 복사는 카드를 **클릭해 상세 서랍(Drawer)을 열었을 때** 바로 확인한다.
- **KPI 교체**:
  - ❌ `안 본 것 67 / 봤어 0 / 써먹었어 0` (부채감 지표 폐지)
  - ✅ `이번 주 집중 클립 N개 · 완료한 실행 M개` (전진 지표)

---

## 4. 주간 5분 정리 (매주 일요일)
1. 14일 이상 `active`에 머문 클립은 자동으로 `reference`로 내린다 (“안 썼다면 지금 급한 게 아니다”).
2. `scripts/build_feed.py`를 실행해 `data/widget-feed.json`과 `README.md` 요약 섹션을 갱신한다.
3. Elara는 `PREMISE.md`의 P1~P3 중 완료된 것이 있으면 상태를 바꾸고 다음 1액션 한 줄만 수정한다.

---

## 5. 위젯 연결 구조 (Single Source of Truth)

```text
[Muse / 인스타] ──(1차 게이트: PREMISE.md 대조)──▶ [GitHub insight-vault/clips/*.md]
                                                           │
                                              (scripts/build_feed.py)
                                                           ▼
                                              [data/widget-feed.json]  ◀── 초경량 단일 진실 원천 (<15KB)
                                                   ╱            ╲
                                                  ▼              ▼
                                     [Claude Duet 보관함]   [홈 화면 / 웹 위젯]
                                      (상세 탐색·실행)       (1초 확인: 다음 1액션)
```

위젯은 더 이상 Claude Artifact(로그인 세션 의존, 장문 DOM)를 긁지 않고, **`data/widget-feed.json`** 하나만 읽어 **진행 중인 프로젝트 1~3개와 오늘의 1액션**만 렌더링한다.
