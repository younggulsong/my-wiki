---
type: concept
title: Tool Use
aliases: [도구 사용, Tool Calling, Function Calling]
domain: [ai]
tags: [에이전트, 도구, LLM응용]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[Agentic AI]]"]
relates_to: ["[[ReAct]]", "[[Human-in-the-Loop]]", "[[Model Context Protocol (MCP)]]"]
sources: []
---
# Tool Use

> LLM이 텍스트를 생성하는 데서 그치지 않고 검색, 계산, API 호출 같은 외부 도구를 선택적으로 실행해 행동을 확장하는 능력.

Tool Use는 에이전트가 자신이 할 수 없는 일을 외부 시스템에 위임하는 방식이다. 검색엔진으로 최신 정보를 찾거나, 코드 실행기로 계산을 검증하거나, 업무 API를 호출해 실제 상태를 바꾸는 식이다. 모델은 도구 호출을 위한 인자만 생성하고, 실제 실행은 외부 런타임이 담당한다.

[[ReAct]]는 Tool Use를 추론 루프 안에 넣는 대표 패턴이다. Thought 단계에서 다음 행동을 계획하고, Action 단계에서 도구를 호출하며, Observation 단계에서 결과를 다시 읽는다. 이렇게 하면 모델의 내부 추론과 외부 세계의 상태 변화가 닫힌 루프로 연결된다.

실무에서는 도구 스키마 관리와 권한 통제가 중요하다. 도구 수가 많아질수록 어떤 도구를 언제 쓸지, 실패했을 때 어떻게 복구할지, 사람이 언제 개입할지 정해야 한다. 그래서 Tool Use는 [[Human-in-the-Loop]]와 [[Model Context Protocol (MCP)]] 같은 인프라와 함께 다뤄진다.

## 관계
- [[Agentic AI]]가 수동적 LLM과 다른 가장 직접적인 차이는 Tool Use다.
- [[ReAct]]는 추론과 Tool Use를 교차 반복하는 표준 패턴이다.
- [[Human-in-the-Loop]]는 위험한 도구 실행을 사람이 끊어주는 안전장치다.

## 출처
- [[(2026) Agentic AI Systems in the Age of Generative Models]]
- [[(2026) From Large AI Models to Agentic AI]]
