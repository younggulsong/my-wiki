---
type: concept
title: The Pile
aliases: [더 파일, Pile]
domain: [ai, dataset]
tags: [데이터셋, 언어모델, 사전학습, 다양성텍스트]
created: 2026-07-04
updated: 2026-07-04
sources: ["[[(2026) From Large AI Models to Agentic AI]]"]
---
# The Pile

> EleutherAI가 22개의 상이한 고품질 도메인 지식 텍스트를 병합하여 구축한 825GB 규모의 대형 언어 모델 사전학습용 오픈소스 다양성 데이터셋.

### 1. 개요 및 목적 (Overview & Purpose)
* **목적**: 기존 단일 웹 크롤러(Common Crawl) 기반 학습이 갖는 편향성을 차단하고, 수학, 학술 연구, 코드, 역사적 텍스트 등 도메인 다양성을 극대화하여 거대 모델의 다학제적 상식, 논리 추론, 전문 지식 이해 능력을 육성하는 것입니다.
* **역사적 배경**: 오픈소스 AI 연구 그룹인 EleutherAI가 GPT-Neo, GPT-J 등의 자체 자율 모델을 사전학습시키기 위해 2020년 말 릴리즈하였습니다.
* **배포 라이선스**: 아카이브에 포함된 22개 서브 데이터셋별 각기 다른 오픈소스 라이선스 및 퍼블릭 도메인을 따릅니다.

### 2. 데이터 구조 및 스펙 (Data Schema)
* **스펙**: 총 약 3,000억 개의 토큰(Tokens)을 포함하는 825 GiB 분량의 무압축 플레인 텍스트.
* **서브 도메인 구성**: 총 22개의 고품질 텍스트 서브셋으로 기하학적 가중치가 반영되어 구성됩니다:
  * **Pile-CC (Common Crawl 정제본)**: 27%
  * **PubMed Central & PubMed Abstracts (의생명 과학)**: 15.2%
  * **GitHub (오픈소스 코드)**: 7.6%
  * **USPT (미국 특허 데이터베이스)**: 5.6%
  * **FreeLaw (법률 명세서)**: 3.8%
  * **Wikipedia, Gutenberg, Books3, arXiv, StackExchange** 등 포함.
* **물리적 데이터 포맷**: 개별 도큐먼트 텍스트와 서브셋 출처 메타데이터가 한 줄씩 기입된 JSON Lines(JSONL) 형식.

### 3. 데이터 예시 (Data Example Snippet)
The Pile의 원시 JSON Lines 포맷 데이터 예시 스니펫입니다:

```json
{"text": "Substituted hydrazines. Part II. The action of methyl iodide on phenylhydrazine...\nIn a previous paper (J. Chem. Soc., 1903, 83, 111) it was shown that when methyl iodide acts on phenylhydrazine, a mixture of products is formed...", "meta": {"pile_set_name": "PubMed Central"}}
{"text": "def calculate_median(lst):\n    \"\"\"Calculates the median of a given numerical list\"\"\"\n    sorted_lst = sorted(lst)\n    n = len(sorted_lst)\n    if n % 2 == 1:\n        return sorted_lst[n // 2]\n    else:\n        return (sorted_lst[n // 2 - 1] + sorted_lst[n // 2]) / 2", "meta": {"pile_set_name": "Github", "language": "Python"}}
```

### 4. 한계 및 노이즈 (Limitations & Bias)
* **저작권 라이선스 충돌 (Books3 리스크)**: 소설 및 단행본 스캔 텍스트가 대량 포함된 `Books3` 서브셋의 저작권 위반 여부가 법률적 쟁점으로 떠오르며, 향후 배포 사이트에서 삭제되거나 메타(Meta) LLaMA 3 등 후속 대형 모델 학습 시 해당 도메인 배제가 의무화되는 결과를 초래했습니다.
* **특정 도메인 편향**: 영어(English) 이외의 타 언어 텍스트 비중이 극히 미미하여 다국어 학습에는 적합하지 않습니다.

## 관계
- [[The Stack]]은 The Pile의 Github 서브셋 경험을 계승해 독립 개발된 코드 데이터셋입니다.
- 이 데이터셋으로 학습된 모델은 다양한 [[Large Language Model]]의 기초 지식을 체계화하는 백본이 되었습니다.

## 출처
- [[(2026) From Large AI Models to Agentic AI]]
