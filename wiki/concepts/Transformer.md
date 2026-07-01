---
type: concept
title: Transformer
aliases: [트랜스포머, 트랜스포머 모델]
domain: [ai]
tags: [딥러닝, 아키텍처]
origin: background
created: 2026-06-27
updated: 2026-06-28
builds_on: ["[[Attention]]", "[[Positional Encoding]]", "[[Multi-Head Attention]]"]
relates_to: ["[[GPT]]", "[[BERT]]", "[[Mixture of Experts]]", "[[Mamba]]", "[[FlashAttention]]"]
sources: []
---
# Transformer

> 순환 없이 오직 [[Attention]]만으로 시퀀스를 모델링하는 신경망 구조 (Vaswani et al., 2017).

## 왜 Transformer인가

[[RNN]]은 시퀀스를 토큰 순서대로 처리한다 — $h_t = f(h_{t-1}, x_t)$. 이 구조는 두 가지 문제를 낳는다. 첫째, 순차 의존성 때문에 병렬화가 불가능해 학습이 느리다. 둘째, 장거리 의존성: 거리 $d$만큼 떨어진 두 토큰의 정보가 만나려면 $d$번의 연산을 거쳐야 해, 그 과정에서 기울기 소실이 일어난다. Transformer는 두 문제를 [[Attention]]으로 한 번에 해결한다 — 임의의 두 토큰이 단 한 번의 연산으로 직접 통신한다.

## 아키텍처 구성

원래 논문의 Transformer는 **인코더-디코더** 쌍이다.

**인코더 레이어** (N번 반복):
1. Multi-Head Self-Attention
2. Feed-Forward Network (FFN)

**디코더 레이어** (N번 반복):
1. Masked Multi-Head Self-Attention (미래 토큰 차단)
2. Cross-Attention (인코더 출력 참조)
3. Feed-Forward Network

각 서브레이어는 **잔차 연결(residual connection)**과 **레이어 정규화(Layer Norm)**으로 감싼다:

$$\text{output} = \text{LayerNorm}(x + \text{Sublayer}(x))$$

잔차 연결은 기울기 소실을 막고, Layer Norm은 학습을 안정화한다.

## Feed-Forward Network (FFN)

Attention이 토큰 간 정보를 교환하는 반면, FFN은 각 토큰의 표현을 독립적으로 변환한다:

$$\text{FFN}(x) = \text{ReLU}(xW_1 + b_1)W_2 + b_2$$

$W_1$은 보통 $d_{\text{model}}$을 $4d_{\text{model}}$로 확장하고, $W_2$가 다시 $d_{\text{model}}$로 투영한다. FFN 파라미터가 전체 파라미터의 절반 이상을 차지하며, 여기에 "사실적 지식"이 저장된다는 해석이 있다. [[Mixture of Experts]]는 이 FFN을 희소 전문가 집합으로 교체한다.

## Pre-Norm vs Post-Norm

원래 논문은 **Post-Norm** (잔차 연결 후 정규화)이었으나, 깊은 모델에서 학습 불안정 문제가 있었다. 현대 대형 모델([[GPT]] 계열 포함)은 대부분 **Pre-Norm** (정규화 후 잔차 연결)을 채택한다:

$$\text{output} = x + \text{Sublayer}(\text{LayerNorm}(x))$$

Pre-Norm은 학습 초기 기울기 흐름이 더 안정적이다.

## 변형 계열

- **디코더 전용**: [[GPT]] 계열 — 자기회귀 언어 생성.
- **인코더 전용**: [[BERT]] 계열 — 문맥 이해·분류.
- **인코더-디코더**: 원래 번역 모델(T5, BART) — 시퀀스-투-시퀀스 과제.

## 관계
- [[GPT]]는 디코더만 쌓은 자기회귀 언어 모델이다.
- [[BERT]]는 인코더만 쌓고 마스킹 언어 모델로 사전학습한다.
- [[Mixture of Experts]]는 FFN을 희소 전문가 집합으로 교체해 파라미터 효율을 높인다.
- [[Mamba]]는 Attention의 $O(N^2)$ 연산 복잡도를 개선하기 위해 선형 시간($O(N)$)으로 시퀀스를 모델링하는 대표적인 상태공간 모델이다.
- [[FlashAttention]]은 GPU 메모리 병목을 하드웨어 레벨에서 줄여 Attention의 연산 효율과 공간 효율을 극대화한 최적화 기술이다.

## 출처
- Vaswani et al. (2017) "Attention Is All You Need".
