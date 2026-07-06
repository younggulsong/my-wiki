---
type: concept
title: BDI Model
aliases: [Belief-Desire-Intention, BDI 모델, 믿음-욕구-의도 모델]
domain: [ai]
tags: [에이전트, 인지과학, 고전AI]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: []
relates_to: ["[[Agentic AI]]", "[[World Model]]", "[[ReAct]]"]
sources: ["[[(2026) Agentic AI Systems in the Age of Generative Models]]", "[[(2026) The Role of Agentic AI in Healthcare]]"]
---
# BDI Model

> 자율 에이전트의 인지 구조를 Belief(세계에 대한 현재 지식)·Desire(달성하려는 목표)·Intention(실행하기로 결정한 행동 계획)으로 모델링하는 고전 에이전트 아키텍처 (Bratman 1987; Rao & Georgeff 1991).

BDI는 인간의 실천적 추론(practical reasoning)을 소프트웨어 에이전트로 옮기려 한 1990년대 AI 이론에서 나왔다. 세 컴포넌트의 역할은 다음과 같다.

**Belief**: 에이전트가 환경에 대해 보유한 지식 베이스 — 센서·메모리·외부 정보로 지속 갱신된다. 현실의 완전한 반영이 아니라 **에이전트의 현재 믿음**이라는 점이 핵심이다(불확실성을 명시적으로 수용).

**Desire**: 에이전트가 달성하려는 목표 집합 — 충돌하거나 우선순위가 있을 수 있다. 목표 위계(goal hierarchy)로 표현된다.

**Intention**: Desire 중에서 실제 실행하기로 **확정된** 계획 — 자원 제약·실현 가능성·우선순위를 고려해 선택된다. 일단 Intention이 형성되면 에이전트는 방해가 없는 한 그 계획을 유지하며 실행한다(commitment).

BDI 아키텍처는 1990년대 멀티에이전트 시뮬레이션과 로보틱스에서 널리 쓰였다. LLM 기반 [[Agentic AI]]는 이 구조를 현대화한다 — Belief는 [[Context Engineering]]과 메모리 모듈, Desire는 시스템 프롬프트의 목표 설정, Intention은 [[ReAct]] 루프의 Action 선택에 대응한다. [[World Model]]은 BDI의 Belief 표현을 환경 시뮬레이션으로 확장한 것으로 볼 수 있다.

## 관계
- [[Agentic AI]]의 인지 아키텍처적 조상 — Belief→메모리/컨텍스트, Desire→목표, Intention→실행 계획으로 현대화됐다.
- [[World Model]]은 BDI의 Belief를 확률적 환경 모델로 확장한다.
- [[ReAct]]의 Thought-Action 루프는 BDI의 Intention 형성과 실행 사이클에 대응한다.

## 출처
- [[(2026) Agentic AI Systems in the Age of Generative Models]]
- [[(2026) The Role of Agentic AI in Healthcare]]
- Bratman (1987) "Intention, Plans, and Practical Reason" — BDI 철학적 기원.
- Rao & Georgeff (1991) "Modeling rational agents within a BDI-architecture" — 컴퓨터 과학 구현.
