---
title: "AI는 채팅창 밖으로 나와 작업 표면이 된다 — 첫 CLI는 marketing-brief"
creator: "Elara (본인 생각)"
category: Marketing
platform: other
url: "https://muse.ai"
date_saved: 2026-12-15
favorite: true
status: reference
tags: [insight, marketing, artisan, cli, widget, skydive, marketing-brief]
project: none
type: note
---

# AI는 채팅창 밖으로 나와 작업 표면이 된다 — 첫 CLI는 marketing-brief

## 핵심 한 줄

CLI는 실행을 작고 정확하게, 위젯은 확인을 한눈에, Skydive는 조작을 실시간으로 바꾼다. 아티잔에게 남는 일은 도구를 더 많이 아는 것이 아니라, 어떤 반복 작업을 맡기고 어디서 사람이 멈춰 판단할지 정하는 것이다.

## 메모

### 세 게시물을 묶은 관점

- MCP vs CLI: 반복 작업은 넓은 도구 설명과 원본 데이터를 매번 대화에 올리기보다, 작은 명령이 필요한 결과만 반환하게 만든다.
- Claude 위젯: 확인이 필요한 정보는 채팅창을 열지 않아도 홈 화면에서 바로 볼 수 있게 꺼낸다.
- OpenAI Skydive: AI가 화면을 실시간으로 보며 직접 조작하되, 전송·삭제 같은 중요한 순간에는 사람이 멈춰 판단한다.
- 공통점은 AI가 답변하는 창에서 벗어나 실행, 확인, 조작이 일어나는 작업 표면 자체가 된다는 것이다.

### 첫 CLI 결정

Elara의 첫 CLI 프로젝트는 `marketing-brief`로 정했다.

```bash
marketing-brief --days 7
```

경쟁사·타이어·AI 마케팅 공개 뉴스를 모아 중복을 제거하고, 관련도 높은 5개만 짧게 반환한다. 전략 판단은 사람이 한다.

각 항목은 아래 다섯 가지만 보여준다.

- 날짜와 출처
- 핵심 변화 한 줄
- 왜 중요한지 한 줄
- 다음 액션 후보 한 줄
- 원문 링크

선택 옵션은 `--topic`, `--limit`, `--format markdown|json`, `--dry-run`이다. 이미 본 URL은 로컬 캐시에 기록해 다음 실행에서 제외할 수 있게 한다.

### 사람이 멈추는 지점

CLI는 수집, 중복 제거, 순위화까지만 한다. 아래는 Elara가 판단한다.

- 우리 브랜드에 실제로 중요한 소식인지
- 대응할 가치가 있는지
- 캠페인, 콘텐츠, 보고서 중 어디에 쓸지
- 내부 공유가 필요한지

### 안전 원칙

- 공개 정보만 사용한다.
- 회사 내부 자료, 로그인 정보, 비공개 문서는 사용하지 않는다.
- 출처와 날짜를 항상 붙인다.
- 확인되지 않은 주장은 사실처럼 쓰지 않는다.
- 실패하면 어느 출처에서 막혔는지 짧게 표시한다.
- `--dry-run`에서는 캐시를 바꾸지 않는다.
- 같은 명령을 다시 실행해도 결과가 크게 흔들리지 않게 한다.

### 첫 버전 완료 기준

- `marketing-brief --days 7` 한 번으로 상위 5개가 나온다.
- 중복 기사가 보이지 않는다.
- 각 항목에 날짜, 출처, 링크가 있다.
- 출력이 짧아서 바로 읽고 판단할 수 있다.
- 실패한 출처가 있어도 전체가 멈추지 않는다.

### Claude Code에 줄 첫 프롬프트

```text
경쟁사·타이어·AI 마케팅 공개 뉴스를 모아 중복을 제거하고 관련도 높은 5개만 반환하는 작은 CLI를 만들어줘.

명령 이름은 marketing-brief, 기본 실행은 marketing-brief --days 7 이야.
공개 출처만 사용하고 회사 내부 자료나 로그인 정보는 쓰지 마.
각 항목은 날짜, 출처, 핵심 변화, 왜 중요한지, 다음 액션 후보, 원문 링크만 보여줘.
--format json, --limit, --dry-run 옵션을 넣어줘.
실패한 출처가 있어도 전체가 멈추지 않게 하고, 어디서 실패했는지 짧게 알려줘.
먼저 파일 구조와 구현 계획을 보여주고 내 승인을 받은 뒤 만들어줘.
```

현재 상태는 설계 확정까지이며, 아직 구현하지 않았다. 다음 단계는 이 프롬프트를 Claude Code에 넣고 파일 구조와 구현 계획을 승인받는 것이다.

## 출처

- [클코치 MCP vs CLI 릴스](https://www.instagram.com/reel/Dg9sXW0PKoP/)
- [프롬왓 Claude 위젯 게시물](https://www.instagram.com/p/Dg9N0Ujkaty/)
- [트렌드 딸깍 OpenAI Skydive 게시물](https://www.instagram.com/p/Dg9hTnaowpL/)
