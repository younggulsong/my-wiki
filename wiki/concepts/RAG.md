---
type: concept
title: RAG
aliases: [Retrieval-Augmented Generation, 검색 증강 생성, 검색 보강 생성]
domain: [ai]
tags: [LLM, 정보검색, 생성모델]
origin: background
created: 2026-06-27
updated: 2026-06-28
builds_on: ["[[Embedding]]"]
relates_to: ["[[GPT]]", "[[Hallucination]]", "[[Fine-tuning]]", "[[BERT]]", "[[Agentic AI]]", "[[Graph RAG]]"]
sources: ["[[(2026) From Large AI Models to Agentic AI]]"]
---
# RAG

> **Retrieval-Augmented Generation**(검색 증강 생성)의 약어로, 질의와 유사한 문서를 외부 저장소에서 검색해 프롬프트에 주입함으로써, LLM의 지식 한계와 [[Hallucination]]을 보완하는 아키텍처 패턴.

## 동기

LLM의 지식은 사전학습 컷오프에 고정되어 있고, 특수 도메인 지식을 파라미터에 넣으려면 비싼 [[Fine-tuning]]이 필요하다. RAG는 이를 **검색 시간에 외부 문서를 끌어와 프롬프트에 추가**하는 방식으로 우회한다.

## 기본 파이프라인

**색인 단계** (오프라인):
1. 문서를 청크(chunk)로 분할.
2. 각 청크를 [[Embedding]] 모델로 벡터화.
3. 벡터 데이터베이스에 저장.

**질의 단계** (런타임):

$$\text{score}(q, d_i) = \frac{E(q) \cdot E(d_i)}{\|E(q)\| \cdot \|E(d_i)\|}$$

질의 $q$의 [[Embedding]] $E(q)$와 각 문서 청크 $E(d_i)$의 코사인 유사도로 상위 $k$개를 검색해 프롬프트에 삽입한다.

**생성 단계**:
```
[검색된 청크 1]
[검색된 청크 2]
...
질문: {query}
답변:
```
이 프롬프트를 LLM에 넣어 근거 기반 응답을 생성한다.

## RAG vs Fine-tuning

| | RAG | [[Fine-tuning]] |
|--|--|--|
| 지식 갱신 | 문서 추가만 (즉각) | 재학습 필요 |
| 출처 명시 | 가능 | 불가 |
| 추론 비용 | 검색 오버헤드 | 기본 모델과 동일 |
| 적합 용도 | 최신 지식·도메인 문서 | 행동 양식·도메인 언어 |

## Advanced RAG

**Naive RAG의 한계**: 검색 품질이 전체를 제한하고("garbage in, garbage out"), 청크 경계에서 문맥이 잘리며, 검색된 내용과 LLM 내부 지식이 충돌할 수 있다.

개선 기법:
- **하이브리드 검색**: 밀집 벡터 검색(의미 유사도) + 희소 BM25(키워드 매칭)를 결합해 재순위(reranking).
- **HyDE** (Hypothetical Document Embeddings): 질의 대신 "이 질문에 대한 가상 답변"을 LLM으로 생성하고 그 임베딩으로 검색. 질의-문서 임베딩 분포 불일치 완화.
- **계층적 청킹**: 요약 청크(코스)와 상세 청크(파인)를 이중 색인하여 넓은 범위 검색 후 세부 내용 주입.
- **Self-RAG**: LLM이 검색 필요 여부를 스스로 판단하고, 검색된 내용의 관련성을 자체 평가.
- **[[Graph RAG]]**: 지식 그래프와 커뮤니티 요약을 활용해 청크 검색만으로 놓치기 쉬운 글로벌 질문과 다중 홉 관계 질문을 보완.

## 관계
- [[Hallucination]] 완화가 RAG의 가장 큰 동기이지만, 검색 실패 시 오히려 오류가 생길 수 있다.
- [[Embedding]]의 품질이 검색 성능을 직접 결정한다 — RAG의 핵심 병목.
- 단순 벡터 검색 청크에 의존하는 일반 RAG와 달리, [[Graph RAG]]는 전체 지식 그래프의 커뮤니티 요약을 기반으로 작동해 거시적 글로벌 질의에 강하다.
- [[Agentic AI]]의 Knowledge Base 레이어에서 [[Graph RAG]]로 확장 운용된다.

## 출처
- Lewis et al. (2020) "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks" — Facebook AI Research.
- Gao et al. (2023) "Retrieval-Augmented Generation for Large Language Models: A Survey".
- [[(2026) From Large AI Models to Agentic AI]] — Graph RAG 및 KG 기반 외부 학습 정리.
