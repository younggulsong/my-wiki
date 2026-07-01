---
type: source
title: Agentic AI Systems in the Age of Generative Models
source_type: paper
authors: [Linga Reddy Alva, Bishwajeet Pandey]
year: 2026
source_ref: raw/papers/s10462-025-11458-6.pdf
domain: [ai]
tags: [에이전틱AI, 아키텍처, 클라우드]
created: 2026-06-28
updated: 2026-06-28
concepts: ["[[Agentic AI]]", "[[ReAct]]", "[[Human-in-the-Loop]]", "[[BDI Model]]", "[[Multi-Agent System]]"]
---
# Agentic AI Systems in the Age of Generative Models

> Alva & Pandey (2026). AI Review 59:88. 모듈형 Agentic AI 프레임워크 제안 — Perception·Planning·Memory·Execution·Communication 5모듈 + 3층 자율성 스택.

## 핵심 내용

### 문제
AutoGPT·ReAct·LangChain·CrewAI 같은 기존 Agentic AI 프레임워크는 장기 메모리 유지, 오류 복구, 다중 에이전트 협조, 클라우드/엣지 혼합 배포에서 취약하다. 이는 이 프레임워크들이 tool-centered(절차 중심)에 머물러 cognition-centered(인지 중심)로 나아가지 못했기 때문이다.

### 방법
Perception·Planning·Memory·Execution·Communication 5개 모듈과 LLM Scaffold를 중심으로 한 모듈형 Agentic AI 프레임워크를 설계한다. 자율성을 Reactive(즉각 반응)·Deliberative(맥락적 계획)·Meta-Cognitive(자기반성·재계획) 3층으로 계층화하고, 각 층이 과제 복잡도에 따라 동적으로 활성화된다.

### 결론
제안 프레임워크는 AutoGPT·ReAct·AutoGen 대비 멀티턴 일관성·도구 호출 성공률·목표 완료율에서 우수한 성능을 보였다. 지속 메모리 레이어와 동적 재계획 전략이 장기 작업의 안정성을 크게 높인다.

### 시사점
[[Human-in-the-Loop]]를 메타인지 레이어에 통합하면 자율성과 안전성을 동시에 확보할 수 있다. [[BDI Model]] 같은 인지과학 이론을 공학적 스케일링과 결합하는 방향이 다음 세대 Agentic AI의 핵심 과제다.

## 갱신한 개념
- [[ReAct]] (신규) · [[Human-in-the-Loop]] (신규) · [[BDI Model]] (신규)
- [[Agentic AI]] (보강 — 3층 자율성 스택, agent vs. agentic 구분)
