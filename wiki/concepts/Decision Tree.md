---
type: concept
title: Decision Tree
aliases: [의사결정나무, 결정 트리, CART, ID3, C4.5]
domain: [ai]
tags: [머신러닝, 지도학습, 트리모델]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: []
relates_to: ["[[Gradient Boosted Decision Trees]]", "[[XGBoost]]", "[[Explainable AI]]"]
sources: []
---
# Decision Tree

> **Decision Tree**(의사결정나무)는 특성 공간을 축에 평행한 초평면(Axis-aligned Hyperplane)으로 반복 분할하여, IF-THEN 규칙 기반의 트리 구조로 분류 및 회귀 예측을 수행하는 머신러닝 모델.

## 1. 분할 기준과 불순도 (Impurity Measures)

Decision Tree는 각 노드에서 불순도(Impurity)를 가장 크게 감소시키는 특성과 분할 임계값(Threshold)을 탐욕적(Greedy)으로 선택한다.

### 분류 (Classification)
- **지니 불순도 (Gini Impurity)** (CART 알고리즘 표준):
  $$H(K) = 1 - \sum_{k=1}^{K} p_k^2$$
- **엔트로피 (Entropy)** (ID3, C4.5 알고리즘 표준):
  $$H(K) = -\sum_{k=1}^{K} p_k \log_2(p_k)$$

여기서 $p_k$는 해당 노드에서 클래스 $k$가 차지하는 비율이다. 정보 분할 이득(Information Gain)은 부모 노드의 불순도와 자식 노드들의 가중 불순도 합의 차이로 정의된다:

$$\text{Gain}(S, A) = H(S) - \sum_{v \in \text{Values}(A)} \frac{|S_v|}{|S|} H(S_v)$$

### 회귀 (Regression)
회귀 문제에서는 노드 내 타겟 값의 분산(Variance) 또는 평균제곱오차(MSE)를 최소화하도록 분할한다:

$$\text{MSE} = \frac{1}{N} \sum_{i=1}^{N} (y_i - \hat{y})^2$$

여기서 $\hat{y}$는 해당 노드에 속한 샘플들의 타겟 평균값이다.

## 2. 트리의 과적합과 가지치기 (Pruning)

Decision Tree는 트리의 깊이(Depth) 제한이 없으면 훈련 데이터의 모든 개별 샘플을 외워버려 극심한 과적합(Overfitting)에 빠진다. 이를 방지하기 위해 두 가지 가지치기 기법을 사용한다:
1. **사전 가지치기 (Pre-pruning)**: `max_depth`, `min_samples_split`, `min_samples_leaf` 등의 하이퍼파라미터를 설정하여 트리의 성장을 도중에 멈춘다.
2. **사후 가지치기 (Post-pruning / Cost-Complexity Pruning)**: 트리를 완벽히 키운 후, 비용 복잡도 손실 함수 $\mathcal{L}_\alpha(T) = R(T) + \alpha |T|$를 최소화하는 방향으로 하위 노드를 제거한다 ($R(T)$는 검증 오차, $|T|$는 단말 노드 수).

## 3. 장단점 및 특성

- **장점**: 모델 구조가 직관적이어서 사람이 시각적으로 이해하고 해석하기 쉽다([[Explainable AI]]). 전처리(스케일링, 정규화)의 영향을 거의 받지 않는다.
- **단점**: 축에 평행한 분할만 가능하므로 빗면 형태의 대각선 결정 경계를 복잡한 계단 모양으로만 근사할 수 있다. 데이터의 작은 변화에도 트리 구조가 크게 흔들리는 높은 분산(High Variance) 문제를 가진다.

## 관계
- [[Gradient Boosted Decision Trees]] 및 Random Forest 같은 앙상블 아키텍처의 기본 약한 학습기(Weak Learner)로 사용된다.
- [[Explainable AI]] 영역에서 규칙 기반 시각화가 가능한 가장 대표적인 화이트박스(White-box) 모델이다.

## 출처
- Breiman et al. (1984) "Classification and Regression Trees" (CART).
- Quinlan (1986) "Induction of Decision Trees" (ID3).
