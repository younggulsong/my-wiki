---
type: concept
title: Perturbation
aliases: [섭동, 변조, 입력 변형, Perturbation Sampling]
domain: [ai]
tags: [XAI, 설명가능성, 샘플링]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: []
relates_to: ["[[LIME]]", "[[Surrogate Model]]", "[[SHAP]]"]
sources: []
---
# Perturbation

> 원 입력의 일부 특성이나 구성요소를 의도적으로 바꿔 모델 예측이 어떻게 달라지는지 관찰하는 분석 방법.

Perturbation은 블랙박스 모델을 직접 열어보지 않고도 입력과 출력의 민감도를 조사하는 방법이다. 텍스트에서는 단어를 제거하거나 마스킹하고, 이미지에서는 패치를 흐리게 하거나 가리며, 표 데이터에서는 특성 값을 바꾼다. 그런 다음 모델 예측이 얼마나 변하는지를 보고 어떤 입력 요소가 중요했는지 추정한다.

[[LIME]]은 설명하려는 입력 주변에 많은 perturbation 샘플을 만든 뒤, 각 샘플에 대한 블랙박스 예측을 이용해 [[Surrogate Model]]을 학습한다. 가까운 샘플에는 큰 가중치를 주고 먼 샘플에는 작은 가중치를 주기 때문에, perturbation 분포는 설명의 안정성과 품질을 크게 좌우한다.

Perturbation 기반 설명은 직관적이지만 위험도 있다. 사람이 보기에는 자연스러운 변형이어도 모델 입력 공간에서는 비현실적인 샘플이 될 수 있고, 그런 샘플에 대한 예측을 학습하면 설명이 실제 데이터 분포와 어긋날 수 있다. [[SHAP]]의 KernelSHAP도 특성 부분집합을 샘플링한다는 점에서 perturbation적 성격을 가진다.

## 관계
- [[LIME]]은 Perturbation을 통해 국소 설명용 데이터를 만든다.
- [[Surrogate Model]]은 perturbation 샘플과 블랙박스 예측을 바탕으로 학습된다.
- [[SHAP]]의 일부 근사 구현도 특성 제거·복원 샘플링에 의존한다.

## 출처
- Ribeiro et al. (2016) "Why Should I Trust You?": Explaining the Predictions of Any Classifier.
