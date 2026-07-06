---
type: concept
title: Checkpoint (Claude Code)
aliases: [/rewind, 체크포인트, 되감기]
domain: [ai]
tags: [Claude Code, 되돌리기, 세션관리]
origin: commissioned
created: 2026-07-04
updated: 2026-07-04
builds_on: ["[[Claude Code]]"]
relates_to: ["[[CLAUDE.md]]"]
sources: []
---
# Checkpoint (Claude Code)

> Claude Code가 사용자 프롬프트마다 자동으로 파일·대화 상태의 스냅숏을 남겨, `/rewind`로 이전 시점의 코드나 대화 내역만 선택적으로 되돌릴 수 있게 하는 세션 내 되돌리기 메커니즘.

체크포인트는 별도 설정 없이 매 사용자 프롬프트마다 자동 생성되고, 세션이 끝난 뒤에도 30일간(설정 가능) 남아 나중에 세션을 재개해도 접근할 수 있다. 핵심 한계는 **무엇이 추적되는가**에 있다 — `Write`·`Edit`·`NotebookEdit` 도구로 이뤄진 파일 변경과 대화 턴만 기록되며, `Bash`로 실행한 `rm`·`mv`·`sed -i` 같은 부수효과나 세션 밖에서 사용자가 직접 고친 파일은 체크포인트에 잡히지 않는다. 즉 체크포인트는 Claude Code 자체의 편집 도구를 되돌리는 장치이지, git처럼 파일시스템 전체의 이력을 보증하는 버전 관리 대체재가 아니다.

`/rewind`(또는 입력창이 비어 있을 때 Esc 두 번)를 실행하면 세션 중 보냈던 프롬프트 목록이 뜨고, 각 시점에 대해 "코드와 대화 모두 복원", "대화만 복원(파일은 유지)", "코드만 복원(대화는 유지)", 혹은 그 시점부터/그 시점까지의 대화를 요약해 압축하는 옵션 중 하나를 고를 수 있다. 복원을 선택하면 원래 프롬프트가 입력창에 다시 채워져 수정 후 재전송할 수 있다. 파일과 대화를 독립적으로 되돌릴 수 있다는 점이 이 기능의 실질적 가치다 — 예컨대 Claude가 엉뚱한 방향으로 대화를 끌고 갔지만 그 과정에서 만든 파일은 쓸모 있을 때, 대화만 되감고 코드는 남길 수 있다.

## 관계
- [[Claude Code]]의 세션 내 안전망으로, 파괴적 행동에 대한 최후 방어선 중 하나다(단 Bash 부수효과는 예외).
- 복원 후에도 [[CLAUDE.md]]는 별도로 디스크에서 다시 읽혀 주입되므로 프로젝트 규칙 자체는 되감기의 영향을 받지 않는다.

## 출처
- Anthropic Claude Code Checkpointing 문서 (code.claude.com/docs/en/checkpointing, 2026-07 기준).
