---
type: concept
title: Policy Gradient
aliases: [정책 경사, 정책 그래디언트, Policy Gradient Method]
domain: [ai]
tags: [강화학습, 최적화]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: []
relates_to: ["[[RLHF]]", "[[PPO]]", "[[GRPO]]", "[[Advantage Estimation]]"]
sources: []
---
# Policy Gradient

> 행동을 선택하는 정책 자체를 미분 가능한 함수로 두고, 기대 보상이 커지는 방향으로 정책 파라미터를 직접 업데이트하는 강화학습 방법.

강화학습에서 정책 $\pi_\theta(a \mid s)$는 상태 $s$에서 행동 $a$를 선택할 확률분포다. Policy Gradient는 가치 함수를 먼저 정확히 학습한 뒤 행동을 고르는 방식이 아니라, 정책 파라미터 $\theta$가 기대 리턴 $J(\theta)$를 직접 높이도록 경사를 추정한다:

$$\nabla_\theta J(\theta) = \mathbb{E}\!\left[\nabla_\theta \log \pi_\theta(a_t \mid s_t) A_t\right]$$

여기서 $A_t$는 그 행동이 평균적 행동보다 얼마나 나았는지를 나타내는 [[Advantage Estimation|advantage]]다. $\nabla_\theta \log \pi_\theta$는 선택한 행동의 로그확률을 올리거나 내리는 방향을 제공하고, advantage가 양수면 그 행동을 더 자주 선택하게, 음수면 덜 선택하게 만든다.

LLM 정렬에서는 상태가 프롬프트, 행동이 생성 토큰 또는 응답이 된다. [[RLHF]]의 PPO나 [[GRPO]]는 모두 이 정책경사 관점 위에서, 언어 모델이 높은 보상을 받는 응답의 확률을 올리도록 학습한다.

## 관계
- [[PPO]]는 Policy Gradient 업데이트가 너무 커져 정책이 붕괴하지 않도록 clipping을 넣은 안정화 알고리즘이다.
- [[GRPO]]는 Critic 없이 그룹 상대 보상으로 advantage를 구성하지만, 최종적으로는 정책 확률을 조정하는 Policy Gradient 계열이다.
- [[Advantage Estimation]]은 Policy Gradient의 분산과 안정성을 좌우하는 핵심 신호다.

## 출처
- Sutton et al. (1999) "Policy Gradient Methods for Reinforcement Learning with Function Approximation".
