---
type: concept
title: SHAP
aliases: [Shapley Additive Explanations, 샤프]
domain: [ai]
tags: [XAI, 설명가능성, 특성중요도]
origin: commissioned
created: 2026-06-27
updated: 2026-06-28
builds_on: ["[[Shapley Value]]", "[[Cooperative Game Theory]]"]
relates_to: ["[[Explainable AI]]", "[[Bucketization]]", "[[Data Engineering Attack]]", "[[LIME]]", "[[Cooperative Game Theory]]", "[[Vulnerabilities of SHAP]]"]
contradicts: []
sources: ["[[(2025) SHAP-based Explanations are Sensitive to Feature Representation]]"]
---
# SHAP

> **Shapley Additive Explanations**의 약어로, [[Shapley Value]]를 머신러닝에 적용해, 한 예측에 각 입력 특성이 기여한 정도를 계산하는 사후(post-hoc) 설명 기법.

## 핵심 공식

예측 $f(x)$를 특성 기여도의 합으로 분해한다(가산적 특성 귀속, additive feature attribution):

$$f(x) = \phi_0 + \sum_{i=1}^{M} \phi_i$$

여기서 $\phi_0 = \mathbb{E}[f(X)]$는 기준값(베이스라인, 훈련셋 평균 예측), $\phi_i$는 특성 $i$의 [[Shapley Value]]다. **효율성** 공리 덕에 모든 기여도의 합이 $f(x) - \phi_0$, 즉 이 예측이 평균 예측에서 얼마나 벗어났는지를 정확히 복원한다. 이 성질을 **fidelity**라 부른다.

$\phi_i$의 부호는 예측을 양(+)/음(-) 방향으로 밀었는지를, 절댓값 $|\phi_i|$는 기여 크기를 나타낸다.

## 효율적 근사: TreeSHAP와 KernelSHAP

정확한 [[Shapley Value]] 계산은 $O(2^M)$ ($M$=특성 수)이라 실용적이지 않다. Lundberg & Lee(2017)는 두 가지 효율적 근사를 제안했다:

**KernelSHAP**: [[Model-Agnostic Explanation|모델 비의존]] 방식. 특성 부분 집합을 샘플링해 [[LIME]]과 유사하게 선형 회귀로 $\phi_i$를 추정한다. 임의 블랙박스 모델에 적용 가능하지만 느리다.

**TreeSHAP**: 트리 계열 모델(XGBoost·LightGBM·RandomForest) 전용. 트리 구조를 활용해 $O(TL^2)$ ($T$=트리 수, $L$=최대 리프 수)로 정확한 값을 빠르게 계산한다. 실무에서 가장 널리 쓰인다.

## 해석 방법

**폭포수 플롯(Waterfall plot)**: 개별 예측에서 각 특성이 베이스라인에서 최종 예측까지 어떻게 기여했는지 누적 시각화.

**비 플롯(Beeswarm/Summary plot)**: 전체 데이터셋의 SHAP 값 분포를 특성별로 표시 — 어떤 특성이 전반적으로 중요한지, 값이 높을 때 양/음 기여를 하는지 파악.

**SHAP 상호작용**: $\phi_{ij}$로 두 특성 $i, j$의 **상호작용 기여**를 분리 계산할 수 있다.

## 한계와 취약점

SHAP는 **학습된 모델과 전처리된 데이터 위에서 사후(post-hoc)로** 동작하므로, 연산 복잡도, 표본 왜곡, 적대적 조작 문제 등 다양한 [[Vulnerabilities of SHAP|취약점과 한계]]를 지닌다. 상세 내용은 별도 독립 노트인 [[Vulnerabilities of SHAP]]를 참조한다.

1. **특성 표현 의존성**: 동일한 원본 정보라도 전처리([[Bucketization]] 등)에 따라 특성 표현이 달라지면 SHAP 값이 크게 달라진다.
2. **[[Data Engineering Attack]]**: 이 취약점을 악용해 모델 예측은 그대로 두고 전처리만 바꿔 SHAP 설명을 의도적으로 조작할 수 있다.

## 관계
- [[Shapley Value]] 위에 구축된 구현체로, 공정성 공리를 만족하는 특성 기여도를 제공한다.
- [[Cooperative Game Theory]]의 공리적 배분 아이디어를 머신러닝 특성 귀속으로 옮긴 구현체다.
- [[Explainable AI]]에서 가장 널리 사용되는 사후 설명 기법이다.
- [[Vulnerabilities of SHAP]] 노트에서 본 기법의 근사 연산 한계 및 보안 취약점을 심도 있게 다룬다.
- [[Bucketization]] 같은 전처리 선택이 특성 중요도에 크게 영향을 미친다는 것이 [[Data Engineering Attack]] 연구의 핵심 발견이다.
- 국소적 영역에서 무작위 변조를 거쳐 선형 근사를 구하는 [[LIME]]과 달리, SHAP은 협력 게임 이론의 공정 배분 공식을 기반으로 더 견고한 수학적 일관성을 제공한다.

## 출처
- [[(2025) SHAP-based Explanations are Sensitive to Feature Representation]]
- Lundberg & Lee (2017) "A Unified Approach to Interpreting Model Predictions" — SHAP 원 논문.
- Lundberg et al. (2020) "From Local Explanations to Global Understanding with Explainable AI for Trees" — TreeSHAP.
