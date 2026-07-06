---
type: concept
title: Data Engineering Attack
aliases: [데이터 엔지니어링 공격, 특성 표현 공격, Feature engineering attack]
domain: [ai]
tags: [XAI, 적대적공격, 공정성, 데이터엔지니어링]
origin: commissioned
created: 2026-06-27
updated: 2026-06-27
builds_on: ["[[Bucketization]]"]
relates_to: ["[[SHAP]]", "[[Explainable AI]]"]
contradicts: ["[[SHAP]]"]
sources: ["[[(2025) SHAP-based Explanations are Sensitive to Feature Representation]]"]
---
# Data Engineering Attack

> 모델을 그대로 둔 채 입력 특성의 *표현*만 바꿔, 사후 설명이 보여주는 특성 중요도를 조작하는 공격.

[[SHAP]] 같은 사후 설명은 학습된 모델과 전처리된 데이터 위에서 계산되므로, 모델을 재학습하지 않고 전처리(특성 표현)만 바꿔도 설명이 달라진다. 공격자(예: 차별 소지를 숨기려는 대출 심사 기관)는 이 점을 악용해, 나이·인종 같은 보호 특성이 실제로는 결정에 쓰이는데도 SHAP 상으로는 **덜 중요해 보이게** 만들 수 있다.

구체적 수단은 두 가지다. 연속 특성은 [[Bucketization]]의 구간 경계를 **베이지안 최적화(Bayesian Optimization)**로 골라 보호 특성의 SHAP 순위를 최소화하고(목적함수 = SHAP 순위 낮추기, 제약 = fidelity 유지), 범주 특성(예: 인종)은 White+Black처럼 범주를 병합해 중요도를 희석한다. 핵심은 **fidelity(설명이 원래 예측을 복원하는 충실도)를 거의 떨어뜨리지 않으면서** 중요도를 숨긴다는 점이라, 감사자가 알아채기 어렵다. 논문 실험에서 인종을 두 범주로 합치면 중요도가 거의 0까지 떨어졌다.

함의: 공정성 감사 프레임워크는 모델·데이터뿐 아니라 **데이터 엔지니어링 결정**까지 감사 범위에 넣어야 한다. 같은 통찰을 거꾸로 쓰면, 의미 있는 특성의 중요도를 일관되게 높이는 *건설적* 전처리 설계도 가능하다.

## 관계
- [[SHAP]]의 사후 설명 특성을 악용한다 — 모델 재학습 없이 설명만 바꾼다.
- [[Bucketization]](연속 특성)과 범주 병합(범주 특성)을 공격 수단으로 쓴다.
- 모델 편향을 다루는 기존 적대적 공격과 달리, *합법적으로 보이는 평범한 전처리*만으로 설명을 조작한다는 점이 새롭다.

## 출처
- [[(2025) SHAP-based Explanations are Sensitive to Feature Representation]]
