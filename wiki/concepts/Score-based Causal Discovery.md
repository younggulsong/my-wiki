---
type: concept
title: Score-based Causal Discovery
aliases: [점수 기반 인과 발견]
domain: [ai, statistics]
tags: [인과발견, GES, BIC, NOTEARS, 구조학습]
origin: commissioned
created: 2026-06-30
updated: 2026-06-30
builds_on: ["[[Causal Discovery]]"]
relates_to: ["[[Constraint-based Causal Discovery]]"]
sources: []
---
# Score-based Causal Discovery

> 후보 인과 그래프(DAG)가 주어진 데이터를 얼마나 잘 설명하는지 나타내는 점수(Score) 함수를 정의하고, 이 점수를 극대화하는 최적의 그래프 구조를 탐색하는 인과 발견 방법론.

점수 기반 인과 발견(Score-based Causal Discovery)은 인과 구조 학습을 일종의 모델 선택(Model Selection) 또는 최적화 문제로 취급한다. 각 후보 그래프 $G$에 대해 데이터 $D$와의 적합도를 정량화하는 점수 함수를 부여하고, 전체 그래프 공간 내에서 이 점수를 가장 높게 만드는 그래프를 찾는 것이 목표다. 점수 함수는 일반적으로 데이터에 대한 모델의 로그 우도(log-likelihood)와 그래프의 복잡도(에지 수)에 대한 패널티 항을 결합하여 오버피팅을 방지하도록 설계된다. 대표적인 점수 함수로는 베이즈 정보 기준(BIC, Bayesian Information Criterion)과 베이지안 관점에서 사전 확률을 통합하는 BDeu(Bayesian Dirichlet equivalent uniform) 점수가 있다.

이 방법론의 핵심 도전 과제는 변수의 수가 늘어남에 따라 가능한 DAG의 수가 초지수적으로(super-exponentially) 증가하여 전체 탐색이 불가능해진다는 점이다. 이를 해결하기 위해 다양한 탐색 알고리즘이 제안되었다.
- **GES (Greedy Equivalence Search)**: Markov 동등성 클래스(CPDAG) 공간 상에서 작동하는 대표적인 2단계 탐색 알고리즘이다. 첫 번째 단계인 순방향 탐색(FES, Forward Equivalence Search)에서는 빈 그래프에서 시작하여 점수를 가장 크게 향상시키는 에지를 탐욕적으로 추가한다. 점수 개선이 멈추면, 두 번째 단계인 역방향 탐색(BES, Backward Equivalence Search)으로 전환하여 점수를 높일 수 있는 에지를 탐욕적으로 제거해 나간다. 충분한 데이터와 Faithfulness 가정이 만족될 경우, GES는 이론적으로 참인 Markov 동등성 클래스를 찾아내는 전역 최적성이 보장된다.
- **Hill Climbing (HC)**: 개별 DAG 공간에서 작동하며, 무작위 혹은 특정 시작 상태에서 에지의 추가(addition), 제거(deletion), 반전(reversal) 연산을 반복 적용하여 국소 최적(local optimum) 점수를 향하는 대표적인 휴리스틱 탐색 기법이다.

최근에는 이러한 이산 탐색의 비효율성을 극복하기 위해 **NOTEARS (Non-combinatorial Optimization for Learning DAGs)**와 같은 연속 최적화(Continuous Optimization) 기반 접근법이 각광받고 있다. NOTEARS는 방향 비순환(acyclicity) 제약 조건을 이산적인 탐색 제약이 아닌, 인접 행렬 $W$에 대한 연속 미분 가능한 함수 $h(W) = \text{Tr}(e^{W \circ W}) - d = 0$ (여기서 $d$는 변수 개수, $\circ$는 아다마르 곱)의 형태로 수식화하였다. 이를 통해 인과 구조 학습 문제를 제약 조건이 있는 연속 최적화 문제로 변환하여 경사 하강법(gradient descent) 등의 연속 최적화 라이브러리를 활용해 빠르게 솔루션을 구하는 길을 열었으며, 비선형 관계 및 딥러닝과의 결합으로 활발히 확장되고 있다.

## 관계
- [[Causal Discovery]]의 핵심 방법론으로서, 조건부 독립성 검정에 의존하는 [[Constraint-based Causal Discovery]]와 대비된다. 점수 기반 방식은 데이터 분포 전체의 우도를 평가하므로 노이즈에 비교적 강하다는 평가를 받는다.
- [[Structural Causal Model]]의 관계 식별 시, 변수가 연속적이고 선형 가우시안 분포를 따를 때 BIC 점수가 인과 방향의 식별 가능성(identifiability) 한계 내에서 최적의 동등 클래스를 찾는 기준이 된다.

## 출처
- Chickering, D. M. (2002). Optimal structure identification with greedy search. *Journal of Machine Learning Research*, 3, 507-554.
- Zheng, X., Aragam, B., Ravikumar, P. K., & Xing, E. P. (2018). DAGs with NO TEARS: Continuous optimization for structure learning. *Advances in Neural Information Processing Systems*, 31.
