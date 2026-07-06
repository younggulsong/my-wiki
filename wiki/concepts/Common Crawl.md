---
type: concept
title: Common Crawl
aliases: [커먼 크롤, CommonCrawl]
domain: [ai, dataset]
tags: [데이터셋, 언어모델, 사전학습, 웹크롤링]
created: 2026-07-04
updated: 2026-07-04
sources: ["[[(2026) From Large AI Models to Agentic AI]]"]
---
# Common Crawl

> 전 세계 인터넷 상의 수십억 개 웹 페이지를 정기적으로 크롤링하여 누구나 무료로 다운로드하고 가공할 수 있도록 아카이빙된 페타바이트(PB)급 초대형 원시 웹 데이터셋.

### 1. 개요 및 목적 (Overview & Purpose)
* **목적**: 기계학습 연구자 및 개발자들에게 전 세계 웹 사이트의 텍스트와 원시 HTML을 무료로 공개하여, 대규모 언어 모델(LLM)의 비지도 사전학습(Self-Supervised Pre-training)에 필요한 지식 베이스를 공급하는 것입니다.
* **역사적 배경**: 비영리 단체인 Common Crawl Foundation에서 2008년부터 주기적으로 수집 및 관리하고 있습니다. 초기에는 검색엔진 연구용으로 구축되었으나, GPT-3 및 LLaMA 등 현대 모든 트랜스포머 기반 거대 모델들의 절대적인 비지배적 사전학습 소스로 부각되었습니다.
* **라이선스**: 크리에이티브 커먼즈 등의 라이선스 조건을 타겟 사이트의 로봇 배제 표준(`robots.txt`)을 준수하여 가공하며, 퍼블릭 도메인으로 무료 개방됩니다.

### 2. 데이터 구조 및 스펙 (Data Schema)
* **스펙**: 매달 약 20억~30억 개의 웹 페이지가 추가되며, 전체 누적 데이터 볼륨은 수십 Petabytes에 달합니다.
* **물리적 데이터 포맷**: 데이터셋은 다음과 같은 3가지 아카이브 형태로 제공됩니다:
  * **WARC (Web ARChive)**: 요청/응답 HTTP 헤더와 원본 HTML 소스 코드 전체를 압축한 원시 데이터.
  * **WAT (Web Analysis Archive)**: WARC 파일을 파싱하여 링크 구조, HTML 태그 분석, 메타데이터만 추출한 JSON 형태의 분석 데이터.
  * **WET (Web Text Extraction)**: HTML 태그를 모두 제거하고 인코딩 변환을 거쳐 순수 플레인 텍스트(Plain Text)만 남겨둔 텍스트 추출 데이터. (LLM 사전학습에 직접 인풋으로 사용됨)

### 3. 데이터 예시 (Data Example Snippet)
WET(Web Text Extraction) 포맷 파일의 물리적 텍스트와 아카이브 메타데이터 헤더 예시 스니펫입니다:

```http
WARC/1.0
WARC-Type: conversion
WARC-Target-URI: https://example.com/ai-history
WARC-Date: 2026-07-04T00:15:30Z
WARC-Record-ID: <urn:uuid:f1a23c4e-56d7-8e9f-0a1b-2c3d4e5f6a7b>
Content-Length: 420
Content-Type: text/plain

Artificial Intelligence: A Brief Overview of Deep Learning
Deep learning is a subset of machine learning, which is essentially a neural network with three or more layers. These neural networks attempt to simulate the behavior of the human brain—albeit far from matching its ability—allowing it to "learn" from large amounts of data.
For more information, visit our main page at https://example.com.
```

### 4. 한계 및 노이즈 (Limitations & Bias)
* **노이즈 및 저품질 콘텐츠**: 기계적 번역 스팸, 무의미한 도박/성인 광고물, 중복된 문장(보일러플레이트, 내비게이션 바 메뉴 등)이 다량 유입되어 가공되지 않은 상태에서는 학습 효율을 급격히 떨어뜨립니다.
* **편향성 및 유해성**: 인터넷 웹 전반에서 긁어오기 때문에 성적 편향, 폭력적 혐오 발언, 개인식별정보(PII) 누출의 리스크가 큽니다.
* **정제 비용**: 그대로 모델 학습에 사용하지 못하며, AI 연구사들은 Common Crawl을 수집한 뒤 고도의 정제 필터(예: C4, RefinedWeb 등의 휴리스틱 규칙 및 분류기를 활용한 품질 필터링)를 독립 설계하여 데이터의 90% 이상을 폐기하고 남은 고품질 데이터만 사용합니다.

## 관계
- [[C4]] 및 [[The Pile]]은 이 **Common Crawl** 데이터를 기반으로 중복 제거 및 텍스트 품질 정제 가공을 거쳐 구축된 고품질 파생 데이터셋들입니다.
- 이 데이터의 플레인 텍스트 추출물은 [[Large Language Model]] 및 [[Agentic AI]]의 인지 능력 배양을 위한 기본 지식 사전학습 데이터로 투입됩니다.

## 출처
- [[(2026) From Large AI Models to Agentic AI]]
