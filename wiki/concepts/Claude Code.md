---
type: concept
title: Claude Code
aliases: [클로드 코드, Claude Code CLI]
domain: [ai]
tags: [Anthropic, 에이전트, CLI, 코딩]
origin: commissioned
created: 2026-07-04
updated: 2026-07-04
builds_on: ["[[Claude]]"]
relates_to: ["[[Agentic AI]]", "[[Tool Use]]", "[[Multi-Agent System]]", "[[Model Context Protocol (MCP)]]", "[[ReAct]]", "[[Claude Agent SDK]]", "[[Hook (Claude Code)]]", "[[Permission Mode (Claude Code)]]", "[[Plugin (Claude Code)]]", "[[Checkpoint (Claude Code)]]", "[[Auto-Compact (Claude Code)]]"]
sources: []
---
# Claude Code

> Anthropic이 만든 터미널 기반 자율 코딩 에이전트로, 사용자의 저장소 안에서 파일 읽기/쓰기·명령 실행·웹 검색 같은 도구를 직접 호출해 소프트웨어 작업을 수행한다.

Claude Code는 [[Claude]] 모델을 두르는 CLI 하네스(harness)로, 단일 대화가 아니라 반복적인 도구 호출 루프로 동작한다. 이 하네스는 [[Claude Agent SDK]] 위에 지어진 참조 애플리케이션이다 — 같은 도구·권한·서브에이전트 엔진을 라이브러리로 노출해 자체 애플리케이션에 내장할 수도 있다. 사용자의 자연어 요청을 받으면 Read/Edit/Write/Bash 같은 내장 도구와 프로젝트에 등록된 MCP 서버([[Model Context Protocol (MCP)]])를 조합해 목표를 스스로 계획·실행·검증한다. 이 루프는 [[ReAct]] 패턴처럼 추론(생각)과 행동(도구 호출)을 교차 반복하지만, Claude Code는 여기에 프로젝트 맥락을 지속시키는 여러 확장 레이어를 얹는다: 슬래시 명령어([[Slash Command]])로 반복 작업을 단축하고, 에이전트 스킬([[Agent Skill]])로 특정 과제에 필요한 지식을 필요할 때만 불러오며, [[CLAUDE.md]] 파일로 프로젝트 규칙을 세션마다 자동 주입하고, 서브에이전트([[Subagent (Claude Code)]])로 독립적인 하위 작업을 병렬 위임한다. 이 확장들을 [[Plugin (Claude Code)]]으로 묶으면 프로젝트 경계를 넘어 배포·공유할 수 있다.

Claude Code의 안전장치는 두 층으로 나뉜다 — 선언적 승인 게이트인 [[Permission Mode (Claude Code)]]가 "이 행동을 물어볼지 자동 진행할지"를 정하고, [[Hook (Claude Code)]]이 도구 호출 전후에 임의의 스크립트를 강제해 결정론적 검증·자동화를 얹는다. 매 프롬프트마다 자동으로 남는 [[Checkpoint (Claude Code)]] 덕분에 파일 편집과 대화를 독립적으로 되돌릴 수 있고, 세션이 길어져 컨텍스트가 한계에 가까워지면 [[Auto-Compact (Claude Code)]]가 대화 이력을 요약하면서도 CLAUDE.md만은 예외적으로 재주입한다. 요금제([[Claude Pricing]])에 따라 사용 가능한 모델과 세션당 호출량이 달라지며, 작업 난이도에 맞춰 모델과 추론 강도([[Effort (Claude)]])를 전환하는 것이 비용·품질을 조절하는 핵심 지렛대다.

## 관계
- [[Claude]] 모델 계열을 실제 소프트웨어 작업에 투입하는 CLI 하네스이며, [[Claude Agent SDK]]가 그 기반 엔진을 라이브러리로 노출한다.
- [[Slash Command]]·[[Agent Skill]]·[[CLAUDE.md]]·[[Subagent (Claude Code)]]는 모두 Claude Code가 제공하는 확장 메커니즘이고, [[Plugin (Claude Code)]]은 이들을 배포 단위로 묶는다.
- [[Permission Mode (Claude Code)]](선언적 게이트)와 [[Hook (Claude Code)]](프로그래밍 가능한 보강)이 함께 안전장치를 이룬다.
- [[Checkpoint (Claude Code)]]와 [[Auto-Compact (Claude Code)]]는 각각 되돌리기와 컨텍스트 관리를 담당하는 세션 수명 메커니즘이다.
- [[Multi-Agent System]]의 오케스트레이터-워커 패턴을 서브에이전트 기능으로 구현한다.
- [[Model Context Protocol (MCP)]]로 외부 도구·데이터 소스와 연결된다.

## 출처
- Anthropic Claude Code 공식 문서 (code.claude.com/docs, 2026-07 기준).
