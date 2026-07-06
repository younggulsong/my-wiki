---
type: concept
title: Subagent (Claude Code)
aliases: [서브에이전트, Task tool, Agent tool]
domain: [ai]
tags: [Claude Code, 멀티에이전트, 병렬처리]
origin: commissioned
created: 2026-07-04
updated: 2026-07-04
builds_on: ["[[Multi-Agent System]]", "[[Claude Code]]"]
relates_to: ["[[Tool Use]]", "[[Human-in-the-Loop]]"]
sources: []
---
# Subagent (Claude Code)

> Claude Code가 독립된 컨텍스트 창과 도구 권한을 가진 별도의 Claude 세션을 메인 대화 안에서 위임·병렬 실행하는 기능.

서브에이전트는 [[Multi-Agent System]]의 오케스트레이터-워커 패턴을 Claude Code 하네스 안에서 구체화한 것이다. 각 서브에이전트는 `.claude/agents/*.md` 파일로 정의되며, YAML 프런트매터에 `name`(식별자), `description`(위임 트리거 조건), `tools`(허용 도구 목록, 생략 시 UI 전용 도구를 뺀 메인 세션의 전체 도구를 상속), `model`(모델 오버라이드), `isolation: worktree`(공유 작업 디렉터리 대신 별도 git worktree를 부여) 등을 지정한다. 메인 대화가 `@서브에이전트이름`으로 명시 호출하거나, 과제 설명이 어떤 서브에이전트의 `description`과 맞아떨어지면 Claude가 자율적으로 위임한다.

서브에이전트의 핵심 특성은 컨텍스트 격리다 — 메인 대화의 이전 turn을 상속하지 않는 완전히 새로운 컨텍스트 창에서 시작하며, 작업이 끝나면 요약된 결과만 메인 대화로 돌아온다(재개 세션 ID를 지정하지 않는 한 이전 기억이 없다). 이 격리는 두 가지를 가능하게 한다: 서로 독립적인 하위 작업을 한 메시지 안에서 동시에(병렬로) 여러 서브에이전트에 fan-out할 수 있고, 저렴한 모델(Haiku)에 탐색·리서치를 맡기고 메인 대화는 비싼 모델(Opus)로 최종 판단만 담당하는 비용 분리가 가능하다. 실행은 포그라운드(메인 대화가 완료까지 블록되며 권한 확인이 사용자에게 그대로 전달)와 백그라운드(시작 시점에 필요한 도구 권한을 한 번에 확인받고, 이후 자동 승인되어 병행 실행) 두 모드로 나뉜다.

## 관계
- [[Multi-Agent System]]이 서술하는 순서적/비순서적 협력 패턴을 Claude Code 안에서 구현한 실전 사례다.
- [[Claude Code]]의 도구 생태계([[Tool Use]]) 위에서 동작하며, 위험한 행동은 [[Human-in-the-Loop]] 방식으로 사용자 확인을 거친다.

## 출처
- Anthropic Claude Code Subagents 문서 (code.claude.com/docs/en/sub-agents, 2026-07 기준).
