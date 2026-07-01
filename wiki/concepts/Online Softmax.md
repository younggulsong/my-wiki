---
type: concept
title: Online Softmax
aliases: [온라인 소프트맥스, 블록 소프트맥스, Streaming Softmax]
domain: [ai]
tags: [최적화, Attention, 수치안정성]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[Attention]]"]
relates_to: ["[[FlashAttention]]", "[[Tiling]]"]
sources: []
---
# Online Softmax

> 전체 벡터를 한 번에 저장하지 않고 블록을 순차적으로 보면서도 최댓값과 정규화 분모를 갱신해 정확한 Softmax를 계산하는 방법.

Softmax는 보통 전체 점수 벡터 $x$의 최댓값 $m$을 빼서 수치적으로 안정하게 계산한다:

$$\text{softmax}(x_i) = \frac{\exp(x_i - m)}{\sum_j \exp(x_j - m)}$$

문제는 [[Tiling]]된 Attention에서는 한 행의 모든 점수를 동시에 가지고 있지 않다는 점이다. Online Softmax는 지금까지 본 블록의 최대값 $m$과 분모 누적값 $\ell$을 유지한다. 새 블록에서 더 큰 최대값 $m'$이 나오면, 기존 누적값을 $\exp(m-m')$만큼 재스케일한 뒤 새 블록의 값을 더한다.

이 덕분에 [[FlashAttention]]은 Attention score 행렬 전체를 HBM에 저장하지 않고도 정확한 Softmax 결과를 얻는다. 즉, Online Softmax는 FlashAttention이 "근사 Attention"이 아니라 exact Attention 최적화가 되게 만드는 핵심 수치 기법이다.

## 관계
- [[FlashAttention]]은 Online Softmax로 타일별 score를 안전하게 누적한다.
- [[Tiling]]이 메모리 이동을 줄이는 구조라면, Online Softmax는 그 구조 안에서 Softmax의 전역 정규화를 유지하는 수학적 장치다.
- [[Attention]]의 결과를 바꾸지 않기 때문에 모델 품질을 희생하지 않는다.

## 출처
- Milakov & Gimelshein (2018) "Online normalizer calculation for softmax".
- FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness (Tri Dao et al., 2022).
