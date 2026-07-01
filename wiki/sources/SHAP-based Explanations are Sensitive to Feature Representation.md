---
type: source
title: SHAP-based Explanations are Sensitive to Feature Representation
source_type: paper
authors: [Hyunseung Hwang, Andrew Bell, Joao Fonseca, Venetia Pliatsika, Julia Stoyanovich, Steven Euijong Whang]
year: 2025
venue: FAccT '25
source_ref: raw/papers/3715275.3732105.pdf
url: https://doi.org/10.1145/3715275.3732105
domain: [ai]
tags: [XAI, SHAP, 공정성, 데이터엔지니어링]
created: 2026-06-27
updated: 2026-06-27
concepts: ["[[SHAP]]", "[[Shapley Value]]", "[[Explainable AI]]", "[[Bucketization]]", "[[Data Engineering Attack]]", "[[Cooperative Game Theory]]"]
---
# SHAP-based Explanations are Sensitive to Feature Representation

> Hwang, Bell, Fonseca, Pliatsika, Stoyanovich, Whang (KAIST·NYU, FAccT 2025). 평범한 데이터 전처리만으로 SHAP 설명을 조작할 수 있음을 처음으로 체계적으로 보인 논문. ([github.com/Aguno/Shap-Attack](https://github.com/Aguno/Shap-Attack))

## 핵심 내용

### 문제
[[SHAP]] 기반 공정성 감사는 모델 예측이 아니라 **특성 표현(feature representation)**에도 민감한가? 기존 XAI 공격 연구는 모델이나 데이터 자체를 변조했지만, 합법적으로 보이는 전처리 선택이 설명을 흔들 수 있는지는 연구된 바 없었다.

### 방법
ACS Income·ACS Public Coverage 데이터셋에서 모델(XGBoost)을 고정한 채 나이의 [[Bucketization]] 경계와 범주 특성의 인코딩 방식만 변조했다. 두 가지 공격을 설계했다: (1) 베이지안 최적화로 구간 경계를 탐색해 보호 특성 중요도를 낮추는 연속 공격, (2) 범주를 병합해 중요도를 희석하는 범주 공격.

### 결론
모델 예측(fidelity)을 거의 유지하면서 나이 특성의 SHAP 순위를 최대 20위까지 변동시킬 수 있었다. 보호 특성의 중요도를 사실상 0으로 만드는 것도 가능했다. 이는 [[Data Engineering Attack]]이 현실적·합법적 공격 경로임을 처음으로 체계적으로 입증한 것이다.

### 시사점
SHAP 기반 공정성 감사는 모델 검사만으로 충분하지 않다 — 데이터 엔지니어링 결정(전처리 파이프라인)도 감사 범위에 포함해야 한다. LIME 등 다른 사후 설명 기법도 동일한 취약성을 가질 가능성이 높다.

## 갱신한 개념
- [[SHAP]] (신규) · [[Shapley Value]] (신규) · [[Explainable AI]] (신규) · [[Bucketization]] (신규) · [[Data Engineering Attack]] (신규)

## 메모
- 한계: 범주 공격은 사전 정의된 의미 있는 그룹에 의존. 보호 특성을 개별적으로만 다룸(상호작용 미고려).
- 후속 탐색 후보: [[LIME]] 등 다른 사후 설명의 동일 취약성 비교.
