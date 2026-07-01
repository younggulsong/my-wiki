---
type: concept
title: Ontology
aliases: [온톨로지]
domain: [ai]
tags: [지식표현, 시맨틱웹, 온톨로지]
origin: commissioned
created: 2026-06-30
updated: 2026-06-30
builds_on: []
relates_to: ["[[Knowledge Graph]]"]
sources: []
---
# Ontology

> 특정 도메인의 지식 영역을 구성하는 개념(Class), 개념 간의 관계(Property), 개체(Individual), 그리고 이들이 준수해야 하는 논리적 제약 조건(Axiom)을 정형적으로 정의한 지식 명세서.

온톨로지는 지식공학에서 특정 도메인의 개념 체계를 컴퓨터가 이해하고 추론할 수 있는 형식으로 추상화하는 핵심 도구이다. 단순히 명칭이나 단어의 목록을 정의하는 어휘집(Vocabulary)이나 분류 체계(Taxonomy) 수준을 넘어, 개념 사이의 관계 규칙과 논리적 의미(Semantics)까지 엄격하게 규정한다. 온톨로지는 크게 범주와 개념을 나타내는 클래스(Class), 클래스 간의 관계나 특성을 정의하는 프로퍼티(Property), 그리고 구체적인 사실 세계를 구성하는 개체인 인디비주얼(Individual)로 구조화된다. 여기에 공리(Axiom)라 불리는 논리 법칙들을 더해 데이터가 모순되지 않고 일관성을 유지할 수 있도록 보장한다.

[[Knowledge Graph]] 연구에서 온톨로지는 그래프 데이터의 스키마(Schema) 혹은 의미적 설계도 역할을 담당한다. 온톨로지가 없다면 지식 그래프는 노드와 엣지의 일관되지 않은 나열에 불과하겠지만, 온톨로지를 정의함으로써 어떤 유형의 엔티티가 어떤 관계를 맺을 수 있는지 명확한 제약 조건이 부여된다. 예를 들어 '사람' 클래스와 '회사' 클래스를 정의한 뒤, '고용하다'라는 프로퍼티의 도메인(Domain)을 '회사', 레인지(Range)를 '사람'으로 제한하는 식이다. 이러한 정형적 제한은 외부 데이터 소스를 하나로 병합하는 시맨틱 상호운용성(Semantic Interoperability)을 제공하는 핵심 요인이 된다.

웹 환경에서 기계가 해석할 수 있는 분산형 온톨로지를 구현하기 위해, W3C는 [[Resource Description Framework]] 스키마(RDFS)와 보다 풍부한 표현력을 지원하는 [[Web Ontology Language]] 표준을 제정하였다. 이 표준 문서들을 기반으로 작성된 온톨로지는 자동화된 추론 엔진(Reasoner)을 거치면서 명시적으로 입력되지 않은 지식을 연역적으로 도출해 낼 수 있다. 예컨대 'A는 B의 자식이다'와 'B는 C의 형제다'라는 인스턴스가 존재할 때, 온톨로지에 정의된 친족 관계 규칙에 따라 'A의 삼촌은 C이다'라는 새로운 노드 연결을 그래프 상에 자율적으로 복원하고 채워 넣을 수 있다.

## 관계
- [[Knowledge Graph]]는 실생활의 풍부한 인스턴스 데이터를 온톨로지가 규정하는 의미적 뼈대(스키마) 위에 쌓아 올려 완성된다.
- [[Resource Description Framework]]는 온톨로지의 메타데이터와 관계 구조를 주어-서술어-목적어의 삼중항 모델로 매핑하여 웹 상에 기술한다.
- [[Web Ontology Language]]는 온톨로지의 고도화된 논리적 추론 및 제약 조건을 명시할 수 있도록 지원하는 표준 언어다.

## 출처
- Gruber, T. R. (1993). "A translation approach to portable ontology specifications." *Knowledge Acquisition*, 5(2), 199-220.
- Noy, N. F., & McGuinness, D. L. (2001). "Ontology development 101: A guide to creating your first ontology." *Stanford Knowledge Systems Laboratory Technical Report*.
