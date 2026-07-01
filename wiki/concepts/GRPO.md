---
type: concept
title: GRPO
aliases: [Group Relative Policy Optimization, 그룹 상대 정책 최적화]
domain: [ai]
tags: [강화학습, 정렬, 추론모델]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[RLHF]]", "[[Transformer]]", "[[Policy Gradient]]", "[[Advantage Estimation]]"]
relates_to: ["[[PPO]]", "[[Scaling Laws]]", "[[Chain of Thought]]", "[[Large Reasoning Model]]"]
sources: []
---
# GRPO

> **Group Relative Policy Optimization**(그룹 상대 정책 최적화)의 약어로, 별도의 가치 네트워크(Critic) 없이, 동일 프롬프트에서 생성된 답변 그룹의 상대적 보상만으로 언어 모델을 정렬하는 강화학습 알고리즘.

기존 [[RLHF]] 정렬에서 자주 쓰인 [[PPO]]는 정책 네트워크(Actor)와 별도의 가치 네트워크(Critic)를 함께 유지한다. 이 Critic은 답변의 기대 보상을 추정해 정책 업데이트의 분산을 줄이지만, 대형 [[Transformer]] 언어 모델에서는 모델 하나를 더 학습·서빙하는 것에 가까운 메모리와 연산 부담을 만든다.

GRPO는 Critic을 제거하고, 하나의 질문에 대해 정책 모델이 생성한 $G$개의 답변을 서로 비교한다. 각 답변의 보상 $r_i$가 주어지면 그룹 평균 $\mu$와 표준편차 $\sigma$로 정규화해 상대적 [[Advantage Estimation|advantage]] $A_i$를 만든다:

$$A_i = \frac{r_i - \mu}{\sigma}$$

이 값은 "이 답변이 같은 프롬프트에서 나온 다른 답변들보다 얼마나 나은가"를 뜻한다. 절대적인 가치 함수 대신 그룹 내부 순위 신호를 쓰므로 Critic 학습이 필요 없고, 그만큼 대규모 추론 모델의 [[Policy Gradient]] 비용을 낮출 수 있다. 특히 정답 검증이 가능한 수학·코딩 문제에서는 보상 신호를 자동으로 만들 수 있어, [[Large Reasoning Model]]이 긴 [[Chain of Thought]]를 탐색하며 성능을 끌어올리는 데 적합하다.

## 관계
- [[RLHF]]의 [[PPO]] 기반 정책 최적화에서 Critic이 차지하던 메모리와 학습 비용을 줄인 직접적인 발전 형태다.
- [[Policy Gradient]]의 업데이트 구조는 유지하되, [[Advantage Estimation]]을 그룹 상대 보상으로 대체한다.
- DeepSeek-R1 같은 [[Large Reasoning Model]]에서 답변 그룹 간 상대 보상을 통해 추론 과정을 강화하는 핵심 정렬 방식으로 쓰였다.
- [[Scaling Laws]]가 말하는 컴퓨트 확장의 압박 속에서, GRPO는 RL 단계의 단위 비용을 낮춰 더 큰 탐색을 가능하게 한다.

## 출처
- DeepSeek-Math: CoT Reasoning in Foundation Models (2024).
- DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning (2025).
