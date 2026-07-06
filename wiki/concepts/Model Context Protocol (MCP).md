---
type: concept
title: Model Context Protocol (MCP)
aliases: [MCP, 모델 컨텍스트 프로토콜]
domain: [ai]
tags: [에이전트, 프로토콜, 멀티에이전트]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[Agentic AI]]"]
relates_to: ["[[Multi-Agent System]]", "[[Context Engineering]]"]
sources: ["[[(2026) From Large AI Models to Agentic AI]]"]
---
# Model Context Protocol (MCP)

> **Model Context Protocol**(MCP)은 에이전트 간 정보 교환과 작업 협조를 표준화하는 오픈 프로토콜 — 안정적인 저지연 통신과 동적 의사결정을 지원해 [[Multi-Agent System]]의 상호운용성을 보장한다.

[[Agentic AI]] 시스템에서 여러 에이전트가 협력하려면 서로 다른 LLM과 도구들이 일관된 방식으로 정보를 주고받을 수 있어야 한다. MCP는 이 문제를 표준 프로토콜로 해결한다. Anthropic이 제안한 MCP는 도구 정의·호출·결과 반환의 인터페이스를 표준화해, 에이전트가 글로벌 환경 정보 없이도 안정적인 저지연 통신과 동적 의사결정이 가능하도록 설계됐다.

MCP가 중요한 이유는 [[Context Engineering]]을 다중 에이전트 레벨로 끌어올리기 때문이다. 단일 에이전트가 컨텍스트를 구성하는 것을 넘어, 여러 에이전트가 공유 컨텍스트를 협력적으로 구성하고 갱신하는 것을 가능하게 한다. 이를 통해 복잡한 작업에서 에이전트들이 중복 없이 상호보완적으로 동작한다.

Agentic Web의 맥락에서 MCP는 인터넷이 HTTP로 문서 교환을 표준화한 것처럼, **에이전트 생태계의 통신 레이어**를 표준화하는 역할을 한다. 이 방향이 실현되면 이질적인 LLM 기반 에이전트들이 사용자를 대신해 자율적으로 협력하는 "Agentic Web"이 현실화된다.

## 관계
- [[Agentic AI]]의 에이전트 통신 표준화 레이어다.
- [[Multi-Agent System]]에서 에이전트 간 정보 교환을 가능하게 하는 인프라다.
- [[Context Engineering]]을 다중 에이전트 환경으로 확장한다.

## 출처
- [[(2026) From Large AI Models to Agentic AI]]
