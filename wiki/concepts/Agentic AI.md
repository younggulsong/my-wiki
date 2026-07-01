---
type: concept
title: Agentic AI
aliases: [에이전틱 AI, Agent AI, 에이전트 AI]
domain: [ai]
tags: [에이전트, 자율시스템, LLM응용]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[Transformer]]", "[[In-Context Learning]]", "[[Chain of Thought]]"]
relates_to: ["[[Multi-Agent System]]", "[[World Model]]", "[[RAG]]", "[[ReAct]]", "[[Tool Use]]", "[[BDI Model]]", "[[Human-in-the-Loop]]"]
sources: ["[[From Large AI Models to Agentic AI]]", "[[Agentic AI Systems in the Age of Generative Models]]", "[[The Role of Agentic AI in Healthcare]]"]
---
# Agentic AI

> LAM(Large AI Model)이 수동적 응답을 넘어 자율적으로 계획·실행·자기최적화하는 패러다임 — 인식(Perception)·추론(Reasoning)·행동(Action)·기억(Memory)을 닫힌 루프로 통합한다.

기존 LLM은 입력이 들어오면 사전학습 지식으로 출력을 생성하는 **수동적(passive)** 구조다. Agentic AI는 여기서 세 가지를 추가해 **능동적(active)** 시스템으로 전환한다. 첫째, **계획(Planning)**: 복잡한 목표를 하위 작업으로 분해하고 실행 순서를 설계한다([[Chain of Thought]]·Tree-of-Thought 등). 둘째, **도구 호출([[Tool Use]])**: 검색엔진·코드 실행기·API 등 외부 도구를 직접 인보크해 실세계와 상호작용한다. 셋째, **메모리와 자기최적화**: 단기 메모리(진행 중 작업 상태)와 장기 메모리(과거 경험)를 통해 실행 결과를 반추하고 전략을 갱신한다.

![Agentic AI System Architecture](file:///Users/ygsong/MYPROJECTS/my_wiki/raw/images/agentic_ai_architecture.jpg)

Agentic AI 시스템의 핵심 모듈은 여섯 가지다: **Agent**(LLM이 핵심 추론 엔진), **[[World Model]]**(환경 시뮬레이션), **Planner**(작업 분해·실행 계획), **Knowledge Base**([[RAG]]·KG로 구성된 외부 지식), **Tools**(일반 도구·도메인 특화 도구), **Memory**(단기·장기 기억). 이 모듈들이 "입력→추론→도구→피드백→최적화" 루프를 형성한다.

```mermaid
graph LR
    User([User / Goal]) --> Core[Agent Core]
    Core --> Planner[Planner / LRM]
    Planner --> Tools[Tools / MCP]
    Tools --> Env[Environment]
    Env -->|Observation| World[World Model]
    World --> Core
    Core <--> Memory[(Memory / RAG)]
```

[[Multi-Agent System]]에서는 여러 에이전트가 협력(unordered/ordered complementary) 또는 경쟁(adversarial)해 단일 에이전트의 한계인 단일 관점 편향과 복잡 작업의 경로 제약을 극복한다.

LAM과 Agentic AI의 핵심 차이는 **실시간 적응성**이다. LAM은 학습 데이터의 패턴으로 추론하는 반면, Agentic AI는 환경 피드백을 받아 전략을 동적으로 조정한다. 이를 가능하게 하는 기반 기술로 [[Model Context Protocol (MCP)]]·[[Context Engineering]] 등이 부상하고 있다.

## AI agent vs. Agentic AI

문헌에서 두 용어가 혼용되지만 구분이 있다. **AI agent**는 좁게 정의된 과제를 수행하는 단일 자율 실체다. **Agentic AI**는 더 높은 수준의 자율성·적응성·조율 능력을 가지며, 개별 에이전트들이 구성 요소로 작동하는 **상위 패러다임**이다. Agentic AI의 최소 기준: (1) 자율적 운영, (2) 목표 지향적 행동, (3) 행동 개시(도구 호출 등). 장기 메모리나 다중 에이전트 협력은 자율성의 **정도**를 높이지만 최소 기준은 아니다.

## 3층 자율성 스택

자율성의 정도에 따라 세 층으로 구분할 수 있다.

**반응적 자율성(Reactive Autonomy)**: 환경 자극에 즉각 반응하는 가장 가벼운 레이어. 조건-행동 규칙으로 작동하며, 지연 없는 저지연 응답이 필요할 때 쓰인다. 복잡한 추론 없이 빠른 판단만 한다.

**심의적 자율성(Deliberative Autonomy)**: 계획 알고리즘·의미 추론·역사 메모리를 이용해 맥락적 결정을 내린다. [[Chain of Thought]]·[[ReAct]] 같은 추론 패턴이 이 레이어에서 작동한다.

**메타인지적 자율성(Meta-Cognitive Autonomy)**: 자신의 결정을 되돌아보고 전략을 바꾸거나 메모리를 재가중화하는 가장 높은 레이어. 이상 감지, 경로 재설계, 자기평가를 담당한다. [[Human-in-the-Loop]]는 이 레이어에서 윤리 한계나 이상 신호를 감지하면 사람에게 위임하는 방식으로 통합된다.

## 관계
- [[Transformer]]·[[In-Context Learning]]·[[Chain of Thought]] 위에 구축된 상위 패러다임이다.
- [[BDI Model]]은 Agentic AI의 인지 아키텍처적 조상 — Belief·Desire·Intention이 현대 모듈로 대응된다.
- [[ReAct]]는 Agentic AI의 핵심 추론-실행 루프 패턴이다.
- [[Tool Use]]는 Agentic AI가 수동적 LLM과 구분되는 가장 직접적인 행동 층이다.
- [[Multi-Agent System]]은 Agentic AI를 여러 에이전트로 확장한 구조다.
- [[World Model]]은 환경 예측·계획 모듈이다.
- [[RAG]]는 Knowledge Base 구성의 핵심 기법이다.
- [[Human-in-the-Loop]]는 메타인지 레이어에서 자율성을 안전하게 제한한다.

## 출처
- [[From Large AI Models to Agentic AI]]
- [[Agentic AI Systems in the Age of Generative Models]]
- [[The Role of Agentic AI in Healthcare]]
