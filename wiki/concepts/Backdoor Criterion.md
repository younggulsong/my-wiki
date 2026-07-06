---
type: concept
title: Backdoor Criterion
aliases: [역문 기준, 백도어 기준]
domain: [statistics, ai]
tags: [인과관계, Pearl, DAG, 백도어]
origin: commissioned
created: 2026-06-30
updated: 2026-06-30
builds_on: ["[[Structural Causal Model]]"]
relates_to: ["[[Confounder]]", "[[Do-Calculus]]", "[[Frontdoor Criterion]]", "[[Causal Effect Estimation]]"]
---
# Backdoor Criterion

> 인과 그래프(DAG)에서 원인 변수 $X$와 결과 변수 $Y$ 사이에 존재하는 비인과적 연관성(교란 경로)을 차단하여, 개입 효과를 관찰 데이터의 조건부 확률 분포로 식별하기 위한 통제 변수군 $Z$의 선정 조건.

백도어 기준(Backdoor Criterion)은 Judea Pearl의 [[Structural Causal Model|구조적 인과 모델(SCM)]] 체계에서 관찰 데이터를 바탕으로 인과 효과를 식별하기 위한 가장 기본적이면서도 강력한 그래픽 조건이다. 처치 변수 $X$에서 결과 변수 $Y$로 향하는 직접적인 유향 경로(Directed Path) 외에, $X$의 배후(Backdoor)로부터 출발하여 $Y$로 흘러 들어가는 비인과적 경로인 '역문 경로(Backdoor Path)'를 완벽하게 차단할 수 있는 통제 변수 집합 $Z$를 찾기 위한 규칙을 제공한다. 역문 경로는 흔히 두 변수에 동시에 원인을 제공하는 공통 원인인 [[Confounder|교란 변수(Confounder)]]에 의해 발생하며, 이를 통제하지 않으면 인과 관계가 왜곡된다.

구체적으로, 인과 그래프 $G$ 상에서 변수 쌍 $(X, Y)$에 대해 다음 두 가지 조건을 만족하는 변수 집합 $Z$는 백도어 기준을 충족한다고 정의된다.

1. **후손 변수 포함 금지**: $Z$에 속한 어떤 변수도 $X$의 후손(Descendant) 노드가 아니어야 한다.
2. **역문 경로 차단**: $Z$는 $X$로 들어오는 화살표(즉, $X \leftarrow \cdots$)로 시작하여 $Y$에 도달하는 모든 경로(Backdoor Path)를 차단(d-separate)해야 한다.

여기서 첫 번째 조건은 처치의 매개 변수나 결과 변수의 후손을 잘못 통제함으로써 진정한 인과 효과가 지워지거나, 통제하면 도리어 새로운 편향이 생기는 충돌(Collider) 편향을 원천 방지하기 위함이다. 두 번째 조건은 변수 집합 $Z$로 조건부화했을 때 $X$와 $Y$ 사이의 원치 않는 공통 원인에 의한 가짜 상관관계를 완전히 흡수하여 없애는 것을 보장한다.

만약 변수 집합 $Z$가 $(X, Y)$에 대해 백도어 기준을 충족한다면, 개입에 의한 확률 분포인 $P(Y \mid do(X=x))$는 다음과 같이 일반적인 관찰 데이터의 확률 분포인 $P(Y \mid X, Z)$와 $P(Z)$의 결합으로 유도할 수 있는 백도어 조정(Backdoor Adjustment) 공식을 가진다.

$$P(Y \mid do(X=x)) = \sum_{z} P(Y \mid X=x, Z=z) P(Z=z)$$

이 공식은 개입 행동을 명시하는 $do$-연산자가 사라진 완전한 관찰 분포의 형태를 띠므로, 무작위 대조 실험(RCT)을 실제로 진행하지 않고도 과거의 축적된 관찰 데이터만을 활용하여 순수한 인과 효과를 계산할 수 있게 한다. 이는 통계학에서 공변량 보정을 통한 편향 차단 기법을 그래프 이론으로 완벽하게 수식화하여 일반화한 형태이다.

## 관계
- [[Structural Causal Model]]은 백도어 기준을 검증할 수 있는 인과 그래프(DAG) 구조를 명시하는 논리적 뼈대다.
- [[Confounder]]는 백도어 경로를 유발하는 공통 원인 변수로, 백도어 기준을 만족하려면 반드시 차단(통제)되어야 하는 핵심 대상이다.
- [[Frontdoor Criterion]]은 백도어 기준을 만족하는 통제 변수군이 관찰되지 않는 경우에 매개 변수를 대신 활용하여 효과를 식별하는 대안적 방법이다.
- [[Do-Calculus]]의 제2법칙(동작과 관찰의 교환 가능성)은 백도어 조정을 성립시키는 수학적 대수 구조를 직접 뒷받침한다.

## 출처
- [[(2025) Causal Inference with Large Language Model — A Survey]]
