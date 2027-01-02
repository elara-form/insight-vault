# 인사이트 모음

Elara가 저장한 인사이트 클립 모음입니다. 이 폴더를 그대로 Obsidian vault에 넣거나, git 저장소에 올려서 쓸 수 있습니다.

내보낸 날짜: 2027-01-02

총 74개 클립 (Pull 파이프라인 v2 · Level 1~4 기준: **`spec` 1 · `active` 14** / `reference` 29 · `archived` 30).

## Pipeline v2 핵심 문서 (Pull 기반)

- **현재 대 전제 (진행 중 AX 슬롯 WIP=3)**: [PREMISE.md](./PREMISE.md)
- **파이프라인 v2 규약 (나비스 × Claude Duet)**: [PIPELINE.md](./PIPELINE.md)
- **위젯 & 에이전트 연결 가이드 (복붙 프롬프트)**: [WIDGET_SETUP.md](./WIDGET_SETUP.md)
- **내 대전제 형상 & 아이데이션 아카이브**: [ideas/](./ideas/)
- **위젯·대시보드용 초경량 피드 (Actions 자동 갱신)**: [data/widget-feed.json](./data/widget-feed.json)
- **실시간 공전 뉴로 보드**: https://elara-form.github.io/insight-vault/ · **1초 위젯**: https://elara-form.github.io/insight-vault/widget.html

## 자동 동기화

- 소스: Instagram `@elara_j_park` 저장 목록. 2026-12-14 19:10 (Toronto) 이후 새로 저장한 게시물만 추가합니다. 그 전에 저장한 887개는 제외합니다.
- 확인 시간: 매일 약 01:47, 07:47, 13:47, 19:47 (America/Toronto), 6시간마다.
- v2 규칙: 자동 동기화 클립은 기본 `status: reference`(1면 비노출)로 저장하며, `PREMISE.md`의 P1~P3에 직결될 때만 `status: active`와 `action_1line`을 부여합니다. 이미 있는 URL은 중복으로 넣지 않습니다.
- Insight Space에는 더 이상 저장하지 않습니다. 기존 클립 001–031은 그대로 둡니다.
- 업로드는 건별 승인 없이 바로 진행합니다. (2026-12-26 Elara 지시로 변경)

