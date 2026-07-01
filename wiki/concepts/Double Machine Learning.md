---
type: concept
title: Double Machine Learning
aliases: [DML, 이중 머신러닝]
domain: [ai, statistics]
tags: [인과효과, DML, 교란변수, Neyman직교성, 크로스피팅]
origin: commissioned
created: 2026-06-30
updated: 2026-06-30
builds_on: ["[[Causal Effect Estimation]]"]
relates_to: ["[[Conditional Average Treatment Effect]]", "[[Meta-Learners]]", "[[Causal Forest]]"]
sources: []
---
# Double Machine Learning

> 고차원 교란변수(confounders)를 머신러닝 알고리즘으로 모델링하여 제거함으로써, 처치(treatment)가 결과(outcome)에 미치는 인과 효과를 편향 없이 일관되게 추정하는 방법론.

이중 머신러닝(Double Machine Learning, DML)은 고차원 빅데이터 환경에서 기존 선형 통계 모델의 한계를 극복하고 예측력이 뛰어난 머신러닝 모델(예: Random Forest, XGBoost, Neural Networks)을 인과 효과 추정에 안전하게 결합하기 위해 고안되었다. 단순히 머신러닝 모델을 사용하여 교란변수를 통제하려고 하면, 머신러닝 특유의 정규화 편향(regularization bias)이나 오버피팅으로 인해 정작 관심 대상인 처치 계수 추정치에 큰 편향이 발생한다. DML은 **Neyman 직교화(Neyman Orthogonalization)**와 **크로스 피팅(Cross-fitting)**이라는 두 가지 수학적 장치를 통해 이러한 문제를 완벽히 해결한다.

DML의 구체적인 작동 방식은 처치 변수 $T$, 결과 변수 $Y$, 그리고 교란변수 집합 $X$에 대해 다음과 같은 3단계 잔차 대 잔차(residual-on-residual) 회귀 절차로 진행된다. 이는 계량경제학의 Frisch-Waugh-Lovell 정리를 머신러닝 모델로 확장한 것이다.

1. **처치 모델링 (First Stage - Treatment)**: 교란변수 $X$로부터 처치 $T$를 예측하는 머신러닝 모델을 학습하고, 처치 잔차를 구한다: $\tilde{T} = T - \hat{g}(X)$. 이는 $X$에 의해 설명되는 처치의 부분을 제거하고 남은 순수한 처치 변동(treatment variation)을 추출하는 과정이다.
2. **결과 모델링 (First Stage - Outcome)**: 교란변수 $X$로부터 결과 $Y$를 예측하는 머신러닝 모델을 학습하고, 결과 잔차를 구한다: $\tilde{Y} = Y - \hat{m}(X)$. 이는 $X$가 결과에 미치는 직접적인 영향을 제거한 순수 결과 변동을 의미한다.
3. **인과 효과 추정 (Second Stage)**: 두 잔차 간의 관계를 선형 회귀(OLS) 등으로 모델링하여 인과 효과 매개변수 $\theta_0$를 추정한다: $\tilde{Y} = \theta_0 \tilde{T} + \epsilon$.

이 과정에서 오버피팅 편향을 원천 차단하기 위해 **샘플 분할 크로스 피팅(Cross-fitting)**을 적용한다. 데이터를 $K$개의 폴드로 나눈 뒤, $K-1$개 폴드에서 머신러닝 예측기 $\hat{g}$와 $\hat{m}$을 학습하고, 나머지 1개 폴드의 데이터를 대상으로 잔차를 계산하여 $\theta_0$를 추정한다. 이 과정을 순환하며 얻은 추정치들을 최종 평균한다. 또한 DML의 손실 함수(또는 모멘트 조건)는 **Neyman 직교성 조건**을 만족하므로, 첫 번째 단계의 머신러닝 예측 오류가 두 번째 단계의 인과 효과 추정치 $\theta_0$에 미치는 1차적 편향 영향이 수학적으로 상쇄된다. 덕분에 $\hat{g}$와 $\hat{m}$이 전통적인 모수적 수렴 속도($N^{-1/2}$)보다 느린 속도($N^{-1/4}$)로 수렴하더라도, 최종 인과 효과 추정치는 정규분포를 따르며 중심극한정리를 만족하게 된다.

## 관계
- [[Causal Effect Estimation]]의 고차원 대용량 데이터 처리 기법으로, 복잡한 교란 요인이 존재하는 관찰 데이터에서 [[Conditional Average Treatment Effect|CATE]]를 편향 없이 추정하는 데 강점이 있다.
- [[Meta-Learners]] 중 이중 강건(Doubly Robust) 추정 방식의 통계적 수렴성을 이론적으로 지탱하는 토대가 된다.
- [[Causal Forest]]와는 CATE 추정이라는 목표를 공유하되, DML은 잔차화로 교란을 제거하는 방식, Causal Forest는 분할 기준 자체를 인과적으로 수정하는 방식으로 접근이 다르다.

## 출처
- Chernozhukov, V., Chetverikov, D., Demirer, M., Duflo, E., Hansen, C., Newey, W., & Robins, J. (2018). Double/debiased machine learning for treatment causal effects. *The Econometrics Journal*, 21(1), C1-C68.
