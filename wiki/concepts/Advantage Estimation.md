---
type: concept
title: Advantage Estimation
aliases: [Advantage, 어드밴티지 추정, 이점 추정, GAE, Generalized Advantage Estimation]
domain: [ai]
tags: [강화학습, 정렬, 최적화]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[Policy Gradient]]"]
relates_to: ["[[PPO]]", "[[GRPO]]"]
sources: []
---
# Advantage Estimation

> 어떤 행동이 그 상태에서 평균적으로 기대되는 행동보다 얼마나 더 좋거나 나쁜지를 추정해 Policy Gradient 업데이트의 방향과 크기를 정하는 신호.

강화학습에서 보상 $R_t$만 그대로 쓰면 분산이 크다. 같은 행동이 좋은 선택이었는지 판단하려면, 그 상태에서 원래 기대되던 가치 $V(s_t)$와 비교해야 한다. advantage는 보통 다음처럼 정의된다:

$$A_t = Q(s_t, a_t) - V(s_t)$$

여기서 $Q(s_t, a_t)$는 특정 행동을 했을 때의 기대 리턴이고, $V(s_t)$는 그 상태 자체의 평균적 기대 리턴이다. $A_t > 0$이면 그 행동은 평균보다 나았으므로 정책이 더 자주 선택하도록 학습되고, $A_t < 0$이면 확률을 낮춘다.

[[PPO]]에서는 Critic이 $V(s_t)$를 추정해 advantage를 만든다. 반면 [[GRPO]]는 동일 프롬프트에서 생성한 답변 그룹의 평균과 표준편차를 기준으로 상대적 advantage를 계산한다. 즉, value network를 학습하지 않고도 "이 답변이 같은 질문의 다른 답변보다 낫다"는 비교 신호를 만든다.

## 관계
- [[Policy Gradient]]의 경사식에서 advantage는 어떤 샘플의 로그확률을 올릴지 내릴지를 결정한다.
- [[PPO]]는 Critic 기반 advantage 추정과 clipping을 결합한다.
- [[GRPO]]는 그룹 상대 정규화로 advantage를 만들기 때문에 Critic 메모리 비용을 줄인다.

## 출처
- Schulman et al. (2015) "High-Dimensional Continuous Control Using Generalized Advantage Estimation".
