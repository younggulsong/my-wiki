---
type: concept
title: Embedding
aliases: [임베딩, 벡터 임베딩, 단어 임베딩, Word Embedding, Sentence Embedding, Dense Representation, word2vec, GloVe]
domain: [ai]
tags: [딥러닝, 표현학습, 자연어처리]
origin: background
created: 2026-06-27
updated: 2026-06-27
builds_on: []
relates_to: ["[[Tokenization]]", "[[Transformer]]", "[[RAG]]", "[[BERT]]"]
sources: []
---
# Embedding

> 이산(discrete) 객체(토큰·단어·문장·이미지 등)를 연속적인 고차원 밀집 벡터(dense vector)로 표현하는 기법.

## 기본 아이디어

신경망은 수치 연산만 가능하므로, [[Tokenization]]된 토큰 ID를 실수 벡터로 변환해야 한다. 가장 단순한 형태는 어휘집 크기 $|V|$와 임베딩 차원 $d$의 룩업 테이블(embedding matrix) $E \in \mathbb{R}^{|V| \times d}$다 — 토큰 ID $i$를 입력하면 $i$번째 행 $E_i$를 반환한다.

핵심 가치: **의미가 유사한 토큰은 벡터 공간에서 가까이** 위치하게 학습된다. word2vec의 유명한 예: $\vec{\text{king}} - \vec{\text{man}} + \vec{\text{woman}} \approx \vec{\text{queen}}$. 의미 관계가 벡터 연산으로 포착된다.

## 유사도 측정

두 임베딩 $u, v$의 유사도는 주로 **코사인 유사도**로 측정한다:

$$\text{sim}(u, v) = \frac{u \cdot v}{\|u\| \cdot \|v\|}$$

값의 범위는 $[-1, 1]$이며 1에 가까울수록 유사하다. 크기(magnitude)를 무시하고 방향(direction)만 비교하므로, 문장 길이에 무관하게 의미 유사성을 비교할 수 있다.

## 정적 vs 동적 임베딩

**정적(static) 임베딩** (word2vec·GloVe): 단어마다 고정된 벡터 하나. 훈련 후 바뀌지 않는다. "bank"(금융)와 "bank"(강가)가 동일한 벡터 — 문맥 구분 불가.

**동적(contextual) 임베딩** ([[BERT]]·[[GPT]]): 같은 토큰이라도 주변 문맥에 따라 다른 벡터를 생성한다. "나는 은행에 갔다"와 "강둑 은행에 낚시하러 갔다"에서 "은행"이 다른 벡터가 된다. [[Transformer]]의 각 레이어를 통과하면서 표현이 점점 문맥화된다.

## 두 가지 쓰임새

**Token Embedding (좁은 의미)**: [[Tokenization]] 직후 첫 레이어에서 토큰 ID → 벡터 변환. [[Positional Encoding]]과 더해져 모델 입력이 된다.

**Sentence/Document Embedding (넓은 의미)**: 텍스트 조각 전체를 **단일 고정 차원 벡터**로 압축한 표현. [[BERT]]의 [CLS] 토큰, 전용 임베딩 모델(OpenAI text-embedding-3-large, E5, BGE 등)로 생성한다. [[RAG]]에서 문서 검색, 시맨틱 유사도 비교, 클러스터링에 쓰인다.

## 벡터 데이터베이스

수백만~수십억 벡터를 빠르게 검색하는 FAISS·Pinecone·Weaviate·Chroma 같은 특수 데이터베이스가 있다. 정확한 최근접 이웃(exact NN)은 $O(n \cdot d)$이므로, 대규모에서는 HNSW·IVF 같은 근사 알고리즘(ANN)을 사용한다.

## 관계
- [[Tokenization]]이 텍스트를 토큰 ID로 변환하면, Embedding이 그 ID를 벡터로 변환한다.
- [[RAG]]는 문서 Embedding의 코사인 유사도로 관련 청크를 검색하는 핵심 구성 요소로 Embedding을 사용한다.
- [[BERT]]의 문맥적 Embedding이 정적 임베딩보다 강력한 이유는 동일 토큰에 문맥별 다른 벡터를 부여하기 때문이다.

## 출처
- Mikolov et al. (2013) "Distributed Representations of Words and Phrases" — word2vec.
- Pennington et al. (2014) "GloVe: Global Vectors for Word Representation".
