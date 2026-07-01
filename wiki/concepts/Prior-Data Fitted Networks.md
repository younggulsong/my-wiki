---
type: concept
title: Prior-Data Fitted Networks
aliases: [PFN, 사전 데이터 적합 네트워크, PFNs]
domain: [ai]
tags: [머신러닝, 베이즈딥러닝, PFN, 메타러닝]
origin: commissioned
created: 2026-06-28
updated: 2026-06-29
builds_on: ["[[Transformer]]", "[[In-Context Learning]]"]
relates_to: ["[[TabPFN]]", "[[Synthetic Prior Generation]]", "[[Modern Tabular AI]]"]
sources: []
---
# Prior-Data Fitted Networks

> **Prior-Data Fitted Networks**(PFN)는 구조화된 확률적 사전 분포(Prior)에서 합성된 무수한 데이터셋을 사전학습하여, 베이즈 사후 예측 분포(Bayesian Posterior Predictive Distribution) 연산을 [[Transformer]]의 전진 패스(Forward Pass)로 근사하는 머신러닝 프레임워크.

## 1. 베이즈 추론의 한계와 PFN의 정식화

전통적 베이즈 머신러닝에서는 관측 데이터 $D_{\text{train}} = \{(x_i, y_i)\}_{i=1}^N$이 주어졌을 때, 새로운 입력 $x$에 대한 사후 예측 분포(Posterior Predictive Distribution, PPD)를 다음과 같이 적분으로 계산한다:

$$p(y \mid x, D_{\text{train}}) = \int p(y \mid x, \theta) p(\theta \mid D_{\text{train}}) d\theta$$

여기서 $p(\theta \mid D_{\text{train}}) = \frac{p(D_{\text{train}} \mid \theta) p(\theta)}{p(D_{\text{train}})}$이다.

그러나 이 적분은 복잡한 데이터와 모델에서 해석적으로 풀 수 없으며, MCMC(Markov Chain Monte Carlo)나 변분 추론(Variational Inference) 같은 수치적 근사 기법은 연산 시간이 극도로 오래 걸려 실시간 추론에 부적합하다.

PFN(Müller et al., 2021)은 이 베이즈 추론 과정 자체를 **메타 러닝(Meta-Learning)** 및 시퀀스 예측 과제로 재정의한다. 사전 분포 $p(D)$에서 수백만 개의 합성 데이터셋 $D$를 샘플링한 후, Transformer가 주어진 $D_{\text{train}}$을 컨텍스트로 받아 테스트 표본의 $y$를 잘 맞추도록 교사있는 학습(Supervised Learning)을 수행한다:

$$\mathcal{L}_{\text{PFN}} = -\mathbb{E}_{D \sim p(D)} \left[ \sum_{(x, y) \in D_{\text{test}}} \log PFN(y \mid x, D_{\text{train}}) \right]$$

이 손실 함수를 최소화하도록 학습된 PFN은 이론적으로 수학적 베이즈 사후 예측 분포(PPD)를 정확히 근사하게 된다.

## 2. "사후 예측분포를 훈련한다"는 것의 쉬운 의미

### 2.1 기존 학습과의 근본적 차이: 훈련의 최소 단위
기존 머신러닝 모델의 훈련과 PFN의 훈련은 **"무엇을 훈련 단위(Sample)로 삼는가"**에서 근본적인 차이가 있다:
- **기존 지도학습**: 이미지 1장 또는 데이터 행 1개 $(x, y)$가 훈련의 최소 단위다. "이 $x$가 들어오면 정답 $y$를 맞히도록 파라미터를 바꿔라"라고 개별 문제 수준에서 훈련한다.
- **PFN의 훈련 (메타 학습)**: **데이터셋 1개 전체 $D$**가 훈련의 최소 단위다. "이 데이터셋 $D_{\text{train}}$을 읽고, 아직 보지 못한 테스트 문제 $x_{\text{test}}$의 정답 확률을 맞혀라"라고 데이터셋 수준에서 훈련한다. 수백만 개의 서로 다른 데이터셋을 경험하며 **'머신러닝 문제 자체를 푸는 베이즈 연산 알고리즘'**을 내재화한다.

