---
type: concept
title: Synthetic Prior Generation
aliases: [합성 사전 분포 생성, 구조적 사전 생성, Synthetic Prior]
domain: [ai]
tags: [머신러닝, 데이터합성, 베이즈딥러닝, TabPFN]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[Prior-Data Fitted Networks]]"]
relates_to: ["[[TabPFN]]", "[[Modern Tabular AI]]"]
sources: []
---
# Synthetic Prior Generation

> **Synthetic Prior Generation**(합성 사전 분포 생성)은 실세계 실측 데이터(Real-world Data) 없이, 확률과정 및 구조적 인과 모델(SCM) 등 통계적 사전 분포로부터 다양한 기하학적 특성을 갖는 무수한 합성 표 데이터셋을 인공적으로 생성하는 데이터 합성 기법.

## 1. 실세계 데이터 사전학습의 한계와 합성 사전의 필요성

이미지(Vision)나 자연어(NLP) 분야는 인터넷의 대규모 텍스트/이미지를 사전학습 데이터로 활용한다. 반면 표 형태 데이터(Tabular Data)는 다음과 같은 이유로 실세계 데이터 사전학습이 불가능에 가깝다:
1. **통일된 스키마의 부재**: 데이터셋마다 특성(컬럼)의 수, 의미, 타입(연속형, 범주형, 순서형)이 완전히 제각각임.
2. **데이터 보안 및 개인정보**: 금융, 의료 등 주요 표 데이터는 엄격한 개인정보 보호법으로 인해 대규모 수집이 어려움.

[[Prior-Data Fitted Networks|PFN]]과 [[TabPFN]]은 실세계 데이터를 수집하는 대신, **수학적·통계적 메커니즘을 통해 무수한 인공 데이터셋을 생성하는 Synthetic Prior Generation**을 솔루션으로 제시했다.

## 2. 데이터셋 합성 파이프라인과 인과 생성 모델

합성 사전 생성기(Prior Generator)는 단순한 무작위 가우시안 노이즈를 만드는 것이 아니라, 실세계 데이터에 존재하는 복잡한 구조적 관계를 모사한다:

1. **구조적 인과 모델 (Structural Causal Models, SCM)**:
   특성 간의 인과 관계를 나타내는 무작위 방향성 비순환 그래프(Random DAG)를 생성한다. 각 노드(특성)는 부모 노드들의 비선형 함수로 합성된다:
   $$x_j = f_j(\text{Parents}(x_j)) + \epsilon_j$$
2. **함수 메커니즘 믹싱 (Functional Mechanism Mixing)**:
   비선형 함수 $f_j$로 가우시안 프로세스(GP), 다층 페셉트론(MLP), [[Decision Tree]], 신경망 회귀 등 다양한 알고리즘 구조를 임의 조합하여 복잡한 기하학적 결정 경계를 만든다.
3. **노이즈 및 전처리 무작위 주입**:
   이상치(Outliers), 결측치(Missing values), 불균형 클래스 분포, 범주형 노이즈를 확률적으로 주입하여 모델이 실세계 데이터의 다양한 결함에 강건(Robust)해지도록 훈련시킨다.

## 3. 등가성 및 불변성 (Invariance Properties)

합성 데이터 사전학습 시 모델이 반드시 갖추어야 할 핵심 수학적 성질을 생성 단계에서 반영한다:
- **특성 순서 불변성 (Permutation Invariance over Features)**: 컬럼의 순서가 바뀌어도 예측 결과가 동일해야 함.
- **표본 순서 동변성/불변성 (Permutation Invariance/Equivariance over Samples)**: 행(Row)의 순서가 바뀌어도 인맥 학습 결과가 일관되어야 함.

## 관계
- [[Prior-Data Fitted Networks|PFN]] 프레임워크가 베이즈 추론을 학습할 수 있도록 고품질의 사전 확률 공간을 제공하는 핵심 기반 기술이다.
- [[TabPFN]]의 제로샷 추론 성능과 불확실성 측정 능력은 바로 이 Synthetic Prior Generation의 다채로움에 직접적으로 비례한다.

## 출처
- Müller et al. (2021) "Transformers Can Do Bayesian Inference".
- Hollmann et al. (2023) "TabPFN: A Transformer That Solves Small Tabular Classification Problems in a Second".
