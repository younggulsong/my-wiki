---
type: concept
title: AudioSet
aliases: [오디오셋, AudioSet 데이터셋]
domain: [ai, dataset]
tags: [데이터셋, 오디오분류, 소리감지, 멀티모달]
created: 2026-07-04
updated: 2026-07-04
sources: ["[[(2026) From Large AI Models to Agentic AI]]"]
---
# AudioSet

> Google이 YouTube 동영상에서 추출한 200만 개 이상의 10초 오디오 클립과 632개 위계적 클래스로 구성된 대규모 범용 오디오 이벤트 감지 및 음향 분류 데이터셋.

### 1. 개요 및 목적 (Overview & Purpose)
* **목적**: 기계가 인간의 언어 음성뿐만 아니라 일상 세계에서 발생하는 **모든 종류의 소리(아기 울음소리, 차량 클랙션, 악기 연주, 개 짖는 소리, 사이렌 등)를 지각하고 정확한 음향 이벤트로 감지(Audio Event Detection)**할 수 있는 인지 능력을 학습시키는 것입니다.
* **역사적 배경**: Google AI 연구팀이 YouTube 비디오 플랫폼의 방대한 사운드 풀을 가공하여 음향 분석 연구의 이미지넷([[ImageNet]])을 표방하며 2017년 최초 공개하였습니다.
* **배포 라이선스**: Creative Commons Attribution 4.0 International 라이선스 하에 배포됩니다.

### 2. 데이터 구조 및 스펙 (Data Schema)
* **스펙**: 총 208만 개 이상의 10초 분량 YouTube 오디오 클립 세그먼트 (총 5,800시간 이상).
* **위계적 온톨로지 (632개 클래스)**:
  * 최상위 카테고리: Human sounds(사람 소리), Animal(동물), Music(음악), Natural sounds(자연음), Sounds of things(사물 소리), Environment noises(환경 소리) 등.
  * 세부 카테고리: "Screaming"(비명), "Gasp"(헐떡임), "Purr"(고양이 골골송), "Engine roar"(엔진 굉음) 등 극히 세분화된 음향 속성 정의.
* **물리적 데이터 포맷**: 원시 오디오 파일 대신, **YouTube 비디오 ID**, **시작 및 종료 타임스탬프**, 그리고 콤마로 구분된 **온톨로지 라벨 코드 ID 목록**을 포함하는 플랫 CSV 파일 및 미리 추출된 VGGish 오디오 임베딩 피처 TFRecord 파일 형태로 제공됩니다.

### 3. 데이터 예시 (Data Example Snippet)
AudioSet의 학습 세그먼트 매핑 CSV 파일 구조 스니펫 예시입니다:

```csv
# 형식: YouTube비디오ID, 시작시간(초), 종료시간(초), 라벨코드목록(따옴표 내 쉼표 구분)
# 온톨로지 매핑 예: "/m/0dgw9" = Baby cry, "/m/04rlf" = Music
#YTID, start_seconds, end_seconds, positive_labels
--4g1n9QG7c, 30.000, 40.000, "/m/0dgw9,/m/04rlf"
--56mTe1szc, 120.000, 130.000, "/m/02zsn,/m/05zppz"
--7d2n8A9ac, 15.000, 25.000, "/m/07pbtc"
```

### 4. 한계 및 노이즈 (Limitations & Bias)
* **YouTube 비디오의 소멸성**: 원시 오디오 데이터를 Google이 호스팅해 영구 공급하는 것이 아닌, YouTube 링크 주소 기반 배포 형식을 취합니다. 이로 인해 비디오 소유자가 영상을 비공개 처리하거나 저작권 침해로 삭제할 경우, 해당 세그먼트 음원의 재수집이 차단되어 시간이 흐를수록 전체 데이터 세그먼트의 복원율이 낮아지는 한계를 겪습니다.
* **오디오의 복합 중첩 (Overlap Noise)**: 일상 비디오 특성상, 타겟 사운드(예: 아기 울음소리) 뒤에 항상 배경음악(BGM)이 겹치거나 바람 부는 환경 노이즈가 강하게 믹스되어 있어, 순수한 단일 음향 이벤트 디텍션의 오경보율(False Alarm)을 높이는 신호 정제 한계가 존재합니다.

## 관계
- 비디오와 오디오, 자연어를 연계하는 멀티모달 자율 조율([[Large Multimodal Model]]) 기술과, 소음 환경에서 인지 상태를 추정하는 에이전트 환경 피드백 학습에 연동됩니다.
- 음성 인식의 [[LibriSpeech]]를 넘어 환경 소음 인식 영역을 집대성한 음향 마일스톤 데이터셋입니다.

## 출처
- [[(2026) From Large AI Models to Agentic AI]]
