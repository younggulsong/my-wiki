---
type: source
title: "(2025) SHAP-based Explanations are Sensitive to Feature Representation"
source_type: paper
authors: [Hyunseung Hwang, Andrew Bell, Joao Fonseca, Venetia Pliatsika, Julia Stoyanovich, Steven Euijong Whang]
year: 2025
journal: \"FAccT\"
venue: FAccT '25
source_ref: raw/papers/3715275.3732105.pdf
url: https://doi.org/10.1145/3715275.3732105
domain: [ai]
tags: [XAI, SHAP, 공정성, 데이터엔지니어링]
created: 2026-06-27
updated: 2026-07-04
concepts: ["[[SHAP]]", "[[Shapley Value]]", "[[Explainable AI]]", "[[Bucketization]]", "[[Data Engineering Attack]]", "[[Cooperative Game Theory]]"]
---
# (2025) SHAP-based Explanations are Sensitive to Feature Representation

> Hwang, Bell, Fonseca, Pliatsika, Stoyanovich, Whang (KAIST·NYU, FAccT 2025). 평범한 데이터 전처리만으로 SHAP 설명을 조작할 수 있음을 처음으로 체계적으로 보인 논문. ([github.com/Aguno/Shap-Attack](https://github.com/Aguno/Shap-Attack))

## 핵심 내용 (간략 요약)

### 문제
SHAP 기반 사후 설명 및 공정성 감사가 모델 내부 연산뿐 아니라, 전처리 과정의 단순 특성 표현(feature representation) 변화에도 심각한 조작적 취약성을 띠는지 규명되지 않았다.

### 방법
XGBoost 모델을 고정한 상태에서 연속형 변수 구간화(Bucketization) 경계를 베이지안 최적화로 탐색하거나, 범주형 변수를 악의적으로 병합(Shap-Attack)하는 데이터 엔지니어링 공격 기법을 설계했다.

### 결론
모델의 실제 예측 정확도를 그대로 보존(Fidelity 유지)하면서도, 나이 및 성별 등의 보호 특성 SHAP 중요도 순위를 최대 20위 하락시켜 기여도를 0에 가깝게 공정성을 위장할 수 있음을 실증했다.

### 시사점
사후 공정성 감사는 모델 블랙박스 검사만으론 불충분하며, 데이터 전처리 엔지니어링 파이프라인의 하이퍼파라미터 결정 과정까지 감사(Audit) 대상에 반드시 포함해야 한다.

## 세부 내용 (상세 기술)

### 문제
사후 설명 가능한 AI(XAI)의 표준 벤치마크로 자리 잡은 [[SHAP]]은 대출 심사, 채용 등에서 특정 인종/성별에 대한 모델의 차별성 여부를 검사하는 '공정성 감사(Fairness Audit)' 도구로 널리 쓰입니다. 기존의 XAI 공격 기법들은 감사 대상인 기계학습 모델의 가중치를 변조하거나 입력 데이터 값 자체를 조작하는 방식을 취하여 법률적 감사에 쉽게 적발되었습니다. 그러나 전처리 파이프라인의 설계자가 법적으로 완벽히 허용되는 수준의 평범하고 일반적인 특성 가공 및 전처리 파라미터만 조정하더라도 SHAP의 최종 설명값(Shapley Value)을 원하는 대로 위장하거나 조작할 수 있는지에 대해서는 연구된 바가 없었습니다.

### 방법
본 논문은 협조적 게임 이론(Cooperative Game Theory)에 기반한 **Shapley Value 계산 메커니즘**을 타겟 공격 대상으로 삼았습니다. 개별 특성 $i$의 기여도를 정량화하는 Shapley Value $\phi_i(v)$는 다음과 같이 주변부 기여도 가중합으로 계산됩니다:
$$\phi_i(v) = \sum_{S \subseteq N \setminus \{i\}} \frac{|S|!(|N| - |S| - 1)!}{|N|!} \big( v(S \cup \{i\}) - v(S) \big)$$
(여기서 $N$은 전체 입력 특성의 집합, $S$는 특성 $i$를 제외한 모든 부분집합 콜리션, $v(S)$는 특성 집합 $S$의 예측 기여 함수입니다.)

공격자는 모델(XGBoost)과 예측값 $v(S)$를 완전히 고정한 채, 특성 $i$가 부분집합 $S$에 들어갈 때의 한계 기여도 $v(S \cup \{i\}) - v(S)$의 변화를 유도하기 위해 다음 두 가지 **데이터 엔지니어링 공격(Data Engineering Attack)** 기법을 제안했습니다:
* **연속형 특성 공격 (Continuous Attack)**: 연속형 특성(예: 나이)을 구간화([[Bucketization]])할 때, 베이지안 최적화(Bayesian Optimization) 알고리즘을 사용해 모델 정확도의 하락 없이 특정 나이 구간의 Shapley Value 합을 극단적으로 낮추는 최적 경계면 탐색.
* **범주형 특성 공격 (Categorical Attack)**: 원-핫 인코딩 등 범주 변환 시 관련 없는 여러 범주 변수를 병합하여 카디널리티를 낮추고, 이를 통해 타겟 범주의 중요도를 주변 변수로 분산시켜 희석함.

이를 검증하기 위해 실제 공정성 감사용 벤치마크인 ACS Income 및 ACS Public Coverage 데이터셋을 기반으로 공격 실험을 가동했습니다.

### 결론
실증 분석 결과, 설계된 공격이 극도로 치명적임이 증명되었습니다:
* **Fidelity 유지 및 순위 왜곡**: 머신러닝 모델의 예측 결과 정합성(Fidelity)과 정확도를 오차 범위 내로 완전히 유지하면서도, 나이(Age) 특성의 SHAP 기여도 중요도 순위를 **최대 20위 아래로 추락**시키는 데 성공하였습니다.
* **공정성 위장**: 차별 감사의 핵심 지표가 되는 보호 특성(Sensitive Attributes, 성별/인종 등)의 중요도를 사실상 **0(Zero)**에 가깝게 깎아내려, 편향을 가진 모델임에도 SHAP 감사 도구 상으로는 완벽히 공정한 모델인 것처럼 감지망을 완벽히 교란할 수 있음을 입증했습니다.

### 시사점
본 연구는 사후 설명 기법이 전처리 파이프라인의 매크로적 조작에 심각하게 취약함을 증명합니다. 따라서 앞으로의 AI 거버넌스 및 공정성 감사는 모델 가중치 분석에만 머무르는 블랙박스 사후 감사를 탈피해야 합니다. 원본 데이터가 머신러닝에 입력되기까지 거치는 피처 엔지니어링(Feature Engineering) 파이프라인 전반의 모든 캘리브레이션 결정을 버전 관리하고, 감사 대상에 포함해야만 AI 신뢰성을 확보할 수 있습니다. 동일한 수학적 기하 구조를 취하는 LIME 등 타 설명 모델의 전처리 취약성도 추가 연구되어야 합니다.

## 갱신한 개념
- [[SHAP]] (신규) · [[Shapley Value]] (신규) · [[Explainable AI]] (신규) · [[Bucketization]] (신규) · [[Data Engineering Attack]] (신규)

## 메모
- 한계: 범주 공격은 사전 정의된 의미 있는 그룹에 의존. 보호 특성을 개별적으로만 다룸(상호작용 미고려).
- 후속 탐색 후보: [[LIME]] 등 다른 사후 설명의 동일 취약성 비교.
