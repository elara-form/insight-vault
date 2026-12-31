---
title: "The Prompting Playbook 원본 강연 정리 — Margot van Laar (Anthropic), Code with Claude London"
creator: "Margot van Laar (Anthropic Applied AI Engineer)"
category: AI
platform: "youtube"
url: "https://www.youtube.com/watch?v=G2B0YWuJUgI"
date_saved: 2026-12-29
favorite: false
status: active
source: manual
type: clip
tags: [claude, prompting, anthropic, evals, agents]
project: P1-level1-manual
extract: "지침·매뉴얼이 안 먹힐 때 고치는 2가지 기술 — ① role/guidelines/policy/tone을 태그로 분리 ② '기본 통과 / 과거 실패 / AI가 멈출 경계' 3종 체크리스트로 테스트"
skip_check: "34분 풀영상 정주행은 스킵 OK — 체크: 지침이 안 먹힐 때 '프롬프트를 통째로 새로 쓰기' 대신 '실패 사례 3개를 놓고 태그부터 정리'해 본 적 있나? 애매하면 ①② 원칙만 5분 확인"
---

# The Prompting Playbook 원본 강연 정리 — Margot van Laar (Anthropic), Code with Claude London

## 핵심 한 줄

프롬프트 작업의 대부분은 새로 쓰기가 아니라 디버깅이다 — 평가(eval)를 먼저 깔고, 실패 모드를 하나씩 측정하며 고치는 Anthropic 실전 플레이북.

## 메모

클립 055의 X 게시물이 "비밀 영상"처럼 포장한 원본. Code with Claude London 마지막 브레이크아웃 세션(약 34분), 공식 세션 페이지 https://claude.com/code-with-claude/session/ldn-the-prompting-playbook. 두 시나리오로 진행: (1) 모델 마이그레이션 후 깨진 프로덕션 프롬프트 디버깅, (2) 에이전트 신규 구축. 핵심 원칙 — ① 평가가 출발점: control(항상 통과해야 할 기본)/edge(과거 실패)/capability boundary(사람에게 넘기거나 거절해야 할 경계) 세 종류 케이스 없이 개선 여부를 알 수 없고, 실패 원인이 행동 변화인지 능력 부족인지부터 가른다. ② 일반 위생 먼저: XML 태그로 role/guidelines/policy/tone을 분리하고, "너는 사람이야" 같은 거짓 정체성과 복붙한 웹 콘텐츠를 제거하는 것만으로 실패 케이스가 통과. 읽는 사람이 구분 못 하면 모델도 못 한다. ③ 정보 보류 실패: 옛 모델용 방어 패치("틀린 정보 주지 말고 URL로 보내라")를 새 모델이 과하게 따라, 데이터가 있는데도 답을 withheld — 방어 패치는 왜 넣었는지 버전 관리하고, 지시는 양면으로 쓴다. ④ 계산 실패: "정확히 계산하라"는 지시는 능력을 못 만든다 — 계산 도구를 줘야 한다 ("Instructions don't add capability"). ⑤ 에스컬레이션 실패: 비용 한쪽만 쓰면 모델이 그쪽으로 과최적화 — 트레이드오프는 양쪽 비용을 다 적는다. ⑥ 출력 계약: XML 출력 형식 + stop sequence, 복잡하면 structured outputs — 수정이 전부 프롬프트에 있는 게 아니라 하네스에도 있다. ⑦ 신규 구축(직원 스케줄링 에이전트): Sonnet 4.6 기본 전패, Opus 4.7도 전패(위반만 감소), Opus 4.7+adaptive thinking 전원 통과지만 토큰·지연 3배, Sonnet+개선 프롬프트는 출력 토큰 부족으로 실패 — 최종 승자는 생성→평가(위반 근거 제시)→수리 3개 프롬프트 루프로, 전원 통과 + 토큰·지연 최소, 평가 프롬프트에 런타임 소프트 제약을 자연어로 추가할 수 있는 유연성까지. Elara 적용점: 마케팅 프롬프트/에이전트 작업도 "잘 써라"가 아니라 평가 케이스 → 실패 모드 하나씩 → 도구·구조로 고치기.

## 출처

- 원본 영상: [https://www.youtube.com/watch?v=G2B0YWuJUgI](https://www.youtube.com/watch?v=G2B0YWuJUgI)
- 공식 세션 페이지: [https://claude.com/code-with-claude/session/ldn-the-prompting-playbook](https://claude.com/code-with-claude/session/ldn-the-prompting-playbook)
- 강연 심층 요약: [https://the-agent-daily.org/agentnews-experimental/deep-dives/the-prompting-playbook](https://the-agent-daily.org/agentnews-experimental/deep-dives/the-prompting-playbook)
- 경유 게시물(클립 055): [https://x.com/Grow_withAI/status/2137722030564966431](https://x.com/Grow_withAI/status/2137722030564966431)
