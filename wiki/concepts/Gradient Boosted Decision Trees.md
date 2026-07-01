---
type: concept
title: Gradient Boosted Decision Trees
aliases: [GBDT, 그래디언트 부스팅, Gradient Boosting, GBDT 모델]
domain: [ai]
tags: [머신러닝, 앙상블, 부스팅, GBDT]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[Decision Tree]]"]
relates_to: ["[[XGBoost]]", "[[LightGBM]]", "[[CatBoost]]", "[[Modern Tabular AI]]"]
sources: []
---
# Gradient Boosted Decision Trees

> **Gradient Boosted Decision Trees**(GBDT)는 약한 학습기인 [[Decision Tree]]를 순차적으로 결합하고, 이전 단계 모델들의 손실 함수 그래디언트(잔차)를 다음 트리가 학습하도록 부스팅하는 앙상블 아키텍처.

## 1. 부스팅과 그래디언트 디센트의 수학적 원리

GBDT는 무작위로 복원 추출하여 병렬 학습하는 배깅(Bagging, 예: Random Forest)과 달리, 이전 트리의 오차를 다음 트리가 수정하는 **순차적 앙상블(Sequential Ensemble)** 구조를 취한다.

전체 예측 모델 $F_m(x)$는 $M$개 의사결정나무 $f_m(x)$의 가중합으로 구성된다:

$$F_m(x) = F_{m-1}(x) + \nu \cdot f_m(x)$$

여기서 $\nu \in (0, 1]$는 학습률(Learning Rate)이다.

손실 함수 $\mathcal{L}(y, F(x))$를 최소화하기 위해, 매 단계 $m$마다 현재 모델 $F_{m-1}(x)$의 잔차(Pseudo-residuals)를 계산한다. 이는 손실 함수의 음의 그래디언트(Negative Gradient)와 일치한다:

$$r_{i,m} = -\left[ \frac{\partial \mathcal{L}(y_i, F(x_i))}{\partial F(x_i)} \right]_{F(x) = F_{m-1}(x)}$$

새로운 트리 $f_m(x)$는 바로 이 잔차 표본 $(x_i, r_{i,m})$을 회귀 타겟으로 학습하여 오차를 단계적으로 줄여나간다.

## 2. 배깅(Random Forest)과의 비교

| 비교 항목 | Random Forest (배깅) | GBDT (그래디언트 부스팅) |
| :--- | :--- | :--- |
| **트리 생성 방식** | 독립적 병렬 생성 | 순차적 생성 (이전 트리 오차 보정) |
| **개별 트리 특성** | 깊고 과적합된 트리 (Low Bias, High Variance) | 얕고 편향된 약한 학습기 (High Bias, Low Variance) |
| **주요 목표** | 분산(Variance) 감소 | 편향(Bias) 및 분산 동시 감소 |
| **외란 및 노이즈** | 노이즈에 강함 | 노이즈 및 아웃라이어에 과적합될 위험 존재 |

## 3. GBDT의 발전과 프레임워크 생태계

전통적인 GBDT(Friedman, 2001)는 분할점 탐색 속도가 느리고 대규모 데이터셋에서 메모리 병목이 심했다. 이를 극복하기 위해 현대적 GBDT 3대 프레임워크가 등장했다:
1. **[[XGBoost]]**: 2차 테일러 근사와 L1/L2 정규화, 하드웨어 캐시 최적화 도입.
2. **[[LightGBM]]**: GOSS 샘플링과 EBF 특성 번들링으로 훈련 속도 및 메모리 사용량 획기적 절감.
3. **[[CatBoost]]**: Ordered Target Encoding으로 범주형 변수의 타겟 누수 및 편향 원천 차단.

## 관계
- 기초 약한 학습기로 [[Decision Tree]]를 사용한다.
- 현대 실무 표 형태 데이터(Tabular Data) 머신러닝의 표준 아키텍처이며, [[XGBoost]], [[LightGBM]], [[CatBoost]]로 구현된다.
- 최근 딥러닝 기반 표 모델 패러다임인 [[Modern Tabular AI]]와 치열하게 경쟁 및 융합되고 있다.

## 출처
- Friedman (2001) "Greedy Function Approximation: A Gradient Boosting Machine".
