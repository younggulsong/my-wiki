---
type: concept
title: Web Ontology Language
aliases: [OWL]
domain: [ai]
tags: [시맨틱웹, OWL, 온톨로지, 지식표현]
origin: commissioned
created: 2026-06-30
updated: 2026-06-30
builds_on: ["[[Ontology]]", "[[Resource Description Framework]]"]
relates_to: ["[[SPARQL]]", "[[Knowledge Graph]]"]
sources: []
---
# Web Ontology Language

> Resource Description Framework의 어휘적 한계를 넘어, 복잡한 클래스 관계와 프로퍼티 제약 조건을 서술 논리(Description Logic)에 기반하여 정형화하기 위해 제정된 W3C 표준 온톨로지 언어.

Web Ontology Language(OWL)는 단순한 데이터 연결 체계인 [[Resource Description Framework]] 스키마(RDFS)보다 한 단계 진보한 의미론적 표현 능력을 웹 문서에 부여한다. RDFS가 단순히 클래스 계층 구조나 프로퍼티의 도메인/레인지 수준만 정의할 수 있다면, OWL은 기하학적인 논리 관계를 엄밀하게 표명할 수 있다. 예를 들어 두 클래스가 서로 겹치지 않음을 선언하는 서리 배제(`disjointWith`), 한 프로퍼티의 역관계(`inverseOf`), 추이적 성격(`TransitiveProperty`), 대칭성(`SymmetricProperty`) 등을 수학적 서술 논리에 입각하여 공식화한다.

OWL의 구조는 의미적 표현력과 계산적 복잡성 사이의 타협점에 따라 여러 서브 언어(OWL Lite, OWL DL, OWL Full) 혹은 프로파일(OWL 2 EL, QL, RL)로 구분된다. 실무에서 가장 핵심이 되는 부분은 OWL DL로, 추론 시 반드시 계산의 종료를 보장(Decidability)하도록 수학적 논리 형식을 제한한 규격이다. 이를 바탕으로 구축된 온톨로지는 HermiT나 Pellet 같은 자동화된 추론 엔진(Reasoner)을 적용하여 복잡하게 설계된 지식 모델 내의 모순점(Inconsistency)을 신속하게 식별하고, 상속 계층의 불일치를 바로잡아 지식의 구조적 건전성을 검증할 수 있다.

또한 OWL은 개체 수준의 식별 통합을 지원하는 강력한 어휘인 `sameAs`를 제공한다. 서로 다른 지식 공급처에서 독립적으로 발행된 두 개체가 물리적으로 동일함을 `owl:sameAs`를 통해 선언하면, 두 엔티티의 정보는 시맨틱 웹 생태계 안에서 자연스럽게 융합된다. 이 기법은 단편적인 데이터 사일로들을 하나의 거대한 글로벌 웹 단위 [[Knowledge Graph]]로 융화시키는 결정적인 상호 연결 기둥으로 기능하고 있다.

## 관계
- [[Ontology]]는 지식을 추상화하는 기법론이며, OWL은 이러한 기법론을 구체적으로 인코딩하고 해석 가능한 코드로 구현하는 구문적·의미적 표준 도구이다.
- [[Resource Description Framework]]는 OWL의 복잡한 온톨로지 명세를 표현하기 위한 문법적 직렬화 하부 레이어(SPO)를 제공한다.
- [[SPARQL]]은 OWL 온톨로지를 기반으로 활성화된 추론 엔진의 탐색 결과나 삼중항 데이터를 질의할 수 있는 통로가 된다.
- [[Knowledge Graph]]는 OWL의 엄격한 제약 조건을 적용함으로써, 수동 검증이 불가능한 대규모 그래프의 신뢰성을 연역적 추론으로 실시간 모니터링한다.

## 출처
- McGuinness, D. L., & Van Harmelen, F. (2004). "OWL web ontology language overview." *W3C Recommendation*, 10(10), 2004.
- Grau, B. C., et al. (2008). "OWL 2: The next step for OWL." *Web Semantics: Science, Services and Agents on the World Wide Web*, 6(4), 309-322.
