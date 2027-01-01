# 위젯 & 에이전트 실전 연결 가이드 (Pipeline v2.4)

`elara-form/insight-vault`는 이제 **GitHub Actions 자동 빌드**로 `PREMISE.md` · `clips/` · `ideas/` · `data/words.json`이 바뀔 때마다 `data/widget-feed.json`과 `docs/widget-feed.json`이 자동 갱신됩니다.

---

## 1. 실시간 연결 주소 (로그인 불필요)

- **Raw JSON 피드 (위젯·에이전트 공용 SSOT)**:
  `https://raw.githubusercontent.com/elara-form/insight-vault/main/data/widget-feed.json`
- **실시간 공전 뉴로 보드 (GitHub Pages)**:
  `https://elara-form.github.io/insight-vault/`
- **실시간 1초 위젯 화면 (GitHub Pages / 웹 위젯용)**:
  `https://elara-form.github.io/insight-vault/widget.html`

---

## 2. Galaxy / 폰 홈 화면 위젯 연결 방법

### 방법 A — 가장 빠른 연결 (웹 위젯 / 바로가기)
1. Galaxy 홈 화면에서 **웹 위젯 앱**(또는 Chrome/삼성 인터넷 홈 화면 추가)에 아래 URL을 등록:
   - `https://elara-form.github.io/insight-vault/widget.html` (4×2 위젯 최적화)
   - `https://elara-form.github.io/insight-vault/` (전체 공전 뉴로 보드)
2. GitHub에 새 클립이나 `PREMISE.md`가 푸시되면 1분 내로 자동 반영됩니다.

### 방법 B — Claude 앱 홈 화면 위젯 생성 프롬프트 (복붙용)
```text
아래 공개 JSON URL에서 `widget_glance` 배열을 읽어 홈 화면 위젯(4×2)을 만들어줘.
URL: https://raw.githubusercontent.com/elara-form/insight-vault/main/data/widget-feed.json

표시 규칙 (1초 안에 읽혀야 함):
1. 상단 헤더: "ELARA · AX FOCUS" + 오른쪽에 "집중 {stats.active}/15 · 완료 {stats.applied}"
2. P1(Level 1), P2(Level 2→3), P3(Level 4) 3줄만 표시:
   - 각 줄: [P1/P2/P3 배지] + next_action (1줄 요약)
   - 바로 아래 작은 글씨로 top_tip.extract("🎁 ...") 1줄만 표시
3. 위젯 탭 시 https://elara-form.github.io/insight-vault/ 열기.
4. 장문 요약, 안 본 개수(67개 등), 메모 입력창은 절대 넣지 말 것.
```

### 방법 C — Muse(나비스) Galaxy 위젯 갱신 지시 프롬프트 (복붙용)
```text
내 기존 Galaxy AI 작업현황 위젯에 `elara-form/insight-vault`의 최신 JSON 피드를 연결해줘.
데이터 소스: https://raw.githubusercontent.com/elara-form/insight-vault/main/data/widget-feed.json
`widget_glance`의 P1·P2·P3 각각의 `next_action`과 `top_tip.extract` 1줄만 주기 갱신으로 띄워줘.
```

---

## 3. 나비스(Muse) × Claude Duet 전환 지시서 (복붙용 · v2.9 최종본)

### 나비스(Muse)에게 보낼 전환 지시 (그대로 복붙)
```text
insight-vault 파이프라인이 v2.9(Pull 기반 + 루미 비서 UI)로 개편됐어.
앞으로 새 클립을 저장하기 전에 반드시 저장소의 `PREMISE.md`와 `PIPELINE.md`를 먼저 읽어줘.

1. `status: to_watch`는 더 이상 쓰지 마.
2. 인스타 자동 동기화 기본값은 `status: reference`(1면 비노출)로 저장해.
3. `PREMISE.md`의 P1(Level 1 Git 매뉴얼) / P2(Level 2→3 영상·릴스 편집) / P3(Level 4 AI 팀·위젯)에 이번 주 바로 쓰일 때만 `status: active`로 두고, 아래 frontmatter 필드를 꼭 채워줘 (`build_feed.py`가 자동으로 읽어 실시간 보드·위젯에 바로 띄워줘):
   - `project`: `P1-level1-manual` | `P2-level23-video-pipeline` | `P3-level4-ai-team`
   - `icon`: 주제에 어울리는 이모티콘 1개 (예: `"🎬"`)
   - `short`: 뉴로 맵 위성용 짧은 라벨 (예: `"11스킬 순서"`)
   - `extract`: 구체적 수치·순서·구간이 담긴 뽑아먹을 핵심 1문장
   - `secretary_tip`: 루미 비서가 Elara에게 친근하게 건네는 채팅 말투 1~2문장
   - `skip_check`: 스킵 구간 + `제대로 아는지 체크` 1줄 질문 (`PREMISE.md` 기준선 참고)
   - `chips`: `[키워드1, 키워드2, 키워드3]`
4. 내가 대전제 형상이나 번뜩 떠오른 아이디어를 말하면 `clips/` 말고 `ideas/` 폴더에 저장해줘.
5. GitHub `elara-form/insight-vault`에 `[적용요청]` 이슈가 올라오면 확인하고 실행 계획을 잡아줘.
6. 푸시만 하면 GitHub Actions가 `widget-feed.json`과 실시간 보드/위젯을 자동 갱신하니까 별도 수동 빌드는 안 해도 돼.
```

### Claude Duet에게 보낼 전환 지시 (그대로 복붙)
```text
인사이트 보관함이 Pull 기반 v2.9로 개편됐고, 실시간 공전 뉴로 보드(https://elara-form.github.io/insight-vault/)로 자동 배포돼.
앞으로 브리핑하거나 인사이트를 다룰 때 67개 전체 원석을 훑지 말고 아래 JSON 하나만 읽어줘:
https://raw.githubusercontent.com/elara-form/insight-vault/main/data/widget-feed.json

규칙:
1. "안 본 것 67개" 같은 누적 부채 지표는 쓰지 말고, `projects`(P1~P3)의 `next_action`과 `active_clips`의 `secretary_tip`·`extract` 중심으로만 브리핑해줘.
2. 스킵 제안할 때는 `PREMISE.md`의 `Skill Baseline`을 기준으로 `제대로 아는지 체크` 질문을 1줄 붙여줘.
3. 내가 "써먹었어/뽑아먹었어"라고 한 클립은 `status: applied`로 바꾸고 `active`에서 빼줘.
```
