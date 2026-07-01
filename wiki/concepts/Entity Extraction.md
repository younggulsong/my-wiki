---
type: concept
title: Entity Extraction
aliases: [엔티티 추출, 개체명 인식, Named Entity Recognition, NER, 관계 추출]
domain: [ai]
tags: [정보추출, RAG, 지식그래프]
origin: commissioned
created: 2026-06-30
updated: 2026-06-30
builds_on: ["[[Knowledge Graph]]", "[[Entity Resolution]]"]
relates_to: ["[[Graph RAG]]", "[[Link Prediction]]", "[[Causal Knowledge Graph]]"]
sources: []
---
# Entity Extraction

> 비정형 텍스트 코퍼스로부터 의미 있는 대상(사람, 조직, 개념, 행동 등)인 엔티티와 이들 사이의 상호작용을 나타내는 관계를 식별하여 구조화된 형태로 변환하는 정보 추출 기법.

Entity Extraction은 자연어로 표현된 비정형 텍스트를 구조화된 그래프 형태로 변환하는 첫 번째 단계이자 정보 추출(Information Extraction)의 핵심 프로세스이다. 이 기술은 역사적으로 문맥 내에서 고유 명사나 카테고리를 식별하는 개체명 인식(Named Entity Recognition, NER)과 식별된 엔티티들 사이의 의미적 연결을 포착하는 관계 추출(Relation Extraction, RE)의 두 가지 세부 작업으로 나뉘어 발전해 왔다. 전통적인 자연어 처리 기법에서는 사전에 정의된 온톨로지나 기계 학습 모델을 활용하여 한정된 유형의 엔티티와 관계만을 엄격한 스키마 하에서 추출하는 방식을 취했으나, 대규모 언어 모델(LLM)의 등장 이후에는 자연어 지시문을 통해 스키마에 제약받지 않고 유연하게 지식을 추출하는 오픈 도메인 추출(OpenIE) 방식으로 패러다임이 이동하고 있다.

Entity Extraction의 현대적 과제는 추출 결과물의 신뢰성과 일관성을 확보하는 데 있다. 기계적으로 텍스트를 파싱하는 과정에서 동의어나 이형 표기(예: `AI`와 `Artificial Intelligence`)가 서로 다른 노드로 분리되어 추출되는 현상이 빈번하게 발생하며, 이는 전체 그래프의 단절과 지식 파편화를 초래한다. 따라서 정밀한 Entity Extraction 알고리즘은 후속 작업인 [[Entity Resolution]] 및 [[Link Prediction]]과 긴밀하게 연동되어야 한다. 최근의 [[Graph RAG]] 프레임워크에서는 LLM의 컨텍스트 이해 능력을 기반으로 문맥 속에서 드러나지 않은 암묵적 지식이나 복잡한 인과 관계(Cause-Effect)까지도 삼중항(Triple)이나 하이퍼엣지(Hyperedge) 구조로 추출해 내는 연구가 활발히 진행 중이며, 이는 단순한 명사 중심의 지식 표현을 넘어 보다 정교한 인과적 지식망인 [[Causal Knowledge Graph]]를 구축하는 기반이 된다.

## 관계
- [[Knowledge Graph]]의 원자적 구성 요소인 노드와 엣지를 생성하는 물리적 입력 레이어 구실을 한다.
- [[Entity Resolution]]은 Entity Extraction 과정에서 야기되는 이형 표기 및 중복 노드의 결합 문제를 정제하는 보완적 역할을 수행한다.
- [[Graph RAG]] 시스템의 첫 단계로 작동하며, 추출된 엔티티의 밀도와 정확도가 검색 품질을 좌우한다.
- [[Causal Knowledge Graph]]를 구축할 때 원인 변수와 결과 변수, 그리고 이들 사이의 인과적 작용 경로를 언어적 맥락에서 식별해 내는 시발점이 된다.

## 출처
- Edge et al. (2024) "From Local to Global: A Graph RAG Approach to Query-Focused Summarization".
