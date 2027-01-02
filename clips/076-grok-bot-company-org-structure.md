---
title: "봇 회사 조직도 — Chief of Staff 1 + PM 1 + 워커 30+ (Grok Bot 7일 셋업 블루프린트)"
creator: "Angelic (@hellangel_DD) — 원본 아티클 broke boy (@0xfuckpoverty)"
category: AI
platform: "x"
url: "https://x.com/hellangel_DD/status/2139082695716086195"
date_saved: 2027-01-02
favorite: false
status: reference
project: none
source: manual
type: clip
tags: [agents, ai-team, org-structure, loops, handoff, grok]
chips: [봇조직도, 핸드오프, 루프와그래프]
---

# 봇 회사 조직도 — Chief of Staff 1 + PM 1 + 워커 30+ (Grok Bot 7일 셋업)

## 핵심 한 줄
단일 챗 하나로 다 시키지 말고 조직을 짜라는 블루프린트: CEO(본인) 아래 Chief of Staff(라우팅·우선순위) 1, PM(작업 분해·진행 추적) 1, 전문화된 워커 30+로 나누고, 루프(품질 기준 통과까지 반복)와 그래프(봇→봇 자동 인계)로 돌리는 7일 셋업. 출처로 Lauren Tan(SpaceXAI)의 Grok Bot 운영 방식을 인용.

## 요약 (원본 아티클, 2026-10-18, 조회 180만 · 북마크 1.4천)
- **3대 규칙**: ① 프로젝트마다 목표 1개 = 그래프 1개 (노드마다 소유자·입력·출력·완료선 1개씩) ② 봇 하나에 일 하나 (PM과 워커 겸임 금지) ③ 어떤 봇도 혼자 일하지 않음 — 공유 메모리에서 읽고 결과를 다시 씀.
- **조직도**: CEO와 직접 말하는 건 Chief of Staff와 PM 둘뿐. 나머지는 전부 CoS를 거침. "모두가 모두와 말하면" 스케일이 안 남.
- **CoS 프롬프트 요지**: 매일 PM·워커 보고를 전부 읽고 우선순위 5개를 만들어 올바른 봇에 배정, 불명확하면 CEO에게 질문, 결과는 "한 일 / 막힌 것 / 다음" 3줄로 요약.
- **PM 프롬프트 요지**: 목표를 3–5개 작업으로 분해 (소유자·마감·성공 체크 포함), 4시간마다 done/in progress/blocked로 보고, 막히면 다른 봇으로 재배정하거나 CEO에게 보고.
- **워커**: 처음엔 30개가 아니라 3개 (research, writer, coder)부터. 워커마다 입력 1 · 출력 1 · 스킬 1 · 스타일 규칙 1.
- **루프 예시**: Writer 초안 → Reviewer 채점 → 8/10 미만이면 Writer로 반려, 통과까지 반복. **그래프 예시**: Research → Writer → Reviewer → Publisher 자동 인계.
- **메모리/핸드오프**: 작업 후 보고 포맷 고정 (Task / Result / Next action / Blocked by), Google Doc·Notion·텍스트 파일에 저장. 새 봇은 마지막 보고를 읽고 "0부터 다시 시작하지 말고 이어서" 진행. 핸드오프는 원본 채팅 로그가 아니라 구조화된 요약만.
- **스케일**: 잘 되는 워커를 복제 (writer_bot_newsletter / _twitter / _blog) — 발명이 아니라 복제로 늘림. CEO의 하루 결정은 3개만: 우선순위, 막힌 것, 최종 승인.

## 댓글 반응 (본 게시물 기준)
- 본 게시물 (2027-01-01 게시): 조회 13,006 · 좋아요 81 · 북마크 231 · 댓글 1개뿐 — "@bot 이 영상 보고 우리도 이렇게 만들자"는 봇 소환이 전부. 팩트체크·반론 없음.
- 본 게시물 자체는 "3,000달러짜리 강좌보다 낫다"는 과장 래퍼고 실물은 인용된 10월 아티클. Lauren Tan이 실제로 SpaceXAI에서 30+ 봇을 운영한다는 주장은 아티클 저자의 서술뿐, 독립 검증 없음.

## 나비스 메모
- Elara의 AgentPeerChat + 핸드오프 프로토콜 v2 (목표/입력/출력/금지/다음 수신자 5줄)와 구조가 거의 같음. 차이점: 이 블루프린트는 CoS라는 라우팅 전담 역할과 "8/10 미만 반려" 같은 수치형 품질 루프를 명문화한 것 — P3 배석표 다듬을 때 가져올 만한 부품 2개.
- 다만 Grok Bot 전용 셋업이라 그대로 이식은 안 되고, 30+ 워커는 현재 규모(에이전트 3~4개)에 과함. P3 active 슬롯이 이미 차 있어 reference로 보관 — 배석표 개정 시 꺼내 볼 1순위 후보.
