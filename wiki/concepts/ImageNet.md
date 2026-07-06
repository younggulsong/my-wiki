---
type: concept
title: ImageNet
aliases: [이미지넷, ImageNet 데이터셋]
domain: [ai, dataset]
tags: [데이터셋, 비전모델, 사전학습, 이미지분류]
created: 2026-07-04
updated: 2026-07-04
sources: ["[[(2026) From Large AI Models to Agentic AI]]"]
---
# ImageNet

> 프린스턴 대학교 페이페이 리(Fei-Fei Li) 교수팀이 WordNet 명사 사전 계층 구조에 맞추어 수집하고 라벨링한 1,400만 장 이상의 세계 최대 규모 컴퓨터 비전 사전학습용 이미지 데이터베이스.

### 1. 개요 및 목적 (Overview & Purpose)
* **목적**: 기계가 인간처럼 시각적 사물(개, 고양이, 자동차 등)을 정밀하게 분류(Classification)하고 감지할 수 있도록, 대규모 시각 지식 베이스를 공급하여 범용적인 이미지 표상(Visual Representation) 능력을 학습시키는 것입니다.
* **역사적 배경**: 2009년 최초 배포되었습니다. 이후 2010년부터 2017년까지 개최된 **ILSVRC (ImageNet Large Scale Visual Recognition Challenge)** 대회를 통해 딥러닝 혁명의 기폭제가 된 AlexNet(2012), ResNet(2015) 등의 마일스톤 비전 아키텍처들을 탄생시킨 유서 깊은 산실입니다.
* **배포 라이선스**: 연구 및 교육 목적으로 무료 사용 가능하나, 상업적 이용 시 이미지 원 저작자의 권리와 라이선스를 준수해야 합니다.

### 2. 데이터 구조 및 스펙 (Data Schema)
* **스펙**: WordNet의 약 21,841개 카테고리(Synsets, 유의어 집합)에 따라 분류된 총 1,419만 장 이상의 고해상도 자연어 매핑 이미지.
* **ILSVRC 표준 챌린지 셋 (ImageNet-1k)**:
  * 전체 데이터셋 중 가장 널리 쓰이는 표준 부분집합으로, **1,000개의 클래스(Classes)**와 약 128만 장의 훈련(Train) 이미지, 5만 장의 검증(Validation) 이미지, 10만 장의 테스트(Test) 이미지로 구성됩니다.
* **물리적 데이터 포맷**: 개별 이미지는 JPEG 포맷이며, 각 이미지 파일은 WordNet ID(예: `n02084071` - 개/Dog)로 명명된 계층적 서브폴더 구조 하에 평면 배치됩니다. 일부 이미지에는 바운딩 박스(Bounding Box, 객체 좌표) XML 주석이 결합되어 있습니다.

### 3. 데이터 예시 (Data Example Snippet)
ImageNet ILSVRC 바운딩 박스 주석 XML 메타데이터 스펙 예시 스니펫입니다:

```xml
<annotation>
  <folder>n02084071</folder>
  <filename>n02084071_10123</filename>
  <source>
    <database>ImageNet database</database>
  </source>
  <size>
    <width>500</width>
    <height>375</height>
    <depth>3</depth>
  </size>
  <object>
    <name>retriever</name>
    <pose>Unspecified</pose>
    <truncated>0</truncated>
    <difficult>0</difficult>
    <bndbox>
      <xmin>150</xmin>
      <ymin>80</ymin>
      <xmax>420</xmax>
      <ymax>350</ymax>
    </bndbox>
  </object>
</annotation>
```

### 4. 한계 및 노이즈 (Limitations & Bias)
* **문화적 및 인종적 편향 (Person-Net 노이즈)**: 사람(Person) 카테고리의 하위 명사를 크라우드소싱 주석가들이 레이블링하는 과정에서 인종 차별적, 성차별적, 또는 모욕적인 슬랭 단어들이 대량 편향 오지정된 사례가 발견되어, 연구팀이 2019년 이후 대규모 정화 작업을 수행해 유해 라벨을 삭제하였습니다.
* **오개념 분류 (Multi-label의 부재)**: 한 장의 이미지 안에 여러 사물(예: 개와 고양이가 같이 있는 경우)이 존재하더라도 오직 하나의 단일 클래스(Single-label)로만 정답을 매겨 두어, 모델의 분류 오류율 계산 시 다소 가혹한 정답 평가를 유발하는 기술적 불일치가 존재합니다.

## 관계
- [[MNIST & CIFAR-10]]의 소형 기초 단계를 넘어, 컴퓨터 비전이 거대 신경망 모델([[Large Vision Model]]) 시대로 진입하게 만든 역사적 터닝 포인트가 되었습니다.
- 이 데이터셋으로 학습된 AlexNet과 ResNet의 가중치(Pre-trained Weights)는 현대 이미지 임베딩 컨트롤러 설계의 바이블로 직접 기여합니다.

## 출처
- [[(2026) From Large AI Models to Agentic AI]]
