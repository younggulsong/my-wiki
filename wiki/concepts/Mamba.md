---
type: concept
title: Mamba
aliases: [맘바, 상태공간모델, Selective SSM, SSM]
domain: [ai]
tags: [딥러닝, 아키텍처, SSM]
origin: commissioned
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[Transformer]]", "[[State Space Model]]", "[[Selective SSM]]"]
relates_to: ["[[KV Cache]]", "[[Attention]]", "[[Associative Scan]]"]
sources: []
---
# Mamba

> 입력 데이터에 따라 동적으로 가중치가 변하는 선택적 상태공간 모델(Selective SSM) 기반의 선형 시간 신경망 아키텍처.

[[Transformer]]는 모든 토큰 쌍을 비교하는 [[Attention]] 덕분에 강력하지만, 시퀀스 길이 $N$에 대해 계산과 메모리가 대체로 $O(N^2)$로 늘어난다. Mamba는 이 병목을 피하기 위해 [[State Space Model]]을 시퀀스 모델링에 맞게 재구성한다. SSM은 현재 입력과 이전 상태를 이용해 고정 크기 hidden state를 갱신하므로, 길이가 긴 시퀀스도 이론적으로 $O(N)$에 처리할 수 있다.

연속 시간 상태공간 방정식을 이산 시퀀스에 적용하려면 시간 간격 $\Delta$에 맞춰 파라미터를 변환해야 한다. 영차홀드(Zero-Order Hold, ZOH) 이산화의 핵심 형태는 다음과 같다:

$$A_k = \exp(\Delta A), \quad B_k = (\Delta A)^{-1}(\exp(\Delta A) - I) \cdot \Delta B$$

Mamba의 핵심은 SSM 파라미터 $\Delta$, $B$, $C$를 입력 $x$에 의존하도록 만든 [[Selective SSM]] 메커니즘이다. 즉, 모델이 모든 정보를 동일하게 누적하지 않고, 토큰마다 무엇을 기억하고 무엇을 잊을지 선택한다. 이 선택성은 Attention의 내용 기반 라우팅 능력을 일부 흡수하면서도, 추론 시에는 거대한 [[KV Cache]] 대신 고정 크기 상태만 유지하게 만든다. 구현 측면에서는 recurrent 상태 갱신을 [[Associative Scan]]으로 병렬화해 GPU에서 실용적인 속도를 얻는다.

## 관계
- [[Transformer]]의 $O(N^2)$ Attention 병목에 도전하는 대표적인 선형 시간 아키텍처다.
- [[KV Cache]]는 Transformer 디코딩에서 과거 Key·Value를 길이에 비례해 저장하지만, Mamba는 recurrent hidden state 크기가 고정되어 긴 시퀀스 추론의 메모리 증가가 훨씬 작다.
- [[Attention]]이 모든 토큰 쌍의 직접 상호작용을 쓰는 반면, Mamba는 선택적 상태 갱신으로 장기 정보를 압축한다.
- [[Associative Scan]]은 Mamba가 recurrent 구조를 유지하면서도 GPU 병렬성을 얻는 핵심 구현 패턴이다.

## 출처
- Mamba: Linear-Time Sequence Modeling with Selective State Spaces (Albert Gu & Tri Dao, 2023).
