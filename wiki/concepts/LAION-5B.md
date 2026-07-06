---
type: concept
title: LAION-5B
aliases: [라이온-5B, LAION 5B]
domain: [ai, dataset]
tags: [데이터셋, 멀티모달, 이미지생성, CLIP]
created: 2026-07-04
updated: 2026-07-04
sources: ["[[(2026) From Large AI Models to Agentic AI]]"]
---
# LAION-5B

> 비영리 단체 LAION(Large-scale Artificial Intelligence Open Network)이 오픈 프로젝트로 웹에서 수집한 58억 5천만(5.85B) 개의 이미지-텍스트 페어 멀티모달 사전학습용 오픈소스 데이터셋.

### 1. 개요 및 목적 (Overview & Purpose)
* **목적**: 텍스트를 입력하면 어울리는 이미지를 고해상도로 렌더링하는 이미지 생성형 AI(Stable Diffusion 등)와, 이미지와 텍스트를 동일 벡터 공간으로 결합하는 CLIP(Contrastive Language-Image Pre-training) 같은 **초대형 멀티모달 파운데이션 모델의 교차 도메인 학습 데이터**를 완전히 개방된 형태로 공급하는 것입니다.
* **역사적 배경**: 독점 테크사(OpenAI 등)들이 대규모 멀티모달 데이터를 독점하자, 이에 맞서 오픈소스 커뮤니티인 LAION이 2022년 최초 공개하였습니다.
* **배포 라이선스**: CC BY 4.0 라이선스 하에 배포되나, 데이터셋 자체는 이미지 원본을 포함하지 않고 오직 **웹 링크 주소(URLs) 리스트** 형태로만 배포합니다.

### 2. 데이터 구조 및 스펙 (Data Schema)
* **스펙**: 총 58억 5천만 개의 이미지-텍스트 웹 페어로 구성됩니다.
  * **LAION-2B-en**: 영어 이미지-텍스트 페어 (23.2억 개)
  * **LAION-2B-multi**: 다국어 이미지-텍스트 페어 (22.6억 개)
  * **LAION-1B-nolang**: 자연어 텍스트 감지가 안 되는 클립 페어 (12.7억 개)
* **품질 가드 (CLIP filtering)**: 수집된 무작위 웹 소스 중 데이터 품질을 보증하기 위해 OpenAI의 CLIP ViT-B/32 모델을 가동하여 **이미지 임베딩 벡터와 텍스트 임베딩 벡터의 코사인 유사도(Cosine Similarity)를 측정하고, 스코어가 0.28 이상인 페어**만 선별 수록했습니다.
* **물리적 데이터 포맷**: Parquet 포맷 파일들로 제공되며, 이미지 URL(`url`), 텍스트 캡션(`text`), 이미지 치수(`width`, `height`), CLIP 유사도 스코어(`similarity`), 성인물 분류 스코어(`nsfw`)로 구성됩니다.

### 3. 데이터 예시 (Data Example Snippet)
LAION-5B Parquet 인스턴스를 JSON 구조로 변환한 메타데이터 스펙 스니펫입니다:

```json
{
  "url": "https://images.unsplash.com/photo-1546069901-ba9599a7e63c",
  "text": "A white ceramic bowl filled with a fresh mixed green salad containing sliced radishes, cucumbers, and tomatoes.",
  "width": 640,
  "height": 480,
  "similarity": 0.3245,
  "nsfw": "UNLIKELY"
}
```

### 4. 한계 및 노이즈 (Limitations & Bias)
* **윤리적 및 법적 쟁점 (배포 중단 위기)**: 기계적으로 웹 이미지를 수집(Scraping)하다 보니 아동 성착취물(CSAM), 저작권이 엄격한 예술가들의 상용 이미지, 극단적 폭력물 등이 대량 포함되어 있음이 폭로되었습니다. 이에 따라 2023년 말 단체 차원에서 원본 인덱스 다운로드 서비스를 일시 중단하는 조치가 치러졌으며 저작권법 침해 단체 소송이 진행 중입니다.
* **깨진 링크(Broken URLs)**: 외부 사이트의 이미지 링크 주소만 저장하고 있어 시간이 지남에 따라 이미지 주소가 무효화(404 Page Not Found)되어, 실제로 전체 데이터를 복원 학습하려 할 때 획득 가능한 데이터 볼륨이 줄어드는 링크 수명 만료 문제를 겪습니다.

## 관계
- [[Large Multimodal Model]] 및 [[Diffusion Model]] (안정 확산 모델 등)의 이미지 인코더/디코더를 학습시키는 전속 데이터 소스로 투입되었습니다.
- [[Common Crawl]]의 원시 이미지 태그 추출 노하우와 가중치 필터링이 아키텍처적으로 상속되어 탄생했습니다.

## 출처
- [[(2026) From Large AI Models to Agentic AI]]
