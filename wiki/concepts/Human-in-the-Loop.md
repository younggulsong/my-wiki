---
type: concept
title: Human-in-the-Loop
aliases: [HITL, 휴먼인더루프, 인간참여형 AI]
domain: [ai, healthcare]
tags: [AI안전, 에이전트, 거버넌스]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[Agentic AI]]"]
relates_to: ["[[ReAct]]", "[[Multi-Agent System]]", "[[Agentic AI in Healthcare]]"]
sources: ["[[(2026) Agentic AI Systems in the Age of Generative Models]]", "[[(2026) The Role of Agentic AI in Healthcare]]"]
---
# Human-in-the-Loop

> AI 시스템의 의사결정·실행 루프에 사람의 검증·개입·승인 단계를 통합하는 설계 패턴 — 자율성과 안전성의 균형을 제도적으로 확보한다.

완전 자율 에이전트는 효율적이지만 오류·편향·윤리적 위반이 발생했을 때 감지와 복구가 늦다. HITL은 "어느 지점에 사람을 끼울 것인가"를 설계 결정으로 명시한다. 개입 시점에 따라 세 유형이 있다.

**루프 내(In-the-Loop)**: 에이전트가 매 결정 전 사람의 승인을 요청한다. 가장 안전하지만 속도가 느리다. 의료에서 치료 계획 승인이나 처방 최종 확인이 이 방식이다.

**루프 위(On-the-Loop)**: 에이전트가 자율 실행하되 사람이 실시간 모니터링하며 언제든 개입한다. 자율주행의 감독자 모드가 대표 예시다.

**루프 밖(Out-of-the-Loop)**: 사람은 사후에만 검토한다. 속도가 빠르지만 고위험 도메인엔 적합하지 않다.

[[Agentic AI]] 시스템에서 HITL은 **신뢰 임계값 기반**으로 동작하는 경우가 많다. 에이전트의 확신도가 낮거나, 이상 신호가 감지되거나, 윤리적 임계값을 넘으면 자동으로 사람에게 결정을 위임한다. [[ReAct]] 패턴에서는 Thought 단계 사이에 인간 검증을 삽입하는 방식으로 구현된다. 의료([[Agentic AI in Healthcare]])·금융·법률처럼 결과가 번복하기 어렵거나 생명·재산에 영향을 주는 도메인에서는 HITL이 규제 요건이 되는 추세다.

## 관계
- [[Agentic AI]]의 자율성을 안전하게 제한하는 설계 원칙이다.
- [[ReAct]]의 Thought 단계에 사람 승인을 삽입하는 방식으로 구현할 수 있다.
- [[Agentic AI in Healthcare]]에서 임상 안전성 확보의 핵심 요건으로 강조된다.

## 출처
- [[(2026) Agentic AI Systems in the Age of Generative Models]]
- [[(2026) The Role of Agentic AI in Healthcare]]
