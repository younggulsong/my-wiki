---
type: concept
title: SPARQL
aliases: [스파클]
domain: [ai]
tags: [시맨틱웹, SPARQL, 질의언어]
origin: commissioned
created: 2026-06-30
updated: 2026-06-30
builds_on: []
relates_to: ["[[Resource Description Framework]]", "[[Web Ontology Language]]"]
sources: []
---
# SPARQL

> W3C 표준 규격에 따라 분산된 환경의 Resource Description Framework 데이터로부터 원하는 삼중항 패턴을 탐색하고 매칭하여 데이터를 조회하는 선언형 그래프 질의언어.

SPARQL(SPARQL Protocol and RDF Query Language)은 관계형 데이터베이스의 SQL과 유사하게 지식 그래프 환경에서 표준 질의 표준을 제공한다. SQL이 행과 열의 2차원 테이블을 대상으로 연산하는 것과 달리, SPARQL은 그래프 구조로 짜인 [[Resource Description Framework]](RDF) 삼중항들 간의 연결 관계(Graph Pattern)를 매칭하여 원하는 하위 그래프를 추출한다. 쿼리문 내부에 변수(접두사 `?`로 표시)가 포함된 가상의 삼중항 템플릿인 '삼중항 패턴(Triple Pattern)'을 나열하면, 질의 엔진이 실제 RDF 지식베이스에서 이 패턴들과 일치하는 경로를 탐색해 매칭된 결과를 반환하는 방식이다.

SPARQL 쿼리는 목적에 따라 네 가지 핵심 형태로 나뉜다. 가장 보편적인 `SELECT`는 패턴 매칭을 만족하는 변수의 실제 값들을 표(Tabular) 형태로 추출한다. 반면 `CONSTRUCT`는 검색된 데이터를 활용해 템플릿 양식에 맞는 새로운 RDF 서브그래프를 동적으로 생성한다. `ASK`는 특정 지식 패턴의 존재 여부를 참/거짓(Boolean)으로만 판단하고, `DESCRIBE`는 대상 자원에 관한 자세한 링크 정보를 서버 정의 수준의 RDF 데이터로 묶어 반환한다.

또한 SPARQL은 관계형 데이터베이스의 외부 조인(Outer Join)처럼 유연한 매칭을 지원하는 `OPTIONAL`, 조건식을 만족하는 데이터만 선별하는 `FILTER`, 여러 경로를 묶어주는 `UNION`뿐 아니라, 엣지를 따라 전이되는 탐색을 지원하는 프로퍼티 경로(Property Path) 기능도 제공한다. 예컨대 `?person foaf:knows+ ?friend`처럼 서술어에 `+` 기호를 추가하면 우정 관계를 여러 단계 거쳐 도달할 수 있는 모든 노드를 재귀적으로 추적할 수 있어, 네트워크 탐색 연산에 탁월한 편의성을 발휘한다.

이러한 SPARQL 쿼리들은 대개 'SPARQL Endpoint'라 불리는 표준 웹 API 포트를 통해 전송되며, 이를 활용해 위키데이터(Wikidata)나 DBpedia와 같은 거대 오픈 지식 그래프로부터 실시간 데이터를 프로그래밍 방식으로 인출할 수 있다.

## 관계
- [[Resource Description Framework]]는 SPARQL이 동작하기 위한 하부 데이터 모델이며, 모든 SPARQL 질의는 RDF의 SPO 삼중항 패턴 매칭에 절대적으로 의존한다.
- [[Web Ontology Language]]로 정의된 공리와 관계들은 SPARQL Endpoint에서 추론 모듈이 활성화되었을 때 명시적으로 기술되지 않은 추론된 삼중항까지 매칭되도록 돕는다.

## 출처
- Prud'hommeaux, E., & Seaborne, A. (2008). "SPARQL Query Language for RDF." *W3C Recommendation*.
- Harris, S., Seaborne, A., & Prud'hommeaux, E. (2013). "SPARQL 1.1 Query Language." *W3C Recommendation*.
