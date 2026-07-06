---
type: concept
title: MS MARCO
aliases: [MS-MARCO, 마이크로소프트 마르코]
domain: [ai, dataset]
tags: [데이터셋, 언어모델, RAG, 정보검색]
created: 2026-07-04
updated: 2026-07-04
sources: ["[[(2026) From Large AI Models to Agentic AI]]"]
---
# MS MARCO

> Microsoft가 Bing 검색 엔진의 익명 검색 쿼리와 검색 결과 웹 페이지 단락을 활용해 구축한 RAG(검색 증강 생성) 및 정보검색(IR) 훈련/평가용 대규모 벤치마크 데이터셋.

### 1. 개요 및 목적 (Overview & Purpose)
* **목적**: 기계가 정형화된 책 속의 지문만 읽고 답하는 수준을 넘어, 실제 사용자들이 포털에 검색하는 구어체 질의(Query)에 대응하여, 검색된 여러 웹 문서 단락(Passages) 중 정답 단락을 찾아내고(Retrieval/Ranking) 이를 종합해 완결된 자연어 정답을 작성하는(Reading/Generation) 일련의 RAG 역량을 훈련하고 평가하는 것입니다.
* **역사적 배경**: Microsoft가 2016년 최초 릴리즈한 뒤 정보검색(Information Retrieval) 및 독해(MRC) 연구를 위한 가장 영향력 있는 실무 벤치마크로 기능해 왔습니다.
* **배포 라이선스**: 비상업적 학술 목적으로 무료 사용 및 배포 가능합니다.

### 2. 데이터 구조 및 스펙 (Data Schema)
* **스펙**: 약 100만 개 이상의 실제 Bing 익명 검색 질의(Queries)와, 검색 크롤러가 수집한 각 쿼리당 약 10개씩의 웹 페이지 추출 단락(Passages), 그리고 사람이 직접 작성한 고품질 정답(Answers) 18만 개로 구성됩니다.
* **주요 세부 과제**:
  * **Passage Retrieval & Ranking**: 주어진 쿼리에 대해 관련성 순서대로 10개의 단락을 정확히 정렬하는 스코어링 태스크.
  * **Question Answering (RAG)**: 관련 단락들을 입력 인풋으로 삼아, 사용자가 실제로 질문한 쿼리에 대답하는 텍스트 생성 태스크.
* **물리적 데이터 포맷**: `query_id`, `query`, `passages` (개별 단락 텍스트와 정답 부합 여부 식별자 `is_selected` 포함), `answers`의 관계형 구조 JSON.

### 3. 데이터 예시 (Data Example Snippet)
MS MARCO의 QA 및 Passage Retrieval용 JSON Lines 데이터 스니펫 예시입니다:

```json
{
  "query_id": 401827,
  "query": "구글 트랜스포머 논문 발표 연도",
  "passages": [
    {
      "passage_text": "Transformer 아키텍처는 2017년 Google DeepMind 및 구글 브레인 연구진이 'Attention Is All You Need' 논문에서 처음 제안했습니다.",
      "is_selected": 1
    },
    {
      "passage_text": "Attention Is All You Need 논문은 머신러닝의 패러다임을 바꾼 중요한 이정표가 되었으며 수만 번 인용되었습니다.",
      "is_selected": 0
    }
  ],
  "answers": [
    "구글의 Transformer 논문은 2017년에 발표되었습니다."
  ]
]
```

### 4. 한계 및 노이즈 (Limitations & Bias)
* **익명 쿼리의 노이즈**: 실제 인터넷 검색 쿼리를 수집하다 보니 오타, 비문, 불완전하거나 단편적인 검색어(예: "트랜스포머 몇년")가 많아 정합성 있는 인코딩 학습 시 전처리가 필수적입니다.
* **인간 주석가 편향 (Human Label Bias)**: 여러 단락 중 정답 단락을 고르고 답변 문장을 쓰는 과정에 크라우드소싱 주석가의 주관적 편향이 개입되어, 다른 단락에 더 상세한 정답 정보가 포함되어 있음에도 편향되게 오레이블링(Miss-labeling)된 데이터가 일부 누적되어 있습니다.

## 관계
- [[RAG]] (검색 증강 생성) 아키텍처를 구현하고 임베딩 벡터 디스크립터를 평가할 때, 검색 성공률을 검증하는 기준 데이터셋으로 필수 활용됩니다.
- [[Agentic AI]]가 웹 리서치 도구([[Tool Use]])를 사용해 최적의 팩트를 쿼리하여 메모리를 확보하는 과정의 프로토콜 최적화에 적용됩니다.

## 출처
- [[(2026) From Large AI Models to Agentic AI]]
