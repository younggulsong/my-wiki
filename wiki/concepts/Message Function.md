---
type: concept
title: Message Function
aliases: [메시지 함수, Message, 메시지]
domain: [ai]
tags: [그래프, GNN, 딥러닝]
origin: commissioned
created: 2026-07-01
updated: 2026-07-01
builds_on: ["[[Message Passing]]"]
relates_to: ["[[Edge Feature]]", "[[Node Feature Matrix]]"]
---
# Message Function

> 그래프의 메시지 패싱 과정에서 두 노드를 잇는 연결선(Edge)을 타고 전송될 국소적 정보 벡터(Message)를 생성하는 매핑 함수.

Message Function(메시지 함수) $\phi$는 메시지 패싱([[Message Passing]]) 루프의 첫 단계에서 작동하는 정보 구조화 알고리즘이다. 그래프의 각 엣지 $e_{ij} = (v_j, v_i)$에 대해, 메시지 함수는 발신지 노드(Source Node) $j$의 상태 벡터와 수신지 노드(Target Node) $i$의 상태 벡터, 그리고 선택적으로 그 사이에 위치한 엣지 고유 속성([[Edge Feature]])을 연산하여 최종적으로 수신 노드에 도달할 정보 조각 $\mathbf{m}_{ij}$를 생성한다:

$$\mathbf{m}_{ij}^{(t+1)} = \phi\left(\mathbf{h}_i^{(t)}, \mathbf{h}_j^{(t)}, \mathbf{e}_{ij}\right)$$

메시지 함수의 구현 방식에 따라 GNN의 표현력과 도메인 적합성이 정해진다:
1. **단순 노드 특징 전파 (GCN 계열)**: 메시지 함수를 단순히 발신지 특징 벡터에 스케일링 계수를 곱한 단순 선형 사상으로 정의한다. $\phi(\mathbf{h}_j) = W\mathbf{h}_j$.
2. **어텐션 기반 동적 가중 (GAT 계열)**: 메시지 함수 내에 두 노드 벡터의 유사도를 측정하는 가중치 신경망을 탑재하여 이웃의 가치를 동적으로 평가한다.
3. **엣지 결합 연산 (MPNN 및 물리 모델 계열)**: 화학 결합이나 결제 데이터처럼 관계 고유의 성질이 중요할 때, $\mathbf{e}_{ij}$ 벡터를 직접 신경망(MLP)에 입력값으로 인코딩하여 풍부한 물리량과 속성을 메시지에 담아낸다.

## 관계
- [[Message Passing]] 루프 내부에서 가장 먼저 호출되는 구성 요소이며, 도출된 메시지 조각들은 뒤이은 집계(Aggregation) 단계의 입력값으로 쓰인다.
- [[Edge Feature]]가 존재할 경우, 메시지 함수의 입력 변수 슬롯에 대입되어 단순 지향성 전파망을 이종 데이터 속성망으로 심화시키는 링커 역할을 한다.
- [[Node Feature Matrix]] 내의 각 행(노드 임베딩 벡터)들을 인자로 받아 주변 공간 기하에 맞추어 형태를 바꾸는 로컬 트랜스포머 역할을 한다.

## 출처
- Gilmer, J. et al. (2017). "Neural Message Passing for Quantum Chemistry". ICML.
- Battaglia, P. W. et al. (2018). "Relational inductive biases, deep learning, and graph networks". arXiv preprint.
