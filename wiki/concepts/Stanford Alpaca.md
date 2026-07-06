---
type: concept
title: Stanford Alpaca
aliases: [스탠포드 알파카, Alpaca 데이터셋]
domain: [ai, dataset]
tags: [데이터셋, 언어모델, 정렬, SFT]
created: 2026-07-04
updated: 2026-07-04
sources: ["[[(2026) From Large AI Models to Agentic AI]]"]
---
# Stanford Alpaca

> 스탠포드 대학교 연구진이 OpenAI의 text-davinci-003 API를 활용해 Self-Instruct 방식으로 자동 생성한 52,000(52K)개의 지시어-응답 페어 정렬(Alignment)용 데이터셋.

### 1. 개요 및 목적 (Overview & Purpose)
* **목적**: 거대 독점 모델의 대화 지시 능력을 소형 오픈소스 언어 모델(LLaMA-7B 등)에 지시 미세조정(SFT, Supervised Fine-Tuning) 형태로 모사 학습(Distillation)시켜, 극히 낮은 비용으로 고성능 챗봇 비서를 구축하는 것입니다.
* **역사적 배경**: 2023년 3월 스탠포드 대학교 연구진이 발표하여 LLaMA 기반의 오픈소스 대형 언어 모델 정렬 경쟁의 기폭제가 되었습니다.
* **배포 라이선스**: 연구 목적으로만 사용 가능한 비상업적 학술 라이선스(CC BY-NC 4.0)를 따릅니다.

### 2. 데이터 구조 및 스펙 (Data Schema)
* **스펙**: 총 52,002개의 고유한 인스트럭션 데이터 인스턴스.
* **구축 기법 (Self-Instruct)**: 인간이 직접 지시사항을 노작하지 않고, 175개의 고품질 인간 작성 Seed 작업을 바탕으로 LLM에게 "유사한 새로운 지시사항을 무작위 생성해 달라"고 API를 연쇄 호출해 기계적으로 자동 대량 증식하는 방식을 채택했습니다.
* **물리적 데이터 필드**: 개별 인스턴스는 다음과 같은 3가지 JSON 데이터 구조로 기입됩니다:
  * `instruction`: 에이전트가 수행해야 하는 상위 지시나 문제 (필수).
  * `input`: 지시를 해결하는 데 부가적으로 필요한 도큐먼트나 맥락 정보 (옵션).
  * `output`: 지시와 맥락을 바탕으로 생성되어야 하는 타겟 정답/답변 (필수).

### 3. 데이터 예시 (Data Example Snippet)
Stanford Alpaca 데이터셋의 JSON 파일 내부 구조 스니펫입니다:

```json
[
  {
    "instruction": "이메일 제목을 보고 해당 메일이 스팸(Spam)인지 정상(Ham)인지 분류해라.",
    "input": "제목: [광고] 오늘 단 하루! 비트코인 투자 100% 보장!",
    "output": "이 이메일은 광고성 정보와 비정상적인 수익률 보장 문구를 포함하고 있으므로 '스팸(Spam)'으로 분류됩니다."
  },
  {
    "instruction": "대한민국의 수도는 어디인가?",
    "input": "",
    "output": "대한민국의 수도는 서울특별시입니다."
  }
]
```

### 4. 한계 및 노이즈 (Limitations & Bias)
* **상용 경쟁 제한 (OpenAI TOS 충돌)**: OpenAI의 서비스 약관(Terms of Service)은 "OpenAI API에서 얻은 모델 결과물로 OpenAI와 상업적으로 경쟁하는 모델을 학습시키는 행위"를 원천 금지하고 있어, 본 데이터로 훈련한 모델은 상업적 웹 서비스로 배포 불가능합니다.
* **환각(Hallucination)의 복제**: text-davinci-003가 내놓은 오답이나 그럴듯한 거짓말(환각)이 데이터셋에 그대로 스며들어 있어, 소형 모델이 이를 학습했을 때 정합성이 결여되고 겉으로는 유창해 보이지만 팩트 오류를 쏟아내는 '말만 번지르르한 챗봇' 현상을 유발합니다.

## 관계
- 메타의 LLaMA 모델을 이 **Stanford Alpaca** 데이터셋으로 훈련한 결과물이 소형 고효율 챗봇 모델의 시초인 `Alpaca-7B`입니다.
- 이 데이터셋의 등장은 향후 [[Agentic AI]]가 상위 자연어 명령을 수용하는 정렬 레이어(SFT)를 구축하는 데 기초가 되었습니다.

## 출처
- [[(2026) From Large AI Models to Agentic AI]]
