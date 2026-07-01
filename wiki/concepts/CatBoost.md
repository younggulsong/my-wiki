---
type: concept
title: CatBoost
aliases: [Categorical Boosting, 캣부스트]
domain: [ai]
tags: [머신러닝, GBDT, 부스팅, CatBoost]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[Gradient Boosted Decision Trees]]", "[[Decision Tree]]"]
relates_to: ["[[XGBoost]]", "[[LightGBM]]", "[[Modern Tabular AI]]"]
sources: []
---
# CatBoost

> **Categorical Boosting**(CatBoost)은 Ordered Target Encoding과 Ordered Boosting 기법을 도입하여 범주형 특성 처리 시 타겟 누수(Target Leakage)와 예측 편향을 원천 차단하는 [[Gradient Boosted Decision Trees|GBDT]] 프레임워크.

## 1. 범주형 특성(Categorical Features)과 타겟 누수 문제

실무 데이터셋에는 문자열 카테고리(예: 도시 이름, 상품 ID) 같은 범주형 특성이 수반된다. 기존 모델들은 이를 원-핫 인코딩하거나, 범주별 타겟 평균값으로 인코딩(Target Encoding / Mean Encoding)했다.

그러나 수식 $\hat{x}_{i,k} = \frac{\sum_{j=1}^n [x_{j,k} = x_{i,k}] \cdot y_j}{\sum_{j=1}^n [x_{j,k} = x_{i,k}]}$ 처럼 자기 자신의 타겟값 $y_i$까지 포함하여 평균을 구하면, 계산된 인코딩 값에 현재 예측해야 할 정답 정보가 유출되는 **Target Leakage(타겟 누수)**가 발생하여 극심한 과적합을 유발한다.

## 2. 두 가지 핵심 혁신 알고리즘

### A. Ordered Target Encoding (정렬된 타겟 인코딩)
데이터에 무작위 시계열 순서(Random Permutation $\sigma$)를 부여하여, 현재 샘플 $i$보다 **시간상 앞선 샘플들만 이용해** 평균값을 계산한다:

$$\hat{x}_{i,k} = \frac{\sum_{j: \sigma(j) < \sigma(i)} [x_{j,k} = x_{i,k}] \cdot y_j + a \cdot P}{\sum_{j: \sigma(j) < \sigma(i)} [x_{j,k} = x_{i,k}] + a}$$

여기서 $P$는 전체 타겟의 사전 확률(Prior, 평균)이며, $a$는 평활화(Smoothing) 파라미터다. 이를 통해 현재 샘플의 타겟 정보 $y_i$가 인코딩 값에 유출되는 것을 차단한다.

### B. Ordered Boosting (정렬된 부스팅)
전통적 GBDT는 현재 훈련에 사용된 표본들로 다음 트리의 잔차(Residual)를 계산하므로, 단계가 거듭될수록 훈련 데이터에 예측 분포가 치우치는 Prediction Shift(예측 편향)가 발생한다. CatBoost는 각 표본마다 독립된 모델 집합을 유지하여, 현재 관측치를 학습에 사용하지 않은 독립 모델로 잔차를 계산하는 Ordered Boosting을 수행한다.

## 3. 대칭 트리 (Symmetric / Oblivious Trees) 구조

CatBoost는 트리를 생성할 때 동일한 깊이의 모든 노드에 정확히 동일한 분할 조건(Feature & Threshold)을 적용하는 **Symmetric Tree (Oblivious Tree)** 구조를 사용한다.

- **장점**:
  1. 트리의 모든 분할 조건이 일관되므로 트리를 비트 연산(Bitwise Operations) 형태로 표현할 수 있다.
  2. 추론(Inference) 시 조건문을 순차적 탐색할 필요 없이 비트마스크 연산으로 즉시 리프 인덱스를 계산하여, CPU 및 GPU 환경에서 기존 [[XGBoost]]/[[LightGBM]] 대비 최대 수십 배 빠른 초고속 추론 속도를 발휘한다.
  3. 트리 구조가 대칭적이어서 모델 전체의 구조적 정규화 효과를 지닌다.

## 관계
- 범주형 데이터가 다수 포함된 실무 표 데이터(Tabular Data)에서 별도의 전처리 없이 하이퍼파라미터 튜닝만으로도 최고 수준의 성능을 내는 GBDT 구현체다.
- [[XGBoost]], [[LightGBM]]과 함께 현대 표 형태 데이터 머신러닝 생태계를 삼분하고 있다.

## 출처
- Prokhorenkova et al. (2018) "CatBoost: unbiased boosting with categorical features" (NeurIPS 2018).
