---
type: concept
title: FlashAttention
aliases: [플래시어텐션, Flash Attention]
domain: [ai]
tags: [딥러닝, 최적화, 하드웨어]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[Attention]]", "[[Transformer]]", "[[GPU Memory Hierarchy]]", "[[Tiling]]", "[[Online Softmax]]"]
relates_to: ["[[KV Cache]]"]
sources: []
---
# FlashAttention

> GPU 메모리 위계(HBM과 SRAM)를 인지하고 타일링 및 온라인 소프트맥스 기법을 활용하여 대역폭 한계 문제를 줄인 고속 Attention 알고리즘.

전형적인 [[Attention]] 구현은 $QK^T$로 만든 점수 행렬과 Softmax 결과를 HBM에 저장했다가 다시 읽는다. 이 중간 행렬은 시퀀스 길이 $N$에 대해 $O(N^2)$ 크기라서, 실제 병목은 부동소수점 연산량보다 느린 HBM과 빠른 온칩 SRAM 사이의 데이터 이동이 된다([[GPU Memory Hierarchy]]).

FlashAttention은 Attention의 수학적 결과를 바꾸지 않고, 계산 순서를 바꾼다. Q, K, V를 블록으로 나누는 [[Tiling]]으로 SRAM에 올리고, 각 블록의 부분 결과를 누적한다. 전체 점수 행렬을 한 번에 만들지 않기 때문에 HBM에 거대한 Attention map을 쓰지 않아도 된다. Softmax는 행 전체의 최댓값과 분모가 필요하지만, [[Online Softmax]]를 쓰면 블록을 순차적으로 보면서도 수치적으로 안정적인 정규화를 유지할 수 있다.

역전파에서도 포워드 때의 Attention map 전체를 저장하지 않고 필요한 값을 재계산한다. 이 재계산은 추가 연산을 조금 늘리지만, HBM I/O와 메모리 사용량을 크게 줄여 대형 [[Transformer]] 학습과 긴 문맥 prefill을 실용적으로 만든다.

## 관계
- [[Attention]]의 메커니즘은 그대로 두고 GPU 메모리 이동을 줄이는 구현 수준 최적화다.
- [[Transformer]] 훈련과 서빙에서 긴 시퀀스의 prefill 단계 비용을 크게 낮추는 표준 기술이 되었다.
- [[KV Cache]]가 디코드 단계에서 과거 Key·Value 재계산을 피하는 최적화라면, FlashAttention은 주로 prefill과 학습 단계의 대규모 Attention 연산을 빠르게 만든다.
- [[Tiling]]과 [[Online Softmax]]는 [[GPU Memory Hierarchy]]의 HBM 병목을 피하기 위한 핵심 구성요소다.

## 출처
- FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness (Tri Dao et al., 2022).
