---
type: concept
title: RNN
aliases: [Recurrent Neural Network, 순환 신경망]
domain: [ai]
tags: [딥러닝, 시퀀스모델, 시퀀스]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: []
relates_to: ["[[Transformer]]", "[[State Space Model]]", "[[LSTM]]", "[[Mamba]]"]
sources: []
---
# RNN

> **Recurrent Neural Network**(순환 신경망)의 약어로, 이전 시점의 은닉 상태(hidden state)를 다음 시점으로 순차 전달하며 가변 길이 시퀀스 데이터를 모델링하는 순환 신경망 아키텍처.

## 1. 수식적 메커니즘과 연산 구조

Vanilla RNN은 입력을 한 번에 하나씩 처리하며, 현재 시점의 입력 $x_t$와 이전 시점의 은닉 상태 $h_{t-1}$을 결합해 현재 은닉 상태 $h_t$를 갱신한다:

$$h_t = \tanh(W_{hh} h_{t-1} + W_{xh} x_t + b_h)$$

$$y_t = \text{Softmax}(W_{hy} h_t + b_y)$$

여기서 $W_{hh}, W_{xh}, W_{hy}$는 모든 시점(time step)에서 공유되는 가중치 행렬이다. 이 파라미터 공유 덕분에 모델은 임의 길이의 시퀀스를 처리할 수 있다.

## 2. 시간 역전파(BPTT)와 기울기 소실·폭주

RNN의 학습은 시퀀스를 펼쳐(unroll) 손실을 계산한 뒤 역전파하는 **BPTT(Backpropagation Through Time)**를 따른다. 시점 $t$에서 시점 $k$까지의 기울기를 계산할 때 야코비 행렬(Jacobian matrix)의 전치가 연속적으로 곱해진다:

$$\frac{\partial \mathcal{L}_t}{\partial h_k} = \frac{\partial \mathcal{L}_t}{\partial h_t} \prod_{j=k+1}^{t} \frac{\partial h_j}{\partial h_{j-1}}$$

위식에서 $\frac{\partial h_j}{\partial h_{j-1}} \approx W_{hh}^T$이므로, 고유값(eigenvalue)이 1보다 작은 경우 시퀀스가 길어질수록 기울기가 0으로 수렴하는 **기울기 소실(Vanishing Gradient)**이 발생하며, 반대로 1보다 큰 경우 **기울기 폭주(Exploding Gradient)**가 발생한다. 이로 인해 vanilla RNN은 긴 시퀀스의 전반부 정보를 잊어버리는 한계를 갖는다.

## 3. 게이트 구조로의 확장 (LSTM & GRU)

기울기 소실 문제를 극복하기 위해 정보의 흐름을 제어하는 게이트 메커니즘이 도입되었다:
- **LSTM (Long Short-Term Memory)**: 셀 상태(cell state, $c_t$)라는 고속도로를 두고, 망각 게이트($f_t$), 입력 게이트($i_t$), 출력 게이트($o_t$)로 정보를 선택적으로 보존·갱신한다.
- **GRU (Gated Recurrent Unit)**: 리셋 게이트($r_t$)와 업데이트 게이트($z_t$)로 구조를 단순화하여 연산 효율을 높였다.

## 4. 아키텍처 비교

| 모델 계열 | 시퀀스 훈련 병렬성 | 추론 시간 복잡도 | 메모리 복잡도 (시퀀스 길이 $N$) | 장거리 의존성 포착 |
| :--- | :--- | :--- | :--- | :--- |
| **RNN / LSTM** | **불가능** ($O(N)$ 순차) | $O(1)$ / 토큰 | $O(1)$ (상태 유지) | 취약 (LSTM도 장기 소실 존재) |
| **[[Transformer]]** | **가능** ($O(1)$ 병렬) | $O(N)$ / 토큰 | $O(N^2)$ (Attention 행렬) | 완벽 ($O(1)$ 직접 참조) |
| **[[State Space Model\|SSM]]** | **가능** (Convolution/Scan) | $O(1)$ / 토큰 | $O(1)$ (상태 압축) | 우수 ([[Selective SSM]] 기준) |

## 관계
- [[Transformer]]는 RNN의 순차 의존성 및 병렬화 불가 문제를 [[Attention]]으로 완전히 대체하여 거대 언어 모델 시대를 열었다.
- [[State Space Model]]과 [[Mamba]]는 RNN처럼 고정 크기 상태로 시퀀스를 압축하는 장점을 유지하면서도, 훈련 시 병렬화가 가능하도록 수학적으로 재해석한 아키텍처다.

## 출처
- Elman (1990) "Finding Structure in Time".
- Hochreiter & Schmidhuber (1997) "Long Short-Term Memory".
