---
type: concept
title: GNN Training
aliases: [GNN 학습, GNN 학습 방법론, GNN Optimization]
domain: [ai]
tags: [그래프, GNN, 딥러닝, 학습방법론]
origin: commissioned
created: 2026-07-01
updated: 2026-07-01
builds_on: ["[[Message Passing]]", "[[Message Function]]"]
relates_to: ["[[Node Feature Matrix]]", "[[Adjacency Matrix]]", "[[Link Prediction]]"]
sources: []
---
# GNN Training

> 그래프 신경망(GNN) 내부의 메시지 생성 및 업데이트 함수들을 뉴럴 네트워크로 파라미터화하고, 이를 노드·엣지·그래프 수준의 지도학습 목적 함수(Objective)와 결합하여 학습시키는 최적화 패러다임.

GNN Training(GNN 학습)은 순방향 전파 단계인 공간적 정보 교환([[Message Passing]])과 예측 오차를 네트워크 위상 경로를 따라 거꾸로 전파하는 역역전파(Error Backpropagation) 최적화로 구성된다. GNN 내에서 메시지 함수 $\phi$와 업데이트 함수 $U$는 다층 퍼셉트론(MLP)이나 순환 신경망(RNN) 등으로 파라미터화되며, 경사하강법을 통해 이 신경망들의 가중치($W_{\phi}, W_U$)를 갱신한다. 

학습을 위한 입력 데이터 $X$와 목적 타겟 $Y$의 기하학적 형태(Shape) 및 구체적인 학습 방법론은 해결해야 하는 다운스트림 과제 수준(Task Levels)에 따라 3가지 형태로 엄격하게 구분된다:

---

## 1. 노드 수준 학습 (Node-level Tasks)
단일 대규모 그래프 내에서 각 노드의 고유 범주나 수치 속성을 추정하는 태스크 (예: 소셜망 내 악성 사용자 이진 분류).
- **입력 $X$의 형태**: 노드 특징 행렬 $X \in \mathbb{R}^{N \times F}$ 및 구조인 인접 행렬 $A \in \mathbb{R}^{N \times N}$.
- **타겟 $Y$의 형태**: 노드 라벨 벡터 $Y \in \mathbb{R}^{N}$ (멀티클래스 분류의 경우 원-핫 행렬 형태의 $Y \in \{0, 1\}^{N \times C}$).
- **학습 방법론**: 
  - **준지도 학습 (Semi-supervised Learning)**: 대다수 노드는 라벨이 없으며 극소수의 훈련 노드 세트 $V_{\text{train}}$에 대해서만 오차 손실(Cross-Entropy)을 계산하여 역전파를 수행한다.
  - **직관적 학습 (Transductive)**: 훈련, 검증, 평가 시점 모두 동일한 전체 그래프 토폴로지 $(A, X)$를 공유하며, 라벨의 유무만 마스킹하여 최적화한다.
  - **귀납적 학습 (Inductive)**: 훈련 시 보지 못했던 새로운 서브그래프 토폴로지나 노드가 평가 시점에 등장해도 강건하게 메시지를 전파할 수 있도록 이웃 샘플링 기법(GraphSAGE 등)을 도입하여 배치 단위로 최적화한다.

---

