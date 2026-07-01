---
type: concept
title: XGBoost
aliases: [eXtreme Gradient Boosting, 엑스지부스트]
domain: [ai]
tags: [머신러닝, GBDT, 부스팅, XGBoost]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[Gradient Boosted Decision Trees]]", "[[Decision Tree]]"]
relates_to: ["[[LightGBM]]", "[[CatBoost]]", "[[GPU Memory Hierarchy]]", "[[SHAP]]"]
sources: []
---
# XGBoost

> **eXtreme Gradient Boosting**(XGBoost)은 [[Gradient Boosted Decision Trees|GBDT]]에 2차 테일러 근사, L1/L2 규제항, 희소성 인지 분할 탐색 및 하드웨어 인지 캐시 최적화를 도입한 고성능 부스팅 프레임워크.

## 1. 정밀한 손실 함수와 2차 테일러 근사

XGBoost는 매 단계 $t$에서 훈련할 트리 $f_t(x)$에 대해 모델 구조의 복잡도 정규화(Regularization) 항목을 포함한 목적함수(Objective Function)를 정의한다:

$$\mathcal{L}^{(t)} = \sum_{i=1}^{n} l\left(y_i, \hat{y}_i^{(t-1)} + f_t(x_i)\right) + \Omega(f_t)$$

$$\Omega(f_t) = \gamma T + \frac{1}{2}\lambda \sum_{j=1}^{T} w_j^2$$

여기서 $T$는 단말 노드(리프)의 개수, $w_j$는 각 리프의 가중치(출력값)이다.

손실 함수 $l$에 대해 2차 테일러 전개(2nd-order Taylor Expansion)를 적용하면, 목적함수는 1차 그래디언트 $g_i = \partial_{\hat{y}^{(t-1)}} l(y_i, \hat{y}^{(t-1)})$와 2차 그래디언트 $h_i = \partial_{\hat{y}^{(t-1)}}^2 l(y_i, \hat{y}^{(t-1)})$만으로 단순화된다:

$$\tilde{\mathcal{L}}^{(t)} \approx \sum_{i=1}^{n} \left[ g_i f_t(x_i) + \frac{1}{2} h_i f_t^2(x_i) \right] + \gamma T + \frac{1}{2}\lambda \sum_{j=1}^{T} w_j^2$$

리프 노드 $j$에 속하는 인스턴스 집합을 $I_j$라 할 때, 최적의 리프 가중치 $w_j^*$와 그때의 최소 손실 값은 다음과 같이 닫힌 형태(Closed-form)로 유도된다:

$$w_j^* = -\frac{\sum_{i \in I_j} g_i}{\sum_{i \in I_j} h_i + \lambda}$$

$$\tilde{\mathcal{L}}^{(t)}(q) = -\frac{1}{2} \sum_{j=1}^{T} \frac{\left(\sum_{i \in I_j} g_i\right)^2}{\sum_{i \in I_j} h_i + \lambda} + \gamma T$$

## 2. 분할 이득 (Gain) 및 희소성 처리

분할 전후의 손실 감소량을 나타내는 구조적 이득(Gain) 공식은 다음과 같다:

$$\text{Gain} = \frac{1}{2} \left[ \frac{(\sum_{i \in I_L} g_i)^2}{\sum_{i \in I_L} h_i + \lambda} + \frac{(\sum_{i \in I_R} g_i)^2}{\sum_{i \in I_R} h_i + \lambda} - \frac{(\sum_{i \in I} g_i)^2}{\sum_{i \in I} h_i + \lambda} \right] - \gamma$$

Gain이 0보다 작으면 분할을 멈추므로 $\gamma$는 사전 가지치기(Pre-pruning)의 임계값 역할을 수행한다. 또한 결측치(Missing Values)나 원-핫 인코딩으로 발생하는 0값을 처리하기 위해 **Sparsity-aware Split Finding**을 도입하여 결측치가 왼쪽/오른쪽으로 들어가는 경우를 모두 계산해 최적의 기본 방향(Default Direction)을 자동 학습한다.

## 3. 하드웨어 인지 시스템 최적화 (Hardware-Aware Systems)

XGBoost의 폭발적 성공은 알고리즘뿐만 아니라 [[GPU Memory Hierarchy]]를 고려한 시스템 설계에 있다:
- **Column Block Structure**: 특성 데이터를 미리 정렬된 상태로 메모리 블록 단위로 저장하여 병렬 탐색 및 재사용성을 최대화한다.
- **Cache-aware Access**: 비연속적인 메모리 접근 과정에서 발생하는 캐시 미스(Cache Miss)를 줄이기 위해, Prefetching 버퍼를 두어 그래디언트 통계량을 SRAM 캐시에 유지한다.
- **Out-of-core Computation**: RAM 용량을 초과하는 대용량 데이터를 다루기 위해 데이터를 림펠-지브(LZ4) 알고리즘으로 압축하여 디스크 I/O 병목을 극복한다.

## 관계
- 전통적 [[Gradient Boosted Decision Trees|GBDT]]에 2차 그래디언트와 규제항을 도입해 성능과 속도를 모두 끌어올린 구현체다.
- Tree 구조의 고속 연산 특성을 활용하는 대표적 사후 설명 도구인 TreeSHAP([[SHAP]])이 가장 활발하게 적용되는 아키텍처다.

## 출처
- Chen & Guestrin (2016) "XGBoost: A Scalable Tree Boosting System" (KDD 2016).
