---
type: concept
title: Bucketization
aliases: [버킷화, 비닝, Binning, Discretization, 이산화]
domain: [ai]
tags: [데이터엔지니어링, 전처리, 특성표현]
origin: commissioned
created: 2026-06-27
updated: 2026-06-27
relates_to: ["[[SHAP]]", "[[Data Engineering Attack]]"]
sources: ["[[(2025) SHAP-based Explanations are Sensitive to Feature Representation]]"]
---
# Bucketization

> 연속·순서형 값을 여러 구간(bucket)으로 묶어 범주처럼 다루는 데이터 전처리 기법 (비닝/이산화).

예를 들어 나이를 그대로 쓰는 대신 "50 미만 / 50 이상"으로 묶는 식이다. 구간을 나누는 방식이 여럿이다: **등폭(equi-width)**은 값 범위를 균등 분할하고, **등빈도(equi-depth)**는 각 구간에 비슷한 수의 관측치가 들어가게 나눈다(즉 백분위 기반). 구간 경계 자체를 최적화 목표에 맞춰 정하는 **맞춤 구간**도 가능하다.

겉보기엔 무해한 표준 전처리지만, 같은 모델이라도 특성을 버킷화하면 그 특성에 대한 [[SHAP]] 중요도가 크게 달라진다. 직관적으로, 구간이 거칠수록(버킷 수가 적을수록) 그 특성의 값이 뭉뚱그려져 예측에서 덜 두드러져 보이고, 구간이 세밀할수록 다시 중요해진다. 이 민감성을 의도적으로 악용하면 [[Data Engineering Attack]]이 된다.

## 관계
- [[SHAP]] 중요도를 흔드는 대표적 전처리 선택이다.
- 구간 경계를 베이지안 최적화로 고르면 [[Data Engineering Attack]]의 도구가 된다.

## 출처
- [[(2025) SHAP-based Explanations are Sensitive to Feature Representation]]