## 2. 엣지/링크 수준 학습 (Link-level Tasks)
임의의 두 노드 사이에 연결 관계(Edge)가 존재할 확률이나 관계의 카테고리를 추정하는 태스크 (예: 추천 시스템의 구매 링크 예측).
- **입력 $X$의 형태**: 노드 특징 행렬 $X \in \mathbb{R}^{N \times F}$ 및 구조를 담은 인접 행렬 $A \in \mathbb{R}^{N \times N}$.
- **타겟 $Y$의 형태**: 두 노드 쌍이 엣지로 연결되어 있는지 여부를 나타내는 행렬 $Y \in \{0, 1\}^{N \times N}$ (실제 구현 시에는 양성 엣지 리스트).
- **학습 방법론**:
  - **링크 점수화 (Link Scoring)**: 메시지 패싱 후 최종 도출된 두 노드 임베딩 벡터 $\mathbf{h}_i, \mathbf{h}_j$를 활용하여 점수를 계산한다. 가장 흔한 방식은 내적(Inner Product) $\hat{y}_{ij} = \mathbf{h}_i^T \mathbf{h}_j$ 또는 양선형 사상(Bilinear) $\hat{y}_{ij} = \mathbf{h}_i^T W \mathbf{h}_j$, 혹은 결합 MLP 형태를 쓴다.
  - **부정 샘플링 (Negative Sampling)**: 실제로 존재하지 않는 무수히 많은 빈 공간(Negative Edge) 중 일부를 무작위 추출하여 오차를 계산한다. 양성 엣지 쌍의 점수는 1로 수렴하게 하고, 부정 샘플링 쌍의 점수는 0으로 떨어지도록 목적 함수(BCE Loss)를 설계하여 이진 분류 문제로 단순화해 학습한다.

---

## 3. 그래프 수준 학습 (Graph-level Tasks)
서로 크기와 위상이 다른 여러 개의 독립된 그래프 구조 전체의 성질을 분류하거나 회귀 추정하는 태스크 (예: 화합물 분자 그래프의 독성 여부 예측).
- **입력 $X$의 형태**: $M$개의 서로 독립된 그래프 데이터셋 $\{G_k = (A_k, X_k)\}_{k=1}^M$. 각 그래프 $k$의 노드 수 $N_k$는 서로 다르다.
- **타겟 $Y$의 형태**: 그래프 전체의 범주나 수치인 $Y \in \mathbb{R}^{M}$ (멀티태스크 학습의 경우 $Y \in \mathbb{R}^{M \times T}$).
- **학습 방법론**:
  - **리드아웃/풀링 연산 (Readout/Pooling)**: 각 독립 그래프 내 모든 노드의 임베딩 벡터들을 모아 그래프 전체를 요약하는 고정 크기 벡터 $\mathbf{h}_G$를 생성한다. 단순 평균(Mean Pool)이나 합산(Sum Pool) 외에도, 계층적으로 서브클러스터를 이루며 그래프를 압축하는 계층적 풀링(DiffPool, SAGPool)이 사용된다:
    $$\mathbf{h}_G = \text{Readout}\left( \{\mathbf{h}_i^{(L)}\}_{i \in V_G} \right)$$
  - **블록 대각 배치 구조 (Block Diagonal Batching)**: 각기 다른 크기를 가진 독립 그래프들을 행렬 연산 효율을 위해 하나의 거대한 '가상 그래프'의 인접 행렬로 묶어 입력 배치를 구성한다. 인접 행렬들을 블록 대각 구조로 배치하면 연결되지 않은 여러 그래프들을 단일 GPU 전진 패스(Forward Pass)로 고속 연산할 수 있다.

## 관계
- [[Node Feature Matrix]]와 [[Adjacency Matrix]]는 GNN의 준지도 및 직관적 학습 시 최적화 계산 경로를 제공하는 입력 특징 공간 역할을 한다.
- [[Link Prediction]]은 엣지 수준 학습 방법론을 활용한 가장 대표적인 응용 태스크다.
- [[Message Function]]에 주입된 NN 파라미터들은 최종 손실 함수로부터 도출된 그라디언트에 의해 미분의 연쇄 법칙을 타고 하강하며 역방향으로 갱신된다.

## 출처
- Gilmer, J. et al. (2017). "Neural Message Passing for Quantum Chemistry". ICML.
- Hamilton, W. et al. (2017). "Inductive Representation Learning on Large Graphs". NeurIPS.
- Ying, R. et al. (2018). "Graph Convolutional Neural Networks for Web-Scale Recommender Systems". KDD.
