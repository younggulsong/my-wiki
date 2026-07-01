---
type: concept
title: Graph Neural Network
aliases: [GNN, 그래프 신경망]
domain: [ai]
tags: [GNN, 딥러닝, 그래프]
origin: commissioned
created: 2026-06-30
updated: 2026-06-30
builds_on: []
relates_to: ["[[Knowledge Graph]]", "[[Graph Convolutional Network]]", "[[Graph Attention Network]]", "[[Embedding]]"]
sources: []
---
# Graph Neural Network

> 그래프 구조의 데이터를 직접 처리하여 노드, 엣지, 또는 전체 그래프 수준의 특징을 학습하도록 설계된 대표적인 기하학적 딥러닝 아키텍처.

Graph Neural Network(GNN)는 표나 이미지, 텍스트처럼 격자형(Grid-structured)이나 순차형(Sequential) 구조를 가진 기존 데이터 정렬 가정을 무너뜨리고, 관계의 연결 위상만으로 구성된 비정형 그래프 데이터를 다루기 위해 등장하였다. 전통적인 인공신경망은 피처의 고정된 입력 차원을 요구하지만, GNN은 각 노드마다 이웃 노드의 개수(차수, Degree)가 가변적임에도 불구하고 일관된 기하학적 의미 전파가 가능한 신경망 블록을 형성한다.

GNN의 핵심 구동 프레임워크는 **메시지 패싱 패러다임(Message Passing Paradigm)**으로 요약된다. 이는 그래프 상의 모든 노드가 이웃 노드들과 반복적으로 정보를 주고받으며 자신의 표현(Representation)을 고도화하는 과정이다. 구체적으로 레이어 $k$에서 노드 $v$의 상태 벡터 $h_v^{(k)}$는 다음 두 단계를 거쳐 갱신된다:

1. **집계 (Aggregate)**: 노드 $v$의 인접 이웃 노드 집합 $\mathcal{N}(v)$로부터 이전 단계의 특징 상태 정보를 모아서 취합한다.
   $$m_v^{(k)} = \text{AGGREGATE}^{(k)}\left(\left\{h_u^{(k-1)} : u \in \mathcal{N}(v)\right\}\right)$$
   이웃 노드들의 배열 순서가 바뀌어도 동일한 결과가 도출되어야 하므로(순열 불변성, Permutation Invariance), 집계 함수로는 대개 원소들의 순서와 무관한 합산(Sum), 평균(Mean), 최대값 추출(Max) 등이 채택된다.
2. **갱신 (Update / Combine)**: 노드 $v$의 현재 상태 벡터 $h_v^{(k-1)}$와 집계된 이웃 메시지 벡터 $m_v^{(k)}$를 결합하여 새로운 노드 표현을 생성한다.
   $$h_v^{(k)} = \text{UPDATE}^{(k)}\left(h_v^{(k-1)}, m_v^{(k)}\right)$$
   이 단계에서는 다층 퍼셉트론(MLP) 연산과 비선형 활성화 함수가 적용되어 특징 공간의 비선형 결합을 학습한다.

GNN은 수행하고자 하는 목적에 따라 세 가지 주요 태스크를 처리한다. 노드별 속성을 분류하는 노드 분류(Node Classification), 두 노드 간의 엣지 형성 여부를 예측하여 추천 등에 활용하는 링크 예측(Link Prediction), 그리고 분자의 물성이나 독성 등을 판별하기 위해 그래프 전체의 벡터 표현을 구하는 그래프 분류(Graph Classification)이다.

GNN 설계의 고질적인 하드웨어 및 수학적 한계로는 레이어가 깊어질수록 모든 노드의 임베딩 벡터가 평균값으로 수렴하여 서로 구별할 수 없게 되는 **오버 스무딩(Over-smoothing)** 현상, 지수적으로 증가하는 이웃의 정보를 제한된 크기의 벡터에 강제로 구겨 넣다가 핵심 정보가 유실되는 **오버 스쿼싱(Over-squashing)** 현상이 있다. 이를 방지하기 위해 잔차 연결(Residual Connection), 드롭아웃 변형 기법, 혹은 이웃 노드를 선별하여 샘플링하는 기법(GraphSAGE 등)이 고안되어 실무에 정착되었다.

## 관계
- [[Knowledge Graph]]는 엔티티와 관계 스키마가 복잡하게 얽힌 이종(Heterogeneous) 지식망이며, GNN을 적용하면 이 복잡한 지식망 위에서 노드의 의미 전파를 직접 학습 모형으로 녹여낼 수 있다.
- [[Graph Convolutional Network]]는 공간 영역에서의 메시지 패싱 연산을 스펙트럴 그래프 이론의 1차 근사 형태로 단순화하여 대중화시킨 최초의 표준적인 GNN 모델이다.
- [[Graph Attention Network]]는 고정된 이웃 집계 가중치를 탈피하여, 어텐션 메커니즘을 메시지 패싱에 도입함으로써 엣지별 가중치를 동적으로 도출하는 진보된 GNN 모델이다.
- [[Embedding]]은 원시 기호를 저차원 벡터로 바꾸는 기법이며, GNN은 이웃 구조 정보를 보존하며 노드 임베딩을 다이나믹하게 인코딩하는 연산 엔진으로 볼 수 있다.

## 출처
- Kipf, T. N., & Welling, M. (2017). "Semi-supervised classification with graph convolutional networks." *International Conference on Learning Representations (ICLR)*.
- Gilmer, J., et al. (2017). "Neural message passing for quantum chemistry." *International Conference on Machine Learning (ICML)*, 1263-1272.
- Hamilton, W. L., Ying, Z., & Leskovec, J. (2017). "Inductive representation learning on large graphs." *Advances in Neural Information Processing Systems (NeurIPS)*, 30, 1024-1034.