### 2.2 손실 함수(Loss Function)의 역할과 수학적 수렴
PFN은 단순 단답형 정답을 맞히는 대신 **음의 로그 가능도(Negative Log-Likelihood, NLL)** 손실 함수를 사용한다. 이 손실 함수는 신경망에게 "단순히 맞히는 것을 넘어, 데이터셋의 불확실성을 고려한 가장 정교한 확률 분포를 출력하라"고 강제한다.

무수한 가상 데이터셋에 대해 이 NLL 손실을 최소화하도록 트랜스포머의 가중치를 역전파로 갱신하면, 수학적으로 **트랜스포머의 출력값이 베이즈 통계학자가 계산하는 베이즈 사후 예측 분포(PPD) 연산 공식에 기하학적으로 수렴**하게 된다.

### 2.3 기존 학습 vs PFN 훈련 비교

| 비교 항목 | 기존 지도학습 (Standard SL) | PFN의 사후 예측분포 훈련 (PFN Training) |
| :--- | :--- | :--- |
| **훈련 목표** | 특정 데이터셋에서 $x \to y$ 정답 맞히기 | 임의의 데이터셋이 주어졌을 때 **베이즈 사후 확률 연산**하기 |
| **훈련 단위** | 개별 데이터 샘플 1개 | 데이터셋 1개 전체 (수백만 개 데이터셋 반복 메타학습) |
| **결과물** | 특정 문제만 잘 푸는 **'예측 모델'** | 어떤 문제든 읽고 확률을 계산하는 **'베이즈 계산기(알고리즘)'** |
| **학습 방식** | 역전파가 파라미터 $W$를 고침 (Slow Learning) | 트랜스포머 어텐션이 문맥을 읽음 (In-Context Learning) |

## 3. PFN의 핵심 동작 특성

1. **오프라인 연산의 상공 분할 (Amortized Inference)**: 복잡한 베이즈 적분 연산 비용을 사전학습(Offline Training) 단계로 모두 밀어넣는다. 온라인 추론 시에는 신경망의 전진 패스 한 번으로 즉시 사후 분포를 얻는다.
2. **사전 분포의 유연성 (Arbitrary Priors)**: 미분 불가능하거나 복잡한 확률과정, 알고리즘적 데이터 생성 규칙도 사전 분포 $p(D)$로 활용할 수 있다.
3. **인맥 학습과의 결합**: [[Transformer]]의 Self-Attention 메커니즘을 활용하여 표본 간, 특성 간 고차 상호작용을 파라미터 갱신 없이 처리한다.

## 4. 응용 분야

- **표 형태 데이터 추론**: 대표적 성공 사례가 바로 [[TabPFN]]이다.
- **베이즈 최적화 (Bayesian Optimization)**: 가우시안 프로세스(GP) 대체용 서기 모델(Surrogate Model)로 PFN을 사용하여 가이렉트 추론 속도를 향상.
- **시계열 예측 (Time-Series Forecasting)**: 복잡한 무작위 보행 및 계절성 사전 분포를 사전학습한 시계열 PFN 모델 구축.

## 관계
- PFN 프레임워크를 표 데이터(Tabular Data) 영역에 특화하여 정교하게 실용화한 구현체가 [[TabPFN]]이다.
- PFN 사전학습의 품질과 일반화 성능을 결정짓는 핵심 요소가 바로 [[Synthetic Prior Generation]]이다.

## 출처
- Müller et al. (2021) "Transformers Can Do Bayesian Inference" (ICLR 2022).
- Hollmann et al. (2023) "TabPFN: A Transformer That Solves Small Tabular Classification Problems in a Second".
