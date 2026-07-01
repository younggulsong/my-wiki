---
type: concept
title: Entity Resolution
aliases: [엔티티 해소, Entity Alignment, 엔티티 정렬]
domain: [ai]
tags: [데이터정제, 지식그래프, 정보통합]
origin: commissioned
created: 2026-06-30
updated: 2026-06-30
builds_on: ["[[Knowledge Graph]]", "[[Entity Extraction]]"]
relates_to: ["[[Link Prediction]]", "[[Graph RAG]]", "[[Causal Knowledge Graph]]"]
sources: []
---
# Entity Resolution

> 지식 베이스 또는 여러 이기종 데이터 소스 내에서 서로 다른 이름이나 식별자로 나타나는 데이터 레코드나 노드들이 실제 세계의 동일한 객체(Entity)를 가리키고 있음을 판별하여 하나로 병합하는 데이터 통합 및 정제 기법.

Entity Resolution은 다수의 데이터 소스나 문서로부터 지식을 통합하는 과정에서 발생하는 개체 중복 문제를 해결하는 필수적인 정제 작업이다. 비정형 코퍼스에서 [[Entity Extraction]]을 진행하다 보면 동의어, 철자 오류, 생략어, 번역 차이 등으로 인해 동일한 실재가 복수의 고유 노드로 생성되는 일이 다반사로 일어난다. 예를 들어 'SARS-CoV-2', '신종 코로나바이러스', 'COVID-19 바이러스'는 텍스트 형태는 전혀 다르지만 기저의 생물학적 실체는 동일하다. 만약 이들을 개별 노드로 방치한다면 지식 그래프는 잘게 조각나며 위상학적 연결성이 극도로 낮아진다.

Entity Resolution 프로세스는 일반적으로 세 단계를 거쳐 이루어진다. 첫째는 비교 대상의 쌍(Pair)을 줄이는 **블로킹(Blocking)** 단계이다. 노드의 수가 $N$개일 때 단순 비교 연산은 $O(N^2)$의 복잡도를 가지므로 대규모 지식 그래프에서는 연산이 불가능하다. 이를 방지하기 위해 해싱 기법(MinHash, LSH)이나 속성 값의 전처리를 기준으로 유사도가 현저히 낮을 후보 쌍들을 사전에 걸러낸다. 둘째는 후보 쌍 간의 유사도를 측정하는 **속성 매칭(Attribute Matching)** 단계다. 전통적인 텍스트 유사도 메트릭(Jaro-Winkler, Levenshtein Distance)과 사전학습된 언어 모델의 조밀한 임베딩 벡터 간 코사인 유사도를 복합적으로 고려한다. 셋째는 네트워크 토폴로지 구조를 종합해 최종 매칭을 결정하는 **그래프 얼라인먼트(Graph Alignment)** 단계다. 이 단계에서는 노드 자체의 속성뿐만 아니라 인접 노드들의 정렬 상태를 그래프 신경망(GNN)을 기반으로 파악하여 두 노드의 국소적 이웃 토폴로지가 닮았을 때 동일 엔티티로 매칭률을 높이는 방식으로 정보의 일관성을 높인다.

이 작업을 통해 결합된 그래프는 [[Graph RAG]] 검색 아키텍처의 정보 검색 정밀도를 크게 향상시킨다. 질문 속 엔티티가 동의어로 유입되더라도 올바른 단일 허브 노드로 융합되어 있으므로, 관련 컨텍스트를 빠짐없이 추출할 수 있기 때문이다. 인과 추론 분야에서도 [[Causal Knowledge Graph]] 내에 동일한 물리적 변수가 여러 이름으로 나뉘어 존재해 발생하는 인과 효과의 왜곡이나 매개 경로 분석 오류를 예방하는 기반이 된다.

## 관계
- [[Entity Extraction]]의 후속 파이프라인으로 작동하며, 원형 추출물에 포함된 중복과 표기 편차를 물리적으로 통일한다.
- [[Knowledge Graph]] 상에서 이형 노드들을 단일 노드로 결합함으로써 그래프의 전반적인 밀도를 높이고 허브 노드를 도출한다.
- [[Link Prediction]]을 위해 필요한 이웃 구조 정보를 정화하여 링크 예측 알고리즘의 성능을 향상시킨다.
- [[Graph RAG]] 환경에서 질문의 동의어 변형에 대처하여 정보 손실 없이 관련 이웃 노드의 지식을 복구하게 돕는다.

## 출처
- Getoor, L., & Machanavajjhala, A. (2012). "Entity resolution: theory, practice & open challenges". PVLDB.
- Wang, Z. et al. (2018). "Cross-lingual knowledge graph alignment via graph convolutional networks". EMNLP.
