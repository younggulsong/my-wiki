---
type: concept
title: BERT
aliases: [Bidirectional Encoder Representations from Transformers, 버트, RoBERTa, ALBERT, DistilBERT]
domain: [ai]
tags: [딥러닝, 언어모델, Transformer, 자연어처리]
origin: background
created: 2026-06-27
updated: 2026-06-27
builds_on: ["[[Transformer]]", "[[Self-Supervised Learning]]"]
relates_to: ["[[GPT]]", "[[Fine-tuning]]", "[[Embedding]]"]
sources: []
---
# BERT

> **Bidirectional Encoder Representations from Transformers**의 약어로, [[Transformer]] 인코더만으로 구성되어 마스킹된 토큰 예측(MLM)으로 양방향 문맥을 학습하는 사전학습 언어 모델 (Devlin et al., 2019).

## GPT와의 근본적 차이

[[GPT]]는 인과적 마스킹으로 왼쪽→오른쪽만 본다:

$$P(x_t \mid x_1, \ldots, x_{t-1})$$

BERT는 마스킹된 토큰 $x_m$을 **양방향 전체 문맥**으로 복원한다:

$$P(x_m \mid x_1, \ldots, x_{m-1},\; \texttt{[MASK]},\; x_{m+1}, \ldots, x_T)$$

"그가 **은행**에 앉았다"에서 `은행`이 금융기관인지 강가인지 판단하려면 앞뒤 문맥이 모두 필요하다. BERT는 이 양방향성이 핵심 강점이다.

## 사전학습 목적함수

**MLM (Masked Language Modeling)**: 전체 토큰의 15%를 무작위로 선택한 뒤:
- 80%는 `[MASK]`로 치환 → 복원 학습
- 10%는 임의 토큰으로 치환 → 노이즈 강건성
- 10%는 원래 토큰 유지 → 표현 안정성

**NSP (Next Sentence Prediction)**: 두 문장이 실제로 연속인지 예측한다. 그러나 RoBERTa(2019)가 NSP를 제거해도 성능이 유지되거나 향상됨을 보여, 이후 모델에서는 대부분 삭제됐다.

## 특수 토큰과 [CLS]

BERT는 입력 앞에 `[CLS]`(classification) 토큰을, 문장 사이와 끝에 `[SEP]`(separator) 토큰을 붙인다. 모든 레이어를 통과한 `[CLS]` 토큰의 최종 표현은 시퀀스 전체를 응집한 벡터로 여겨지며, 분류 태스크의 입력으로 사용된다.

$$h_{\texttt{[CLS]}} \in \mathbb{R}^{d_{\text{model}}}$$

이 벡터 위에 선형 레이어 하나를 얹어 [[Fine-tuning]]하면 감성 분류·텍스트 함의(entailment) 같은 과제를 빠르게 처리할 수 있다.

## Fine-tuning 패러다임

BERT 이전에는 과제마다 아키텍처를 새로 설계했다. BERT 이후의 표준:

1. 대규모 코퍼스에서 BERT 사전학습.
2. 소량 레이블 데이터로 전체 모델 + 간단한 헤드를 [[Fine-tuning]].

이 패러다임으로 NLP 11개 벤치마크를 2019년에 동시에 갱신했다.

## BERT는 생성 모델이 아니다

인코더만 사용하므로 새 텍스트를 생성할 수 없다. 텍스트를 **표현(representation)으로 변환**하는 데 특화된다. 문장·문서 수준 [[Embedding]]을 얻는 인코더로도 널리 쓰이며, [[RAG]] 시스템의 검색 인코더로도 자주 활용된다.

## 주요 변형

| 모델 | 차이점 |
|------|--------|
| RoBERTa | NSP 제거, 더 많은 데이터·배치 |
| ALBERT | 파라미터 공유로 크기 절감 |
| DistilBERT | Knowledge Distillation으로 BERT의 60% 크기 |
| DeBERTa | 분리된 위치·내용 어텐션으로 성능 향상 |

## 관계
- [[GPT]]는 동일한 [[Transformer]] 위에서 단방향 자기회귀 생성을 택한 상호보완적 설계다.
- [[Fine-tuning]]의 표준 패러다임을 NLP에 확립한 모델이다.
- BERT의 문맥적 [[Embedding]]은 [[RAG]] 검색 인코더로 자주 활용된다.

## 출처
- Devlin et al. (2019) "BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding".
- Liu et al. (2019) "RoBERTa: A Robustly Optimized BERT Pretraining Approach".
