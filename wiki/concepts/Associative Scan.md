---
type: concept
title: Associative Scan
aliases: [병렬 스캔, Prefix Scan, Parallel Scan, 결합법칙 스캔]
domain: [ai]
tags: [병렬화, GPU, 시퀀스모델]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: []
relates_to: ["[[Mamba]]", "[[State Space Model]]", "[[GPU Memory Hierarchy]]"]
sources: []
---
# Associative Scan

> 결합법칙이 성립하는 연산을 prefix 형태로 재배열해, 순차 recurrence를 병렬 하드웨어에서 빠르게 계산하는 알고리즘 패턴.

일반적인 recurrence는 $h_t = f(h_{t-1}, x_t)$처럼 이전 상태가 있어야 다음 상태를 계산할 수 있으므로 순차적이다. 하지만 상태 전이가 결합 가능한 연산으로 표현되면, 전체 시퀀스를 앞에서부터 하나씩 처리하지 않고도 트리 형태로 병렬 prefix를 계산할 수 있다. 이것이 Associative Scan이다.

예를 들어 누적합은 $(a+b)+c = a+(b+c)$가 성립하므로 여러 구간의 합을 병렬로 구한 뒤 합칠 수 있다. SSM의 선형 상태 전이도 적절히 묶으면 구간별 전이 함수를 합성하는 형태가 되어 scan으로 병렬화할 수 있다.

[[Mamba]]는 [[State Space Model]]의 recurrent 성격을 유지하면서도 GPU에서 효율적으로 실행되도록 selective scan 커널을 설계한다. 이때 연산을 SRAM에 머무르게 하고 HBM 왕복을 줄이는 점은 [[GPU Memory Hierarchy]]를 의식한 구현 전략과 연결된다.

## 관계
- [[Mamba]]는 SSM 상태 갱신을 GPU 친화적인 scan으로 계산해 recurrent 모델의 병렬화 약점을 줄인다.
- [[State Space Model]]은 순차 상태 갱신처럼 보이지만, 선형 전이 구조를 이용하면 scan으로 재배열할 수 있다.
- [[GPU Memory Hierarchy]]를 잘 활용하려면 scan 중간값을 온칩 메모리에 최대한 머물게 해야 한다.

## 출처
- Blelloch (1990) "Prefix Sums and Their Applications".
- Mamba: Linear-Time Sequence Modeling with Selective State Spaces (Albert Gu & Tri Dao, 2023).
