---
type: concept
title: Link Prediction
aliases: [링크 예측]
domain: [ai]
tags: [그래프, 지식그래프, 인과추론]
origin: commissioned
created: 2026-06-30
updated: 2026-06-30
builds_on: ["[[Knowledge Graph]]"]
relates_to: ["[[Entity Extraction]]", "[[Entity Resolution]]", "[[Graph RAG]]", "[[Causal Knowledge Graph]]"]
sources: []
---
# Link Prediction

> 그래프 구조 데이터에서 현재 관측되지 않았거나 유실된 노드 간의 연결(Edge) 관계의 존재 여부 또는 미래에 형성될 연결 가능성을 통계적·기계학습적으로 예측하는 작업.

Link Prediction은 불완전한 그래프 데이터를 정제하고 확장하여 풍부한 지식망을 형성하는 핵심 기술이다. 현실세계의 지식 그래프는 정보의 누락이나 추출 과정의 한계로 인해 완성되지 않은 불완전한 상태인 경우가 대부분이다. Link Prediction은 이러한 틈새를 메우기 위해 세 가지 주요 접근법을 사용한다. 첫째는 단순한 구조적 특징을 기반으로 하는 **휴리스틱(Heuristics) 유사도 지표**다. 이는 공통 이웃 노드의 수(Common Neighbors), 이를 노드 차수로 정규화한 자카드 계수(Jaccard Coefficient), 혹은 차수가 낮은 이웃의 기여도를 더 높게 평가하는 아다믹-아다르(Adamic-Adar) 지수 등을 포함한다. 이 방법은 연산이 매우 가볍지만 복잡한 노드 특징이나 다중 관계(Multi-relation) 타입을 학습하지 못한다는 한계가 있다.

둘째는 저차원의 연속적인 벡터 공간으로 노드와 관계를 사상하는 **지식 그래프 임베딩(Knowledge Graph Embedding, KGE)** 기법이다. 대표적으로 TransE는 노드와 관계를 다차원 공간 상의 병진 변환(Translation Vector)으로 모형화하여 $h + r \approx t$ (머리 노드 + 관계 $\approx$ 꼬리 노드)가 성립하도록 학습하며, RotatE는 복소수 공간에서의 회전(Rotation)을 이용해 대칭성, 비대칭성, 역관계 등 복잡한 관계 패턴을 정교하게 유도한다. 셋째는 최근 활발히 연구되는 **그래프 신경망(GNN)** 기반의 링크 예측으로, 노드의 이웃 토폴로지와 특징 정보를 함께 메시지 패싱으로 인코딩하여 양 노드 표현의 외적(Outer Product)이나 다층 퍼셉트론(MLP)을 통해 연결 확률을 분류하는 방식이다.

이러한 Link Prediction 기법은 [[Graph RAG]]의 품질을 획기적으로 개선한다. 원본 문서에서 [[Entity Extraction]]을 진행할 때 누락된 의미론적 연결고리를 링크 예측을 통해 복원함으로써 다중 홉(Multi-hop) 추론의 경로가 끊어지는 현상을 방지할 수 있기 때문이다. 또한 [[Causal Knowledge Graph]]를 구축할 때 관측 데이터 분석만으로는 찾아내기 어려운 잠재적 인과 경로를 예측하는 데 기여하며, 예측된 링크는 추가적인 인과 발견 알고리즘의 강력한 후보 인과 관계로 채택될 수 있다.

## 관계
- [[Knowledge Graph]] 상에서 명시적으로 드러나지 않은 암묵적 사실이나 빠진 엣지를 메워 그래프의 밀집도와 완성도를 높인다.
- [[Entity Extraction]] 시 발생할 수 있는 누락 관계를 복원함으로써 추출 프로세스의 한계를 보완한다.
- [[Entity Resolution]]을 거쳐 겹치는 노드가 단일화된 후, 새롭게 인접하게 된 노드 쌍 간의 새로운 관계를 추론하는 데 활용된다.
- [[Causal Knowledge Graph]]에서 원인 사건과 결과 사건 간의 잠재적인 인과적 영향력을 수치적으로 모델링하고 새로운 인과적 연결을 제안하는 통로가 된다.

## 출처
- Liben-Nowell, D., & Kleinberg, J. (2007). "The link-prediction problem for social networks". Journal of the American Society for Information Science and Technology.
- Bordes, A. et al. (2013). "Translating embeddings for modeling multi-relational data" (TransE). NeurIPS.
- Sun, Z. et al. (2019). "RotatE: Knowledge graph embedding by relational rotation in complex space". ICLR.