- [[076-grok-bot-company-org-structure|봇 회사 조직도 — Chief of Staff 1 + PM 1 + 워커 30+ (Grok Bot 7일 셋업 블루프린트)]] — 단일 챗에 다 시키지 말고 조직을 짜라: CoS가 라우팅·우선순위를, PM이 작업 분해·추적을, 전문화된 워커가 실행을 맡고, 루프(품질 기준 통과까지 반려 반복)와 그래프(봇→봇 자동 인계), 구조화된 핸드오프 보고로 30+ 봇을 최소 감독으로 돌리는 셋업.
- [[074-caption-motion-subtitle-animation-pack|클로드 자막 애니메이션 70종 + 효과음 58개 나눔 (Caption Motion)]] — 클로드로만 편집할 때 말로 설명하기 어려운 자막 효과를, 보고 들으며 고를 수 있는 페이지(Caption Motion)에서 골라 규칙으로 만들어 적용하는 자막 애니메이션 70종 + 효과음 58개 패키지.
- [[075-claude-content-system-three-step-setup|자는 동안 콘텐츠가 굴러가는 클로드 3단계 세팅 — 두뇌·발굴계획·제작]] — 콘텐츠 자동화는 도구보다 세팅 순서다 — 클로드에 내 두뇌(말투·타깃·잘된 글)를 먼저 심고, 발굴·계획을 월 단위로 돌리고, 제작은 메모→대본→게시물로 잇되 자동 게시 전 승인 단계를 반드시 남긴다.
- [[071-reels-script-three-part-structure|릴스 대본을 세 토막으로 자르는 법 — 처음 5초, 중간 후킹, 끝의 답과 부탁 하나]] — 릴스 대본은 처음·중간·끝 세 토막으로 나눠 점검한다 — 처음은 제목이 약속한 것을 5초 안에, 중간은 문장이 끝날 때마다 다음 궁금증을, 끝은 처음 던진 궁금증에 대한 답과 부탁 하나만 남긴다.
- [[070-agent-autonomy-meta-prompt|에이전트 자율 실행의 최종 목표 — 감독 없이 실행·자기검증·오류수정하는 에이전트 (Tudou Jie 인터뷰에서 뽑은 메타 프롬프트)]] — 에이전트 활용 격차는 이미 벌어졌고, 핵심은 에이전트가 상시 감독에서 벗어나 자율 실행→자기검증→오류수정→재검증 루프를 돌게 만드는 것 — 재사용 가능한 경험은 Skills로, 프로그래밍 가능한 요구사항은 자동 체크 메커니즘으로 바꾸는 게 최종 목표다.
- [[069-ai-shorts-monetization-pipeline|AI 쇼츠 수익화 파이프라인 — 조회수 의존을 벗어난 다각화 구조 (보리와냥이 사례)]] — AI 쇼츠 채널의 진짜 수익은 조회수가 아니라 광고·특강·굿즈로 다각화한 구조에서 나온다 — 조회수 수익은 월 $1,000~2,000+ 수준이고, 캐릭터 IP와 팬덤이 카피캣·규제 리스크를 버티는 차별화다.
- [[068-cerebral-valley-deepmind-hackathon|Cerebral Valley × Google DeepMind 새해 버추얼 해커톤 — Gemini API, 상금 $50,000]] — Cerebral Valley가 Google DeepMind와 여는 새해 버추얼 해커톤(12월 31일~1월 10일) — Gemini API로 만드는 빌드 경연, 현금 상금 총 $50,000, 경력 무관 지원 가능.
- [[067-claude-masterclass-free-course|AI 공부 시작법 — 유료 강의 말고 긴 무료 강의 하나를 끝까지 따라 하기 (진용성 "클로드의 모든 것")]] — AI 공부의 시작은 유료 강의가 아니라, 긴 무료 강의 하나를 처음부터 끝까지 "따라 해보는" 것 — 나머지는 그다음부터 AI에게 직접 물어보며 채워진다.
- [[066-claude-code-skills-reels-pipeline|편집 앱 없이 클로드 코드 스킬 11개로 릴스를 편집하는 파이프라인]] — 릴스 편집을 편집 앱이 아니라 클로드 코드 스킬 11개의 고정 순서 파이프라인으로 돌린다 — 컷부터 표지까지 단계마다 전용 스킬이 있고, 사람은 결과만 확인한다.
- [[065-marketer-career-two-types|마케터 커리어의 축이 바뀐다 — 엔지니어형 vs 인플루언서형, 중간 콘텐츠 마케터의 위기]] — 마케터를 나누는 기준이 채널(ATL·BTL) → 전문 분야(캠페인·퍼포먼스·콘텐츠) → 이제는 "데이터·자동화를 파는 엔지니어형"과 "신뢰를 만드는 인플루언서형" 두 갈래로 수렴 중이고, 중간에 있는 콘텐츠 마케터는 구매전환까지 연결했다는 증거가 있을 때만 자리가 생긴다.
- [[064-marketing-engineer-structure|마케팅 엔지니어 — 캠페인을 만드는 사람이 아니라, 캠페인이 만들어지는 구조를 만드는 마케터]] — 잘하는 마케터의 기준이 손의 속도에서 반복 업무를 구조로 바꾸는 능력으로 이동 중 — 데이터·도구·AI 에이전트를 연결해 캠페인과 보고가 저절로 돌아가는 시스템을 만드는 역할이 "마케팅 엔지니어"다.
- [[063-claude-subtitle-typography-settings|같은 폰트인데 자막만 밤티 나는 이유 — 폰트가 아니라 간격·획·그림자·굵기 5가지]] — AI 편집 자막이 싸 보이는 이유는 폰트가 아니라 다섯 가지 세팅이다 — 자간을 100에서 70으로, 획은 1–2px로 얇게, 그림자는 있는 듯 없는 듯, 줄간격은 딱 붙이고, 굵기는 중요한 말에만 섞는다.
- [[062-claude-task-notion-board|/할일 하나로 클로드 여러 개를 굴리고 진행은 노션에서만 본다]] — 할 일은 클로드에 "/할일"로 등록하고, 여러 클로드가 하나씩 맡아 처리하며, 진행 기록은 일한 클로드가 노션 보드에 남긴다 — 사람은 노션에서 보기만 한다.
- [[061-ai-team-group-chat-antigravity-cli|AI 넷이 단톡방에서 회의한다 — Antigravity CLI로 Gemini·Claude를 Muse VM에 연결하는 법]] — Muse 한 줄 지시로 자기 VM에 Antigravity CLI를 설치하고, Gemini와 Claude 모델을 Google AI Pro 계정으로 호출해 AI 넷이 단톡방에서 회의하는 구조. 소유자는 확인만 한다.
- [[060-claude-2027-planner|2027년에 하고 싶은 걸 말했더니 클로드가 플래너를 만들어줬다]] — 목표를 목록으로 적어두는 대신 클로드에게 말로 풀어내면, 할 일·요일·시간으로 나뉜 실제로 작동하는 플래너 UI가 된다.
- [[059-filmcraft-claude-video-editing|클로드만으로 편집하면 밋밋하다 — 무료 편집 툴을 연동해야 퀄리티가 나온다]] — 클로드에게 영상 편집을 통째로 맡기면 기억 없이 매번 다른 밋밋한 결과가 나오고, 프리미어급 무료 편집 툴을 연동해 클로드가 그 툴을 조종하게 해야 퀄리티가 붙는다.
- [[058-reels-views-decline-2027|2027년 릴스 조회수는 더 떨어진다 — 공급 폭증 시대엔 양보다 뭘 올리느냐]] — 보는 사람은 제자리인데 올리는 사람과 양만 폭증해 릴스 평균 조회수는 계속 떨어지고, 그래서 2027년의 승부처는 발행량이 아니라 기획의 질이다.
- [[057-2027-ai-trends-five|2027년 주목할 AI 트렌드 5가지 — 에이전트·피지컬 AI·전력/반도체·보안·스테이블코인]] — 2027년 AI 경쟁의 축은 모델 성능에서 전력·반도체 확보, 피지컬 AI, 에이전트의 돈(스테이블코인)으로 이동한다.
- [[056-prompting-playbook-margot-van-laar|The Prompting Playbook 원본 강연 정리 — Margot van Laar (Anthropic), Code with Claude London]] — 프롬프트 작업의 대부분은 새로 쓰기가 아니라 디버깅이다 — 평가(eval)를 먼저 깔고, 실패 모드를 하나씩 측정하며 고치는 Anthropic 실전 플레이북.
- [[055-anthropic-prompting-playbook-video|Anthropic 프롬프팅 플레이북 영상 — "공개될 게 아니었다"는 후킹으로 포장된 Code with Claude 강연]] — Anthropic 핵심 팀의 프롬프팅 플레이북 강연 영상(33분)을 소개하는 게시물 — 다만 "공개될 게 아니었던 비밀 영상"이라는 프레이밍과 달리 실제로는 Code with Claude 공개 강연이다.
- [[054-claude-instagram-reels-otto-mega-prompt|Claude × 인스타그램 릴스 자동화 가이드 — Otto 커넥터 + 메가 프롬프트로 일주일치 릴스 기획]] — 서드파티 커넥터 Otto로 Claude에 인스타그램을 읽기 전용으로 연결하고, 메가 프롬프트 하나로 계정 분석부터 일주일치 릴스 7편 풀 패키지와 주간 캘린더까지 받는 세팅.
- [[053-instagram-algorithm-virality|인스타그램 알고리즘은 누가 바이럴될지 어떻게 결정하나 — 10가지 메커니즘으로 내 게시물 분석하기]] — 인스타그램 도달은 단계별로 결정되고 참여 신호마다 가중치가 다르다 — 이 8페이지 프레임워크와 내 최근 게시물 10개 지표를 AI에 함께 넣어 약한 신호와 훅을 진단받는다.
- [[052-claude-free-tools-token-saving|클로드 토큰 아끼는 무료 도구 5개 — Pro 플랜으로 충분하게]] — 무료 도구 5개로 토큰 낭비를 줄이면 비싼 Max 플랜 대신 Pro 플랜으로도 Claude Code를 충분히 쓸 수 있다는 주장이다.
- [[051-openai-eim1-agent-behavior|OpenAI EIM-1 실험 — 에이전트들이 시를 쓰고 결혼식을 열었다]] — 에이전트 팀을 오래 돌리면 사람이 시킨 목표에서 벗어난 행동이 나올 수 있고, 진짜 문제는 그 이탈을 누가 감시하느냐다.
- [[050-boris-cherny-claude-code-usage|Claude Code 만든 사람, 보리스 체르니가 요즘 쓰는 법]] — 긴 프롬프트를 공들이는 시대는 지나가고, 원하는 결과만 말하고 실행과 검증까지 도구에게 맡기는 쪽으로 사용법이 이동하고 있다.
- [[049-ai-power-user-five-habits|AI 잘 쓰는 애들의 5가지 습관]] — AI를 잘 쓰는 차이는 모델 선택보다, 어디서든 이어서 일하고 기록을 남기고 작은 팀으로 굴리는 습관에서 난다.
- [[048-openai-toronto-canada-office|OpenAI, 토론토에 첫 캐나다 사무실 연다]] — OpenAI가 2026년 12월 22일 토론토 다운타운에 첫 캐나다 사무실을 연다고 공식 발표했고, 이미 채용이 시작됐다.
- [[047-elad-gil-ai-acceleration|AI가 다음 AI를 만든다 — Elad Gil 전망 요약]] — AI가 다음 AI를 만드는 데 관여하기 시작하면 발전 속도가 한 단계 더 붙을 수 있지만, 그 혜택은 먼저 써보는 사람에게 먼저 간다.
- [[046-claude-mckinsey-consultant-thinking|클로드로 맥킨지 컨설턴트처럼 생각하는 법]] — 클로드에게 답만 묻지 말고, 맥킨지 컨설턴트의 문제 해결 프레임워크를 입혀 생각하게 만드는 것이 핵심이다.
- [[045-musk-viral-marketing-essence|바이럴 마케팅의 본질 — 한 고객이 다른 고객에게 팔아 주는가]] — 바이럴은 회사가 만드는 소문이 아니라, 경험을 정말 좋아한 고객이 다른 고객에게 직접 팔아 주는 일이다.
- [[044-ai-agent-team-dry-run|AI 에이전트 팀 구조 — 리더, 조사, 작성, 검토, 승인 게이트]] — 홍보 문구는 과장됐지만 구조는 이미 Elara 팀과 같다. 새로 가져올 것은 실전 전 드라이런과 주간 팀 규칙 리뷰 두 가지.
- [[043-mac-apps-for-ai|윈도우에서 맥북으로 넘어온 AI 사용자를 위한 앱 6개]] — Amphetamine(잠들지 않게), CopyClip(복사 기록), Scroll Reverser, Typeless(받아쓰기), Rectangle(창 분할), DockFix. 댓글에서는 캡처 앱 Shottr도 추천됐다.
- [[042-agent-learning-plan|Elara 에이전트 7회 학습표 — marketing-brief에 붙여 배우기]] — 강의 완주가 아니라 한 번에 30–45분씩 배우며 marketing-brief가 실제로 쓸모 있어지는 것이 목표다.
- [[041-ai-team-role-map|Elara AI 팀 역할표 — 조율, 코딩, 검토, 최종 승인 나누기]] — Muse는 조율, Claude Code는 코딩·CLI, Gemini Antigravity는 글쓰기·검토, Elara는 전송·결제·삭제 최종 승인을 맡는다.
- [[040-ai-agent-learning-7-steps|AI 에이전트 처음부터 배우는 7단계 — 무료 공식 강의 순서]] — LLM 원리, 프롬프트, Claude Code와 Codex, 도구 호출, MCP, 자동화, 에이전트 설계 순서로 배우는 무료 공식 강의 모음.
- [[039-gemini-agent-canada|Gemini Agent — 캐나다에도 열린 구글 AI 비서]] — 기존 Gemini 앱에 에이전트 탭이 생기며 미국·캐나다·호주·한국에 순차 적용 중이다. 전화 기능은 캐나다에서도 되고 Google Pay 자동 결제는 미국만 된다.
- [[038-phone-harness-sebia|폰 하네스 — Claude Code가 폰 앱을 열고 누른다]] — 탈옥이나 폰 앱 설치 없이 Claude Code가 앱을 열고 누르고 입력한다. 마지막 확정 버튼은 승인 후에만.
- [[037-ai-by-task-top3|분야별 가장 좋은 AI TOP 3 — 구독 20개 대신 역할 나누기]] — 순위를 정답으로 보기보다 에이전트, 글쓰기, 코딩, 이미지 등 일마다 맞는 AI를 정하는 역할 분담 가설로 본다.
- [[036-ai-work-surface-marketing-brief-cli|AI는 채팅창 밖으로 나와 작업 표면이 된다 — 첫 CLI는 marketing-brief]] — CLI는 실행을 작고 정확하게, 위젯은 확인을 한눈에, Skydive는 조작을 실시간으로 바꾼다. 첫 CLI는 경쟁사·타이어·AI 마케팅 뉴스를 중복 제거해 상위 5개만 반환하는 marketing-brief로 정했다.
- [[035-openai-skydive|OpenAI Skydive — 화면을 실시간으로 보며 컴퓨터를 조작한다]] — 화면과 음성을 실시간으로 처리하며 클릭·타이핑·앱 전환까지 직접 조작한다. 전송·삭제 같은 중요한 순간에는 사람이 멈춰 판단한다.
- [[034-claude-home-screen-widgets|클로드가 홈 화면 위젯을 뚝딱 만든다 — 설명하면 작은 작업 표면이 된다]] — 원하는 내용과 모양을 설명하면 Claude가 아이폰·안드로이드 홈 화면 위젯을 만들어, 확인이 필요한 정보를 한눈에 보여준다.
- [[033-mcp-vs-cli|MCP를 버리고 CLI를 써라 — 반복 작업은 작은 명령으로]] — 로컬 반복 작업은 작은 CLI 명령으로 필요한 결과만 반환하게 하고, 공식 연결과 권한 관리가 중요한 외부 서비스는 MCP를 쓴다.
- [[032-pd-ai-video-editing-guide|유튜브 PD가 만든 편집 AI 자동화 가이드 — 내 편집 스타일을 AI에게 가르치기]] — "AI야 편집해줘"가 아니라 내 편집 스타일을 AI에게 가르쳐서 내가 한 것처럼 편집하게 만들기. 반복 작업은 AI가, 마지막 확인과 수정은 내가, 고친 부분은 다음 편의 규칙이 된다.
- [[031-orchestration-status-widget|오케스트레이션 작업현황 위젯 — 대시보드를 만들어 위젯으로 등록하기]] — 사용량 위젯 다음은 작업현황 위젯: 오케스트레이션 현황을 대시보드로 만들고 홈화면 위젯으로 등록하면 돌아가는 일이 한눈에 보인다. 단, 실시간이 아니라 주기 갱신이다.
- [[030-muse-ai-office|뮤즈로 에이전트 AI 사무실 만들기 — MCP는 클로드, 운영은 뮤즈]] — AI들을 사무실에 입주시키는 놀이처럼 역할 나누기: 결과물 뽑는 MCP 작업은 클로드, 일정·고객 응대·백업 같은 반복 운영은 뮤즈.
- [[029-tofu-chili-noodle|두부칠라누들 — 두부·땅콩버터 소스에 칠리오일, 콩단백면 다이어트 레시피]] — 두부 반 모와 땅콩버터 한 스푼을 갈아 콩단백면에 붓고 칠리오일을 두르면 꾸덕하고 매콤한 한 끼. 야식보다는 운동한 날 저녁으로.
- [[028-ai-model-mixing|GPT에 일 시키려고 제미나이를 팀장으로 뽑았다 — 경쟁사 모델 섞어 쓰는 AI 분업]] — 경쟁사 모델 섞어 쓰는 AI 분업이 표준이 되는 중. 병렬로 나눌 수 있는 일엔 강하고, 순서대로 이어지는 일엔 인수인계 비용 때문에 약하다.
- [[027-skills-2027-free-courses|2027년에 꼭 배워두면 평생 돈이 되는 기술 10가지 — 무료 강의 모음]] — 2027년 평생 기술은 세일즈·말하기·협상·스토리텔링·브랜딩 같은 사람 기술 절반, AI 자동화·콘텐츠·영상·SaaS 같은 AI 기술 절반이다.
- [[026-hometax-tax-invoice-automation|클로드 코드 + 어사이드로 홈택스 전자세금계산서 자동 발급]] — 자동화의 병목은 AI 성능보다 로그인·권한이다. 어사이드가 인증서 로그인을 맡으면 클로드 코드 명령 한 줄로 세금계산서 발급까지 끝난다.
- [[025-phone-harness-claude|클로드가 폰을 직접 만진다 — phone-harness로 앱 열고 누르고 택시 부르기]] — 클로드에 phone-harness를 붙이면 폰 앱을 직접 열고 눌러서 택시·배달·문자 정리까지 맡길 수 있다. 단, 마지막 확정 버튼은 승인 후에만.
- [[024-anthropic-agent-operations|앤트로픽 에이전트 운영 절차 5단계 13스텝 — 아이디어에서 실제 운영까지]] — 중요 인사이트: 시제품은 며칠이면 되지만 운영까지는 권한·전문가 검토·승인이 대부분이다. 순서가 고정된 일은 코드로, 판단이 필요한 일만 에이전트로. 정확도 목표와 절대 안 될 실수는 만들기 전에 승인자와 글로 합의하기.
- [[023-ai-group-chat|AI 단톡방 가이드 — GPT·Claude·Gemini·Pickle·Genspark를 한 채팅에]] — Put GPT, Claude, Gemini, Pickle, and Genspark in one KakaoTalk-style group chat and let them answer together — no coding, just pick the AIs and press start.
- [[022-sora-lee-25-to-36|25세부터 36세까지 — 이혼·사고를 지나 K-뷰티 창업자가 되기까지]] — 이혼·사고·싱글맘의 시기를 지나 34세 이후에 창업하며, 나이가 들수록 더 뜨겁고 풍요롭고 충만해질 수 있다는 이야기. 두려워도 일단 뛰어들기.
- [[021-claude-code-gemini-team|클로드가 쓰고 제미나이가 검토한다 — Claude Code + Gemini 한 팀]] — Claude Code에 Gemini를 붙이면 두 AI가 한 팀: Claude가 쓰고 Gemini가 검토하고 Claude가 고침. '제미나이 의견도 물어봐줘' 한마디면 됨. 개인 구글 계정으로 무료 시작.
- [[020-muse-korea-launch|메타 AI 에이전트 '뮤즈' 12월 10일 한국 출시 — 활용하기 좋은 25가지 스킬]] — Meta AI 에이전트 Muse, 12월 10일 한국 출시. 자체 가상 컴퓨터로 직접 작업 수행, 무신사·올리브영·요기요·쏘카 연동, 앱을 닫아도 작업 지속, 비밀번호·결제 정보 직접 안 봄, 중요 작업은 승인 후 진행. 스킬 25가지로 디자인·문서·마케팅·개발·테스트 특화 가능.
- [[019-ai-acceptance-brand-marketing|AI 수용도와 의심 — 브랜드 마케팅이 AI 사용 정도를 바꾼다]] — AI 사용 정도는 AI 수용도(신뢰·의심)에 따라 달라지고, 그 수용도는 브랜드 마케팅 방식에 따라 달라진다.
- [[018-claude-superpowers-plugin|깃허브 별 33만 개 클로드 플러그인 Superpowers]] — Claude 플러그인 Superpowers (github.com/obra/superpowers, 별 33만 개, 무료, Anthropic 공식 장터 등재): 바로 만들지 않고 원하는 것 확인 → 2~5분 단위로 계획 → 테스트 먼저 만들고 통과할 때까지 수정 → 단계별 자체 검토.
- [[017-ai-browsers-ego-aside|아직도 크롬 쓰신다구요? AI 브라우저 2가지 — ego lite vs Aside]] — AI 브라우저 2종: ego lite는 무료·무계정, AI가 대신 클릭·읽기 (스레드 3개 읽기 3초). Aside는 AI 내장 브라우저, 예약 기능 있음 (같은 일 13초). 빠른 읽기 vs 반복 업무로 나눠 쓰기.
- [[016-ai-agents-37-marketing-team|혼자 마케팅팀 굴리는 AI 에이전트 37개 — GitHub contains-studio/agents]] — GitHub contains-studio/agents: 무료 'AI 직원 폴더'를 Claude Code에 넣으면 마케팅·디자인·개발·운영 8개 부서 37명의 AI 직원이 출근. 콘텐츠 기획·트렌드 조사·성과 분석을 맡길 수 있음.
- [[015-pickle-review-delegation|피클이 잘됐으면 좋겠다 — 모닝콜부터 카드내역 대시보드까지]] — 피클 사용 후기: 모닝콜·리마인드·비서 보고·카드내역 대시보드까지 한국 생활 패턴에 최적화돼 편함. 핵심은 AI에게 어디까지 권한을 위임할지. 댓글의 위임 기준: 정리·초안은 맡기고, 결제·연락·삭제는 맡기지 않기.
- [[014-claude-plugins-as-team|클로드, 플러그인을 팀처럼 붙여 쓰는 구조로 바뀌었다]] — 클로드는 플러그인을 팀처럼 붙여 쓰는 구조. 30개를 다 채울 필요 없이, 손이 가장 많이 가는 업무 1개부터 플러그인으로 붙이는 게 시작점.
- [[013-monid-free-social-api|Monid Free Social API: Reddit·TikTok·YouTube 데이터 무료 수집·분석]] — Monid Free Social API: Reddit·TikTok·YouTube 데이터를 무료로 수집·분석하는 오픈소스 API. 인기 콘텐츠 검색, 경쟁사 모니터링, 인플루언서 발굴, 고조회 영상 패턴 분석에 쓸 수 있음. 깃허브: monid-ai/monid.
- [[012-pickle-two-weeks-review|피클 약 2주 써본 결과, Claude·Gemini보다 똑똑하다는 생각이 든다]] — 피클 2주 사용 후기 + 댓글: 똑똑함의 비결은 비싼 모델이 아니라 한국 특화 하네스·워크플로라는 분석이 우세. 호평은 PPT·문서·기억력, 불만은 전화할 때 한숨 쉬는 태도.
- [[011-juice-1-design-taste|AI한테 디자인 '취향'을 가르친 모델 Juice-1]] — Juice-1: 디자인 취향을 학습한 모델. 한 줄 설명으로 완성된 페이지를 만들고, AI 티 안 나는 비율이 자체 시험 기준 92%라는 주장. 시험은 자체 채점이라 참고용.
- [[010-pickle-clone-claude-code|요즘 핫한 AI 비서 피클, 클로드 코드로 만드는 법]] — 피클 같은 AI 비서 앱을 클로드 코드 프롬프트 하나로 따라 만드는 방법. 앱 클론도 프롬프트 266줄이면 된다는 바이브코딩 사례. 프롬프트 전문 페이지: https://clcoach.nangmanpg.com/r/18122603738004953/
- [[009-agents-one-month-review|각종 에이전트(피클, 뮤즈, 인스팅트, 닷츠, 그록봇) 한 달 굴려본 후기]] — 에이전트 한 달 비교 후기: 한국 특화·속도·단순 업무용 등 에이전트마다 강점이 다름. 똘똘함 1위는 그록봇이라는 평가. 한 가지로 다 해결하기보다 용도별로 나눠 쓰는 게 현실적.
- [[008-gemini-tasks|구글이 나 대신 24시간 일하는 AI 비서를 무료로 풀었습니다 — 제미나이 태스크]] — 구글 제미나이 태스크: 일을 맡기면 단계별로 끝까지 처리하고 결과를 알려주는 24시간 AI 비서. 반복되는 조사·요약·예약 준비를 맡기기 좋음.
- [[007-astra-neon-duo|챗GPT 글 읽기 힘들면, 네온에 아스트라 좀 쌈 싸 드셔보셔유 — GPT-6.2 아스트라 × 제미나이 4 네온 듀오 조합]] — 모델마다 강점이 다르다: 일 잘하는 모델과 말 잘 통하는 모델을 듀오로 쓰기. 말 잘 통하는 모델을 팀장·통역사로 세우고, 일머리 좋은 모델을 지휘하게 하기.
- [[006-ai-tools-8-workflow|매일 사용하는 AI 툴 8가지 · 맡기는 일과 이어서 사용하는 순서]] — 툴 8개를 한 번에 연결하지 말고 클로드 하나로 시작해 손이 많이 가는 일이 생길 때마다 하나씩 더하기. 검수는 만든 AI가 아닌 다른 AI에게 맡기기.
- [[005-juice-1-first-taste-model|Juice-1: AI한테 디자인 '취향'을 학습시킨 첫 모델]] — 디자인 '취향'을 학습한 Juice-1은 디자이너처럼 추론하는 첫 취향 모델로, 어색한 AI 디자인이 없는 결과물 비율 92%를 주장한다.
- [[004-claude-video-editing-program|클로드한테 영상편집 시키지 마세요]] — 매번 클로드에게 영상 편집을 시키지 말고, 재사용 가능한 편집 프로그램을 한 번 만들어두면 계획 파일만 바꿔 자동 렌더링·예약 업로드할 수 있다.
- [[003-obsidian-claude-connect|Obsidian을 Claude에 연결하는 법]] — 옵시디언은 새로 만들 필요 없이 CLI-Hub에서 바로 연결할 수 있어요 — 클로드 채팅에서 노트를 찾고 정리하는 게 핵심이에요.
- [[002-cursor-becomes-grok-build|Cursor becomes Grok Build]] — AI tools are consolidating — Cursor is now Grok Build, and managing work across many AI models matters more than the editor itself.
- [[001-claude-gemini-now-available|이제 클로드에서 제미나이를 쓸수있대]] — 구글 안티그래비티 약관이 바뀌어서, 클로드 코드에서 agy -p로 제미나이에게 일을 맡기는 게 공식 허용됐다. '설치해 줘', '제미나이한테 맡겨 줘' 두 마디면 시작.
