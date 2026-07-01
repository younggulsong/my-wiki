---
type: concept
title: TransE
aliases: [Translating Embeddings]
domain: [ai]
tags: [지식그래프, KGE, TransE]
origin: commissioned
created: 2026-06-30
updated: 2026-06-30
builds_on: ["[[Knowledge Graph Embedding]]"]
relates_to: ["[[RotatE]]"]
sources: []
---
# TransE

> 지식 그래프의 관계를 임베딩 공간 상에서 헤드 엔티티 벡터와 테일 엔티티 벡터 간의 병진(이동) 연산으로 설계하여 학습하는 대표적인 거리 기반 지식 그래프 임베딩 알고리즘.

TransE(Bordes et al., 2013)는 지식 그래프 임베딩 기하학에서 가장 기본이 되는 모형으로, 워드 임베딩 공간에서 발견되었던 단어 간의 선형 이동 관계(예: $\text{King} - \text{Man} + \text{Woman} \approx \text{Queen}$)에서 직관적 영감을 얻었다. TransE는 삼중항 $(h, r, t)$가 참일 때 헤드 엔티티의 벡터 $\mathbf{h}$에 관계의 병진 벡터 $\mathbf{r}$을 더하면 테일 엔티티의 벡터 $\mathbf{t}$와 물리적으로 가까워져야 한다고 상정한다. 즉, 임베딩 공간에서의 이상적인 선형 연산 형태는 $\mathbf{h} + \mathbf{r} \approx \mathbf{t}$가 된다.

수학적으로 TransE의 삼중항 점수 함수 $f_r(h, t)$는 L1 노름($L_1\text{-norm}$) 또는 L2 노름($L_2\text{-norm}$)을 기반으로 다음과 같이 정의된다:

$$f_r(h, t) = -\|\mathbf{h} + \mathbf{r} - \mathbf{t}\|_{1/2}$$

학습 과정에서는 올바른 삼중항의 거리 비용 $d(h, r, t) = \|\mathbf{h} + \mathbf{r} - \mathbf{t}\|$은 최소화하고, 잘못 복사된 부정(Negative) 삼중항 $d(h', r, t')$의 거리는 최대화하기 위해 다음과 같은 마진 기반 랭킹 손실 함수(Margin-based Ranking Loss)를 채택하여 확률적 경사하강법으로 최적화한다:

$$\mathcal{L} = \sum_{(h,r,t) \in \mathcal{S}} \sum_{(h',r,t') \in \mathcal{S}'_{(h,r,t)}} \max\left(0, \gamma + d(h,r,t) - d(h',r,t')\right)$$

여기서 $\mathcal{S}$는 관측된 실제 삼중항의 집합이고, $\mathcal{S}'_{(h,r,t)}$는 원래 삼중항의 헤드나 테일을 무작위 엔티티로 교체한 가짜 삼중항 집합이다. $\gamma > 0$는 올바른 삼중항과 가짜 삼중항 사이에 유지되어야 하는 안전 마진(Margin) 하이퍼파라미터다.

TransE는 모델 구조가 극도로 단순하여 수억 개의 노드로 이루어진 대단위 지식 그래프에서도 연산 효율이 매우 뛰어나다는 막강한 강점을 지닌다. 그러나 명확한 기하학적 한계도 존재한다. 가장 치명적인 약점은 일대다(1-to-N), 다대일(N-to-1), 다대다(N-to-N) 등 복잡한 다중 관계를 잘 표현하지 못한다는 점이다. 예컨대 'A국가'라는 헤드 엔티티가 '수도'라는 관계 $r$을 통해 여러 '대표 랜드마크'($t_1, t_2$)와 연결되어 있다면, TransE는 $\mathbf{h} + \mathbf{r} \approx \mathbf{t}_1$과 $\mathbf{h} + \mathbf{r} \approx \mathbf{t}_2$를 동시에 맞추려다 결국 $\mathbf{t}_1 \approx \mathbf{t}_2$라는 극단적인 임베딩 수렴 오류를 초래한다. 또한 대칭적 관계(Symmetric Relation, 예: 친척 관계)가 주어지면 $\mathbf{r} \approx \mathbf{0}$ 및 $\mathbf{h} \approx \mathbf{t}$가 되어 고유한 엔티티 분별력을 잃게 된다.

이러한 문제를 해결하기 위해 관계 전용 투영 평면이나 행렬을 투입하는 후속 연구들(TransH, TransR, TransD 등)과 복소수 기하 공간을 사용하는 [[RotatE]]가 탄생하였다.

## 관계
- [[Knowledge Graph Embedding]]은 TransE의 이론적 상위 개념으로, TransE는 이 프레임워크의 개척자 노릇을 했다.
- [[RotatE]]는 TransE의 실질적 선형 모델 한계를 보수하기 위해, 병진 연산 대신 복소수 평면에서의 회전 연산으로 관계를 재정의한 발전 모델이다.

## 출처
- Bordes, A., Usunier, N., Garcia-Duran, A., Weston, J., & Yakhnenko, O. (2013). "Translating embeddings for modeling multi-relational data." *Advances in Neural Information Processing Systems (NeurIPS)*, 26, 2787-2795.
