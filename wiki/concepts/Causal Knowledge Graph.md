---
type: concept
title: Causal Knowledge Graph
aliases: [인과 지식 그래프, CKG]
domain: [ai]
tags: [인과추론, 지식그래프]
origin: commissioned
created: 2026-06-30
updated: 2026-06-30
builds_on: ["[[Causal Inference]]", "[[Knowledge Graph]]"]
relates_to: ["[[Causal Reasoning over Knowledge Graphs]]", "[[Causal Graph Neural Network]]", "[[Causal Abstraction on Graphs]]", "[[Explainable AI using Causal KGs]]"]
---
# Causal Knowledge Graph

> 노드가 사건이나 변수를 나타내고, 엣지가 단순한 의미적 연관성(Semantic Association)을 넘어 방향성을 가진 인과적 영향력(Causal Relationship)과 그 메커니즘을 표현하는 특화된 지식 그래프 구조.

Causal Knowledge Graph는 인공지능이 세계를 단순한 상관관계의 집합이 아닌 인과적 법칙에 따라 역동적으로 파악하도록 돕는 차세대 지식 표상 체계이다. 전통적인 [[Knowledge Graph]]는 `(A, IsAssociatedWith, B)`나 `(A, IsPartof, B)`와 같이 주어-술어-목적어 형식의 삼중항(Triple)을 통해 개념적이고 정적인 지식을 정리하는 데 집중해 왔다. 그러나 이러한 연관 정보만으로는 한 변수를 변화시켰을 때 다른 변수에 어떤 변화가 촉발되는지 예측하는 개입(Intervention)이나, 일어나지 않은 과거의 대안 시나리오를 가설화하는 반사실적 추론(Counterfactual Reasoning)을 실행할 수 없다.

Causal Knowledge Graph는 유방향 아사이클릭 그래프(Directed Acyclic Graph, DAG) 구조 위에 주디아 펄(Judea Pearl)의 구조적 인과 모형(Structural Causal Model, SCM) 프레임워크를 투영하여 이 한계를 보완한다. 이 그래프 구조 상에서 각 엣지는 원인 변수 $X$에서 결과 변수 $Y$로 향하는 물리적인 영향력의 흐름을 나타내며, 엣지 자체에는 단순 지향성뿐만 아니라 인과 효과의 가중치, 확률적 전이 행렬, 혹은 변수 간의 비선형 함수 관계식($Y = f(X, U)$)과 같은 정량적 메커니즘 정보가 명시적으로 또는 매개변수 형태로 결합된다. 이에 따라 단순한 상관 데이터에서 흔히 드러나는 허위 상관(Spurious Correlation)이나 교란 변수(Confounder)를 수학적으로 배제하고 고유한 인과 효과를 온전히 고립시켜 추정할 수 있게 된다.

이러한 Causal Knowledge Graph를 대규모로 구축하는 데는 여러 한계가 존재한다. 실제 데이터 분석을 통해 인과 방향을 찾는 전통적인 인과 발견(Causal Discovery) 알고리즘은 변수의 개수가 늘어남에 따라 계산 복잡도가 지수적으로 늘어나며 데이터 상에 보이지 않는 잠재 공동 원인(Hidden Confounders)에 취약하다. 이를 해결하기 위해 최근 연구에서는 LLM의 방대한 상식과 텍스트 이해도를 Prior로 주입해 대략적인 인과 DAG를 구성하게 한 후, 실제 구조화된 필드 데이터를 통해 엣지의 유무와 가중치를 정밀 검증 및 미세 조정하는 하이브리드 접근법이 제시되고 있다.

## 관계
- [[Knowledge Graph]]의 구조적 토폴로지를 공유하되, 관계 엣지의 의미적 규격을 엄격한 인과적 작용성으로 재정의한다.
- [[Causal Reasoning over Knowledge Graphs]]의 연산 대상이 되는 데이터 구조 체계 역할을 한다.
- [[Causal Graph Neural Network]]는 Causal Knowledge Graph의 유방향 구조와 물리적 인과 역학 정보를 직접 메시지 패싱 연산에 활용한다.
- [[Explainable AI using Causal KGs]]의 기반 모델로 작동하여, 신경망 의사결정의 중간 논리를 인과 전파 경로로 환원하여 인간에게 설명할 수 있게 돕는다.

## 출처
- Pearl, J. (2009). "Causality: Models, Reasoning, and Inference". Cambridge University Press.
- Zuberi, S. et al. (2022). "Causal Knowledge Graphs: A Survey". arXiv preprint.
