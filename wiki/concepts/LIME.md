---
type: concept
title: LIME
aliases: [Local Interpretable Model-agnostic Explanations, 국소 설명 모델, 라임]
domain: [ai]
tags: [XAI, 설명가능성, 머신러닝]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[Explainable AI]]", "[[Model-Agnostic Explanation]]", "[[Surrogate Model]]"]
relates_to: ["[[SHAP]]", "[[Perturbation]]"]
sources: []
---
# LIME

> **Local Interpretable Model-agnostic Explanations**의 약어로, 임의의 블랙박스 모델 주변에 변형 데이터를 만들고, 그 국소 영역에서 단순한 대리 모델을 학습해 개별 예측을 설명하는 모델 아그노스틱 사후 설명 기법.

LIME은 복잡한 모델 전체를 전역적으로 이해하기 어렵더라도, 특정 입력 $x$ 주변의 좁은 영역에서는 단순한 모델로 근사할 수 있다는 가정에서 출발한다. 설명하려는 입력 주변에 단어 제거, 픽셀 마스킹, 특성 값 변조 같은 [[Perturbation]] 샘플 $z$를 만들고, 원래 블랙박스 모델 $f$가 각 샘플에 내는 예측을 관찰한다. 그런 다음 $x$와 가까운 샘플일수록 더 큰 가중치 $\pi_x(z)$를 주어 선형 모델 같은 [[Surrogate Model]] $g$를 학습한다.

LIME의 목적함수는 원 모델과 국소 대리 모델의 차이를 줄이면서, 설명 자체는 사람이 이해할 만큼 단순하게 유지하는 것이다:

$$\text{Explanation}(x) = \arg\min_{g \in G} \mathcal{L}(f, g, \pi_x) + \Omega(g)$$

여기서 $\mathcal{L}(f, g, \pi_x)$는 $x$ 주변에서 $f$와 $g$의 예측 차이이고, $\Omega(g)$는 설명 모델의 복잡도 페널티다. 예를 들어 텍스트 분류에서는 "이 단어들이 양성 예측을 밀어 올렸다"처럼 국소 선형 가중치를 설명으로 제시한다.

## 관계
- [[Explainable AI]]에서 가장 널리 알려진 모델 아그노스틱 사후 설명 방법 중 하나다.
- [[SHAP]]과 마찬가지로 개별 예측의 특성 기여도를 설명하지만, SHAP은 [[Shapley Value]]의 공리적 배분을 따르고 LIME은 국소 선형 근사를 따른다.
- [[Model-Agnostic Explanation]] 방식이라 모델 내부 파라미터 없이도 적용 가능하지만, [[Perturbation]] 샘플링과 거리 가중치 선택에 민감해 설명 안정성이 흔들릴 수 있다.

## 출처
- "Why Should I Trust You?": Explaining the Predictions of Any Classifier (Marco Tulio Ribeiro et al., 2016).
