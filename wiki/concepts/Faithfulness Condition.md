---
type: concept
title: Faithfulness Condition
aliases: [충실성 가정, Faithfulness Assumption, Invariance Condition]
domain: [statistics, ai]
tags: [인과관계, 확률모델, DAG]
origin: commissioned
created: 2026-06-30
updated: 2026-06-30
builds_on: ["[[Causal Markov Condition]]"]
relates_to: ["[[Structural Causal Model]]", "[[Causal Inference]]"]
sources: ["[[(2025) Causal Inference with Large Language Model — A Survey]]"]
---
# Faithfulness Condition

> 인과 그래프(DAG)와 데이터의 확률 분포 간의 정합성을 규정하는 가정으로, 관찰 데이터 분포에서 나타나는 모든 조건부 독립성(conditional independence)이 우연한 상쇄 효과가 아니라 오직 인과 그래프 상의 d-separation(인과적 단절)에 의해서만 발생하는 현상이라고 전제하는 가정.

충실성 가정은 통계적 독립성 정보만을 활용해 기저의 기하학적 인과 그래프를 복원하고자 할 때 없어서는 안 될 핵심적인 가정이다. 이 가정이 성립할 때, 확률 분포 상의 조건부 독립 관계는 그래프의 d-separation 관계와 일대일 대응을 이루게 된다. 즉, 변수 $X$와 $Y$가 $Z$가 주어졌을 때 조건부 독립이라면, 그래프 상에서도 $X$와 $Y$ 사이의 모든 인과적 경로는 $Z$에 의해 차단(d-separated)되어 있어야 한다.

$$\text{If } X \perp_P Y \mid Z \text{ is true, then } X \perp_G Y \mid Z \text{ is also true.}$$

만약 충실성 가정이 깨지는 상황(unfaithfulness)이 발생한다면, 실제로는 두 변수 사이에 강한 인과 관계가 존재함에도 불구하고 통계적으로는 마치 서로 완벽하게 독립인 것처럼 관찰되어 인과 분석에 치명적인 오류를 범하게 된다. 이러한 미충실성은 여러 개의 인과적 경로를 따라 흐르는 상반된 인과 효과들이 정확하게 비례하여 상쇄될 때 일어난다. 가장 클래식한 예시로, 어떤 약물 $X$가 질병 $Y$의 치유율을 높이는 직접적인 효과(직접 효과 $> 0$)가 있는 동시에, 그 약물이 심각한 호르몬 부작용 $Z$를 유발하여 완치율을 떨어뜨리는 간접적인 효과(간접 효과 $< 0$)도 가지고 있다고 해보자.

$$X \rightarrow Y \quad \text{and} \quad X \rightarrow Z \rightarrow Y$$

만약 이 약물의 직접 치료 효과와 호르몬 부작용에 따른 간접 방해 효과의 크기가 소수점 아래 자리까지 완벽하게 일치하여 서로를 상쇄시킨다면, 전체 데이터 상에서 약물 복용 여부 $X$와 완치율 $Y$는 통계적으로 완전히 독립인 것으로 계산된다. 이로 인해 인과 그래프 상에서는 엄연히 연결선이 있음에도 불구하고, 데이터 분석을 통해서는 $X$와 $Y$ 사이에 아무런 인과 관계가 없다는 잘못된 판정을 내리게 된다.

다행히 현실 세계의 모수 공간(parameter space)에서 이처럼 여러 경로의 계수들이 소수점 끝자리까지 절묘하게 일치해 제로(0)로 상쇄될 확률은 수학적으로 측도 0(measure zero)에 가깝다. 따라서 대부분의 인과 탐색 방법론에서는 이 충실성 가정이 타당하게 성립한다고 보고 이를 기본 전제로 삼는다. [[Causal Markov Condition]]이 그래프 구조로부터 확률적 독립성을 이끌어내는 정방향의 흐름이라면, 충실성 조건은 역으로 데이터에서 관찰한 통계적 독립성을 활용해 그래프 구조를 재현하는 역방향의 흐름을 보장함으로써, 인과 관계를 추론하고 그래프를 탐색하는 통계적 근거를 뒷받침한다.

## 관계
- [[Causal Markov Condition]]의 완벽한 짝(converse) 역할을 하는 가정이며, 두 가정이 동시에 충족되어야만 통계적 독립성과 그래프의 기하학적 차단(d-separation)이 상호 필요충분조건이 된다.
- [[Structural Causal Model]]의 모형 식별성(identifiability)과 구조 학습에 매우 중요하며, 이를 통해 선형 구조 방정식의 모수들이 인위적으로 0이 되어 경로가 숨겨지는 상황을 배제한다.
- 데이터에서 인과 그래프 구조를 학습하는 [[Causal Discovery]] 알고리즘(예: PC Algorithm, FCI Algorithm)은 이 가정이 주는 조건부 독립성 판별 기준에 100% 의지한다.
- [[Causal Inference]]에서 관찰 데이터를 바탕으로 개입의 효과를 추정하고 반사실을 논증할 수 있는 통계적 신뢰성의 범위를 한계 짓는 선제적 제약이다.

## 출처
- [[(2025) Causal Inference with Large Language Model — A Survey]]
