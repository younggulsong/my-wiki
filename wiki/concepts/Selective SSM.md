---
type: concept
title: Selective SSM
aliases: [Selective State Space Model, 선택적 상태공간 모델, 선택적 SSM]
domain: [ai]
tags: [딥러닝, 시퀀스모델, SSM, Mamba]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[State Space Model]]"]
relates_to: ["[[Mamba]]", "[[Attention]]", "[[Associative Scan]]", "[[GPU Memory Hierarchy]]"]
sources: []
---
# Selective SSM

> **Selective State Space Model**(선택적 상태공간 모델)의 약어로, State Space Model의 이산화 파라미터와 입력·출력 행렬을 입력 토큰에 동적으로 동기화하여, 시퀀스 길이 복잡도 $O(N)$을 유지하면서 정보의 선택적 기억과 망각을 가능하게 하는 아키텍처.

## 1. 기본 SSM의 한계와 선택성(Selectivity)의 필요성

기존 [[State Space Model|상태공간 모델(SSM)]]은 파라미터 $(\Delta, B, C)$가 시퀀스의 모든 시점에서 고정된 시불변(Time-invariant) 시스템이었다. 이 구조는 합성곱(Convolution)을 통한 병렬 학습이 가능하다는 장점이 있지만, **시퀀스 내의 핵심 정보와 불필요한 정보(노이즈)를 구분하여 선택적으로 기억하거나 잊는 능력**이 약했다. 

자연어 처리나 복잡한 추론 과제에서는 불필요한 단어(관사, 조사 등)는 빠르게 잊고, 핵심 엔티티나 논리적 맥락은 오래 보존해야 한다. Selective SSM은 파라미터를 입력 $x_t$의 함수로 선언하여 이 문제를 해결한다.

## 2. 입력 의존적 파라미터화 (Input-Dependent Parameterization)

Selective SSM에서는 매 시점 $t$마다 들어오는 입력 토큰 $x_t \in \mathbb{R}^{B \times L \times D}$에 선형 투영(Linear Projection)을 적용하여 파라미터 $\Delta_t, B_t, C_t$를 동적으로 생성한다:

$$B_t = \text{Linear}_N(x_t)$$

$$C_t = \text{Linear}_N(x_t)$$

$$\Delta_t = \text{Softplus}(\text{Parameter} + \text{Linear}_D(x_t))$$

여기서 $\Delta_t$는 타임스텝(단계 크기)을 결정한다. $\Delta_t$가 크면 현재 입력 $x_t$를 크게 반영하고 상태를 빠르게 갱신하며, $\Delta_t$가 0에 가까우면 현재 입력을 무시하고 이전 은닉 상태 $h_{t-1}$를 그대로 유지한다. 즉, $\Delta_t$가 게이팅(gating) 메커니즘 역할을 수행한다.

## 3. 시변 시스템(Time-varying)과 하드웨어 인식 알고리즘

파라미터가 시점 $t$에 따라 변하게 되면(Time-varying), 더 이상 글로벌 1D 합성곱 커널 $K$를 사전에 계산하여 FFT로 병렬 처리할 수 없다($y = K * x$ 공식 성립 불가).

이 한계를 극복하기 위해 Mamba 연구진은 **하드웨어 인식 상태 공간 알고리즘(Hardware-aware State Space Algorithm)**을 도입했다:
1. **[[Associative Scan]] (병렬 스캔)**: 상태 갱신 식 $h_t = \bar{A}_t h_{t-1} + \bar{B}_t x_t$가 결합법칙(Associative property)을 만족한다는 점을 이용하여, $O(N)$ 병렬 prefix 수식으로 변환한다.
2. **커널 융합 (Kernel Fusion)**: [[GPU Memory Hierarchy]]를 적극 활용하여, intermediate states $h_t$를 용량이 작고 느린 HBM에 전송하지 않고 온칩(On-chip) SRAM 내에서 시퀀스 전체의 스캔 연산을 융합(Fused) 계산한 후 결과만 HBM에 기록한다.

## 4. Attention과의 비교

| 특성 | [[Attention]] (Transformer) | Selective SSM ([[Mamba]]) |
| :--- | :--- | :--- |
| **메커니즘** | 모든 토큰 쌍(Pairwise) 명시적 연산 ($QK^T$) | 입력 의존적 상태 갱신 ($\Delta_t, B_t, C_t$) |
| **훈련 시간 복잡도** | $O(N^2)$ | $O(N)$ |
| **추론 메모리 (KV Cache)** | $O(N)$ (시퀀스 길이에 비례해 계속 증가) | $O(1)$ (고정 크기 상태 $h_t$만 유지) |
| **선택적 라우팅 방식** | 과거의 특정 위치를 직접 픽업 | 입력에 따라 기억 속도/망각률 조절 |

## 관계
- [[Mamba]] 아키텍처의 핵심 엔진에 해당한다.
- [[Associative Scan]] 및 [[GPU Memory Hierarchy]]의 SRAM 캐싱 기술에 직접적으로 의존한다.
- [[Attention]]의 내용 기반 처리 능력과 고전 [[State Space Model]]의 선형 시간 복잡도 장점을 결합한 하이브리드 성격을 갖는다.

## 출처
- Gu & Dao (2023) "Mamba: Linear-Time Sequence Modeling with Selective State Spaces".
