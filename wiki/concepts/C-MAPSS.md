---
type: concept
title: C-MAPSS
aliases: [C-MAPSS 데이터셋, NASA 제트엔진 데이터]
domain: [ai, dataset, automation]
tags: [데이터셋, 제조AI, 예방정비, RUL, 센서망]
created: 2026-07-04
updated: 2026-07-04
sources: ["[[(2025) Agentic AI for Intent-Based Industrial Automation]]", "[[(2026) Agentic AI in Engineering and Manufacturing]]"]
---
# C-MAPSS

> NASA가 터보팬(Turbofan) 제트엔진의 작동 조건 및 센서 열화 상태를 모사하여 생성한, 기계 장비의 잔여 수명(RUL, Remaining Useful Life) 예측 및 예방 정비 알고리즘 평가용 시뮬레이션 데이터셋.

### 1. 개요 및 목적 (Overview & Purpose)
* **목적**: 제조 공장 및 가혹 물리 환경의 장비 고장을 사전에 예방하기 위해, **제트엔진 센서 스트림 데이터를 기반으로 현재 엔진이 고장나기 직전까지 남은 가동 사이클(RUL)을 정밀 실시간 예측**하는 이상 진단(Anomaly Detection) 및 수명 모델 학습용 골드 표준 데이터를 제공하는 것입니다.
* **역사적 배경**: NASA의 예지 보전 챌린지(PHM Conference Challenge)의 기틀용으로 최초 공개되었습니다. 물리 시스템의 열화 메커니즘을 시뮬레이터로 정교히 수립해 실제 센서 거동을 입증했습니다.
* **배포 라이선스**: 미국 NASA 연구 성과물로 퍼블릭 도메인 하에 완전 개방되어 있습니다.

### 2. 데이터 구조 및 스펙 (Data Schema)
* **스펙**: 엔진 유닛(Units)이 가동을 시작해 고장(Failure)이 발생하여 정지하는 시점까지의 전체 라이프사이클 시퀀스로 구성됩니다. 4개의 각기 다른 가동 환경(운전 조건 1가지~6가지 혼합) 서브셋(FD001~FD004)으로 나뉩니다.
* **물리적 데이터 필드 (CSV/TXT Schema)**:
  * **Unit Number**: 제트엔진 개별 일련번호.
  * **Time in Cycles**: 엔진이 가동된 횟수 (1 cycle 당 1회 운전).
  * **Operational Settings (3개)**: 운전 고도, 스로틀 조작량 등 설정 변수.
  * **Sensor Measurements (21개)**: 온도, 팬 속도, 압력 등 엔진 내부 21개 채널 센서 값 (`s1`~`s21`).

### 3. 데이터 예시 (Data Example Snippet)
C-MAPSS FD001 훈련 텍스트 파일의 1개 엔진 작동 초기 사이클의 물리적 데이터 스펙 스니펫 예시입니다:

```csv
# 형식: Unit | Cycle | Setting1 | Setting2 | Setting3 | s1 | s2 | s3 ... s21
# s2 = 저압 압축기 입구 온도, s3 = 고압 압축기 입구 온도 등
1 1 -0.0007 0.0004 100.0 518.67 641.82 1589.70 1400.60 14.62 21.61 554.36 2388.06 9046.10 1.30 47.47 521.66 2388.02 8138.62 8.41 0.03 392 2388 100.00 39.06 23.41
1 2  0.0019 -0.0003 100.0 518.67 642.15 1591.82 1403.14 14.62 21.61 553.75 2388.04 9044.07 1.30 47.49 522.28 2388.07 8131.49 8.43 0.03 392 2388 100.00 39.00 23.42
```

### 4. 한계 및 노이즈 (Limitations & Bias)
* **시뮬레이션과 현실의 물리 간극 (Sim-to-Real Gap)**: 컴퓨터 시뮬레이션으로 수립된 데이터이므로 실제 공장 및 운전 현장에서의 불규칙한 전자기적 센서 잡음, 임의 충격으로 인한 급작스러운 파손 메커니즘을 완벽하게 대변하지 못해, 현업 배치 시 예측 편차가 발생합니다.
* **평가 지표의 비대칭적 페널티 조건**: 예방 정비 도메인 특성상, 엔진 수명을 늦게 예측해 엔진이 공중 폭발하는 오차(지연 정비)는 너무 빨리 교체하는 오차(조기 정비)보다 수백 배 치명적입니다. 단순 RMSE(평균 제곱근 오차)로 평가할 경우 조기 정비와 지연 정비의 리스크 편차를 구분하지 못하므로, 아래와 같은 **비대칭 스코어 손실 함수 $S$**를 설계 검증 도구로 강제 사용해야 합니다.

$$\text{Error } d_i = \text{Predicted RUL}_i - \text{Actual RUL}_i$$
$$S = \sum_{i=1}^{N} s_i, \quad s_i = \begin{cases} e^{-\frac{d_i}{13}} - 1 & \text{for } d_i < 0 \text{ (조기 예측)} \\ e^{\frac{d_i}{10}} - 1 & \text{for } d_i \ge 0 \text{ (지연 예측)} \end{cases}$$

## 관계
- 에이전트가 예방 보전 의도를 정밀 수행하는 시스템 벤치마크인 [[(2025) Agentic AI for Intent-Based Industrial Automation]]에서 비대칭 오차 스코어 튜닝용 학습 척도로 활용되었습니다.
- 물리 OT 레거시 제약 하에 자율 통제를 구축하는 [[Agentic AI]] 및 Bounded Autonomy 설계 가이드라인 구축에 직접 투입됩니다.

## 출처
- [[(2025) Agentic AI for Intent-Based Industrial Automation]]
- [[(2026) Agentic AI in Engineering and Manufacturing]]
