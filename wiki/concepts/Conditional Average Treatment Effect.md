---
type: concept
title: Conditional Average Treatment Effect
aliases: [CATE, 조건부 평균 개입 효과, 조건부 평균 처치 효과]
domain: [statistics, ai]
tags: [인과관계, 인과추론, 처치효과]
origin: commissioned
created: 2026-06-30
updated: 2026-06-30
builds_on: ["[[Average Treatment Effect]]"]
relates_to: ["[[Causal Effect Estimation]]", "[[Propensity Score]]", "[[Causal Forest]]", "[[Meta-Learners]]", "[[Double Machine Learning]]"]
---
# Conditional Average Treatment Effect

> 개체의 공변량(Covariates) 혹은 특징(Features)을 조건으로 할 때 정의되는 하위 집단 수준의 평균 처치 효과.

조건부 평균 처치 효과(Conditional Average Treatment Effect, CATE)는 모집단 전체의 평균인 [[Average Treatment Effect|평균 처치 효과(ATE)]]를 넘어, 특정 속성을 공유하는 하위 집단(Subpopulation) 또는 개별 특징 수준에서 처치(Treatment)가 미치는 영향의 이질성(Heterogeneity)을 파악하고자 할 때 사용하는 인과적 평가지표다. 개인화 마케팅, 정밀 의학(Precision Medicine), 맞춤형 복지 정책 설계 등 개별화된 의사결정이 중요해진 현대의 비즈니스와 연구 분야에서 핵심적인 개념으로 자리잡았다. 잠재적 결과 프레임워크(Potential Outcomes Framework)에 기초하여, 사전 처치 공변량 $X$의 구체적인 값 $x$가 주어졌을 때의 잠재적 결과 차이에 대한 조건부 기댓값으로 정의된다.

$$CATE(x) = \mathbb{E}[Y(1) - Y(0) \mid X=x]$$

CATE는 흔히 이질적 처치 효과(Heterogeneous Treatment Effects, HTE)를 정량화하는 용도로 해석된다. 예컨대 새로운 신약의 전반적인 효과(ATE)는 긍정적일지라도, 연령, 기저질환 등 개별 특징 $X$에 따라 오히려 부작용이 나타나거나 효능이 없을 수 있다. CATE는 이러한 복잡한 개별 반응의 편차를 공식화하여 추정함으로써, 각 개체에게 최적의 처치를 추천하는 개인화된 처방 정책을 수립할 수 있는 근거를 제공한다. 통계적으로 CATE를 식별하기 위해서는 ATE 추정과 동일하게 일관성(Consistency), 양의 확률(Positivity), 그리고 주어진 공변량 하에서의 교환가능성(Exchangeability) 가정이 국소적 혹은 전역적으로 만족되어야 한다.

최근 기계학습 분야에서는 고차원 데이터에서 CATE를 정밀하게 추정하기 위한 다양한 알고리즘들이 활발히 연구되고 있다. 고전적인 선형 회귀 분석의 교차항(Interaction Terms) 모델링 방식에서 나아가, 데이터 기반의 비선형적인 관계를 학습할 수 있는 [[Causal Forest]](인과 포레스트)나 신경망 기반 방법론들이 대표적이다. 특히 처치 여부를 머신러닝 모형의 특성으로 단순 포함하여 학습하는 S-Learner, 처치군과 통제군을 독립적인 예측 모형으로 따로 학습시켜 차이를 내는 T-Learner, 두 단계의 잔차(Residual) 기반 예측 구조로 선택 편향을 교정하는 X-Learner 및 R-Learner 등 다양한 [[Meta-Learners|Meta-learner]] 계열 알고리즘이 CATE 추정에 적용되고 있다.

## 관계
- [[Average Treatment Effect]]는 CATE의 공변량 $X$에 대한 주변화(Marginalization) 결과로 얻어지는 값이며, CATE의 상위 개념이다.
- [[Causal Effect Estimation]]은 CATE와 같은 인과 관계 정량화 기표들을 실제 데이터에서 편향 없이 식별하고 유도하는 학문적/실무적 과제다.
- [[Propensity Score]]는 공변량 차이로 인한 선택 편향을 차단하기 위해 CATE 추정 알고리즘(예: Doubly Robust Learner 등)에 핵심적인 가중치 정보로 통합된다.

## 출처
- [[(2025) Causal Inference with Large Language Model — A Survey]]
