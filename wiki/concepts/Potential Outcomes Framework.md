---
type: concept
title: Potential Outcomes Framework
aliases: [잠재 결과 프레임워크, Rubin Causal Model, 루빈 인과 모델]
domain: [statistics, ai]
tags: [인과관계, Rubin, 통계]
origin: commissioned
created: 2026-06-30
updated: 2026-06-30
builds_on: ["[[Causal Inference]]"]
relates_to: ["[[Structural Causal Model]]", "[[Confounder]]", "[[Ladder of Causation]]"]
sources: ["[[(2025) Causal Inference with Large Language Model — A Survey]]"]
---
# Potential Outcomes Framework

> Jerzy Neyman이 처음 제안하고 Donald Rubin이 일반화한 인과 추론 방법론으로, 개별 분석 대상이 처치(treatment)를 받았을 때와 받지 않았을 때 각각 나타날 수 있는 가상의 잠재적 결과들의 대비를 통해 인과 관계를 정의하는 통계적 프레임워크.

잠재 결과 프레임워크의 핵심 사상은 어떠한 실험 단위(individual) $i$에 대해, 처치 변수 $W_i \in \{0, 1\}$ ($1$은 처치군, $0$은 대조군)에 따른 두 가지 잠재적 결과(potential outcomes) $Y_i(1)$과 $Y_i(0)$이 동시에 존재한다고 가정하는 데서 출발한다. 개별 단위 $i$에 대한 인과 효과(Individual Treatment Effect, ITE)는 다음과 같이 두 잠재 결과의 차이로 정의된다.

$$\tau_i = Y_i(1) - Y_i(0)$$

그러나 현실 세계에서 한 개인은 처치를 받거나($W_i=1$) 받지 않는($W_i=0$) 단 하나의 선택만 할 수 있으므로, 우리가 실제로 관찰하는 결과 $Y_i$는 $Y_i = W_i Y_i(1) + (1 - W_i) Y_i(0)$ 형태로 나타난다. 즉, $Y_i(1)$을 관찰했다면 $Y_i(0)$은 관찰할 수 없으며 그 반대도 마찬가지다. 이렇게 관찰되지 못한 다른 편의 잠재적 결과를 반사실(counterfactual)이라고 하며, 개별 수준에서 $Y_i(1)$과 $Y_i(0)$을 동시에 관찰할 수 없다는 현실적 한계를 **인과 추론의 근본 문제(Fundamental Problem of Causal Inference)**라고 부른다.

이 근본적인 문제를 해결하고 집단 수준에서 평균적인 인과 효과(Average Treatment Effect, ATE)를 식별(identification)하기 위해, 잠재 결과 프레임워크는 몇 가지 결정적인 가정들을 도입한다. 가장 대표적인 가정이 **SUTVA**(Stable Unit Treatment Value Assumption)로, 한 단위의 잠재적 결과가 다른 단위의 처치 여부에 영향을 받지 않고(간섭 배제), 각 처치의 형태가 모두 동일해야 함(단일 처치 버전)을 요구한다. 또한 관찰 데이터에서 인과 효과를 추정하기 위해서는 공통 원인인 [[Confounder]](교란요인)를 모두 모형화하여 처치 배정이 잠재적 결과와 무관하게 무작위로 이루어졌다고 가정하는 **Ignorability**(무작위성 혹은 Conditional Independence) 가정을 충족해야 한다. 이러한 가정 하에서 연구자는 성향 점수 매칭(Propensity Score Matching, PSM)이나 Inverse Probability Weighting(IPW) 같은 기법을 적용해 교란 편향이 제거된 평균 인과 효과를 올바르게 계산할 수 있다.

## 관계
- [[Causal Inference]] 분야에서 주디아 펄의 [[Structural Causal Model]]과 더불어 양대 산맥을 형성하는 핵심 패러다임이다.
- [[Structural Causal Model]]이 방향성 그래프(DAG)와 구조 방정식으로 원인들의 관계를 구조화하여 식별하는 반면, 잠재 결과 프레임워크는 처치 배정 메커니즘과 잠재 결과들의 분포 조건에 고도로 집중하며, 수학적으로는 두 체계가 동일한 반사실 논리로 변환될 수 있음이 증명되었다.
- [[Confounder]]는 Ignorability 가정을 무너뜨리는 주범이므로, 잠재 결과 프레임워크 하에서 편향 없는 인과 효과를 구하기 위해 공변량(covariates)으로서 반드시 식별 및 통제되어야 한다.
- [[Ladder of Causation]]의 관점에서 볼 때, 잠재 결과 프레임워크는 개입(Rung 2)에 의한 처치 효과 추정에 확고한 기초를 제공하며 개별 ITE와 같은 반사실적 정의(Rung 3)의 개념을 바탕으로 사다리를 넘나든다.

## 출처
- [[(2025) Causal Inference with Large Language Model — A Survey]]
