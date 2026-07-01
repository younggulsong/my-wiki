---
type: concept
title: KV Cache
aliases: [키-값 캐시, Key-Value Cache, KV 캐시, PagedAttention]
domain: [ai]
tags: [LLM, 추론 최적화, 효율화]
origin: background
created: 2026-06-27
updated: 2026-06-28
builds_on: ["[[Attention]]"]
relates_to: ["[[GPT]]", "[[Transformer]]", "[[Multi-Head Attention]]", "[[FlashAttention]]", "[[Mamba]]", "[[GPU Memory Hierarchy]]"]
sources: []
---
# KV Cache

> **Key-Value Cache**(키-밸류 캐시)의 약어로, 자기회귀 생성 중 이전 토큰들의 Key·Value 행렬을 메모리에 저장해, 매 단계 중복 연산을 제거하는 추론 최적화 기법.

## 왜 필요한가

[[GPT]] 같은 디코더 전용 모델은 토큰을 하나씩 생성한다. $t$ 번째 토큰을 생성할 때 [[Attention]] 계산은:

$$\text{Attention}(q_t,\; K_{1:t},\; V_{1:t})$$

여기서 $K_{1:t}, V_{1:t}$는 위치 1부터 $t$까지의 모든 Key·Value다. 문제는 $K_{1:t-1}, V_{1:t-1}$은 이전 스텝에서 이미 계산했는데 또 계산한다는 것이다. KV Cache는 이 K·V를 메모리에 저장해 재사용한다.

## 연산 복잡도 개선

KV Cache **없을 때**: $t$번째 스텝에서 $O(t \cdot d)$의 행렬 연산 필요. $T$개 토큰 생성 시 총 $O(T^2 \cdot d)$.

KV Cache **있을 때**: 각 스텝에서 새 토큰의 $k_t, v_t$만 계산하고 캐시에 append. 총 $O(T \cdot d)$ — 선형으로 감소.

## 메모리 요구량

KV Cache의 메모리는 [[GPU Memory Hierarchy]]에서 주로 HBM을 압박한다:

$$\text{Memory}_{\text{KV}} = 2 \times L \times H \times d_k \times T \times \text{dtype\_size}$$

여기서 $L$은 레이어 수, $H$는 헤드 수(K, V 각각 1개씩이므로 2배), $d_k$는 헤드 차원, $T$는 시퀀스 길이다. 예: LLaMA-2-70B(80레이어, 64헤드, $d_k=128$)에서 4096 토큰을 FP16으로 캐시하면 약 40GB — 모델 파라미터 자체보다 더 클 수 있다.

## 메모리 절감 기법

**MQA/GQA** ([[Multi-Head Attention]]): K·V 헤드 수를 $H$에서 $G \ll H$로 줄이면 KV Cache 크기가 $H/G$배 감소.

**PagedAttention**: GPU 메모리를 운영체제의 가상 메모리처럼 고정 크기 **페이지**로 나눠 관리한다. KV Cache가 연속 메모리를 차지할 필요가 없어 단편화가 없어지고 동시 요청 처리 효율이 크게 향상된다. vLLM 추론 엔진이 이 방식을 채택해 처리량을 기존 대비 최대 24배 향상시켰다.

**Sliding Window Attention**: 최근 $w$개 토큰의 K·V만 유지해 캐시 크기를 $O(w)$로 고정한다(Mistral 등). 먼 컨텍스트는 손실되므로 긴 문서 이해에 제약이 있다.

**KV 양자화**: K·V를 INT8 또는 FP8로 양자화해 크기를 절반 이하로 줄인다. 품질 손실이 일부 있으나 수용 가능한 수준이다.

## 관계
- [[Attention]]의 K·V 구조가 KV Cache의 전제다.
- [[Multi-Head Attention]]의 MQA/GQA 변형은 KV Cache 크기를 헤드 수 조절로 줄인다.
- KV Cache 없는 자기회귀 생성은 사실상 실용 불가 — 현대 LLM 추론 엔진의 기본 최적화다.
- [[FlashAttention]]은 프리필(Prefill) 단계의 Attention 연산을 GPU SRAM 수준에서 가속하는 반면, KV Cache는 디코드(Decode) 단계의 중복 K·V 계산을 제거한다.
- [[Mamba]]는 recurrent hidden state의 크기가 고정되어 시퀀스 길이가 늘어나도 Transformer식 KV Cache 저장용 거대 메모리가 필요하지 않다.

## 출처
- Kwon et al. (2023) "Efficient Memory Management for Large Language Model Serving with PagedAttention" — vLLM.
