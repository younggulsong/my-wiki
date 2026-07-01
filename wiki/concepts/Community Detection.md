---
type: concept
title: Community Detection
aliases: [커뮤니티 탐지, 그래프 군집화, Leiden Algorithm, Louvain Algorithm]
domain: [ai]
tags: [그래프, RAG, 지식그래프]
origin: commissioned
created: 2026-06-30
updated: 2026-06-30
builds_on: ["[[Knowledge Graph]]"]
relates_to: ["[[Graph RAG]]", "[[Link Prediction]]", "[[Causal Knowledge Graph]]"]
sources: []
---
# Community Detection

> 그래프 구조를 분석하여 내부의 노드들 간 연결은 조밀하고, 서로 다른 군집 간의 연결은 상대적으로 희소한 부분 그래프(Subgraph)들의 집합을 식별하는 알고리즘적 기법.

Community Detection은 거대하고 복잡한 네트워크 구조에서 거시적인 위상학적 패턴을 도출하는 핵심 그래프 알고리즘이다. 지식 그래프를 포함한 대규모 그래프 데이터는 전체 구조를 한눈에 파악하기 어렵기 때문에, 노드들의 연결 밀도를 기반으로 의미 있는 하위 그룹인 '커뮤니티'를 나누는 작업이 필수적이다. 수학적으로 많은 Community Detection 알고리즘은 네트워크의 분할이 무작위 분할에 비해 얼마나 조밀하게 이루어졌는지를 측정하는 지표인 모듈성(Modularity, $Q$)을 극대화하는 방향으로 설계된다. 대표적인 휴리스틱 방법론인 Louvain 알고리즘은 각 노드를 독립된 커뮤니티로 시작해 인접 노드와 병합했을 때 모듈성 증가량이 최대가 되는 방향으로 지역적(Local) 병합을 반복하고, 이를 다시 거대 노드로 축소하여 계층을 쌓아 올리는 방식을 취한다.

최근에는 Louvain 알고리즘이 모듈성 탐색 과정에서 중간 단계에 연결성이 끊어지거나 위상적으로 무의미한 커뮤니티를 발견하는 한계(단절 커뮤니티 문제)를 극복하기 위해 Leiden 알고리즘이 널리 채택되고 있다. Leiden 알고리즘은 커뮤니티 병합 단계와 네트워크 축소 단계 사이에 노드 재배치(Refinement) 단계를 추가하여, 추출된 커뮤니티 내부가 실제로 조밀하게 연결되도록 보장한다. 이와 같은 커뮤니티 탐지 기술은 [[Graph RAG]] 패러다임에서 전역적 요약(Global Summarization)을 가능하게 하는 뼈대가 된다. 지식 그래프 전체를 계층적 커뮤니티로 분할한 뒤, 각 커뮤니티에 속한 노드와 엣지의 관계적 서사를 LLM이 미리 요약 보고서로 생성해 두는 방식이다.

더 나아가 인과 추론 분야에서는 Community Detection이 변수 집합 사이의 잠재적 교란 요인(Confounder) 무리를 식별하거나, 복잡한 인과 시스템을 더 단순한 상위 개념으로 묶는 [[Causal Abstraction on Graphs]]의 실용적 도구로 활용된다. 고차원의 개별 사건들을 밀접하게 상호작용하는 물리적 군집 단위로 묶어 분석함으로써, 다수의 매개 변수나 교란 변수를 통제 가능한 수준의 거시적 변수로 추상화할 수 있기 때문이다.

## 관계
- [[Knowledge Graph]]의 조밀한 부분들을 위상학적으로 묶어 의미론적 컨텍스트 장(Semantic Context Field)을 형성한다.
- [[Graph RAG]]에서 글로벌 질의(Global Query)에 대답하기 위해 지식 그래프를 다중 레벨의 요약 리포트 단위로 구획하는 데 활용된다.
- [[Causal Knowledge Graph]] 상에서 고차원 인과 변수들을 기능적으로 연관된 하위 도메인으로 범주화하여 인과 추론 계산의 복잡도를 낮추는 통로를 제공한다.
- [[Link Prediction]]과 연동하여 동일 커뮤니티 내의 유실된 관계를 높은 확률로 예측하는 사전 확률 분포로 기능할 수 있다.

## 출처
- Traag, V. A., Waltman, L., & van Eck, N. J. (2019). "From Louvain to Leiden: guaranteeing well-connected communities". Scientific reports.
- Edge, D. et al. (2024). "From Local to Global: A Graph RAG Approach to Query-Focused Summarization".
