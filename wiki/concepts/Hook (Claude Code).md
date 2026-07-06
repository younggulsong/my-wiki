---
type: concept
title: Hook (Claude Code)
aliases: [Claude Code 훅, 라이프사이클 훅, PreToolUse, PostToolUse]
domain: [ai]
tags: [Claude Code, 자동화, 훅]
origin: commissioned
created: 2026-07-04
updated: 2026-07-04
builds_on: ["[[Claude Code]]"]
relates_to: ["[[Permission Mode (Claude Code)]]", "[[Tool Use]]"]
sources: []
---
# Hook (Claude Code)

> 도구 호출·세션 시작/종료 같은 Claude Code의 생애주기 이벤트마다 정해진 셸 명령을 실행시켜, 승인·차단·컨텍스트 주입을 결정론적으로 강제하는 자동화 메커니즘.

Claude Code의 에이전트 루프는 확률적이라 매번 똑같이 행동한다고 보장할 수 없다 — 훅은 이 틈을 메우는 결정론적 장치다. `PreToolUse`(도구 실행 직전, 차단 가능), `PostToolUse`(실행 직후), `SessionStart`/`SessionEnd`, `UserPromptSubmit`, `Stop`(응답 완료), `SubagentStop`, `PreCompact`/`PostCompact`, `Notification` 등 수십 개 이벤트가 정의돼 있으며, 프로젝트 `.claude/settings.json`이나 개인 `~/.claude/settings.json`의 `hooks` 필드에 이벤트별로 등록한다. 각 등록 항목은 `matcher`(도구 이름 문자열, `Edit|Write` 같은 OR, `mcp__github__*` 같은 MCP 와일드카드, 정규식, 또는 전체 매치 `*`)로 어떤 도구 호출에 반응할지 정하고, 실제 실행할 `command`를 지정한다.

훅 스크립트는 stdin으로 `session_id`·`cwd`·`hook_event_name`과 이벤트별 필드(`PreToolUse`라면 `tool_name`·`tool_input`)가 담긴 JSON을 받는다. 종료 코드가 핵심 신호다 — 0이면 stdout의 JSON이 파싱돼 반영되고, 2면 차단 오류로 처리돼 도구 호출 자체가 막히며 stderr가 Claude에게 그대로 보여진다. stdout JSON의 `hookSpecificOutput.decision: "block"`으로 위험한 명령을 막거나(예: `rm -rf` 패턴 탐지), `additionalContext` 필드로 세션 시작 시 현재 git 브랜치 같은 동적 정보를 주입하거나, `PostToolUse`에서 편집 직후 자동 포매터를 돌리는 식으로 활용한다. 이 결정론성이 [[Permission Mode (Claude Code)]]의 확률적 승인 프롬프트와 다른 지점이다 — 권한 시스템은 "물어볼지 말지"를 정하는 게이트이고, 훅은 스크립트로 임의의 검증·변형·부수효과를 강제하는 프로그래밍 가능한 레이어다.

## 관계
- [[Claude Code]]의 에이전트 루프에 결정론적 개입 지점을 제공하는 메커니즘이다.
- [[Permission Mode (Claude Code)]]와 상호작용한다 — 훅이 동적으로 허용/차단을 판단할 수 있지만, 명시적 `ask` 규칙은 훅의 허용 판단보다 우선한다.
- [[Tool Use]] 호출 하나하나에 개입해 검증·변형·알림을 수행한다.

## 출처
- Anthropic Claude Code Hooks 문서 (code.claude.com/docs/en/hooks, code.claude.com/docs/en/hooks-guide, 2026-07 기준).
