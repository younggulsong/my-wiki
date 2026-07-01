---
type: concept
title: Model-Agnostic Explanation
aliases: [모델 아그노스틱 설명, 모델 비의존 설명, Model Agnostic Explanation]
domain: [ai]
tags: [XAI, 설명가능성]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[Explainable AI]]"]
relates_to: ["[[LIME]]", "[[SHAP]]", "[[Surrogate Model]]"]
sources: []
---
# Model-Agnostic Explanation

> 모델 내부 구조에 접근하지 않고 입력과 출력의 관계만 관찰해 예측 근거를 설명하는 XAI 접근.

Model-Agnostic Explanation은 설명 대상 모델이 무엇인지 묻지 않는다. 딥러닝이든 트리 앙상블이든 외부 API든, 입력을 넣고 출력을 받을 수 있으면 설명을 시도한다. 그래서 폐쇄형 모델, 상용 API, 복잡한 앙상블처럼 내부 파라미터를 볼 수 없는 상황에서 특히 유용하다.

이 접근의 전형적 방식은 입력을 바꾸어 예측 변화를 관찰하거나, 원 모델의 행동을 모방하는 [[Surrogate Model]]을 학습하는 것이다. [[LIME]]은 특정 입력 주변에서 국소 선형 대리 모델을 만들고, [[SHAP]]의 KernelSHAP은 모델 비의존 방식으로 [[Shapley Value]]를 근사한다.

장점은 범용성이고, 단점은 충실도와 샘플 효율이다. 내부 구조를 모르기 때문에 많은 질의가 필요할 수 있고, 입력을 어떻게 변형하느냐에 따라 설명이 달라질 수 있다.

## 관계
- [[LIME]]은 대표적인 Model-Agnostic Explanation 기법이다.
- [[SHAP]] 중 KernelSHAP은 모델 비의존 설명으로 동작하지만, TreeSHAP처럼 모델 구조를 활용하는 변형도 있다.
- [[Surrogate Model]]은 모델 비의존 설명을 구현하는 흔한 방식이다.

## 출처
- Ribeiro et al. (2016) "Why Should I Trust You?": Explaining the Predictions of Any Classifier.
- Lundberg & Lee (2017) "A Unified Approach to Interpreting Model Predictions".
