---
type: concept
title: LJ Speech
aliases: [LJ스피치, LJ Speech 데이터셋]
domain: [ai, dataset]
tags: [데이터셋, 음성합성, TTS, 단일화자]
created: 2026-07-04
updated: 2026-07-04
sources: ["[[(2026) From Large AI Models to Agentic AI]]"]
---
# LJ Speech

> 단일 여성 화자가 영어 논픽션 도서를 낭독한 약 24시간 분량의 고품질 오디오 클립 및 정렬 텍스트로 구성된 음성 합성(TTS, Text-to-Speech) 표준 데이터셋.

### 1. 개요 및 목적 (Overview & Purpose)
* **목적**: 기계가 텍스트 입력(텍스트 문자열)을 자연스러운 인간 목소리 음성 파형으로 재생성하는 **텍스트-to-음성(TTS, Text-to-Speech) 및 음성 합성 모델(Tacotron, VITS 등)의 고정밀 발음 및 음질 훈련**에 특화된 표준 코퍼스를 제공하는 것입니다.
* **역사적 배경**: Keith Ito가 2017년 공개한 공개 도메인 데이터셋으로, 음질 노이즈가 없는 깨끗한 녹음 상태와 정밀한 문장 텍스트 동기화 덕분에 TTS 업계 표준 벤치마크 및 시작 데이터셋으로 독보적인 인기를 유지하고 있습니다.
* **배포 라이선스**: 퍼블릭 도메인(Public Domain)으로 완전히 선언되어 상업적 이용 및 개조에 아무런 조건 제한이 없습니다.

### 2. 데이터 구조 및 스펙 (Data Schema)
* **스펙**: 단일 여성 화자(Linda Johnson)가 7권의 영어 논픽션 서적을 낭독한 13,100개의 짧은 오디오 클립.
* **물리적 데이터 포맷**:
  * **오디오 파일**: 22,050Hz 샘플링 레이트, 16비트 깊이, 단일 채널(Mono)로 정규화된 **WAV** 포맷. 개별 오디오 길이는 1초에서 10초 사이입니다.
  * **메타데이터**: 파이프 문자(`|`)를 구분자로 하는 단일 CSV 파일(`metadata.csv`) 구조. 개별 행은 오디오 파일명, 주석가가 입력한 원문 텍스트(Raw Text), 숫자를 글자로 풀어 쓴 정규화 텍스트(Normalized Text)의 3개 필드로 구성됩니다.

### 3. 데이터 예시 (Data Example Snippet)
LJ Speech의 `metadata.csv` 내 파이프 구분 기호 기반 음성 정규화 명세 스니펫 예시입니다:

```csv
# 형식: 파일명 | 원시 텍스트 | 숫자/약어가 정규화된 텍스트
LJ001-0001|Printing, in the only sense with which we at present have to do it,|Printing, in the only sense with which we at present have to do it,
LJ001-0002|in the year 1448.|in the year fourteen forty-eight.
LJ001-0003|Dr. John Brown said,|Doctor John Brown said,
LJ001-0004|Mr. Smith visited the UK.|Mister Smith visited the United Kingdom.
```

### 4. 한계 및 노이즈 (Limitations & Bias)
* **단일 음색/화자 편향**: 오직 1명의 여성 화자 발화 데이터만 포함하므로, 이 데이터셋 단독으로 학습한 음성 합성 모델은 다양한 남성 목소리, 아동 목소리, 혹은 억양이 다른 해외 방언 음색을 합성해 낼 수 없습니다. 다중 화자 TTS(Multi-speaker TTS) 훈련을 위해선 대량의 타인 음성셋(LibriTTS 등) 병합이 의무화됩니다.
* **감정적 단조로움**: 도서 낭독 체계를 취하고 있어 또박또박하고 명확한 발음 학습에는 우수하지만, 실제 흥분, 슬픔, 비꼬는 억양 등 실생활 대화 에이전트에 필요한 역동적인 감정 오디오(Emotional Speech) 변조 능력을 학습하는 데는 극도로 한계가 있습니다.

## 관계
- 딥마인드의 웨이브넷(WaveNet) 및 타코트론(Tacotron) 등 음성 합성의 패러다임을 바꾼 신경망 보코더(Vocoder) 모델 성능의 질적 척도로 줄곧 활용되었습니다.
- [[Agentic AI]]가 사용자에게 자율 음성 비서 형태로 실시간 발화 피드백을 내놓는 자연스러운 음성 출력단(Back-end TTS) 합성 엔진 학습에 연동됩니다.

## 출처
- [[(2026) From Large AI Models to Agentic AI]]
