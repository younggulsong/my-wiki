---
type: concept
title: Meta-Learners
aliases: [메타 러너, S-Learner, T-Learner, X-Learner]
domain: [ai, statistics]
tags: [인과효과, 메타러너, SLearner, TLearner, XLearner, CATE]
origin: commissioned
created: 2026-06-30
updated: 2026-06-30
builds_on: ["[[Conditional Average Treatment Effect]]", "[[Causal Effect Estimation]]"]
relates_to: ["[[Causal Effect Estimation]]", "[[Conditional Average Treatment Effect]]", "[[Double Machine Learning]]", "[[Causal Forest]]"]
sources: []
---
# Meta-Learners

> 표준적인 지도 학습 머신러닝 알고리즘(예: Random Forest, XGBoost 등)을 메타 알고리즘 내부의 기저 학습기(base learner)로 활용하여 조건부 평균 처치 효과(CATE)를 추정하는 방법론적 프레임워크.

메타 러너(Meta-Learners)는 예측 성능이 검증된 임의의 기계학습 모델을 그대로 차용하면서, 목적에 맞는 구조적 설계를 통해 개별 대상별 맞춤형 인과 효과인 [[Conditional Average Treatment Effect|CATE]](조건부 평균 처치 효과)를 구하는 기법이다. CATE는 특성 변수 $X$가 주어졌을 때 처치 $W=1$과 통제 $W=0$ 간의 반응 차이인 $\tau(X) = E[Y(1) - Y(0) \mid X]$로 정의된다. 이를 해결하기 위해 기저 모델을 구성하고 조합하는 방식에 따라 S-Learner, T-Learner, X-Learner 등으로 분류된다.

- **S-Learner (Single Learner)**: 처치 여부를 나타내는 지시 변수 $W$를 다른 특성 변수 $X$와 함께 하나의 단일 피처로 묶어 단 하나의 머신러닝 모델 $f(X, W)$를 학습시킨다.
  
  $$\hat{\tau}_{S}(X) = \hat{f}(X, 1) - \hat{f}(X, 0)$$
  
  모든 데이터를 한 번에 학습하므로 데이터 효율성이 높다는 장점이 있다. 그러나 교란변수 $X$의 차원이 매우 높거나 결과 $Y$에 대한 $X$의 영향력이 처치 $W$보다 압도적으로 클 경우, 정규화(regularization) 과정에서 처치 변수 $W$의 영향력이 강제로 축소(shrinkage)되거나 의사결정 나무 모델 등에서 처치 변수가 스플릿 기준으로 선택되지 않아 CATE가 0으로 편향되는 치명적인 취약점(selection bias / regularization bias)이 존재한다.
- **T-Learner (Two Learners)**: 처치 그룹($W=1$)만을 위한 모델 $f_1(X)$과 통제 그룹($W=0$)만을 위한 모델 $f_0(X)$을 각각 독립적으로 학습시킨다.
  
  $$\hat{\tau}_{T}(X) = \hat{f}_1(X) - \hat{f}_0(X)$$
  
  처치 변수의 효과가 강제로 희석되는 S-Learner의 문제를 원천 방지한다. 하지만 각 모델은 전체 데이터의 일부만을 학습하므로 표본 크기가 줄어들며, 처치 그룹과 통제 그룹의 크기가 극도로 불균형한 상황(imbalanced data)에서는 샘플 수가 적은 쪽의 모델이 매우 불안정하게 학습된다는 단점이 있다.
- **X-Learner (Crossover Learner)**: 두 그룹의 데이터 불균형이 심한 상황을 극복하기 위해 설계된 다단계(multi-stage) 알고리즘이다. 먼저 T-Learner 방식으로 첫 단계 모델인 $\hat{f}_1$과 $\hat{f}_0$을 학습시킨다. 그 후, 실제 관찰되지 않은 반사실적(counterfactual) 결과를 기학습된 모델로 대체하여 각 개별 노드의 가상 인과 효과(imputed treatment effect) $D$를 도출한다. 즉, 처치 그룹에 대해서는 $D_1 = Y_1 - \hat{f}_0(X_1)$을, 통제 그룹에 대해서는 $D_0 = \hat{f}_1(X_0) - Y_0$을 구한다. 다음으로 이 가상 인과 효과 $D_1$과 $D_0$를 각각 타깃으로 삼아 특징 변수 $X$로부터 이를 예측하는 두 개의 두 번째 단계 모델 $g_1(X)$과 $g_0(X)$을 학습시킨다. 마지막으로 성향 점수(propensity score) 모델 $e(X)$를 통해 두 예측 모델의 가중 평균을 구한다.
  
  $$\hat{\tau}_{X}(X) = e(X)\hat{g}_0(X) + (1-e(X))\hat{g}_1(X)$$
  
  이 구조는 샘플 수가 많은 다수 집단의 정보를 가져와 소수 집단의 반사실을 정교하게 보강하므로, 데이터 불균형이 극심한 의료나 마케팅 A/B 테스트에서 탁월한 CATE 추정 성능을 보여준다.

## 관계
- [[Conditional Average Treatment Effect]]를 실제 데이터에서 구현하기 위한 핵심 ML 알고리즘 군으로, [[Causal Effect Estimation]]의 하위 실행 레이어에 해당한다.
- [[Double Machine Learning]]은 Neyman 직교화로 편향을 이론적으로 제거하는 방식이며, Meta-Learners와 상호 보완적으로 활용된다.
- [[Causal Forest]]는 나무 분할 기준 자체를 인과 이질성 극대화로 직접 수정한 점에서 외부 기저 모델을 감싸는 Meta-Learners와 설계 철학이 다르다.

## 출처
- Künzel, S. R., Sekhon, J. S., Bickel, P. J., & Yu, B. (2019). Metalearners for estimating heterogeneous treatment effects using machine learning. *Proceedings of the National Academy of Sciences*, 116(10), 4156-4165.
