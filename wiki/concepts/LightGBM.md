---
type: concept
title: LightGBM
aliases: [라이트지비엠, LGBM]
domain: [ai]
tags: [머신러닝, GBDT, 부스팅, LightGBM]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[Gradient Boosted Decision Trees]]", "[[Decision Tree]]"]
relates_to: ["[[XGBoost]]", "[[CatBoost]]", "[[Modern Tabular AI]]"]
sources: []
---
# LightGBM

> **LightGBM**은 GOSS(Gradient-based One-Side Sampling)와 EBF(Exclusive Feature Bundling) 기법을 바탕으로 대규모 데이터셋에서 메모리 사용량과 훈련 시간을 획기적으로 줄인 [[Gradient Boosted Decision Trees|GBDT]] 프레임워크.

## 1. 두 가지 핵심 혁신 기술

전통적 GBDT나 초기 [[XGBoost]]는 모든 데이터 표본과 모든 특성에 대해 분할점을 탐색했기 때문에 데이터 크기 $N$과 특성 수 $P$가 커지면 분할 탐색 비용 $O(N \times P)$가 폭발했다. LightGBM은 두 가지 알고리즘으로 이를 극복했다:

### A. GOSS (Gradient-based One-Side Sampling)
그래디언트가 큰 샘플은 모델의 학습이 부족한 상태이므로 정보량이 많고, 그래디언트가 작은 샘플은 이미 잘 학습되어 오차가 적다. GOSS는 다음과 같이 표본을 샘플링한다:
1. 그래디언트 절대값 기준으로 상위 $a \times 100\%$ 데이터(큰 그래디언트)는 100% 모두 유지한다.
2. 나머지 하위 데이터(작은 그래디언트)에서는 무작위로 $b \times 100\%$만 추출한다.
3. 데이터 수가 줄어든 만큼 손실을 보상하기 위해, 무작위 추출된 작은 그래디언트 데이터에는 상수 $\frac{1-a}{b}$를 곱해 분할 이득 계산 시 증폭(Amplification)시킨다.

이 방식을 통해 정확도 손실을 최소화하면서 표본 수 $N$을 대폭 줄인다.

### B. EBF (Exclusive Feature Bundling)
고차원 데이터(예: 원-핫 인코딩된 표 형태 데이터)는 희소(Sparse)하여 서로 동시에 0이 아닌 값을 가질 확률이 낮다(상호 배타적 특성). EBF는 상호 배타적인 여러 특성을 하나의 번들(Bundle)로 묶어 특성 수 $P$를 실질적으로 줄인다. 이는 그래프 색칠 문제(Graph Coloring Problem)와 유사하며, 특성 수가 수만 개에 달할 때 탐색 속도를 획기적으로 개선한다.

## 2. Leaf-wise 트리 성장 전략

대부분의 GBDT 알고리즘([[XGBoost]] 기본 설정 등)이 트리의 균형을 맞추며 깊이를 한 단계씩 늘려가는 **Level-wise (Depth-wise)** 방식을 사용하는 반면, LightGBM은 **Leaf-wise (Best-first)** 방식을 채택한다.

- **Level-wise**: 모든 노드를 동일하게 분할하므로 불필요한 노드까지 생성되어 연산 낭비가 생김.
- **Leaf-wise**: 전체 노드 중 분할 손실 감소량(Gain)이 가장 큰 단일 리프 노드를 선택해 유연하게 깊이 파고든다. 동일한 분할 횟수 대비 손실(Loss)을 훨씬 더 많이 줄일 수 있다. 
- 단, 데이터가 적을 때 과적합되기 쉬우므로 `max_depth`와 `min_data_in_leaf`로 깊이를 제한해야 한다.

## 3. 히스토그램 기반 알고리즘 (Histogram-based Algorithm)

연속형 특성 값을 $K$개(기본값 255개)의 이산적 빈(Bin)으로 묶는 히스토그램 알고리즘을 사용한다.
- 데이터 포인트마다 일일이 정렬할 필요 없이 $O(K)$ 연산으로 분할점을 탐색한다.
- 메모리 사용량이 정렬 방식의 $\frac{1}{8}$ 수준으로 대폭 감소한다.
- 부모 노드의 히스토그램과 한쪽 자식 노드의 히스토그램을 알면, 다른 쪽 자식 노드의 히스토그램은 뺄셈($H_{\text{right}} = H_{\text{parent}} - H_{\text{left}}$)만으로 2배 빠르게 구할 수 있다.

## 관계
- 빅데이터 및 대규모 테이블 데이터에서 [[XGBoost]]보다 수 배 이상 빠른 속도를 자랑하는 GBDT 구현체다.
- 범주형 특성 특화 모델인 [[CatBoost]]와 함께 실무 표 데이터 머신러닝의 쌍벽을 이룬다.

## 출처
- Ke et al. (2017) "LightGBM: A Highly Efficient Gradient Boosting Decision Tree" (NeurIPS 2017).
