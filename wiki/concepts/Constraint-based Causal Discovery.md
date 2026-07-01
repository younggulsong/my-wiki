---
type: concept
title: Constraint-based Causal Discovery
aliases: [제약 기반 인과 발견]
domain: [ai, statistics]
tags: [인과발견, PC알고리즘, 조건부독립성, CPDAG]
origin: commissioned
created: 2026-06-30
updated: 2026-06-30
builds_on: ["[[Causal Discovery]]"]
relates_to: ["[[Causal Markov Condition]]", "[[Faithfulness Condition]]"]
sources: []
---
# Constraint-based Causal Discovery

> 데이터에서 변수 간의 조건부 독립성 검정을 통해 인과 그래프의 뼈대를 구축하고, 방향을 제한하는 규칙들을 적용하여 Markov 동등성 클래스(CPDAG)를 식별하는 인과 발견 방법론.

제약 기반 인과 발견(Constraint-based Causal Discovery)은 변수들 사이의 통계적 독립 및 조건부 독립 관계를 일종의 '제약 조건(constraint)'으로 삼아 전체 인과 구조를 역추적하는 접근법이다. 이 패러다임은 데이터의 분포가 기저의 실제 인과 그래프와 통계적으로 일치한다는 가정인 [[Causal Markov Condition]]과 [[Faithfulness Condition]]에 근간을 둔다. 조건부 독립성 검정(Conditional Independence Test)을 통해 통계적 연관성을 정교하게 쪼개어 나가며, 인과 화살표의 유무와 그 방향을 결정하는 것이 핵심 절차이다.

대표적인 알고리즘으로는 **PC 알고리즘(Peter-Clark Algorithm)**과 측정되지 않은 교란 변수(latent confounder)가 존재할 수 있는 상황까지 다루는 **FCI 알고리즘(Fast Causal Inference)**이 있다. PC 알고리즘은 먼저 모든 변수가 연결된 완전 무방향 그래프(fully connected undirected graph)에서 시작한다. 이후 조건부 독립성 검정을 수행하여 독립인 변수 쌍 사이의 에지를 순차적으로 제거해 뼈대(skeleton)를 복원한다. 이때 조건부 집합(conditioning set)의 크기를 0개부터 시작해 점진적으로 늘려가며 불필요한 계산을 줄인다. 에지 제거가 완료되면, 서로 인접하지 않은 두 노드 $X$와 $Z$가 공통 인접 노드 $Y$를 공유하는 모든 트리플($X - Y - Z$)에 대해 v-구조($X \to Y \leftarrow Z$) 여부를 검사한다. 만약 $Y$가 $X$와 $Z$를 조건부 독립으로 만드는 분리 집합(separating set, sepset)에 포함되지 않는다면, $Y$를 충돌 노드(collider)로 판단하고 화살표를 $X \to Y \leftarrow Z$로 방향 지어 v-구조를 찾아낸다. 마지막으로 v-구조가 아닌 노드들에 대해 Meek 규칙(Meek rules)을 순차적으로 적용하여, 새로운 v-구조나 유향 순환(directed cycle)을 생성하지 않도록 에지의 방향을 결정해 나간다.

이 과정을 거쳐 도출되는 결과는 단일한 DAG가 아니라, 통계적으로 동일한 조건부 독립 관계를 공유하는 **Markov 동등성 클래스(Markov Equivalence Class)**를 나타내는 **CPDAG(Completed Partially Directed Acyclic Graph)**이다. CPDAG 내부에서 어떤 에지들은 방향이 결정되지만(유향 에지), 통계적 제약만으로는 방향을 알 수 없는 에지들은 무방향으로 남게 된다. 제약 기반 방법론은 대규모 변수 집합에 대해서도 비교적 빠르고 일관되게 참인 뼈대를 찾을 수 있다는 장점이 있으나, 독립성 검정의 오류가 그래프 전체로 전파되기 쉽고(error propagation), 표본 크기가 충분히 크지 않을 경우 검정력(power)이 저하되어 잘못된 그래프를 도출할 위험이 크다.

## 관계
- [[Causal Discovery]]의 주요 갈래 중 하나로, 점수 기반 방식과 달리 개별 조건부 독립성 검정 결과에 전적으로 의존한다.
- [[Causal Markov Condition]]은 그래프의 부모 노드들을 조건부로 했을 때 각 노드가 자신의 비후손(non-descendants)들과 조건부 독립이 된다는 제약을 제공한다.
- [[Faithfulness Condition]]은 데이터에서 관찰되는 모든 조건부 독립 관계가 오직 그래프의 구조(d-separation)에 의해서만 발생하며, 파라미터 간의 우연한 상쇄에 의해 발생하지 않는다는 가정으로, 제약 기반 알고리즘의 타당성을 지탱하는 핵심 기둥이다.

## 출처
- Spirtes, P., Glymour, C. N., & Scheines, R. (2000). *Causation, Prediction, and Search*. MIT Press.
