---
type: concept
title: Tiling
aliases: [타일링, Blocking, 블로킹]
domain: [ai]
tags: [GPU, 최적화, 행렬연산]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[GPU Memory Hierarchy]]"]
relates_to: ["[[FlashAttention]]", "[[Online Softmax]]"]
sources: []
---
# Tiling

> 큰 행렬이나 텐서를 작은 블록으로 나누어 빠른 온칩 메모리에 올리고, 블록 단위로 계산해 데이터 이동을 줄이는 최적화 기법.

GPU에서 큰 행렬 연산을 그대로 수행하면 데이터가 HBM과 연산 유닛 사이를 반복해서 오간다. Tiling은 계산을 작은 타일로 나누어, 한 번 SRAM에 올린 데이터를 최대한 여러 번 재사용하게 만든다. 같은 FLOP라도 HBM 읽기·쓰기가 줄어들면 실제 실행 시간은 크게 줄어든다.

[[FlashAttention]]에서 Tiling은 Q, K, V를 블록으로 나누는 형태로 나타난다. 각 Q 블록은 여러 K/V 블록과 곱해지고, 중간 Attention score 전체를 저장하지 않은 채 출력 누적값만 갱신한다. 이때 Softmax 정규화는 전체 행을 한 번에 볼 수 없으므로 [[Online Softmax]]가 필요하다.

Tiling의 품질은 하드웨어에 강하게 의존한다. 타일이 너무 크면 SRAM에 들어가지 않고, 너무 작으면 병렬성이 낮아지거나 오버헤드가 커진다. 그래서 고성능 커널은 GPU 세대의 shared memory 크기, register 압박, warp scheduling까지 고려한다.

## 관계
- [[GPU Memory Hierarchy]]에서 SRAM의 작은 용량과 빠른 속도를 활용하기 위한 기본 패턴이다.
- [[FlashAttention]]은 Attention을 타일 단위로 재구성해 HBM에 $O(N^2)$ 중간 행렬을 쓰지 않는다.
- [[Online Softmax]]는 Tiling된 Attention에서도 정확한 Softmax를 유지하게 해준다.

## 출처
- FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness (Tri Dao et al., 2022).
