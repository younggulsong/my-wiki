---
type: concept
title: Tokenization
aliases: [토크나이제이션, 토크나이저, 토큰화, BPE, Byte Pair Encoding, WordPiece, SentencePiece, 서브워드 분할]
domain: [ai]
tags: [자연어처리, 전처리]
origin: background
created: 2026-06-27
updated: 2026-06-27
builds_on: []
relates_to: ["[[Embedding]]", "[[GPT]]", "[[Transformer]]"]
sources: []
---
# Tokenization

> 텍스트를 신경망이 처리할 수 있는 정수 ID 시퀀스(토큰)로 변환하는 과정.

## 왜 토큰인가

신경망은 실수 연산만 가능하다. 문자열을 직접 넣을 수 없으므로, 텍스트를 먼저 **토큰**이라는 단위로 쪼개고 각 토큰에 정수 ID를 부여한다. 이 ID가 [[Embedding]] 레이어의 룩업 테이블을 거쳐 실수 벡터가 되고, 비로소 [[Transformer]]의 입력이 된다.

토크나이저는 언어 모델의 **어휘집(vocabulary)**을 정의한다 — 모델이 이해하고 생성할 수 있는 원자 단위의 목록.

## 세 가지 수준

**문자(character) 수준**: 'h', 'e', 'l', 'l', 'o'처럼 문자 하나가 토큰. 어휘집이 작지만(~100개) 시퀀스가 길어지고, 단어 의미를 단위로 처리하지 못한다.

**단어(word) 수준**: "hello", "world"처럼 공백 기준 분할. 직관적이지만 어휘집이 수십만 개로 커지고, "running"·"run"·"runner"가 무관한 ID를 갖는 OOV(Out-Of-Vocabulary) 문제가 생긴다.

**서브워드(subword) 수준**: 두 방식의 절충. 현대 LLM이 모두 채택하는 방식이다.

## BPE (Byte Pair Encoding)

가장 널리 쓰이는 서브워드 알고리즘이다. 과정:

1. 텍스트를 바이트(또는 문자) 단위로 초기화한다.
2. 훈련 코퍼스에서 **가장 자주 등장하는 인접 쌍**을 찾아 새 토큰으로 합친다.
3. 원하는 어휘집 크기 $|V|$에 도달할 때까지 반복한다.

예: "low", "lower", "newest", "widest" 코퍼스에서 반복하면 `l o w`, `e r`, `n e w`, `e s t`, `w i d` 등의 서브워드가 만들어진다. 빈도 높은 단어는 단일 토큰으로, 희귀 단어는 서브워드 조합으로 처리된다 — OOV 문제가 없다.

## 어휘집 크기와 효율

| 모델 | 알고리즘 | $\|V\|$ |
|------|---------|--------|
| GPT-2 | BPE | 50,257 |
| BERT | WordPiece | 30,522 |
| LLaMA 3 | BPE | 128,256 |
| GPT-4 (추정) | tiktoken BPE | ~100,000 |

어휘집이 크면 같은 텍스트를 **더 적은 토큰**으로 표현할 수 있어 컨텍스트 효율이 높아진다. 반면 [[Embedding]] 행렬 $E \in \mathbb{R}^{|V| \times d}$ 크기가 커지고, 드문 토큰의 표현 학습이 부족해진다.

## 다국어 불평등

영어 중심으로 설계된 토크나이저는 한국어·중국어·아랍어 같은 언어에서 같은 의미의 텍스트를 영어보다 **2~5배 더 많은 토큰**으로 쪼갠다. 이는 컨텍스트 창(context window)의 효율적 사용을 저해하고, 토큰 수 기반 과금 시 불리하게 작용한다.

## 토크나이저는 모델에 묶여 있다

훈련 때 쓴 토크나이저를 추론 때도 반드시 동일하게 써야 한다. 다른 토크나이저를 쓰면 ID가 달라져 모델이 완전히 다른 [[Embedding]]을 조회하게 된다.

## 관계
- [[Embedding]]은 토큰 ID를 벡터로 변환하는 다음 단계다.

## 출처
- Sennrich et al. (2016) "Neural Machine Translation of Rare Words with Subword Units" — BPE를 NLP에 도입.
- Kudo & Richardson (2018) "SentencePiece: A simple and language independent subword tokenizer and detokenizer".
