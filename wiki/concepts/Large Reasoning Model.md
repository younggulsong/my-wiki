---
type: concept
title: Large Reasoning Model
aliases: [LRM, 대형 추론 모델]
domain: [ai]
tags: [추론, 강화학습, LLM]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[Chain of Thought]]", "[[RLHF]]", "[[Scaling Laws]]"]
relates_to: ["[[GPT]]", "[[In-Context Learning]]", "[[GRPO]]"]
sources: ["[[(2026) From Large AI Models to Agentic AI]]"]
---
# Large Reasoning Model

> 다단계 논리 추론을 전문으로 강화한 LLM 계열 — 강화학습 기반 추론 체인 최적화로 수학·프로그래밍·과학 같은 복잡한 과제에서 탁월한 성능을 낸다.

일반 LLM은 다음 토큰 예측으로 학습하기 때문에 여러 추론 단계가 연쇄되는 문제에서 오류가 누적되기 쉽다. LRM은 이를 극복하기 위해 **다단계 학습 프레임워크**를 채택한다. 먼저 베이스 모델을 사전학습한 뒤, RL로 추론 체인 생성을 최적화한다 — 정답 정확도뿐 아니라 추론 과정의 논리적 일관성과 형식 일치까지 보상 함수에 포함한다. 이 과정에서 [[Chain of Thought]] 능력이 자연스럽게 내재화된다.

대표 LRM은 **OpenAI o1**과 **DeepSeek R1**이다. o1은 Monte Carlo Tree Search(MCTS)와 Procedural Reward Modeling(PRM)을 활용해 복잡한 추론을 가능하게 했지만, 폐쇄 소스이고 계산 비용이 높다. DeepSeek R1은 [[GRPO]] 알고리즘으로 o1에 준하는 추론 성능을 오픈소스로 구현해, 추론 역량의 민주화에 기여했다. Qwen-QwQ도 도메인 특화 과제에서 o1급 성능을 보인다.

LRM은 LLM 계열의 진화 방향 중 하나로, [[Scaling Laws]]가 단순 데이터·파라미터 규모 확장에서 **추론 시간 연산(test-time compute)** 확장으로 이동하는 흐름을 대표한다. [[RLHF]]에서 발전한 보상 모델 기반 학습이 핵심이며, [[Agentic AI]]의 Planner 모듈로 자주 채용된다.

## 관계
- [[Chain of Thought]]는 LRM이 내재화하는 추론 표현 방식이다.
- [[RLHF]]에서 출발했지만, 보상 신호를 정확도와 추론 과정 일관성까지 확장했다.
- [[GRPO]]는 DeepSeek R1 계열에서 Critic 없는 그룹 상대 보상으로 추론 RL 비용을 낮춘 대표 알고리즘이다.
- [[Agentic AI]]의 Planner로 주로 사용된다 — 느린 사고(slow thinking)로 하위 작업을 분해한다.

## 출처
- [[(2026) From Large AI Models to Agentic AI]]
