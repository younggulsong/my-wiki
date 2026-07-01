---
type: concept
title: Graph RAG
aliases: [그래프 RAG, 그래프알에이지, 지식그래프 RAG, Knowledge Graph RAG]
domain: [ai]
tags: [RAG, 지식그래프, 에이전트]
origin: commissioned
created: 2026-06-30
updated: 2026-06-30
builds_on: ["[[RAG]]", "[[Knowledge Graph]]", "[[Entity Extraction]]", "[[Community Detection]]", "[[Entity Resolution]]"]
relates_to: ["[[Hallucination]]", "[[Agentic AI]]", "[[Causal Knowledge Graph]]"]
sources: []
---
# Graph RAG

> 텍스트에서 엔티티와 그 관계를 명시적으로 추출하여 지식 그래프를 구성하고, 질문과 관련된 서브그래프 토폴로지 또는 그래프 커뮤니티의 추상화된 요약을 프롬프트 컨텍스트로 제공하는 고급 검색 증강 생성(Retrieval-Augmented Generation) 아키텍처.

Graph RAG는 전통적인 문서 청크 기반의 임베딩 유사도 검색을 넘어서 지식의 상호 연결성을 활용하는 하이브리드 지식 보강 시스템이다. 일반적인 [[RAG]]는 긴 텍스트를 기계적으로 분할하여 벡터 데이터베이스에 색인한 뒤, 질의문과 가장 인접한 몇 개의 텍스트 청크만을 추출한다. 이러한 단순 벡터 탐색 기법은 청크들 사이에 흩어져 있는 다중 홉(Multi-hop) 지식을 연결하여 통합적인 답변을 완성해야 하거나, "전체 문서군에 나타난 핵심 논점과 트렌드는 무엇인가" 같은 광범위하고 분산된 글로벌(Global) 질문에 대해서는 전체 지식의 맥락을 포착하지 못해 심각한 답변 누락이나 [[Hallucination]]을 일으킨다.

Graph RAG는 이러한 단점을 극복하기 위해 두 가지 주요 탐색 전략을 결합한다. 첫째는 **로컬 검색(Local Search)** 방식으로, 질문에서 인지된 엔티티들을 시작점으로 하여 지식 그래프의 연결을 따라 1-홉 혹은 2-홉 이상의 인접한 이웃 노드들과 관계 엣지를 동적으로 수집한다. 이 방식은 고도로 집중되고 구조화된 국소 컨텍스트를 풍부한 정보 밀도로 모델에 제공한다. 둘째는 **글로벌 검색(Global Search)** 방식으로, [[Community Detection]] 알고리즘을 사용해 전체 지식 그래프를 계층 구조로 클러스터링하고 각 서브-커뮤니티 단위의 메타-서사를 미리 요약해 둔 뒤, 이 커뮤니티 보고서들의 상위 요약본을 조회한다. 이로써 모델은 제한된 컨텍스트 윈도우 내에서도 막대한 양의 텍스트 원본 전체를 아우르는 통찰력 있는 글로벌 종합 답변을 생성해 낸다.

여기서 지식의 토대가 되는 그래프가 불완전하거나 결함이 있으면 Graph RAG의 효율성이 크게 떨어진다. 따라서 [[Entity Extraction]]의 정확성을 보완하기 위한 [[Entity Resolution]]을 적용해 노드 파편화를 막고, [[Link Prediction]]을 이용해 추출 과정에서 결실된 의미 경로를 동적으로 복원해 주는 정밀한 전처리 파이프라인이 필수적이다. 더 나아가, 단순히 단어 간의 연관을 넘어서는 정밀한 논리 구조를 제공하기 위해 인과론적 개념망인 [[Causal Knowledge Graph]]를 Graph RAG에 주입하려는 노력이 본격화되고 있다. 인과적 관계 정보를 내재한 그래프 구조를 활용하면, 단순 연관 관계에 따른 유추를 넘어 변수의 개입이나 반사실적 조건에서의 변화를 탐색하는 추론이 가능해져, [[Agentic AI]] 시스템의 지식 접근 정밀성과 설명 가능성이 혁신적으로 격상된다.

## 관계
- [[RAG]]의 기본 텍스트 청크 검색 한계를 그래프 토폴로지 상의 국소 검색 및 계층적 전역 요약으로 해소한다.
- [[Community Detection]]을 통해 생성된 계층적 군집 요약 리포트를 글로벌 검색의 주요 컨텍스트 원천으로 삼는다.
- [[Entity Resolution]]을 필수로 요구하며, 노드의 동의어 결합을 통해 다중 홉 경로 탐색의 단절을 예방한다.
- [[Causal Knowledge Graph]]와 융합함으로써 사실 확인을 위한 단순 정보 검색 수준을 넘어 구조적 인과 검증을 수반한 지식 증강 생성을 수행한다.

## 출처
- Edge, D. et al. (2024). "From Local to Global: A Graph RAG Approach to Query-Focused Summarization". Microsoft Research.
