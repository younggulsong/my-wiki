---
type: concept
title: Node Feature Matrix
aliases: [노드 특징 행렬, Node Attribute Matrix]
domain: [ai]
tags: [그래프, GNN, 딥러닝]
origin: commissioned
created: 2026-06-30
updated: 2026-06-30
builds_on: []
relates_to: ["[[Adjacency Matrix]]", "[[Edge Feature]]", "[[Embedding]]"]
---
# Node Feature Matrix

> 그래프의 모든 노드가 가지는 고유한 속성이나 특성(Feature)들을 행 단위로 나열하여 정렬한 행렬 표현식.

Node Feature Matrix(노드 특징 행렬) $X \in \mathbb{R}^{N \times F}$는 그래프 $G = (V, E)$의 개별 개체(노드)들이 머금고 있는 고유 속성을 기계가 처리할 수 있는 형태의 테이블로 모델링한 것이다. 행의 크기 $N$은 그래프 내 노드의 총 개수($|V|$)에 대응하고, 열의 크기 $F$는 각 노드가 지닌 특성(Feature)의 수치 차원수다. 노드 특징의 내용으로는 텍스트를 처리한 [[Embedding]] 벡터, 물리적인 화합물 노드의 원자 정보, 유저의 데모그래픽 프로필 등 무엇이든 대입될 수 있다.

[[Graph Neural Network|GNN]]에서 노드 특징 행렬 $X$는 [[Adjacency Matrix]] $A$와 유기적으로 결합하여 동역학적인 공간 전파 연산을 일으킨다. 가장 직관적인 기초 선형 전파 공식은 다음과 같은 행렬곱 형태로 묘사된다:

$$H^{(l+1)} = \sigma(D^{-1}AH^{(l)}W^{(l)})$$

여기서 $H^{(l)}$은 $l$번째 레이어에서의 노드 특징 행렬(입력값 $H^{(0)} = X$)이고, $A$는 인접 행렬이며, $D$는 차수 행렬(Degree Matrix)로 각 노드 이웃 수에 비례하여 곱해진 값들을 평균 내는 스케일링 역할을 수행한다. 이 행렬곱 식은 단순히 대수적 연산에 그치지 않고, "이웃 노드의 특징 상태를 자신의 노드로 한 단계 전파하여 융합한다"는 메시지 패싱(Message Passing) 메커니즘을 내포한다.

## 관계
- [[Adjacency Matrix]]와 결합하여 그래프 상의 국소 기하 구조(Local Topology) 정보와 개체 고유의 속성 지식을 상호 전파하는 딥러닝 연산을 구동한다.
- 고정된 정적 정보(원-핫 인코딩 등) 형태의 입력 노드 특징 행렬은 레이어를 거치며 노드 간의 유사성과 연결 경로를 압축한 밀집 [[Embedding]] 표현으로 거듭난다.
- [[Edge Feature]]가 존재하는 딥러닝 모델에서는 메시지 융합 연산 시 노드 특징 벡터뿐 아니라 그 사이에 존재하는 엣지 속성 벡터도 함께 고려된다.

## 출처
- Kipf, T. N., & Welling, M. (2017). "Semi-Supervised Classification with Graph Convolutional Networks". ICLR.
- Hamilton, W., Ying, Z., & Leskovec, J. (2017). "Inductive Representation Learning on Large Graphs". NeurIPS.
