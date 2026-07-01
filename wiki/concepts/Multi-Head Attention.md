---
type: concept
title: Multi-Head Attention
aliases: [멀티헤드 어텐션, MHA, Multi-Query Attention, MQA, Grouped Query Attention, GQA]
domain: [ai]
tags: [딥러닝, 아키텍처, Transformer]
origin: background
created: 2026-06-27
updated: 2026-06-27
builds_on: ["[[Attention]]"]
relates_to: ["[[Transformer]]", "[[KV Cache]]"]
sources: []
---
# Multi-Head Attention

> 동일 입력에 대해 독립적인 [[Attention]] 연산을 $h$개 병렬로 수행해, 각기 다른 관점의 표현을 동시에 포착하는 구조.

## 수식

각 헤드 $i$는 서로 다른 투영 행렬 $W_i^Q, W_i^K, W_i^V$로 독립적인 Attention을 수행한다:

$$\text{head}_i = \text{Attention}(QW_i^Q,\; KW_i^K,\; VW_i^V)$$

$h$개의 헤드를 연결(concatenate)한 뒤 다시 선형 투영한다:

$$\text{MultiHead}(Q, K, V) = \text{Concat}(\text{head}_1, \ldots, \text{head}_h)\,W^O$$

차원 분할로 비용을 절약한다. 헤드당 차원을 $d_k = d_{\text{model}} / h$로 줄이기 때문에 $h$개 헤드 전체의 연산량은 단일 풀-차원 Attention과 거의 동일하다.

## 왜 여러 헤드가 필요한가

단일 Attention 헤드는 입력의 "하나의 관점"만 포착한다. 예를 들어 "철수가 영희에게 책을 건넸다"에서 한 헤드는 주어-동사 관계(철수→건넸다)를, 다른 헤드는 목적어-동사 관계(책→건넸다)를, 또 다른 헤드는 지시 대상(영희)을 추적할 수 있다. 이 정보들을 단일 Attention으로 동시에 포착하기 어렵다.

분석 연구(Voita et al., 2019)에 따르면 실제로 특정 헤드가 구문 구조, 어휘 의미, 공지시(coreference), 위치 관계를 각각 전담하는 경향이 있다. 그러나 헤드의 역할은 학습 후 사후 관찰이며, 명시적으로 지정되지 않는다.

## 메모리 효율 변형

[[KV Cache]]의 크기는 헤드 수에 비례해 커진다. 긴 컨텍스트 서빙 시 이것이 병목이 돼 두 가지 변형이 등장했다.

**MQA (Multi-Query Attention)**: K·V를 단 한 개의 헤드로 공유하고 Q만 $h$개 헤드를 유지한다. KV Cache 크기를 $h$배 줄이지만 표현력이 약간 저하된다.

**GQA (Grouped Query Attention)**: Q 헤드를 $g$개 그룹으로 묶어 그룹당 K·V 하나를 공유한다. MHA와 MQA 사이를 절충한다. $g = h$이면 MHA, $g = 1$이면 MQA다. LLaMA 2/3·Gemma·Mistral 등 현대 오픈소스 LLM이 GQA를 채택한다.

## 관계
- [[Transformer]]의 모든 Attention 서브레이어는 Multi-Head Attention으로 구현된다.
- [[KV Cache]] 크기가 헤드 수에 비례하므로, MQA/GQA는 긴 컨텍스트 서빙의 메모리 병목을 완화한다.

## 출처
- Vaswani et al. (2017) "Attention Is All You Need".
- Shazeer (2019) "Fast Transformer Decoding: One Write-Head is All You Need" — MQA.
- Ainslie et al. (2023) "GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints".
- Voita et al. (2019) "Analyzing Multi-Head Self-Attention: Specialized Heads Do the Heavy Lifting, the Rest Can Be Pruned".
