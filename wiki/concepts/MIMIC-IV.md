---
type: concept
title: MIMIC-IV
aliases: [MIMIC-IV 데이터셋, 미믹-4, MIMIC]
domain: [ai, dataset, healthcare]
tags: [데이터셋, 의료AI, EHR, 임상기록, 중환자실]
created: 2026-07-04
updated: 2026-07-04
sources: ["[[(2026) The Role of Agentic AI in Healthcare]]"]
---
# MIMIC-IV

> MIT LCP(Laboratory for Computational Physiology)와 베스 이스라엘 데이커니스 의료센터가 공동으로 구축한, 실제 중환자실(ICU) 입원 환자 수십만 명의 전자의무기록(EHR)을 비식별화하여 연구용 개방한 세계 유일의 골드 표준 의료 데이터셋.

### 1. 개요 및 목적 (Overview & Purpose)
* **목적**: 의료 기계학습 모델이 실제 임상 기록을 학습하여 **(1) 환자의 급성 사망 위험도 조기 감지(Mortality Prediction), (2) 질병 유무 분류(Phenotyping), (3) 적정 약물 투여량 추천 및 입원 일수 예측** 등 임상 의사결정을 보조(Clinical Decision Support)할 수 있는 고정밀 임상 지식을 학습하는 것입니다.
* **역사적 배경**: MIMIC-III의 설계를 계승하여 2021년 최초 릴리즈되었습니다. 데이터베이스 설계를 현대화하고, 실제 병원 운영계 시스템 스키마를 더 완벽하게 모사했습니다.
* **배포 라이선스 및 안전 거버넌스 (Credentialing)**: 미국 보건의료정보보호법(HIPAA) 규정을 완벽히 충족하도록 설계되었습니다. 다운로드를 위해선 공식 웹사이트(PhysioNet)에서 **인간 대상 연구 윤리 교육(CITI Program)을 이수하고 승인을 획득**해야만 데이터셋 압축 파일을 다운로드할 수 있습니다.

### 2. 데이터 구조 및 스펙 (Data Schema)
* **스펙**: 2008년부터 2019년까지 베스 이스라엘 중환자실에 내원 및 입원한 총 30만 명 이상의 환자 임상 시퀀스 데이터.
* **테이블 구조 (Relational CSV Schema)**:
  * `patients`: 환자 성별, 나이, 사망 일자 메타데이터.
  * `admissions`: 입원 및 퇴원 시간, 입원 경로, 보험 정보.
  * `chartevents`: 중환자실 베드사이드 모니터에서 수집되는 실시간 활력 징후 (체온, 수축기/이완기 혈압, 심박수, 산소포화도 등).
  * `labevents`: 채혈 등 실험실 화학 검사 결과 수치.
  * `prescriptions`: 처방 약물, 투여 경로, 투여량 정보.
  * `diagnoses_icd`: 환자에게 확진된 국제질병분류(ICD-9 / ICD-10) 코드 목록.

### 3. 데이터 예시 (Data Example Snippet)
MIMIC-IV의 실시간 중환자실 환자 활력징후 차트이벤트(`chartevents.csv`) 물리적 CSV 필드 스니펫 예시입니다:

```csv
# 필드: 환자일련번호(subject_id), 입원번호(hadm_id), 수집시간(charttime), 항목코드(itemid), 수치값(valuenum), 단위(valueuom)
# itemid 220045 = 심박수(Heart Rate, bpm), 220179 = 수축기혈압(Systolic BP, mmHg)
subject_id,hadm_id,charttime,itemid,valuenum,valueuom
10012845,28014827,2026-07-04 02:15:00,220045,82.0,bpm
10012845,28014827,2026-07-04 02:15:00,220179,120.0,mmHg
10012845,28014827,2026-07-04 02:30:00,220045,85.0,bpm
```

### 4. 한계 및 노이즈 (Limitations & Bias)
* **미국 단일 병원 편향**: 보스턴의 베스 이스라엘 데이커니스 의료센터 단 한 곳의 환자 구성원 및 임상 가이드라인에 편향되어 있습니다. 아시아나 유럽 등 타 국가 병원의 인종적 유전성 차이, 의료 수가 체계 차이, 약물 처방 선호 관행에 이 데이터로 훈련한 모델을 그대로 배치하면 오진율이 비정상적으로 높게 나타납니다.
* **임상 텍스트의 극심한 누락 및 비식별화 노이즈**: 의사의 손글씨 차트 텍스트나 간호 기록 내에 실명이 들어간 부위가 `[**Known Person**]` 등으로 마스킹 대체되어 있어, 자연어 맥락 모델(LLM)이 문장을 해석할 때 정보 유실 노이즈가 발생합니다.

## 관계
- 헬스케어 도메인 에이전트의 오진 및 위험을 추적하는 스코핑 리뷰 [[(2026) The Role of Agentic AI in Healthcare]] 연구의 핵심 분석 뼈대로 기능합니다.
- 임상 환경에서 실시간 환자 생체 징후 이상을 추론하여 경고를 알리는 [[Agentic AI in Healthcare]] 인지 컨트롤러 학습의 바이블로 투입됩니다.

## 출처
- [[(2026) The Role of Agentic AI in Healthcare]]
