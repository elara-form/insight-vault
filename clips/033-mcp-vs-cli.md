---
title: "MCP를 버리고 CLI를 써라 — 반복 작업은 작은 명령으로"
creator: "클코치 (@cl.coach.ai)"
category: Marketing
platform: reel
url: "https://www.instagram.com/reel/Dg9sXW0PKoP/"
date_saved: 2026-12-15
favorite: false
status: reference
tags: [insight, marketing, cli, mcp, claude-code]
project: none
---

# MCP를 버리고 CLI를 써라 — 반복 작업은 작은 명령으로

## 핵심 한 줄

자주 반복하는 작업은 MCP 서버에 계속 연결하기보다, 원칙을 주고 Claude가 작은 CLI 명령으로 만들어 실행하게 하는 편이 가볍고 정확하다.

## 메모

- MCP는 AI가 외부 도구를 발견하고 호출하는 어댑터다. 도구 설명과 반환 데이터가 대화 맥락을 차지하고, 서버 연결 상태에 영향을 받는다.
- CLI는 터미널에서 직접 실행하는 명령이다. 필요한 값만 계산하거나 걸러서 짧게 반환하도록 설계할 수 있다.
- 예: 환불 건수만 알고 싶을 때 주문 1만 줄을 읽어오는 대신, `refund-count` 명령이 숫자 하나만 반환하게 한다.
- 캡컷·프리미어처럼 공식 MCP가 없는 도구도 로컬 명령이나 스크립트로 연결할 수 있다.
- 실패했을 때 명령을 직접 다시 실행해 어디서 막혔는지 확인하기 쉽다.
- 다만 MCP가 항상 나쁜 것은 아니다. 공식 연결, 인증, 권한 관리, 여러 클라이언트에서 같은 도구를 써야 하는 경우에는 MCP가 적합하다.
- 정리하면 로컬 반복 작업은 CLI, 외부 서비스의 공식 연결은 MCP다.
- 댓글 427개 중 앞 50개를 확인했다. 대부분 “CLI” 자료 요청과 DM 안내였고, 제작자가 말한 원칙 11가지의 실제 내용은 확인하지 못했다.

## 출처

[클코치 MCP vs CLI 릴스](https://www.instagram.com/reel/Dg9sXW0PKoP/)
