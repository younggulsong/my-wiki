---
type: concept
title: Context Engineering
aliases: [컨텍스트 엔지니어링]
domain: [ai]
tags: [에이전트, 프롬프트, LLM응용]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[In-Context Learning]]", "[[RAG]]"]
relates_to: ["[[Agentic AI]]", "[[Model Context Protocol (MCP)]]"]
sources: ["[[(2026) From Large AI Models to Agentic AI]]"]
---
# Context Engineering

> 에이전트의 의사결정·지각 능력을 향상시키기 위해, 환경·상황·시간 등 맥락 정보를 실시간으로 구성하고 에이전트에 전달하는 기법.

[[In-Context Learning]]이 고정된 예시를 프롬프트에 넣는 것이라면, Context Engineering은 이를 동적으로 확장한다. 에이전트가 처한 상황(환경 상태, 사용 가능한 도구, 이전 대화 이력, 외부 검색 결과 등)을 실시간으로 조합해 최적의 컨텍스트 윈도우를 구성한다. 이를 통해 에이전트는 고정된 프롬프트 대신 **상황에 맞는** 정보를 바탕으로 더 정확하고 적응적인 결정을 내릴 수 있다.

실용적으로는 세 요소가 결합된다. 첫째, [[RAG]]를 통한 외부 문서 검색으로 도메인 지식을 실시간 주입한다. 둘째, 메모리 모듈([[Agentic AI]]의 단기·장기 메모리)에서 관련 과거 경험을 인출한다. 셋째, 현재 환경 상태(도구 실행 결과, 오류 메시지, 센서 데이터 등)를 컨텍스트에 통합한다.

Context Engineering은 단순 프롬프트 작성(Prompt Engineering)을 **시스템 레벨**로 격상한 개념이다. [[Model Context Protocol (MCP)]]은 Context Engineering을 여러 에이전트에 걸쳐 표준화하는 프로토콜로, 에이전트 간 컨텍스트 공유와 협조를 가능하게 한다.

## 관계
- [[In-Context Learning]]을 동적·시스템적으로 확장한 개념이다.
- [[RAG]]는 Context Engineering의 외부 지식 주입 레이어다.
- [[Agentic AI]]에서 에이전트 루프의 "인식(Perception)" 단계에 해당한다.
- [[Model Context Protocol (MCP)]]는 다중 에이전트 환경에서의 컨텍스트 표준화 프로토콜이다.

## 출처
- [[(2026) From Large AI Models to Agentic AI]]
