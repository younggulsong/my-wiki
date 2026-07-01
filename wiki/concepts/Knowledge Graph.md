---
type: concept
title: Knowledge Graph
aliases: [지식 그래프, KG, 엔티티 관계 그래프]
domain: [ai]
tags: [지식그래프, RAG, 그래프]
origin: commissioned
created: 2026-06-28
updated: 2026-06-30
builds_on: []
relates_to: ["[[Ontology]]", "[[Resource Description Framework]]", "[[Web Ontology Language]]", "[[Property Graph]]", "[[Knowledge Graph Embedding]]", "[[Graph Neural Network]]", "[[Graph RAG]]", "[[Entity Extraction]]", "[[Community Detection]]"]
sources: []
---
# Knowledge Graph

> 실세계의 엔티티들과 이들 사이의 다양한 관계를 노드와 엣지로 이루어진 그래프 구조로 정형화하여 표현한 지식 베이스.

Knowledge Graph는 개별 문서나 데이터베이스 테이블에 흩어져 있는 지식을 연결된 형태의 네트워크로 통합한다. 기존의 데이터베이스가 테이블 간의 관계(Join)를 쿼리 시점에 계산하는 반면, Knowledge Graph는 관계 자체를 일급 시민(First-class Citizen)으로 다루어 명시적으로 저장한다. 수학적으로 Knowledge Graph $KG$는 엔티티 집합 $\mathcal{E}$, 관계 집합 $\mathcal{R}$, 그리고 이들의 연결 정보인 삼중항(Triple) 집합 $\mathcal{T} \subseteq \mathcal{E} \times \mathcal{R} \times \mathcal{E}$의 삼조(Tuple)로 표현된다. 각 삼중항은 주어(Subject), 서술어(Predicate), 목적어(Object)로 구성되어 지식의 최소 단위를 형성한다.

지식을 그래프로 구조화하면 단순한 키워드 매칭을 넘어서는 고차원적 추론과 맥락 이해가 가능해진다. 예컨대 기계는 `DeepSeek R1 - uses - GRPO`와 `GRPO - builds_on - Policy Gradient`라는 연결 관계를 탐색하여 `DeepSeek R1`이 결국 `Policy Gradient` 계열의 알고리즘에 기반하고 있다는 사실을 직접적인 텍스트 언급 없이도 추론할 수.있다. 이와 같은 특성은 정보 검색, 질의응답 시스템, 그리고 거대 언어 모델의 신뢰성을 높이기 위한 외부 지식 주입 도구인 [[Graph RAG]]의 핵심 기반이 된다.

Knowledge Graph를 구축하고 관리하는 표준적인 접근법은 크게 두 가지 갈래로 나뉜다. 하나는 W3C가 제안한 시맨틱 웹 표준 체계로, [[Resource Description Framework]]를 통해 전역 식별자(URI) 기반의 그래프를 빌드하고 [[Ontology]] 및 [[Web Ontology Language]]를 활용해 도메인의 개념 체계와 제약 조건을 정의하는 방식이다. 다른 하나는 데이터의 직관적 관리와 빠른 탐색을 지향하는 [[Property Graph]] 모델로, 노드와 엣지 자체에 키-값 쌍의 속성(Property)을 주입할 수 있어 대규모 트랜잭션 중심의 기업형 그래프 데이터베이스에서 널리 활용된다.

현대의 머신러닝 연구에서는 이렇게 구축된 이산적인 기호 지식을 연속적인 벡터 공간으로 투영하는 [[Knowledge Graph Embedding]] 기술이나, 그래프 구조의 전파 메커니즘을 학습 모형으로 내재화하는 [[Graph Neural Network]]를 결합하여 지식 그래프 내의 누락된 관계를 예측하고 새로운 지식을 발굴하는 방향으로 진화하고 있다.

## 관계
- [[Ontology]]는 Knowledge Graph가 담을 수 있는 엔티티의 범주와 허용 가능한 관계 스키마를 논리적으로 규정한다.
- [[Resource Description Framework]]는 Knowledge Graph의 지식을 삼중항 형식으로 상호 연결하고 배포하기 위한 표준 명세이다.
- [[Web Ontology Language]]는 지식 그래프 상에서 논리적 추론(Reasoning)을 통해 명시적으로 정의되지 않은 새로운 사실을 도출하는 도구이다.
- [[Property Graph]]는 속성을 노드와 엣지에 부여함으로써 지식 그래프를 상용 그래프 DB 상에 실용적으로 구현하는 대안적 모델이다.
- [[Knowledge Graph Embedding]]은 기호화된 Knowledge Graph를 저차원 밀밀 벡터로 매핑하여 통계적 기계 학습을 수행한다.
- [[Graph Neural Network]]는 지식 그래프의 구조 정보와 노드/엣지의 피처를 신경망 연산으로 집계하여 노드 분류나 링크 예측을 수행한다.
- [[Graph RAG]]는 텍스트 문서군으로부터 지식 그래프를 추출한 뒤, 검색기와 언어 모델을 결합하여 맥락이 강화된 정밀한 답변을 생성하는 아키텍처이다.
- [[Entity Extraction]]과 [[Community Detection]]은 텍스트 데이터로부터 Knowledge Graph를 구축하고 대단위 구조를 군집화하여 분석하는 주요 방법론이다.

## 출처
- Hogan, A., et al. (2021). "Knowledge Graphs." *ACM Computing Surveys (CSUR)*, 54(4), 1-37.
- Edge, M., et al. (2024). "From Local to Global: A Graph RAG Approach to Query-Focused Summarization." *arXiv preprint arXiv:2404.16130*.
