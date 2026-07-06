---
type: concept
title: Structural Causal Model
aliases: [SCM, 구조적 인과 모델, 구조 인과 모형, structural equations]
domain: [ai, statistics]
tags: [인과관계, Pearl, DAG, 구조 방정식]
origin: commissioned
created: 2026-06-29
updated: 2026-06-30
builds_on: ["[[Causal Markov Condition]]"]
relates_to: ["[[Causal Inference]]", "[[Ladder of Causation]]", "[[Causal Discovery]]", "[[Causal Effect Estimation]]", "[[Faithfulness Condition]]", "[[Confounder]]", "[[Collider]]", "[[Mediator]]"]
sources: ["[[(2025) Causal Inference with Large Language Model — A Survey]]"]
---
# Structural Causal Model

> Judea Pearl이 제안한 인과 관계 표현 프레임워크로, 시스템 내부의 인과적 구조를 내생 변수, 외생 변수, 그리고 이들 간의 구조 방정식들의 트리플 $(U, V, F)$로 형식화하여 표현한 수학적 모델.

구조적 인과 모델(SCM)은 어떤 시스템 안에서 변수들이 서로 어떻게 인과적으로 영향을 주고받는지를 엄밀하게 정의하기 위해 세 가지 요소로 구성된다. 첫째, $U$는 시스템 외부에서 결정되어 주어지는 외생 변수(exogenous variables)들의 집합으로, 모델 내의 다른 변수들에 의해 결정되지 않으며 대개 관찰되지 않는 에러나 배경 요인을 나타낸다. 둘째, $V$는 시스템 내부에서 다른 변수들에 의해 결정되는 내생 변수(endogenous variables)들의 집합으로, 실제 우리가 관심 있게 분석하고자 하는 관찰 가능한 요인들이다. 셋째, $F$는 각 내생 변수 $V_i \in V$에 대해 그 값을 결정하는 함수들의 집합이며, 다음과 같은 구조 방정식(structural equations)의 형태로 표현된다.

$$V_i = f_i(\text{pa}_i, U_i)$$

여기서 $\text{pa}_i \subseteq V \setminus \{V_i\}$는 변수 $V_i$의 직접적인 원인이 되는 부모 노드들의 집합이고, $U_i \subseteq U$는 해당 함수에 작용하는 외생 노이즈 변수다. 이러한 구조 방정식의 가장 중요한 특징은 물리 법칙과 유사하게 비대칭적(asymmetric)이라는 점이다. 즉, $Y = aX + U$라는 방정식은 $X$가 $Y$의 원인임을 의미하며, 대수적으로 $X = (Y - U)/a$로 이항하여 정리하더라도 $Y$가 $X$의 원인이 됨을 뜻하지 않는다. 이 비대칭성 덕분에 SCM은 단순한 연관성을 넘어 실제 개입의 효과를 명확히 정의할 수 있다.

각 SCM은 자연스럽게 방향 비순환 그래프(DAG, Directed Acyclic Graph) 형태의 인과 그래프를 유도한다. 이 그래프에서 노드는 내생 변수 $V$를 나타내고, 한 노드에서 다른 노드로 향하는 화살표는 직접적인 인과 경로를 지칭한다. SCM 상의 확률적 독립성과 그래프 상의 기하학적 연결성은 [[Causal Markov Condition]]과 [[Faithfulness Condition]]이라는 두 가지 핵심 가정을 통해 연결된다. 이 가정들을 바탕으로, SCM은 특정 변수의 값을 강제로 고정하는 do-연산자($do(X=x)$)를 통해 개입(intervention)을 대수적으로 정의하며, 그래프의 구조적 단절 여부를 판단하는 d-separation 규칙을 활용해 [[Confounder]](교란요인)를 통제하기 위한 백도어 기준(backdoor criterion)을 판별한다. 또한 이미 관찰된 데이터와 상충하는 가상의 시나리오를 시뮬레이션함으로써 개인 수준의 반사실적 추론(counterfactual reasoning)까지 수행할 수 있는 수학적 토대를 제공한다.

## 관계
- [[Ladder of Causation]]은 SCM의 수학적 도구를 바탕으로 연관, 개입, 반사실이라는 인과 추론의 세 단계를 정립한다.
- [[Causal Markov Condition]]은 SCM에 의해 유도된 DAG 상의 부모 노드가 주어졌을 때 비후손 노드들과 조건부 독립이 된다는 가정으로, 그래프 구조와 확률 분포를 연결하는 일차적 토대다.
- [[Faithfulness Condition]]은 데이터 내의 조건부 독립성이 오직 DAG의 구조(d-separation)에 의해서만 유도된다는 가정으로, SCM에서 인과 경로의 효과가 우연히 정확히 상쇄되는 상황을 배제한다.
- [[Confounder]]는 SCM 그래프 상에서 두 변수에 동시에 화살표를 보내는 분기(fork) 구조로 나타나며, 백도어 경로를 형성하므로 통제가 요구된다.
- [[Collider]]는 두 화살표가 모여 부딪치는 구조($X \rightarrow C \leftarrow Y$)로, d-separation에 의해 평소에는 경로가 막혀 있으나 조건부화(통제)하면 경로가 열려 인위적인 상관관계가 발생하는 특성을 지닌다.
- [[Mediator]]는 원인과 결과 사이를 잇는 중간 경로($X \rightarrow M \rightarrow Y$)를 형성하며, SCM 상에서 직접 효과와 간접 효과의 분리 분석을 가능하게 한다.

## 출처
- [[(2025) Causal Inference with Large Language Model — A Survey]]
