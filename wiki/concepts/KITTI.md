---
type: concept
title: KITTI
aliases: [키티, KITTI 데이터셋]
domain: [ai, dataset]
tags: [데이터셋, 비전모델, 자율주행, 라이다, 센서퓨전]
created: 2026-07-04
updated: 2026-07-04
sources: ["[[(2026) From Large AI Models to Agentic AI]]"]
---
# KITTI

> 독일 칼스루에 공과대학(KIT)과 도요타 시카고 기술연구소(TTIC)가 자율주행 차량에 스테레오 카메라, 3D LiDAR, GPS/IMU 센서를 탑재하고 실제 도시 도로망에서 수집한 자율주행 인지 알고리즘 표준 벤치마크 데이터셋.

### 1. 개요 및 목적 (Overview & Purpose)
* **목적**: 자율주행 차량이 실제 도로 환경에서 보행자, 자전거, 차량 등의 3D 위치를 실시간 파악하고 센서를 융합(Sensor Fusion)할 수 있도록, **3D Object Detection, Multi-object Tracking, Optical Flow, Depth Estimation** 등의 다차원 공간 컴퓨터 비전 태스크 학습 및 성능 평가용 골드 표준 데이터를 제공하는 것입니다.
* **역사적 배경**: 2012년 최초 공개되었으며, 자율주행 산업계와 연구계에서 실시간 카메라-LiDAR 캘리브레이션과 3D 물체 추적 알고리즘의 유효성을 공인 검증받는 기준 플랫폼으로 오랜 기간 군림해 왔습니다.
* **배포 라이선스**: 비상업적 학술 연구 목적으로 Creative Commons Attribution-NonCommercial-ShareAlike 3.0 라이선스 하에 무료 공개되어 있습니다.

### 2. 데이터 구조 및 스펙 (Data Schema)
* **스펙**: 주행 차재 센서로 수집된 약 6시간 분량의 실시간 다중 센서 시퀀스.
* **센서 장비 구성**:
  * 2대의 고해상도 컬러 및 흑백 스테레오 카메라 (Stereo Cameras).
  * Velodyne 64채널 3D LiDAR 스캐너 (포인트 클라우드 수집).
  * GPS/IMU 고정밀 관성 항법 시스템.
* **물리적 데이터 포맷**: 3D 물체 바운딩 박스 라벨 정보가 들어 있는 텍스트 파일과 포인트 클라우드 좌표 바이너리 파일(`.bin`) 등으로 구성됩니다. 3D 박스는 물체의 클래스 정보와 함께 3D 기하 중심 좌표(x, y, z), 크기(Height, Width, Length), 회전각(Yaw) 등을 15개 열의 플랫 텍스트 형태로 주석 제공합니다.

### 3. 데이터 예시 (Data Example Snippet)
KITTI 3D Object Detection 라벨 텍스트 파일의 물리적 1개 라인 명세 스니펫 예시입니다:

```text
# 형식: type | truncated | occluded | alpha | bbox2d(4개) | dimensions3d(h,w,l) | location3d(x,y,z) | rotation_y
Car 0.00 0 -1.57 325.20 180.50 450.10 320.20 1.45 1.62 3.85 2.15 1.55 12.45 -1.56
Pedestrian 0.10 1 0.85 210.10 150.20 280.40 310.60 1.75 0.65 0.80 -1.25 1.40 8.50 0.95
```

### 4. 한계 및 노이즈 (Limitations & Bias)
* **환경 분포 한계 (칼스루에 도시 편향)**: 데이터가 수집된 지역이 오직 독일 칼스루에 도시 근교 및 터널, 고속도로로 고정되어 있습니다. 이로 인해 한국이나 아시아권의 빽빽한 아파트 숲, 고층 밀집 빌딩가, 비포장 황야 도로, 또는 폭설이나 국지성 호우 등 가혹한 날씨 컨텍스트에 대한 데이터가 결여되어 있어 실제 서비스 배포 시 일반화 모델 붕괴 위험을 겪습니다.
* **어노테이션 누락**: 정면 센서 촬영 범위를 벗어나거나 거리가 수십 미터 이상 멀어져 포인트 클라우드가 희소(Sparse)해진 원거리 차량들에 대해 주석가들의 레이블 누락 현상이 다소 존재합니다.

## 관계
- 차량을 정밀 자동 통제하는 제어 모듈과 물리 [[World Model]]을 학습시키는 에이전트 인지 제어([[Agentic AI]]) 훈련의 핵심 교재로 작용합니다.
- 카메라 이미지와 레이저 LiDAR 반사 정보를 동시에 수집하는 대표적인 [[Large Multimodal Model]] 계열의 센서퓨전 모듈 훈련 뼈대가 되었습니다.

## 출처
- [[(2026) From Large AI Models to Agentic AI]]
