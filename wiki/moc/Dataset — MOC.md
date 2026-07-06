---
type: moc
title: Dataset — MOC
domain: [dataset]
created: 2026-07-04
updated: 2026-07-05
---
# Dataset — MOC

이 분야의 지도. 인공지능 모델의 사전학습, 파인튜닝, 선호도 정렬 및 벤치마킹 평가를 지탱해 온 핵심 데이터셋들을 유형별로 분류하고 학습 경로를 제공합니다.

## 읽는 길 (핵심 줄기)

### 1. 거대 언어 모델(LLM)의 성장 및 정렬 경로
- **인터넷 규모 사전학습**: [[Common Crawl]] (원시 웹) ➔ [[C4]] (정제 웹) ➔ [[The Pile]] (다양성 학술/코드 융합)
- **인스트럭션 및 선호도 정렬**: [[Stanford Alpaca]] (SFT/지시미세조정) ➔ [[UltraFeedback]] (DPO/RLHF 선호도 피드백) ➔ [[MS MARCO]] (RAG & 독해 실무 평가) ➔ [[Seal-0]] (지저분한 검색 정보 판별 및 에이전트 RAG 평가)

### 2. 컴퓨터 비전 및 멀티모달의 진화 경로
- **이미지 분석의 기초**: [[MNIST]] & [[CIFAR-10]] (초기 연구) ➔ [[ImageNet]] (합성곱 혁명 및 분류) ➔ [[MS-COCO]] (객체 검출/세그멘테이션 표준)
- **멀티모달 및 3D/자율주행**: [[LAION-5B]] (텍스트-이미지 생성 모델 학습) ➔ [[Objaverse]] (3D 그래픽 에셋) / [[KITTI]] (자율주행 다중 센서망)

### 3. 음성 및 오디오 인식/합성 경로
- **ASR & TTS**: [[LibriSpeech]] (음성 인식 1000시간) / [[LJ Speech]] (음성 합성 단일 낭독) ➔ [[AudioSet]] (오디오 이벤트 감지) / [[VoxCeleb]] (동영상 화자 식별)

### 4. 코드 완성 및 수학적 추론 에이전트 경로
- **소스코드 학습**: [[The Stack]] (오픈소스 리포지토리 사전학습) ➔ [[HumanEval]] (코딩 벤치마크) / [[SWE-bench]] (현업 에이전트 이슈 해결 테스트)
- **수학적 자율 추론**: [[GSM8K]] (초등 서술형 CoT 훈련) ➔ [[MATH]] (경시 대회 난이도 추론)

### 5. 에이전트 실행 및 로보틱스 자율 행동 경로
- **컴퓨터 조작 에이전트**: [[WebArena]] (웹 브라우저 및 OS 환경 조작)
- **로보틱스 자율 제어**: [[Open X-Embodiment]] (이종 로봇 팔 제어) / [[RT-1 / RT-2]] (Vision-Language-Action 제어)

### 6. 고위험 산업 및 생명과학 연구 경로
- **의료 및 바이오**: [[PubMed]] (문헌 데이터베이스) ➔ [[MIMIC-IV]] (전자의무기록 표준) / [[PDB (Protein Data Bank)]] (3D 단백질 구조)
- **제조 자동화 예방정비**: [[C-MAPSS]] (NASA 제트엔진 열화 시뮬레이션 센서망)

---

## 전체 데이터셋 개념 (자동)
```dataview
TABLE updated, tags
FROM "wiki/concepts"
WHERE contains(domain, "dataset")
SORT updated DESC
```

## 최근 갱신 데이터셋 (자동)
```dataview
LIST
FROM "wiki/concepts"
WHERE contains(domain, "dataset")
SORT updated DESC
LIMIT 10
```
