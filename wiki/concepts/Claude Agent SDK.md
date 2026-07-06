---
type: concept
title: Claude Agent SDK
aliases: [claude-agent-sdk, Agent SDK]
domain: [ai]
tags: [Anthropic, SDK, 에이전트, 개발자도구]
origin: commissioned
created: 2026-07-04
updated: 2026-07-04
builds_on: ["[[Claude Code]]", "[[Claude]]"]
relates_to: ["[[Subagent (Claude Code)]]", "[[Tool Use]]", "[[Model Context Protocol (MCP)]]"]
sources: []
---
# Claude Agent SDK

> Claude Code를 구동하는 것과 동일한 에이전트 엔진(도구·훅·권한·서브에이전트·MCP)을 라이브러리 형태로 제공해, 터미널 UI 없이 자체 애플리케이션에 자율 에이전트를 내장할 수 있게 하는 Anthropic SDK.

[[Claude Code]]는 사실 이 SDK 위에 지어진 하나의 참조 애플리케이션이다. Python(`claude-agent-sdk`)과 TypeScript(`@anthropic-ai/claude-agent-sdk`)로 제공되며, Claude Code의 대화형 터미널·IDE 확장 대신 자신의 프로세스 안에서 같은 에이전트 루프(생각 → 도구 선택 → 실행 → 결과 해석 → 반복)를 돌린다. 노출되는 표면은 Claude Code와 사실상 동일하다: Read/Write/Edit/Bash/Glob/Grep 같은 내장 도구, [[Hook (Claude Code)]]와 동일한 생애주기 이벤트(단 셸 스크립트가 아니라 콜백 함수로 등록), 도구별 허용/거부/질문 권한과 권한 모드, `Agent(agent_type)` 도구로 위임하는 [[Subagent (Claude Code)]], 그리고 [[Model Context Protocol (MCP)]] 서버 연결까지 포함한다. `CLAUDE.md`·스킬·서브에이전트 정의 같은 파일 기반 설정을 자동으로 불러올지는 `setting_sources`(Python)/`settingSources`(TypeScript) 옵션으로 선택할 수 있다.

두 선택지의 갈림길은 인터랙티브성과 임베딩 여부다 — 실시간으로 사람이 개입하며 반복 개발하는 상황이라면 Claude Code CLI가 적합하고, CI/CD 파이프라인·이메일 비서·리서치 에이전트·자체 제품에 에이전트 능력을 내장하려면 Agent SDK로 프로그램을 짠다. SDK는 실행 중 타입이 지정된 메시지 스트림(`SystemMessage`, `AssistantMessage`, `ToolUseBlock`, `ResultMessage` 등)을 순차적으로 내보내므로, 호출부는 이를 파싱해 세션 ID를 저장하거나 진행 상황을 UI에 반영한다.

## 관계
- [[Claude Code]]가 실제로 구현하는 기반 엔진이며, 같은 도구·훅·권한·서브에이전트 표면을 라이브러리로 노출한다.
- [[Subagent (Claude Code)]] 위임과 [[Model Context Protocol (MCP)]] 연결을 프로그램적으로 제어할 수 있게 한다.

## 출처
- Anthropic Claude Agent SDK 문서 (code.claude.com/docs/en/agent-sdk/overview, 2026-07 기준).
