---
type: concept
title: Average Treatment Effect
aliases: [ATE, 평균 개입 효과, 평균 처치 효과]
domain: [statistics, ai]
tags: [인과관계, 인과추론, 처치효과]
origin: commissioned
created: 2026-06-30
updated: 2026-06-30
builds_on: ["[[Causal Effect Estimation]]"]
relates_to: ["[[Conditional Average Treatment Effect]]", "[[Propensity Score]]", "[[Inverse Probability Weighting]]"]
---
# Average Treatment Effect

> 대상 모집단 전체에서 특정 처치(Treatment)를 적용했을 때 나타나는 평균적인 결과와 적용하지 않았을 때 나타나는 평균적인 결과의 차이.

평균 처치 효과(Average Treatment Effect, ATE)는 [[Causal Effect Estimation|인과 효과 추정]] 분야에서 가장 널리 활용되는 대표적인 집단 수준의 인과적 평가지표다. 특정 정책, 치료법, 혹은 비즈니스 개입이 모집단 전체에 미친 순수한 효과의 평균적 크기를 대변한다. 잠재적 결과 프레임워크(Potential Outcomes Framework) 하에서, 임의의 개체 $i$에 대해 처치(1)와 통제(0)를 적용했을 때 발생 가능한 두 가지 잠재적 결과를 각각 $Y_i(1)$과 $Y_i(0)$이라 정의하면, 개별 개체 수준의 인과 효과는 이들의 차이인 $\tau_i = Y_i(1) - Y_i(0)$으로 산출된다. 그러나 실제 관찰에서는 개체 $i$에게 한 가지 상태의 결과만 발생하므로($Y_i = T_i Y_i(1) + (1 - T_i) Y_i(0)$), 개별 수준의 인과 효과를 직접 계산하는 것은 불가능하다. ATE는 이러한 한계를 극복하기 위해 기대값 연산자 $\mathbb{E}[\cdot]$을 통해 집단 전체의 평균적인 차이로 목표값을 정의한다.

$$ATE = \mathbb{E}[Y(1) - Y(0)]$$

ATE를 관찰 데이터로부터 편향 없이 식별(Identification)하기 위해서는 일반적으로 세 가지 핵심 가정이 만족되어야 한다. 첫째는 일관성(Consistency)으로, 실제로 관찰된 결과 $Y$는 그 개체가 받은 처치 상태에 대응하는 잠재적 결과와 일치해야 한다는 점이다($T=t$ 이면 $Y=Y(t)$). 둘째는 양의 확률(Positivity) 혹은 선택성 가정으로, 모집단 내의 모든 개체가 처치군과 통제군에 속할 확률이 0보다 커야 함을 의미한다($0 < P(T=1 \mid X) < 1$). 셋째는 교환가능성(Exchangeability) 혹은 강한 무시가능성(Strong Ignorability)으로, 주어진 공변량 $X$ 하에서 잠재적 결과의 분포가 처치 할당 여부와 무관하게 독립적이어야 한다는 조건이다($(Y(1), Y(0)) \perp\!\!\!\perp T \mid X$). 이 가정이 충족되면, 관찰 데이터의 조건부 기댓값을 가중 평균하여 ATE를 식으로 유도할 수 있다.

$$ATE = \sum_{x} (\mathbb{E}[Y \mid T=1, X=x] - \mathbb{E}[Y \mid T=0, X=x]) P(X=x)$$

만약 이러한 통제 변수 $X$를 제대로 보정하지 않고 단순하게 관찰 데이터 내 처치군의 평균과 통제군의 평균을 단순 비교하게 되면, 처치 집단 선택 과정에서 발생하는 외생적 요인들에 의해 편향(Selection Bias)이 유입된다. 이로 인해 통계적으로 나타나는 단순 연관성 차이인 $\mathbb{E}[Y \mid T=1] - \mathbb{E}[Y \mid T=0]$은 진정한 인과 효과인 ATE와 일치하지 않게 된다. 따라서 ATE를 정확하게 추정하기 위해서는 [[Propensity Score|성향 점수(Propensity Score)]]를 이용해 매칭하거나, [[Inverse Probability Weighting|역확률 가중치(IPW)]] 기법을 적용하여 모집단의 원래 공변량 분포를 재구성하는 식의 편향 보정이 필수적이다.

## 관계
- [[Causal Effect Estimation]]은 ATE를 비롯한 다양한 수준의 처치 효과를 계산하고 규명하는 상위 인과 추론 과제다.
- [[Conditional Average Treatment Effect]]는 모집단 전체의 평균인 ATE를 특정 하위 그룹 수준으로 세분화한 조건부 지표다.
- [[Propensity Score]] 및 [[Inverse Probability Weighting]]은 관찰 데이터에서 교환가능성을 확보하여 ATE를 편향 없이 추정하기 위해 사용되는 핵심 방법론들이다.

## 출처
- [[(2025) Causal Inference with Large Language Model — A Survey]]
