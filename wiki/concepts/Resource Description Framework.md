---
type: concept
title: Resource Description Framework
aliases: [RDF, 자원 기술 프레임워크]
domain: [ai]
tags: [시맨틱웹, RDF, 지식표현]
origin: commissioned
created: 2026-06-30
updated: 2026-06-30
builds_on: ["[[Knowledge Graph]]"]
relates_to: ["[[Ontology]]", "[[Web Ontology Language]]", "[[SPARQL]]"]
sources: []
---
# Resource Description Framework

> 웹 상의 자원을 고유하게 식별하고 이들 사이의 관계를 기술하기 위해 W3C에서 제정한 표준 데이터 모델이자 시맨틱 웹의 기본 표현 구조.

Resource Description Framework(RDF)는 웹 상의 모든 객체를 자원(Resource)으로 규정하고, 이 자원들에 대한 속성과 관계를 정형화된 삼중항(Triple) 형태로 표현하는 메커니즘을 정의한다. RDF 삼중항은 주어(Subject), 서술어(Predicate), 목적어(Object)로 구성되는 유향 그래프 구조다. 주어는 관계의 주체가 되는 자원, 서술어는 주어와 목적어의 관계 유형을 나타내는 프로퍼티(Property), 목적어는 관계의 대상이 되는 자원 혹은 구체적인 텍스트/숫자 값인 리터럴(Literal)을 지칭한다. 이러한 단순하고 보편적인 SPO 구조는 임의의 도메인 지식을 유연하고 무한히 확장할 수 있는 그래프 네트워크로 환원시킨다.

RDF의 가장 중요한 기술적 특징은 식별을 위해 URI(Uniform Resource Identifier) 혹은 IRI(Internationalized Resource Identifier)를 전면 도입했다는 점이다. 데이터베이스 테이블의 내부 ID와 달리, RDF 그래프에서 주어와 서술어, 그리고 자원 성격의 목적어는 글로벌 네임스페이스인 URI 형식으로 식별된다. 이는 전 세계의 서로 다른 데이터 설계자들이 독립적으로 구축한 데이터셋을 식별자 충돌(Collision) 없이 논리적으로 결합할 수 있게 보장한다. 예를 들어 한 기관에서 정의한 인물의 이메일 정보와 다른 기관에서 정의한 동일인의 직장 정보를 두 그래프의 노드가 동일한 URI를 참조하고 있다는 사실 하나만으로 완전하게 병합할 수 있다.

RDF 데이터는 XML 파일 구조로 저장하는 RDF/XML 외에도, 사람이 읽고 쓰기 쉬운 텍스트 기반의 Turtle 형식, 가장 단순한 회선 형태의 N-Triples, 웹 개발자들에게 친숙한 JSON-LD 등 다양한 형태로 직렬화(Serialization)될 수 있다. 또한 RDF의 기본 구조 위에서 클래스 간 상속 구조(`subClassOf`)나 프로퍼티의 제한 규범(`domain`, `range`)을 부여하기 위해 스키마 정의 규격인 RDFS(RDF Schema)가 결합된다. 이는 더 복잡한 추론 논리를 담기 위한 [[Web Ontology Language]]의 초석이 된다.

## 관계
- [[Knowledge Graph]]는 RDF의 삼중항 표현 모델과 URI 네임스페이스 사상을 차용하여 대규모 상호 연결형 지식 베이스를 구축한다.
- [[Ontology]]는 RDF의 원시적인 데이터 표현 프레임워크 위에 기하학적 제약과 추론 체계를 덧씌워 엄격한 시맨틱 도메인을 선언한다.
- [[Web Ontology Language]]는 RDF/RDFS가 제공하는 추론 기능의 한계를 메우기 위해 한층 강력한 서술 논리 명세를 RDF 구문 위에 구현한다.
- [[SPARQL]]은 분산되어 배포된 RDF 그래프 데이터로부터 필요한 삼중항 패턴과 경로를 조회하기 위한 전용 선언형 질의언어이다.

## 출처
- Lassila, O., & Swick, R. R. (1999). "Resource description framework (RDF) model and syntax specification." *W3C Recommendation*.
- Brickley, D., & Guha, R. V. (2014). "RDF Schema 1.1." *W3C Recommendation*.
