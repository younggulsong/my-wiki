---
type: concept
title: Property Graph
aliases: [속성 그래프]
domain: [ai]
tags: [그래프데이터베이스, PropertyGraph, 그래프]
origin: commissioned
created: 2026-06-30
updated: 2026-06-30
builds_on: []
relates_to: ["[[Knowledge Graph]]", "[[Resource Description Framework]]"]
sources: []
---
# Property Graph

> 노드(정점)와 엣지(간선)에 임의의 키-값(Key-Value) 속성(Property)을 부여할 수 있으며, 각 구성 요소에 유형을 구분하는 라벨을 지정하는 유향 멀티그래프 데이터 모델.

Property Graph는 현대적 그래프 데이터베이스(예: Neo4j, Amazon Neptune 등)와 기업용 지식 관리 솔루션에서 널리 활용되는 실용적인 그래프 모델이다. 이 모델은 크게 네 가지 기본 요소로 규정된다. 첫째, 도메인의 대상(엔티티)을 의미하는 노드(Node), 둘째, 노드들의 직접적인 연결이자 방향성이 명시된 유향 간선인 엣지(Edge), 셋째, 노드와 엣지의 역할을 범주화해 필터링을 돕는 라벨(Label), 넷째, 노드와 엣지의 세부 정보를 저장하는 키-값 쌍 형태의 속성(Property)이다. 관계형 데이터베이스의 외래키 조인과 달리, 엣지 자체가 속성 정보를 직접 포함하고 노드를 직접 연결하기 때문에 다차원 네트워크 탐색이 극도로 빠르게 처리된다.

Property Graph의 최대 강점은 엣지(관계) 자체에 속성을 부여할 수 있는 유연함에 있다. 예컨대 'A가 B라는 회사에 근무한다'는 사실을 정의할 때, 단순 관계 선언을 넘어 `since: 2021`이나 `role: Team Lead`와 같은 세부적인 관계 메타데이터를 엣지에 직접 기록할 수 있다. 이는 [[Resource Description Framework]](RDF) 모델이 관계에 추가적인 정보를 부여하기 위해 삼중항 자체를 다시 노드화하는 중화(Reification) 과정을 필요로 하는 것에 비해 훨씬 직관적이고 가볍다.

다만 시맨틱 웹의 표준 계열인 RDF 모델과 비교했을 때 Property Graph는 명확한 트레이드오프가 존재한다. RDF는 글로벌 표준 네임스페이스(URI)와 [[Web Ontology Language]](OWL) 기반의 엄격한 자동 추론 환경을 기본 탑재하고 있어 분산 이종 데이터의 자동 연동에 특화되어 있다. 반면 Property Graph는 단일 도메인 또는 한정된 서비스 내부에서의 깊은 경로 탐색, 복잡한 인덱싱, 빠른 속도의 트랜잭션 처리에 최적화되어 있으며 쿼리 언어(예: Cypher, Gremlin)를 통해 데이터 흐름을 직관적으로 조율한다.

| 비교 항목 | RDF (Resource Description Framework) | Property Graph |
| :--- | :--- | :--- |
| **기본 모델** | 주어-서술어-목적어의 삼중항 (Statement-based) | 노드, 엣지, 프로퍼티, 라벨 (Attribute-based) |
| **식별자 체계** | 전역적 고유 식별자 (URI/IRI) | 내부 데이터베이스 관리용 로컬 식별자 |
| **관계 메타데이터** | 삼중항 재구조화(Reification)를 필요로 하여 다소 복잡함 | 엣지에 키-값 속성을 직접 내장하여 매우 단순함 |
| **논리 추론** | 온톨로지(OWL/RDFS) 기반의 자동 연동 추론 지원 | 기본 미지원 (쿼리 논리 또는 외부 알고리즘 활용) |
| **주요 사용처** | 공공 데이터 개방, 글로벌 온톨로지 연동, 연합 검색 | 추천 엔진, 사기 거래 탐지, 내부 IT 계통 영향 분석 |

## 관계
- [[Knowledge Graph]]는 지식의 정밀한 모델링 목적에 맞춰 RDF 기반의 시맨틱 네트워크나 Property Graph 기반의 고속 탐색 인프라 중 하나를 선택적으로 취해 구현된다.
- [[Resource Description Framework]]는 Property Graph의 실용적인 속성 모델과 끊임없이 비교 및 상호 변환되며, 최근에는 RDF-star 표준 등을 통해 Property Graph의 엣지 속성 장점을 흡수하려 하고 있다.

## 출처
- Robinson, I., Webber, J., & Eifrem, E. (2015). *Graph Databases: New Opportunities for Connected Data*. O'Reilly Media, Inc.
- Angles, R. (2018). "The property graph database model." *Proceedings of the 12th International Conference on Advances in Databases, Knowledge, and Data Applications*, 20-25.
