---
type: concept
title: Attention
aliases: [어텐션, Self-Attention, 자기어텐션, Scaled Dot-Product Attention, Cross-Attention]
domain: [ai]
tags: [딥러닝, 아키텍처, Transformer]
origin: background
created: 2026-06-27
updated: 2026-06-27
builds_on: []
relates_to: ["[[Transformer]]", "[[Multi-Head Attention]]", "[[KV Cache]]"]
sources: []
---
# Attention

> 시퀀스 내 모든 토큰이 서로를 직접 참조해 가중합을 구하는 메커니즘.

## 핵심 공식

Attention은 Q(Query)·K(Key)·V(Value) 세 행렬로 동작한다:

$$\text{Attention}(Q, K, V) = \text{Softmax}\!\left(\frac{QK^T}{\sqrt{d_k}}\right)V$$

각 토큰의 Query가 모든 토큰의 Key와 내적해 유사도를 측정하고(내적이 클수록 더 "관련 있음"), 그 결과를 Softmax로 정규화해 확률 분포로 만든 뒤, 그 가중치로 Value를 합산한다. $\sqrt{d_k}$로 나누는 **스케일링**은 차원이 커질수록 내적 값이 커져 Softmax 기울기가 소실되는 문제를 막는다 — $d_k = 64$면 내적의 기댓값이 $\sqrt{64} = 8$ 배 커지므로 그만큼 나눠 정규화한다.

## Q·K·V는 어디서 오는가

Q, K, V는 입력 $X \in \mathbb{R}^{n \times d}$에 각기 다른 학습 가능한 투영 행렬 $W^Q, W^K, W^V$를 곱해 얻는다:

$$Q = XW^Q, \quad K = XW^K, \quad V = XW^V$$

이 세 역할의 직관: **Q는 "무엇을 찾는가"**, **K는 "나는 무엇인가"**, **V는 "내 정보"**다. Q·K 내적이 "Q가 K를 얼마나 원하는가"를 측정하고, 그 가중치로 V를 혼합한다.

## Self-Attention vs Cross-Attention

**Self-Attention**: Q·K·V 모두 같은 시퀀스에서 나온다. 각 토큰이 같은 시퀀스의 다른 토큰을 참조 — 문장 내 문맥 이해에 쓰인다.

**Cross-Attention**: Q는 한 시퀀스(디코더), K·V는 다른 시퀀스(인코더)에서 나온다. [[Transformer]] 인코더-디코더 구조에서 디코더가 인코더 출력을 참조할 때 사용한다.

**Causal(masked) Self-Attention**: 미래 토큰을 볼 수 없도록 어텐션 맵의 상삼각 부분을 $-\infty$로 마스킹한다. [[GPT]] 같은 디코더 전용 모델에서 자기회귀 생성을 가능하게 한다.

## 복잡도와 한계

시퀀스 길이 $n$에 대해 $Q K^T$ 행렬은 $\mathbb{R}^{n \times n}$이므로 **시간·공간 복잡도가 $O(n^2)$**다. $n = 128,000$ 토큰이면 이 행렬만 수십 GB가 필요하다. 이를 해소하는 연구로 Flash Attention(IO-aware 타일링으로 메모리 $O(n)$으로 감소), Sliding Window Attention, Linear Attention 등이 있다.

## 어텐션 맵 해석

$\text{Softmax}(QK^T / \sqrt{d_k})$의 결과는 $n \times n$ 가중치 행렬로, **어텐션 맵(attention map)**이라 부른다. 행 $i$의 열 $j$가 크면 토큰 $i$가 토큰 $j$를 강하게 참조한다는 의미다. 이 맵을 시각화하면 특정 헤드가 구문·의미·지시 대상 관계를 포착하는 것을 관찰할 수 있으나, 어텐션 가중치가 곧 "중요도"는 아니라는 비판([[Explainable AI]] 영역의 논쟁)도 있다.

## 관계
- [[Multi-Head Attention]]은 Attention을 $h$개 병렬로 실행해 다양한 관점을 동시에 포착한다.
- [[KV Cache]]는 자기회귀 생성 중 $K \cdot V$를 재사용해 추론 비용을 낮춘다.
- [[Transformer]]는 Attention만으로 시퀀스를 처리하는 아키텍처다.
- [[Positional Encoding]]은 Attention이 모르는 순서 정보를 보완한다.

## 출처
- Bahdanau et al. (2015) "Neural Machine Translation by Jointly Learning to Align and Translate" — Attention 메커니즘의 선구.
- Vaswani et al. (2017) "Attention Is All You Need" — Scaled Dot-Product Attention 제안.
