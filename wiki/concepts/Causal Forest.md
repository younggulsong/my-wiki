---
type: concept
title: Causal Forest
aliases: [인과 포레스트, Causal Random Forest]
domain: [ai, statistics]
tags: [인과효과, CausalForest, GRF, 아너스티, CATE]
origin: commissioned
created: 2026-06-30
updated: 2026-06-30
builds_on: ["[[Causal Effect Estimation]]"]
relates_to: ["[[Conditional Average Treatment Effect]]", "[[Double Machine Learning]]", "[[Meta-Learners]]", "[[Decision Tree]]"]
sources: []
---
# Causal Forest

> Random Forest 아키텍처를 기반으로 개별 데이터 특징에 따른 인과 효과의 이질성(Heterogeneity)을 포착하여 조건부 평균 처치 효과(CATE)를 비모수적으로 추정하는 머신러닝 알고리즘.

인과 포레스트(Causal Forest)는 Susan Athey와 Stefan Wager가 제안한 방법론으로, 다차원 공간 상에서 처치 효과가 어떻게 다르게 나타나는지(Heterogeneous Treatment Effects)를 탐색하기 위해 의사결정 나무(Decision Tree)의 앙상블 구조를 인과 추론에 맞춤형으로 변형한 모형이다. 전통적인 Random Forest는 타깃 변수 $Y$의 예측 오차(MSE)를 최소화하도록 노드를 분할하지만, Causal Forest는 자식 노드 간 **처치 효과의 이질성(difference/variance of treatment effects)을 극대화**하도록 분할 기준을 정의한다. 이를 통해 변수 공간을 인과 효과가 서로 다른 하위 영역으로 유연하게 구획화할 수 있다.

Causal Forest가 일반적인 머신러닝 모델과 구별되는 통계학적 강점은 크게 두 가지이다.

- **아너스티 성질 (Honesty Property)**: 인과 포레스트에서 개별 나무(Honest Tree)는 학습 데이터를 절반으로 나누어 각각 다른 용도로 사용하는 샘플 분할(split-sample) 방식을 따른다. 한쪽 절반의 데이터로는 노드를 어디서 분할할지 결정하는 '나무 구조(structure)'를 학습하고, 나머지 절반의 데이터로는 결정된 단말 노드(leaf node) 내에서 처치 효과의 크기(treatment effect)를 계산한다. 이 구조는 노드 분할 경계를 탐색하는 데 사용된 데이터의 노이즈가 처치 효과 추정에 전이되는 오버피팅을 방지한다. 덕분에 추정량의 편향이 점근적으로 사라지고(asymptotically unbiased), 모수적 분석과 유사하게 점근적 정규성(asymptotic normality)을 만족하게 되어 신뢰구간(confidence interval)의 계산 및 통계적 가설 검정이 가능해진다.
- **일반화된 랜덤 포레스트 (GRF, Generalized Random Forests)**: Athey et al. (2019)에 의해 정립된 GRF 프레임워크는 Causal Forest를 국소 모멘트 조건(local moment conditions)을 해결하는 가중 커널 추정기(weighted kernel estimator)로 재해석한다. 즉, 포레스트가 각 테스트 포인트 $x$에 대해 가중치 함수 $\alpha_i(x)$를 학습하고, 이 가중치를 이용해 국소적으로 일반화 적률법(GMM) 문제를 풀어내는 방식이다. 이를 통해 단순한 연속형 처치 효과 뿐만 아니라, 도구 변수(Instrumental Variables)가 결합된 인과 효과 추정 등으로 광범위하게 확장될 수 있게 되었다.

## 관계
- [[Conditional Average Treatment Effect|CATE]]의 비모수 추정기로, [[Causal Effect Estimation]]의 복잡한 비선형·고차원 교호작용 환경에 특히 강력하다.
- [[Meta-Learners]]가 표준 머신러닝 알고리즘을 겉에서 감싸서 사용하는 형태라면, Causal Forest는 손실 함수와 분할 로직 자체를 인과 목적에 맞추어 직접 개조한 특화형 알고리즘이다.
- [[Double Machine Learning]]이 잔차화 방식으로 교란변수 편향을 제거한다면, Causal Forest는 나무 분할 기준을 인과 이질성 극대화로 바꿔 데이터 구조에서 직접 CATE를 학습한다.

## 출처
- Wager, S., & Athey, S. (2018). Estimation and inference of heterogeneous treatment effects using random forests. *Journal of the American Statistical Association*, 113(523), 1228-1242.
- Athey, S., Tibshirani, J., & Wager, S. (2019). Generalized random forests. *The Annals of Statistics*, 47(2), 1148-1178.
