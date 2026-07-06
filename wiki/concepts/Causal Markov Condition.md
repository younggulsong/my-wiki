---
type: concept
title: Causal Markov Condition
aliases: [인과 마르코프 가정, Causal Markov Assumption]
domain: [statistics, ai]
tags: [인과관계, 확률모델, DAG]
origin: commissioned
created: 2026-06-30
updated: 2026-06-30
builds_on: ["[[Structural Causal Model]]"]
relates_to: ["[[Faithfulness Condition]]", "[[Causal Inference]]"]
sources: ["[[(2025) Causal Inference with Large Language Model — A Survey]]"]
---
# Causal Markov Condition

> 인과 그래프(DAG) 상의 노드 구조와 이들이 이루는 확률 분포 사이의 연결 관계를 규정하는 근본 가정으로, 그래프 상의 모든 임의의 변수가 자신의 직계 부모(parents) 변수들의 값이 주어졌을 때 자신의 후손(descendants)이 아닌 다른 모든 변수들과 조건부 독립(conditionally independent)이라는 규칙.

인과 마르코프 가정은 복잡한 인과 시스템을 수학적으로 단순화하고, 그래프의 기하학적 형태(DAG)로부터 확률 분포의 구조를 엄밀하게 유도할 수 있도록 돕는 핵심 공리이다. 이 가정을 통해, 전체 변수 $V = \{X_1, X_2, \dots, X_n\}$에 대한 결합 확률 분포 $P(X_1, X_2, \dots, X_n)$는 개별 변수가 자신의 직계 부모 노드 $\text{pa}_i$에 조건부화된 확률들의 곱으로 다음과 같이 깔끔하게 인수분해(factorization)된다.

$$P(X_1, X_2, \dots, X_n) = \prod_{i=1}^n P(X_i \mid \text{pa}_i)$$

이 수학적 성질은 기하학적인 "원인"이 그 뒤에 일어나는 모든 연쇄적 파생 사건들(후손 노드)을 제외한 다른 무관한 요인들로부터 대상을 격리하는 역할을 한다는 직관을 표현한다. 예를 들어, 흡연($S$)이 폐에 타르 침착($T$)을 유발하고, 타르 침착이 최종적으로 폐암($C$)을 유발하는 간단한 연쇄 인과 경로 $S \rightarrow T \rightarrow C$가 있다고 하자. 인과 마르코프 가정이 성립한다면, 폐암($C$)의 직계 부모인 타르 침착($T$)의 상태를 고정하여 알고 있을 때 폐암 발생 여부는 흡연 여부와 조건부 독립이 된다. 즉, 부모 변수가 원인의 직접적인 정보 경로를 차단(shielding)하므로, 그 이전 단계의 정보는 결과 예측에 추가적인 정보를 제공하지 못하는 상태($C \perp S \mid T$)가 되는 것이다.

인과 마르코프 조건이 보장하는 핵심은 그래프 상에서 나타나는 기하학적 차단 상태(d-separation)가 실제 데이터의 확률 분포 상에서 반드시 조건부 독립성(conditional independence)으로 발현된다는 점이다. 그러나 이 조건의 역방향, 즉 데이터 분포 상에서 관찰되는 임의의 조건부 독립성이 그래프 상에서 반드시 화살표의 부재(d-separation)를 보장하지는 않는다. 우연히 다른 경로들의 인과 효과가 완벽하게 비례하여 상쇄되는 등의 특수한 상황에서는 그래프가 연결되어 있어도 통계적으로는 독립으로 보일 수 있기 때문이다. 이 역방향의 관계까지 확실하게 강제하여 독립성과 인과적 단절을 일대일 대응으로 만들어주는 파트너 가정이 바로 [[Faithfulness Condition]](충실성 가정)이다.

## 관계
- [[Structural Causal Model]]에서 인과 그래프와 관찰 분포를 연결하여 do-calculus 등의 대수적 변환을 전개할 수 있게 만드는 필수 근본 법칙이다.
- [[Faithfulness Condition]]과 양방향으로 결합할 때 비로소 '통계적 조건부 독립 $\iff$ 그래프 상의 d-separation'이라는 상호 동치 관계가 완성된다. 이 두 결합 구조는 관찰 데이터로부터 인과 그래프를 역으로 학습하는 [[Causal Discovery]] 알고리즘(예: PC 알고리즘)의 이론적 토대가 된다.
- [[Causal Inference]]의 타당성을 입증하고 개입의 효과를 수학적으로 증명하기 위해 기저에 깔려 있는 가장 기초적인 확률론적 전제 조건이다.

## 출처
- [[(2025) Causal Inference with Large Language Model — A Survey]]
