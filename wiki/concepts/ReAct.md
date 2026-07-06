---
type: concept
title: ReAct
aliases: [Reasoning and Acting, 리액트]
domain: [ai]
tags: [에이전트, 프롬프팅, 추론]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[Chain of Thought]]", "[[In-Context Learning]]"]
relates_to: ["[[Agentic AI]]", "[[Tool Use]]", "[[Human-in-the-Loop]]"]
sources: ["[[(2026) Agentic AI Systems in the Age of Generative Models]]"]
---
# ReAct

> **Reason and Act**(Reasoning and Acting)의 약어로, 추론(Reasoning)과 행동(Acting)을 교차 반복하는 에이전트 패턴 — LLM이 생각 단계(Thought)를 언어로 명시하고, 그 결과로 도구를 호출하며(Action), 외부 피드백(Observation)을 다시 추론에 반영한다.

기존 [[Chain of Thought]]는 추론을 언어로 풀어내는 데 강하지만 실세계 [[Tool Use]]와 연결되지 않는다. 반대로 단순 도구 호출만 하는 에이전트는 추론 깊이가 얕다. ReAct (Yao et al., 2022)는 이 둘을 하나의 루프로 통합한다:

```
Thought: 현재 상황을 분석하고 다음 행동을 계획한다.
Action: 도구(검색엔진·코드 실행기·API)를 호출한다.
Observation: 도구 실행 결과를 받아 컨텍스트에 추가한다.
Thought: 새 관찰을 반영해 다시 추론한다.
Action: ...
```

이 루프가 반복되면서 에이전트는 목표에 도달하거나 실패를 감지해 경로를 수정한다. 핵심 가치는 **투명성** — 각 Thought 단계가 언어로 기록되므로 사람이 추론 과정을 추적하고 개입할 수 있다([[Human-in-the-Loop]]와 자연스럽게 결합된다).

주요 Agentic AI 프레임워크(LangChain, AutoGPT 등)가 ReAct를 기본 추론 패턴으로 채택했지만, 한계도 명확하다. **프롬프트 엔지니어링 패턴에 종속**되어 장기 메모리나 다중 에이전트 협조를 지원하지 못하며, 긴 대화에서 오류 누적 시 복구가 어렵다. [[Agentic AI]] 아키텍처는 이 한계를 메모리 모듈, 자기반성, 다중 에이전트 협력으로 극복하려 한다.

## 관계
- [[Chain of Thought]]를 도구 실행과 연결해 단순 언어 추론을 행동 루프로 확장한다.
- [[Agentic AI]]의 기본 추론-실행 패턴이지만, 단독으로는 장기 자율성에 부족하다.
- [[Human-in-the-Loop]]과 결합 시 Thought 단계에서 사람 검증을 삽입할 수 있다.

## 출처
- [[(2026) Agentic AI Systems in the Age of Generative Models]]
- Yao et al. (2022) "ReAct: Synergizing Reasoning and Acting in Language Models."
