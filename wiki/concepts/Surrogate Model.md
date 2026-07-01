---
type: concept
title: Surrogate Model
aliases: [대리 모델, 설명 모델, Surrogate Explanation Model]
domain: [ai]
tags: [XAI, 설명가능성, 모델링]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[Explainable AI]]"]
relates_to: ["[[LIME]]", "[[Model-Agnostic Explanation]]"]
sources: []
---
# Surrogate Model

> 복잡한 원 모델의 예측 행동을 사람이 이해하기 쉬운 단순 모델로 근사해 설명에 사용하는 대체 모델.

Surrogate Model은 원 모델을 바꾸지 않고, 원 모델의 입력-출력 행동을 관찰해 별도의 설명용 모델을 학습한다. 원 모델이 딥러닝, 랜덤포레스트, 앙상블처럼 내부 구조를 이해하기 어려운 블랙박스일 때 특히 유용하다. 설명용 모델은 보통 선형 회귀, 얕은 결정트리, 규칙 리스트처럼 해석 가능한 형태를 쓴다.

[[LIME]]은 Surrogate Model을 국소적으로 학습한다. 설명하려는 입력 주변에서 [[Perturbation]] 샘플을 만들고, 블랙박스 모델의 예측을 라벨처럼 사용한 뒤, 그 주변에서만 잘 맞는 선형 모델을 만든다. 이 선형 모델의 계수가 "어떤 특성이 이 예측을 밀었는가"를 설명한다.

Surrogate Model의 위험은 충실도(fidelity)다. 설명 모델이 단순할수록 이해는 쉽지만, 원 모델의 실제 의사결정 경계를 충분히 따라가지 못할 수 있다. 따라서 설명은 항상 "원 모델 자체"가 아니라 "원 모델의 행동을 근사한 설명"임을 구분해야 한다.

## 관계
- [[LIME]]은 국소 Surrogate Model을 학습하는 대표적인 [[Model-Agnostic Explanation]] 방법이다.
- [[Explainable AI]]에서 Surrogate Model은 해석 가능성과 충실도 사이의 절충을 드러낸다.
- [[Perturbation]] 샘플의 분포가 나쁘면 Surrogate Model도 엉뚱한 국소 근사를 학습한다.

## 출처
- Ribeiro et al. (2016) "Why Should I Trust You?": Explaining the Predictions of Any Classifier.
