---
type: concept
title: LibriSpeech
aliases: [리브리스피치, LibriSpeech 데이터셋]
domain: [ai, dataset]
tags: [데이터셋, 음성인식, ASR, 오디오북]
created: 2026-07-04
updated: 2026-07-04
sources: ["[[(2026) From Large AI Models to Agentic AI]]"]
---
# LibriSpeech

> LibriVox 프로젝트의 퍼블릭 도메인 오디오북 음원에서 추출하여 구축한 1,000시간 분량의 고품질 영어 낭독 음성 및 동기화된 텍스트 코퍼스 데이터셋.

### 1. 개요 및 목적 (Overview & Purpose)
* **목적**: 기계가 인간의 발화 음성 파형을 청취하고 이를 정확한 플레인 텍스트로 받아쓰는 **자동 음성 인식(ASR, Automatic Speech Recognition) 모델(Whisper 등)의 보편 음향 학습**을 훈련하고 성능을 정밀 검증하는 것입니다.
* **역사적 배경**: Johns Hopkins 대학교 연구진 등이 음성 인식 학계의 일관성 없는 평가 기준을 통일하고 연구 스케일을 확장하기 위해 2015년 최초 공개하였습니다.
* **배포 라이선스**: Creative Commons Attribution 4.0 라이선스 하에 전면 무료 배포되고 있습니다.

### 2. 데이터 구조 및 스펙 (Data Schema)
* **스펙**: 총 약 1,000시간 분량의 정제된 영어 발화 음성. 화자(Speakers) 수에 따라 데이터 분할이 세부 정의됩니다:
  * `train-clean-100` / `train-clean-360`: 노이즈가 없는 깨끗한 낭독 음성 (총 460시간).
  * `train-other-500`: 다소 사투리나 저품질 녹음 장비 등이 섞인 발화 음성 (500시간).
  * `dev-clean` / `dev-other` / `test-clean` / `test-other`: 검증 및 테스트용 셋.
* **물리적 데이터 포맷**:
  * **오디오 파일**: 16kHz 샘플링 레이트, 단일 채널(Mono), 무손실 압축 포맷인 **FLAC (Free Lossless Audio Codec)** 규격.
  * **텍스트 스크립트**: 각 화자 및 오디오북 챕터 ID별 폴더 구조 하에, 세션 ID와 대조 텍스트 문자열이 한 행씩 나열된 공백 구분 플랫 텍스트 파일로 매핑 제공됩니다.

### 3. 데이터 예시 (Data Example Snippet)
LibriSpeech 스크립트 파일(`.trans.txt`) 내의 1개 음성 라벨 매핑 구조 예시 스니펫입니다:

```text
# 형식: [화자ID]-[챕터ID]-[시퀀스ID] 발화 텍스트 전체 (대문자 포맷)
1272-128104-0000 PROSPERITY IS A GREAT TEACHER ADVERSITY IS A GREATER
1272-128104-0001 HE WAS OF A VERY QUIET DISPOSITION AND LOVED READING ABOVE ALL THINGS
1272-128104-0002 THE LIBRARY CONSTRUCTED BY THE LATE DUKE WAS OF VAST PROPORTIONS
```

### 4. 한계 및 노이즈 (Limitations & Bias)
* **낭독체(Read Speech) 한계**: 오디오북을 또박또박 낭독하는 차분한 환경에 집중되어 있습니다. 이로 인해 소음이 가득한 거리 환경(Street Noise), 다중 화자의 웅성거림 및 발화 중첩(Overlap), 중간에 말을 더듬거나 어조를 바꾸는 자연스러운 구어체 대화(Conversational Speech)를 인식할 때 성능이 극단적으로 추락하는 도메인 편향 문제를 안고 있습니다.
* **영어 단일 편향**: 수집 데이터 전체가 완벽히 영어 발화로만 한정되어 있어, 글로벌 다국어 음성 엔진 학습을 위해서는 타 국가 언어 음성 데이터를 병합 가공(Common Voice 등)해야 합니다.

## 관계
- OpenAI가 글로벌 다국어 음성 인식 모델 `Whisper`를 학습시키고, 다국어 교차 전이 능력을 벤치마킹하는 기초 검증 자료로 직접 활용되었습니다.
- [[Large Multimodal Model]]이 음성 명령을 받아 텍스트 지시어로 번역해 [[Agentic AI]] 컨트롤러에 실시간 전송하는 음성 입력단(Front-end ASR) 훈련에 매핑됩니다.

## 출처
- [[(2026) From Large AI Models to Agentic AI]]
