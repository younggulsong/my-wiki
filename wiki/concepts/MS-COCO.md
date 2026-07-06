---
type: concept
title: MS-COCO
aliases: [COCO, Common Objects in Context, MS COCO]
domain: [ai, dataset]
tags: [데이터셋, 비전모델, 객체검출, 세그멘테이션, 멀티모달]
created: 2026-07-04
updated: 2026-07-04
sources: ["[[(2026) From Large AI Models to Agentic AI]]", "[[(2026) Exploring Agentic Visual Analytics]]"]
---
# MS-COCO

> Microsoft가 주도하여 일상적인 복잡한 다중 객체 환경 내 사물들의 위치 감지, 정밀 경계면 분할, 그리고 자연어 설명 캡션 훈련을 위해 구축한 비전 및 멀티모달 대표 데이터셋.

### 1. 개요 및 목적 (Overview & Purpose)
* **목적**: 기계가 중심 사물 하나만 분류하는 단순 지능([[ImageNet]])을 넘어, 복잡한 일상적 컨텍스트(Context) 속에서 **(1) 어떤 사물들이 동시에 존재하는지(Classification), (2) 사물들의 2D 박스 위치가 어디인지(Object Detection), (3) 사물의 실제 외곽 경계선을 픽셀 단위로 정확히 분할(Instance Segmentation)**할 수 있는지 정밀 평가하고 훈련하는 것입니다.
* **역사적 배경**: Microsoft와 비전 연구 학계가 2014년 최초 공개하였으며, 이후 욜로(YOLO), 마스크 R-CNN(Mask R-CNN) 등 현대 모든 실시간 물체 검출 알고리즘 성능의 절대적인 벤치마킹 표준으로 자리매김하였습니다.
* **배포 라이선스**: 크리에이티브 커먼즈 라이선스(CC BY 4.0) 하에 공개되어 비상업적 및 상업적 데이터 활용이 가능합니다.

### 2. 데이터 구조 및 스펙 (Data Schema)
* **스펙**: 328,000장 이상의 이미지와 그 내부 사물들에 대한 250만 개의 기하학적 주석(Annotations)을 포함합니다. 클래스는 사람, 자전거, 식기 등 일상적인 80개 범주로 고정됩니다.
* **주요 태스크 세부 구조**:
  * **Object Detection & Keypoint**: 80개 사물의 2D Box 좌표 및 인간 행동 관절 점(Keypoint, 17개 포인트) 매핑.
  * **Stuff Segmentation**: 하늘, 바다, 잔디 등 비정형 배경(Stuff) 영역 분할.
  * **Image Captioning**: 1장 이미지당 사람이 직접 쓴 5개의 자연어 설명 문장 캡션 페어 제공.
* **물리적 데이터 포맷**: JSON 파일 형태이며, 이미지 정보셋(`images`), 카테고리 정보셋(`categories`), 경계면 폴리곤 픽셀 좌표(`segmentation`), 2D 박스 좌표(`bbox`)가 유기적인 외래키 구조로 엮여 있습니다.

### 3. 데이터 예시 (Data Example Snippet)
MS-COCO의 정밀 Instance Segmentation 및 Object Detection 용 JSON 어노테이션 명세 스니펫입니다:

```json
{
  "images": [
    {
      "id": 240182,
      "width": 640,
      "height": 480,
      "file_name": "COCO_train2014_000000240182.jpg"
    }
  ],
  "categories": [
    {"id": 1, "name": "person", "supercategory": "animal"},
    {"id": 2, "name": "bicycle", "supercategory": "vehicle"}
  ],
  "annotations": [
    {
      "id": 1002341,
      "image_id": 240182,
      "category_id": 1,
      "segmentation": [[150.5, 80.0, 180.0, 120.5, 220.0, 310.5, 140.0, 310.5]],
      "area": 14500.8,
      "bbox": [140.0, 80.0, 80.0, 230.5],
      "iscrowd": 0
    }
  ]
}
```

### 4. 한계 및 노이즈 (Limitations & Bias)
* **어노테이션 오차 및 비용**: 사람 주석가가 2D 이미지 속 사물의 모서리를 클릭해 다각형 폴리곤(`segmentation`) 좌표를 따기 때문에, 경계가 겹치거나 투명한 객체(유리컵 등)의 분할선 픽셀 오차가 상존하며 구축 단가가 극도로 비쌉니다.
* **서구 문화 편향**: 수집된 이미지가 미국 등 주로 서구권의 평범한 가정집이나 거리 풍경에 집중되어 있어, 비서구권 고유의 식기나 전통 의상, 거리 표지판 등을 감지할 때 오검출률이 높게 측정되는 문화적 편향 리스크를 안고 있습니다.

## 관계
- 이미지 캡션 데이터셋으로 활용되어, 컴퓨터 비전과 NLP를 연결하는 [[Large Multimodal Model]] 학습의 근원지가 되었습니다.
- [[Agentic AI]]가 주변 물리 기기나 스마트 카메라 이미지에서 위험 요소를 감지하고 공간을 인식하는 인지(Perception) 레이어 훈련에 연동됩니다.

## 출처
- [[(2026) From Large AI Models to Agentic AI]]
- [[(2026) Exploring Agentic Visual Analytics]]
