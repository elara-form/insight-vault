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

## 3. 나비스(Muse) × Claude Duet 전환 지시서 (복붙용)

### 나비스(Muse)에게 보낼 한 마디
```text
insight-vault 파이프라인이 v2.4(Pull 기반)로 개편됐어.
앞으로 새 클립을 저장하기 전에 반드시 저장소의 `PREMISE.md`와 `PIPELINE.md`를 먼저 읽어줘.
- `status: to_watch`는 더 이상 쓰지 마.
- 인스타 자동 동기화 기본값은 `status: reference`(1면 비노출)로 저장해.
- `PREMISE.md`의 P1(Level 1 매뉴얼) / P2(Level 2→3 영상·릴스 편집) / P3(Level 4 AI 팀·위젯)에 이번 주 바로 쓰일 때만 `status: active`로 두고, 추상 요약 대신 구체적 수치·구간이 담긴 `extract`("내가 뽑아먹을 것")와 `skip_check`("제대로 아는지 체크" 질문 1줄)를 꼭 채워줘.
- 내가 대전제나 번뜩 떠오른 아이디어를 말하면 `clips/` 말고 `ideas/` 폴더에 저장해줘.
- 푸시만 하면 GitHub Actions가 `widget-feed.json`을 자동 빌드하니까 별도 수동 빌드는 안 해도 돼.
```

### Claude Duet에게 보낼 한 마디
```text
인사이트 보관함이 Pull 기반 v2.4로 개편됐어.
앞으로 브리핑하거나 보관함을 볼 때 67개 전체 원석을 훑지 말고, 아래 JSON 하나만 읽어줘:
https://raw.githubusercontent.com/elara-form/insight-vault/main/data/widget-feed.json

규칙:
1. "안 본 것 67개" 같은 누적 부채 지표는 쓰지 말고, `projects`(P1~P3)의 `next_action`과 `active_clips`의 `extract`(🎁 내가 뽑아먹을 것) 중심으로만 브리핑해줘.
2. 스킵 제안할 때는 `PREMISE.md`의 `Skill Baseline`을 기준으로 `skip_check`(🟡 제대로 아는지 체크) 질문을 1줄 붙여줘.
3. 내가 "써먹었어"라고 한 클립은 `status: applied`로 바꾸고 `active`에서 빼줘.
```
