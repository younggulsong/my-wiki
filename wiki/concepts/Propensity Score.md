---
type: concept
title: Propensity Score
aliases: [성향 점수]
domain: [statistics, ai]
tags: [인과관계, 인과추론, 통계학]
origin: commissioned
created: 2026-06-30
updated: 2026-06-30
builds_on: ["[[Causal Effect Estimation]]"]
relates_to: ["[[Potential Outcomes Framework]]", "[[Inverse Probability Weighting]]"]
---
# Propensity Score

> 개체의 다양한 관찰된 공변량(Covariates)이 주어졌을 때, 그 개체가 통제군이 아닌 처치군(Treatment Group)에 배정될 조건부 확률.

성향 점수(Propensity Score)는 1983년 Paul Rosenbaum과 Donald Rubin에 의해 제안된 인과 추론의 핵심적인 통계적 매개 지표다. 관찰 데이터(Observational Data)는 무작위 대조 실험(RCT)과 달리 연구 대상의 특성에 따라 처치군에 들어갈 확률이 비무작위적으로 달라지며, 이는 심각한 선택 편향(Selection Bias)을 야기한다. 성향 점수는 이러한 개별 대상들의 수많은 배경 변수(공변량 $X$)를 단 하나의 스칼라 차원인 '처치 확률'로 압축함으로써 복잡한 다차원 매칭 및 통제 문제를 일차원적으로 변환해 주는 강력한 성질을 가진다.

수학적으로 처치 여부를 이진 변수 $T \in \{0, 1\}$이라 하고, 개체의 사전 처치 공변량을 벡터 $X$라 할 때, 성향 점수 $e(X)$는 다음과 같이 조건부 확률로 정의된다.

$$e(X) = P(T = 1 \mid X)$$

성향 점수의 가장 핵심적인 정리인 '균형 점수 정리(Balancing Score Theorem)'에 따르면, 만약 공변량 $X$가 모든 교란 요인을 포함하고 있어 잠재적 결과가 처치 여부와 독립이라는 강한 무시가능성(Strong Ignorability, $(Y(1), Y(0)) \perp\!\!\!\perp T \mid X$) 가정을 만족한다면, 공변량 전체를 통제할 필요 없이 단지 성향 점수 $e(X)$만을 통제하더라도 동일한 교환가능성이 완벽하게 보장된다.

$$(Y(1), Y(0)) \perp\!\!\!\perp T \mid e(X)$$

즉, 성향 점수가 같은 개체들을 모아놓으면 처치군과 통제군 사이의 공변량 $X$의 평균 분포는 서로 동질해지게 되며, 이는 마치 국소적으로 무작위 배정을 수행한 것과 같은 의사 RCT 효과를 재현한다. 성향 점수를 실무에서 응용하는 대표적인 방식으로는 다음 네 가지가 있다. 첫째, 성향 점수가 유사한 처치군과 통제군 개체들을 1:1 등으로 짝짓는 성향 점수 매칭(Propensity Score Matching, PSM), 둘째, 성향 점수의 크기 구간에 따라 대상을 계층화하여 구간 내에서 인과 효과를 구하는 계층화(Stratification/Subclassification), 셋째, 성향 점수를 가중치로 사용하는 [[Inverse Probability Weighting|역확률 가중치(IPW)]], 넷째, 회귀 모형의 공변량 중 하나로 성향 점수를 직접 투입하여 통제하는 공변량 조정(Covariate Adjustment)이다.

성향 점수 방법론은 실제 처치 배정 메커니즘을 예측하는 확률 모형(주로 로지스틱 회귀나 기계학습 분류기)을 성공적으로 구성할 수 있다는 전제 하에 작동한다. 만약 성향 점수 모형이 잘못 설계(Misspecification)되거나, 관찰되지 않은 숨은 교란 변수가 존재할 경우에는 선택 편향을 완전히 제거할 수 없다는 한계가 있다. 또한 성향 점수가 0에 아주 가깝거나 1에 극도로 치우친 개체들이 많아지면 양의 확률(Positivity) 가정이 위배되어 추정치의 분산이 폭발하는 약점이 있어 주의가 요구된다.

## 관계
- [[Potential Outcomes Framework]]은 성향 점수 이론을 지탱하는 기반이 되는 개념으로, 가상의 잠재적 결과 $Y(1)$과 $Y(0)$의 수학적 정의를 제공한다.
- [[Inverse Probability Weighting]]은 성향 점수를 활용해 편향 없는 대표 모집단을 모사하는 가중치 산정 방식이다.
- [[Causal Effect Estimation]]은 성향 점수 분석 기법을 실증적으로 차용하여 평균적 인과 관계를 실용적으로 산출해 낸다.

## 출처
- [[(2025) Causal Inference with Large Language Model — A Survey]]
