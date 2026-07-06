---
type: concept
title: VoxCeleb
aliases: [복스셀럽, VoxCeleb 데이터셋]
domain: [ai, dataset]
tags: [데이터셋, 화자식별, 멀티모달, 유명인음성]
created: 2026-07-04
updated: 2026-07-04
sources: ["[[(2026) From Large AI Models to Agentic AI]]"]
---
# VoxCeleb

> 옥스퍼드 대학교 비주얼 지오메트리 그룹(VGG)이 YouTube 인터뷰 동영상에서 추출한 2,000명 이상의 유명인 고유 목소리 발화 세그먼트 및 동기화된 얼굴 비디오로 구성된 대규모 화자 인식 및 오디오-비주얼 멀티모달 데이터셋.

### 1. 개요 및 목적 (Overview & Purpose)
* **목적**: 기계가 인간의 개별적인 성문(Voiceprint, 목소리의 지문) 특징을 학습하여 **(1) 현재 말하는 사람이 누구인지 신원을 정확히 가려내는 화자 식별/인증(Speaker Identification/Verification)** 역량을 훈련하고, **(2) 목소리 파형과 입술/얼굴 움직임의 정밀한 타이밍 동기화(Active Speaker Detection, Lip Reading)** 등 오디오-비디오 융합 인지력을 훈련시키는 것입니다.
* **역사적 배경**: 옥스퍼드 대학교 VGG 연구팀이 기존의 조용하고 엄격한 연구실 녹음 데이터셋들의 한계를 극복하고 실제 거친 실생활 잡음과 다채로운 카메라 앵글 환경의 발화 지식을 확보하기 위해 2017년(VoxCeleb1)과 2018년(VoxCeleb2)에 걸쳐 발표하였습니다.
* **배포 라이선스**: 연구 및 비상업적 학술 목적으로 무료 사용 가능합니다.

### 2. 데이터 구조 및 스펙 (Data Schema)
* **스펙 (VoxCeleb1 & VoxCeleb2 합산)**:
  * 총 2,000명 이상의 유명인(정치인, 배우, 운동선수 등 다양한 국적 구성).
  * 100만 개 이상의 발화 오디오 클립 및 매칭 얼굴 비디오 트랙 수록.
  * 오디오 소스는 16kHz, 단일 채널(Mono) WAV 규격으로 제공됩니다.
* **주요 검증 태스크**:
  * **Speaker Identification**: 주어진 임의 발화 오디오가 사전에 등록된 $N$명의 유명인 중 누구의 목소리인지 맞춰야 하는 다중 클래스 분류 태스크.
  * **Speaker Verification (1:1 인증)**: 서로 다른 두 오디오 파일의 발화 주체가 동일 인물인지 판별(Equal Error Rate, EER 지표로 평가).

### 3. 데이터 예시 (Data Example Snippet)
VoxCeleb의 화자 ID 매핑 및 비디오 타임스탬프 메타데이터의 JSON 논리 명세 스니펫 예시입니다:

```json
{
  "speaker_id": "id10024",
  "name": "Natalie_Portman",
  "gender": "f",
  "nationality": "USA",
  "videos": [
    {
      "youtube_id": "f2d8a1c9e3g",
      "segments": [
        {
          "segment_id": "00001",
          "start_time": 34.50,
          "end_time": 42.10,
          "face_bounding_box": [120, 80, 240, 200]
        }
      ]
    }
  ]
}
```

### 4. 한계 및 노이즈 (Limitations & Bias)
* **방송 톤의 정갈한 성조 편향**: 유명인들의 인터뷰, 토크쇼, 뉴스 보도 영상 등 카메라 마이크가 정면 배치된 비교적 고품질 마이크 소스 위주로 수집되었습니다. 이 때문에 수집 음원에 에코(Reverberation)가 적고, 실제 일반인이 웅얼거리는 비음, 성대 결절이나 병세로 인한 목소리 갈라짐, 감기 상태 발화, 또는 심하게 감쇠된 전화 통화망 음질 환경의 화자를 식별할 때의 오인식률이 상대적으로 상승하는 왜곡 한계가 있습니다.
* **초상권 분쟁 소지**: 공인(Celebrities)의 얼굴과 성명을 비동의 스크래핑한 데이터셋이므로, 법적 윤리 장벽이 점차 강해지는 AI 저작권 시대에 데이터 배포 및 활용에 대한 지속적 검토 압박이 있습니다.

## 관계
- 얼굴과 음성을 실시간 매칭하는 [[Large Vision Model]] 및 [[Large Multimodal Model]] 계열의 능동 화자 탐지 엔진 훈련에 사용됩니다.
- 음성 전용 훈련 데이터인 [[LibriSpeech]] 및 [[LJ Speech]]의 단일 차원을 영상과의 3차원 물리 동기화 영역으로 확장한 선도적 아키텍처입니다.

## 출처
- [[(2026) From Large AI Models to Agentic AI]]
