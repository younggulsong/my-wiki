---
type: concept
title: State Space Model
aliases: [SSM, 상태공간 모델, 상태 공간 모델]
domain: [ai]
tags: [딥러닝, 시퀀스모델, SSM]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: []
relates_to: ["[[Mamba]]", "[[Selective SSM]]", "[[Transformer]]", "[[Associative Scan]]"]
sources: []
---
# State Space Model

> **State Space Model**(상태공간 모델, SSM)은 입력 시퀀스를 고정 크기 연속 상태(hidden state)의 동역학 방정식으로 모델링하여, 훈련 시 병렬 합성곱 연산과 추론 시 선형 시간 순환 연산을 동시에 달성하는 시퀀스 아키텍처.

## 1. 연속시간 상태공간 방정식

State Space Model은 제어이론과 신호처리에서 유래한 수학적 프레임워크다. Continuous-time 시스템은 1차 미분방정식을 통해 1차원 Continuous Input $x(t) \in \mathbb{R}$를 $N$차원 Latent State $h(t) \in \mathbb{R}^N$로 매핑한 뒤 Output $y(t) \in \mathbb{R}$를 출력한다:

$$\dot{h}(t) = A h(t) + B x(t)$$

$$y(t) = C h(t)$$

여기서 $A \in \mathbb{R}^{N \times N}$는 상태 전이 행렬, $B \in \mathbb{R}^{N \times 1}$는 입력 행렬, $C \in \mathbb{R}^{1 \times N}$는 출력 행렬이다.

## 2. 이산화 (Discretization)

딥러닝 시스템에서 연속 방정식 $x(t)$를 이산 시퀀스 $x_k$로 처리하기 위해 샘플링 주기 $\Delta$를 도입하여 이산화(Discretization)한다. Zero-Order Hold (ZOH) 방식을 사용하면 파라미터 $(A, B)$는 이산 파라미터 $(\bar{A}, \bar{B})$로 변환된다:

$$\bar{A} = \exp(\Delta A)$$

$$\bar{B} = (\Delta A)^{-1} (\exp(\Delta A) - I) \cdot \Delta B$$

이산화된 상태공간 방정식은 다음과 같이 표현된다:

$$h_k = \bar{A} h_{k-1} + \bar{B} x_k$$

$$y_k = C h_k$$

## 3. 이중 표현성: 순환(Recurrence)과 합성곱(Convolution)

SSM의 가장 강력한 수학적 특성은 동일한 시스템을 두 가지 형태로 완전히 동일하게 표현할 수 있다는 점이다:

1. **순환 표현 (Recurrent View)**: $h_k = \bar{A} h_{k-1} + \bar{B} x_k$. 추론(Inference) 시 이전 상태 $h_{k-1}$만 메모리에 유지하므로 토큰당 연산 복잡도 $O(1)$, 메모리 복잡도 $O(1)$로 작동하여 극도로 효율적이다.
2. **합성곱 표현 (Convolutional View)**: 상태 방정식을 전개하면 출력 $y$는 입력 $x$와 컨벌루션 커널 $\bar{K}$의 1차원 합성곱으로 나타난다:
   $$y = K * x, \quad K = (C\bar{B}, C\bar{A}\bar{B}, C\bar{A}^2\bar{B}, \dots, C\bar{A}^{k-1}\bar{B})$$
   학습(Training) 시 전체 시퀀스가 주어지므로 FFT(Fast Fourier Transform)를 통해 $O(N \log N)$ 시간 내에 전체 시퀀스를 완벽히 병렬로 훈련할 수 있다.

## 4. 구조적 SSM (S4)과 한계

초기 SSM(S4 모델 등)은 행렬 $A$에 HiPPO(High-order Polynomial Projection Operators) 대각 구조를 적용해 긴 문맥 기억력을 확보하고 합성곱 훈련을 가능하게 했다. 그러나 파라미터 $(\bar{A}, \bar{B}, C)$가 입력 $x_k$와 무관하게 고정(Time-invariant)되어 있어, 문맥에 따라 정보를 선택적으로 기억하거나 잊는 **내용 기반 라우팅(Content-based Routing)** 능력이 부족했다.

## 관계
- [[Selective SSM]]은 SSM의 파라미터를 입력 시퀀스에 의존적으로 만들어 고정 SSM의 표현력 한계를 극복한 아키텍처다.
- [[Mamba]]는 Selective SSM을 GPU 친화적인 [[Associative Scan]] 연산과 결합하여 실용화한 고성능 모델이다.
- [[Transformer]]가 $O(N^2)$ 비용으로 모든 토큰 쌍의 서브스페이스를 비교하는 반면, SSM은 문맥을 연속 상태 $h$로 압축하여 $O(N)$으로 처리한다.

## 출처
- Gu et al. (2021) "Efficiently Modeling Long Sequences with Structured State Spaces" (S4).
- Gu & Dao (2023) "Mamba: Linear-Time Sequence Modeling with Selective State Spaces".
