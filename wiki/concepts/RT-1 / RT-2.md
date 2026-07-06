---
type: concept
title: RT-1 / RT-2
aliases: [RT-1, RT-2, Robotics Transformer 데이터셋]
domain: [ai, dataset]
tags: [데이터셋, 로보틱스, 제어신호, VLA, 딥마인드]
created: 2026-07-04
updated: 2026-07-04
sources: ["[[(2026) From Large AI Models to Agentic AI]]"]
---
# RT-1 / RT-2

> Google DeepMind가 주방 및 사무실 환경에서 로봇의 다단계 물체 조작과 시각-언어-행동(VLA, Vision-Language-Action) 자율 통합 제어를 학습시키기 위해 수집한 고유 로봇 궤적 및 텍스트 지시어 매핑 데이터셋.

### 1. 개요 및 목적 (Overview & Purpose)
* **목적**: 로봇이 복잡한 주방이나 사무실 공간에서 인간의 자연어 명령(예: "테이블 위에서 다 마신 콜라 캔을 집어서 쓰레기통에 버려라")을 입력받아 카메라 렌즈 시각 이미지를 읽고, 관절 각도와 위치를 실시간 제어하는 **시각-언어-행동(VLA) 통합 인지 제어 신경망 모델(RT-1, RT-2)을 훈련**시키는 것입니다.
* **역사적 배경**: Google DeepMind 연구팀이 로봇의 제어 동작을 인터넷 웹 상의 텍스트 토큰과 다를 바 없는 **이산적 동작 토큰(Action Tokens)**으로 정의하여 스케일업을 증명하고자 2022년(RT-1)과 2023년(RT-2)에 걸쳐 구축 및 활용하였습니다.
* **배포 라이선스**: 연구 목적으로 일부 데이터 스키마 및 오픈소스 프레임워크가 오픈소스로 릴리즈되었습니다.

### 2. 데이터 구조 및 스펙 (Data Schema)
* **스펙**: Everyday Robots 모바일 조작기 기기를 사용하여 수집된 약 13만 개 이상의 로봇 주행 및 물체 조작 데모 에피소드 데이터셋.
* **아키텍처별 토큰화 기법 차이**:
  * **RT-1 데이터**: 로봇의 7자유도 동작 신호(이동 속도 $x,y,z$, 회전 $roll, pitch, yaw$, 그리퍼 개폐)를 **256개의 이산적 정수형 토큰(Discrete Action Tokens)**으로 변환하여 트랜스포머의 출력 토큰 구조와 완전히 통일했습니다.
  * **RT-2 데이터**: 웹 이미지와 텍스트를 학습한 기존 비전-언어 모델(VLM)인 PaLI-X 및 PaLM-E의 어휘 사전(Vocabulary)에 로봇의 7자유도 동작 토큰을 직접 결합하여, 이미지 인풋에 대해 자연어 텍스트와 로봇 제어 신호를 한 번에 동시 토큰 출력하도록 설계했습니다.
* **물리적 데이터 포맷**: 시계열 카메라 이미지 스트림(RGB Frames), 로봇 그리퍼 관절 각도 피드백, 그리고 자연어 명령 텍스트로 구성됩니다.

### 3. 데이터 예시 (Data Example Snippet)
RT-1 / RT-2 모델 학습에 투입된, 텍스트 지시어와 비디오 이미지 프레임 및 이산화된 행동 토큰 매핑 JSON 스펙 스니펫 예시입니다:

```json
{
  "task_description": "pick up the blue cup and place it on the top shelf",
  "episode_duration_seconds": 12.5,
  "frames": [
    {
      "frame_index": 0,
      "rgb_image_path": "frames/episode_0381_frame_0.png",
      "action_tokens": {
        "terminate_episode": 0,
        "world_vector": [128, 128, 130],
        "rotation_vector": [128, 128, 128],
        "gripper_closed": 128
      }
    },
    {
      "frame_index": 45,
      "rgb_image_path": "frames/episode_0381_frame_45.png",
      "action_tokens": {
        "terminate_episode": 0,
        "world_vector": [145, 110, 128],
        "rotation_vector": [128, 135, 128],
        "gripper_closed": 255
      }
    }
  ]
}
```

### 4. 한계 및 노이즈 (Limitations & Bias)
* **특정 모바일 로봇 기기 편향**: Everyday Robots 로봇 모델의 기하학적 관절 한계와 주방/사무실 조명, 가구 배치를 기본 전제로 삼아 수집되었습니다. 이로 인해 로봇 팔 기기 사양이 달라지거나(Franke 등) 공장 조립 라인의 다른 캘리브레이션 환경에 배치하면 액션 토큰 매핑 오차가 생겨 로봇이 테이블 허공을 휘젓는 제어 이상을 겪습니다. (이를 개선하기 위해 이종 플랫폼 데이터를 전부 엮어 스케일업한 것이 [[Open X-Embodiment]]입니다.)

## 관계
- 이 데이터셋의 동작 토큰화 설계를 기반으로, 전 세계 22개 이종 로봇 플랫폼 데이터를 통합해 범용 로봇 팔 제어 벤치마크를 정립한 것이 [[Open X-Embodiment]]입니다.
- 물리 환경과의 실제 상호작용 속에서 자가 계획을 수립하는 [[Agentic AI]] 및 물리적 [[World Model]] 연구의 핵심 재료로 연동됩니다.

## 출처
- [[(2026) From Large AI Models to Agentic AI]]
