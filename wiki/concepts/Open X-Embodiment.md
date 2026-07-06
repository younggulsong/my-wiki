---
type: concept
title: Open X-Embodiment
aliases: [Open X-Embodiment 데이터셋, RT-X 데이터]
domain: [ai, dataset]
tags: [데이터셋, 로보틱스, 제어신호, 멀티모달, RT-X]
created: 2026-07-04
updated: 2026-07-04
sources: ["[[(2026) From Large AI Models to Agentic AI]]"]
---
# Open X-Embodiment

> Google DeepMind와 전 세계 21개 로봇 기관이 협력하여 구축한, 22개 이상의 서로 다른 이종 로봇 플랫폼에서 수집된 100만 개 이상의 로봇 행동 에피소드(Trajectories)를 포함하는 세계 최대 규모의 로봇 통합 학습용 데이터셋.

### 1. 개요 및 목적 (Overview & Purpose)
* **목적**: 특정 단일 로봇 기기 하나에 종속된 기하학적 제어 코딩을 타파하고, 서로 다른 관절 규격과 외형을 가진 다기종 로봇들이 **공통의 자연어 명령(예: "노란 스펀지를 집어서 바구니에 담아라")을 입력받아 카메라 시각 이미지를 지각하고 각자의 모터 토크 신호를 자율 제어해내는 범용 로봇 파운데이션 모델(Generalist Robot Model, RT-X)**을 훈련하는 것입니다.
* **역사적 배경**: Google DeepMind 연구팀 등이 중심이 되어 로봇 공학계의 데이터 파편화 장벽을 부수고 거대 모델 학습 기반을 구축하고자 2023년 말 공개하였습니다.
* **배포 라이선스**: Creative Commons Attribution 4.0 라이선스 하에 누구나 무료 학습 활용이 가능합니다.

### 2. 데이터 구조 및 스펙 (Data Schema)
* **스펙**: 전 세계 22개 이종 로봇 매니퓰레이터(FRANKA, UR5, Shadow Hand, Kuka 등)에서 기록된 100만 개 이상의 실시간 주행 에피소드 궤적. 500개 이상의 스킬 범주를 포괄합니다.
* **물리적 데이터 포맷**: TFRecord 및 RLDS(Reinforcement Learning Datasets) 포맷으로 아카이빙 배포됩니다.
* **스텝별 궤적 필드 (Trajectory Schema)**:
  * **Observation (지각)**: 스테레오 카메라 실시간 비주얼 프레임(`image`), 로봇 그리퍼 관절 각도 상태값(`state`).
  * **Action (동작 제어)**: 엔드 이펙터(End-effector)의 3차원 축 이동 속도 및 회전 벡터(Translation $x,y,z$, Rotation $roll, pitch, yaw$), 그리퍼(Gripper)의 집기/열기 플래그값.
  * **Instruction (명령)**: 발화 텍스트 형태의 자연어 목표 지시문 (`language_instruction`).

### 3. 데이터 예시 (Data Example Snippet)
Open X-Embodiment RLDS 에피소드 내부의 1개 타임스텝 제어 신호를 나타낸 JSON 스니펫 예시입니다:

```json
{
  "episode_id": "rld-dataset-franka-102948",
  "step_index": 42,
  "observation": {
    "camera_image": "/raw/bytes/rgb_frame_042.jpg",
    "joint_states": [0.012, -0.421, 0.824, -2.102, 0.005, 1.624, 0.785],
    "gripper_closed": 0.0
  },
  "action": {
    "delta_position": [0.02, -0.05, 0.001],
    "delta_rotation": [0.0, 0.05, -0.01],
    "gripper_action": 1.0
  },
  "language_instruction": "Move the arm forward and pick up the yellow sponge."
}
```

### 4. 한계 및 노이즈 (Limitations & Bias)
* **제어 신호 차원(Action Space) 불일치의 해소 난제**: 각 로봇 팔마다 모터 개수(자유도, DoF)가 6축, 7축, 24축(손가락형) 등으로 극도로 파편화되어 있습니다. 이를 하나의 뉴럴 네트워크에 집어넣기 위해 액션을 6자유도 속도로 억지로 투사 및 정규화(Normalizing)하다 보니, 미세 수술 로봇이나 정밀 용접 로봇 등의 특수 로봇 고유의 다차원 제어 신호가 깎여나가 손실되는 아키텍처적 한계가 존재합니다.
* **센서 장착 구도의 편향**: 각 연구소마다 촬영 카메라의 렌즈 사양, 조명, 지상 카메라 거치 높이(Perspective)가 제각각이어서 visual 환각 에러가 필연 발생합니다.

## 관계
- 로봇의 시각-언어-행동 융합 모델인 VLA(Vision-Language-Action) 아키텍처이자 Google의 [[RT-1 / RT-2]] 모델들을 범용 스케일업(RT-X)시킨 직접적인 학습 소스입니다.
- 물리 공간 세계에서 자율 동작 명령을 완수하는 [[Agentic AI]] 및 [[World Model]] 연구의 핵심 기반이 됩니다.

## 출처
- [[(2026) From Large AI Models to Agentic AI]]
