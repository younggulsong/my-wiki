---
type: concept
title: Mixture of Experts
aliases: [MoE, 전문가 혼합, 희소 전문가 모델, Sparse MoE, Switch Transformer, Mixtral]
domain: [ai]
tags: [딥러닝, 아키텍처, LLM, 효율화]
origin: background
created: 2026-06-27
updated: 2026-06-27
builds_on: ["[[Transformer]]"]
relates_to: ["[[Scaling Laws]]", "[[GPT]]", "[[KV Cache]]"]
sources: []
---
# Mixture of Experts

> **Mixture of Experts**(전문가 혼합, MoE)는 입력마다 전체 파라미터 중 일부 "전문가" 서브네트워크만 활성화하는 희소 아키텍처 — 파라미터는 많으나 연산은 적게.

## 구조

Dense [[Transformer]]의 Feed-Forward Network(FFN)를 $E$개의 전문가(expert) $\{f_1, \ldots, f_E\}$로 교체한다. **게이팅 네트워크(router)** $G$가 입력 토큰 $x$에 대해 상위 $K$개 전문가를 선택하고 가중합한다:

$$\text{MoE}(x) = \sum_{i \in \text{TopK}(G(x))} g_i(x) \cdot f_i(x)$$

여기서 게이트 값 $g_i(x)$는 선택된 전문가에 대한 Softmax 가중치다:

$$G(x) = \text{Softmax}\!\left(\text{TopK}\!\left(x W_g,\; K\right)\right)$$

선택되지 않은 전문가의 게이트 값은 0 — 연산이 발생하지 않는다.

## 핵심 이점: 파라미터 효율

[[Scaling Laws]]에서 파라미터 수 $N$이 많을수록 손실이 낮아진다. MoE는 이 이점을 추론 비용 증가 없이 얻는다. 예를 들어 Mixtral 8×7B는 총 47B 파라미터지만 토큰당 활성화 파라미터는 13B — 추론 속도는 13B dense 모델과 비슷하면서 성능은 70B에 근접한다.

## 부하 균형 (Load Balancing)

단순 라우팅을 두면 일부 전문가만 과도하게 선택되는 **"전문가 붕괴"(expert collapse)** 현상이 발생한다 — 선택받지 못한 전문가는 학습되지 않는다. 이를 막기 위해 보조 **부하 균형 손실(auxiliary load balancing loss)**을 추가한다:

$$\mathcal{L}_{\text{aux}} = \alpha \cdot E \sum_{i=1}^{E} f_i \cdot P_i$$

여기서 $f_i$는 배치에서 전문가 $i$에 라우팅된 토큰 비율, $P_i$는 게이트 확률의 평균이다. 이 항이 전문가 간 부하를 균등하게 밀어붙인다.

## 현대 적용

| 모델 | 전문가 수 / 활성화 |
|------|----------------|
| Mixtral 8×7B | 8개 / 2개 |
| Mixtral 8×22B | 8개 / 2개 |
| Switch Transformer | 수천 개 / 1개 |
| (추정) GPT-4 | 미공개 |
| Gemini 1.5 | 미공개 |

## 단점

- **통신 오버헤드**: 분산 학습 시 전문가를 여러 GPU에 분산해야 해 all-to-all 통신이 발생한다.
- **전체 파라미터 메모리**: 비활성화 전문가도 GPU(혹은 CPU) 메모리에 올려야 한다.
- **[[KV Cache]]**: 전문가 수에 비례해 캐시가 커질 수 있다(MoE 레이어에서 토큰이 다른 경로를 타므로).
- **추론 복잡성**: 배치 내 서로 다른 토큰이 다른 전문가로 라우팅되어 GPU 활용률이 불균일해진다.

## 관계
- [[Transformer]]의 FFN 서브레이어를 MoE로 교체하는 것이 가장 일반적인 적용 방식이다.
- [[Scaling Laws]]와 맞물려 "동일 추론 컴퓨팅, 더 많은 파라미터"를 실현하는 전략이다.

## 출처
- Shazeer et al. (2017) "Outrageously Large Neural Networks: The Sparsely-Gated Mixture-of-Experts Layer".
- Fedus et al. (2022) "Switch Transformers: Scaling to Trillion Parameter Models with Simple and Efficient Sparsity".
- Jiang et al. (2024) "Mixtral of Experts".
