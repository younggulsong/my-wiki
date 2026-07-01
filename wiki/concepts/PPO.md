---
type: concept
title: PPO
aliases: [Proximal Policy Optimization, 근접 정책 최적화]
domain: [ai]
tags: [강화학습, 정렬, 최적화]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[Policy Gradient]]", "[[Advantage Estimation]]"]
relates_to: ["[[RLHF]]", "[[GRPO]]"]
sources: []
---
# PPO

> **Proximal Policy Optimization**(근사 정책 최적화)의 약어로, 정책 업데이트가 한 번에 너무 멀리 이동하지 않도록 확률비를 clipping해 안정화한 Policy Gradient 강화학습 알고리즘.

일반 [[Policy Gradient]]는 보상이 큰 샘플의 확률을 올리지만, 업데이트가 과하면 정책이 갑자기 바뀌어 이전에 잘하던 행동까지 망가질 수 있다. PPO는 새 정책 $\pi_\theta$와 이전 정책 $\pi_{\theta_{\text{old}}}$의 확률비 $r_t(\theta)$를 보고, 이 비율이 일정 범위를 벗어나면 목적함수를 잘라낸다:

$$r_t(\theta) = \frac{\pi_\theta(a_t \mid s_t)}{\pi_{\theta_{\text{old}}}(a_t \mid s_t)}$$

$$L^{\text{CLIP}}(\theta) = \mathbb{E}\!\left[\min\left(r_t(\theta) A_t,\; \text{clip}(r_t(\theta), 1-\epsilon, 1+\epsilon) A_t\right)\right]$$

이 clipping은 좋은 행동의 확률을 올리되, 너무 급격한 변화는 막는다. 그래서 PPO는 로봇 제어부터 [[RLHF]]까지 널리 쓰인 안정적인 기본 알고리즘이 되었다.

## 관계
- [[RLHF]]의 고전적 3단계 파이프라인에서 보상 모델 이후 정책을 최적화하는 표준 알고리즘이었다.
- [[GRPO]]는 PPO가 요구하던 Critic 기반 value 추정을 제거하고, 답변 그룹 안의 상대 보상으로 업데이트 신호를 만든다.
- [[Advantage Estimation]]이 부정확하면 PPO의 clipping이 있어도 업데이트 방향이 흔들릴 수 있다.

## 출처
- Schulman et al. (2017) "Proximal Policy Optimization Algorithms".
- Ouyang et al. (2022) "Training language models to follow instructions with human feedback".
