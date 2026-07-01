---
type: concept
title: Positional Encoding
aliases: [위치 인코딩, PE, RoPE, Rotary Position Embedding, ALiBi, 절대 위치 인코딩, 상대 위치 인코딩]
domain: [ai]
tags: [딥러닝, 아키텍처, Transformer]
origin: background
created: 2026-06-27
updated: 2026-06-27
builds_on: []
relates_to: ["[[Transformer]]", "[[Attention]]", "[[Embedding]]"]
sources: []
---
# Positional Encoding

> [[Transformer]]에 토큰의 순서(위치) 정보를 주입하는 기법 — [[Attention]] 자체는 순서를 모르기 때문에 필수다.

## 왜 필요한가

[[Attention]] 연산은 입력 집합에 완전히 순서 무관(permutation-invariant)하다. $\text{Attention}(Q, K, V)$에서 토큰 순서를 바꿔도 결과의 **행만 섞일 뿐 값은 달라지지 않는다**. "고양이가 쥐를 잡았다"와 "쥐가 고양이를 잡았다"는 같은 토큰 집합이지만 의미가 정반대다. 위치 정보를 따로 주입해야 한다.

## 사인·코사인 (원래 Transformer)

위치 $pos$, 차원 인덱스 $i$에 대해:

$$\text{PE}_{(pos,\, 2i)} = \sin\!\left(\frac{pos}{10000^{2i/d_{\text{model}}}}\right)$$

$$\text{PE}_{(pos,\, 2i+1)} = \cos\!\left(\frac{pos}{10000^{2i/d_{\text{model}}}}\right)$$

이 인코딩을 [[Embedding]] 벡터에 더해($x + \text{PE}$) 입력으로 사용한다. 학습 파라미터가 없고, 훈련 때 보지 못한 길이에도 수학적으로 외삽(extrapolation)할 수 있다. 10000이라는 밑수는 서로 다른 주파수를 층층이 쌓아, 각 차원이 다른 "파장"의 위치 패턴을 인코딩하게 한다.

## RoPE (Rotary Position Embedding)

절대 위치를 더하는 대신, **두 토큰 사이의 상대 위치**를 Attention 내적에 직접 인코딩한다. 위치 $m$의 Query와 위치 $n$의 Key 내적이 $m - n$에만 의존하도록, Q와 K를 회전 행렬로 변환한다:

$$q_m \cdot k_n = f(q,\, m)^\top f(k,\, n) = g(q,\, k,\, m-n)$$

2차원 블록에서 회전 행렬 $R_\theta^m$으로 표현하면:

$$f(x, m) = R_\theta^m x = \begin{pmatrix}\cos m\theta & -\sin m\theta \\ \sin m\theta & \cos m\theta\end{pmatrix} x$$

RoPE의 장점: 상대 위치 인코딩이므로 절대 위치와 달리 훈련 범위 밖으로 외삽이 자연스럽다. 긴 컨텍스트 파인튜닝(YaRN, RoPE Scaling)과도 잘 결합된다. 현재 LLaMA·Gemma·Qwen·Mistral·Gemini·Claude 등 거의 모든 최신 모델이 RoPE를 채택한다.

## ALiBi (Attention with Linear Biases)

추가 파라미터 없이 Attention 점수에 위치 거리에 비례하는 **음의 선형 바이어스**를 더한다:

$$\text{score}(i, j) = q_i \cdot k_j - m \cdot (i - j)$$

여기서 $m$은 헤드별로 다른 경사(slope) 값이다. 먼 토큰을 자연스럽게 억제하고, 학습 길이를 훨씬 넘는 컨텍스트에도 안정적으로 외삽한다.

## 관계
- [[Transformer]]는 Positional Encoding 없이는 순서 개념이 없다 — 아키텍처의 전제 조건이다.
- RoPE는 [[Multi-Head Attention]]의 Q·K 행렬에 위치 회전을 적용한다.

## 출처
- Vaswani et al. (2017) "Attention Is All You Need" — 사인·코사인 PE.
- Su et al. (2023) "RoFormer: Enhanced Transformer with Rotary Position Embedding" — RoPE.
- Press et al. (2022) "Train Short, Test Long: Attention with Linear Biases Enables Input Length Extrapolation" — ALiBi.
