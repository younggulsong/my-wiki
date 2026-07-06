---
type: concept
title: The Stack
aliases: [더 스택, The Stack 데이터셋]
domain: [ai, dataset]
tags: [데이터셋, 코드모델, 사전학습, 프로그래밍]
created: 2026-07-04
updated: 2026-07-04
sources: ["[[(2026) From Large AI Models to Agentic AI]]"]
---
# The Stack

> Hugging Face와 ServiceNow가 이끄는 BigCode 프로젝트에서 법적으로 허용되는 오픈소스 라이선스를 준수하며 구축한 6TB 규모의 대규모 프로그래밍 소스코드 사전학습 데이터셋.

### 1. 개요 및 목적 (Overview & Purpose)
* **목적**: 코딩 전문 언어 모델(StarCoder 등) 및 자율 소프트웨어 엔지니어링 에이전트를 훈련하기 위해, 무단 웹 스크래핑으로 인한 저작권 침해 분쟁을 방지하고 개발자의 명시적 동의와 안전한 허용 라이선스(Apache, MIT 등) 하에서 수집된 고품질의 소스코드 데이터 풀을 공급하는 것입니다.
* **역사적 배경**: AI 모델의 코드 학습에 대한 저작권 논란이 거세지자, BigCode 컨소시엄이 투명하고 윤리적인 코드 학습 데이터 확보를 목표로 2022년 최초 배포하였습니다.
* **배포 라이선스 및 거버넌스 (Opt-out)**: 개발자가 "내 코드를 학습 데이터셋에서 제외해 달라"고 요청할 수 있는 권리(Opt-out 메커니즘)를 공식 지원하며, 허용적 오픈소스 라이선스만 선별 수록했습니다.

### 2. 데이터 구조 및 스펙 (Data Schema)
* **스펙**: 300개 이상의 프로그래밍 언어(Python, Java, C++, Rust, Javascript 등)를 포괄하며, 총 6.4 Terabytes(무압축) 분량의 소스코드 파일 및 Git 커밋 데이터셋을 포함합니다.
* **보안 및 정제 필터**:
  * 주민등록번호, 비밀 키, API Token 등 민감한 개인 식별자 및 자격 증명(Secrets) 자율 감지 및 난독화 처리.
  * 복사-붙여넣기로 인한 대량 중복 파일(Deduplication) 제거 필터 적용.
* **물리적 데이터 포맷**: 파일의 원시 코드 콘텐츠(`content`), 프로그래밍 언어 식별자(`lang`), 파일 경로(`path`), 리포지토리 명(`repository_name`), 탐지된 라이선스(`license`) 등으로 구성된 JSON/Parquet 구조.

### 3. 데이터 예시 (Data Example Snippet)
The Stack 데이터셋의 단일 코드 인스턴스 JSON 구조 스니펫 예시입니다:

```json
{
  "repository_name": "example-user/fast-api-app",
  "path": "src/main.py",
  "lang": "Python",
  "license": "MIT",
  "content": "from fastapi import FastAPI\n\napp = FastAPI()\n\n@app.get(\"/\")\ndef read_root():\n    return {\"status\": \"running\", \"agent\": \"antigravity\"}",
  "size": 135
}
```

### 4. 한계 및 노이즈 (Limitations & Bias)
* **라이선스 오분류 리스크**: 리포지토리 내의 `LICENSE` 파일이 없거나 부정확하게 기입된 경우, 카피레프트(GPL 등) 계열의 소스코드가 비카피레프트 허용 데이터셋으로 잘못 분류되어 필터에 포함되는 분류 오류 위험이 존재합니다.
* **코드 품질 편향**: 오픈소스 저장소 전체를 긁어오기 때문에 문법적 오류가 있거나 보안 취약점이 가득한 스파게티 코드, 제대로 동작하지 않는 더미 코드 파일이 다량 섞여 있어 모델이 나쁜 개발 패턴을 학습할 소지가 있습니다.

## 관계
- 이 데이터셋의 설계 경험과 정제 기법은 차세대 코딩 성능 평가 지표인 [[HumanEval]]과 에이전트 성능 검증 도구인 [[SWE-bench]]의 기반이 되었습니다.
- [[Model Context Protocol (MCP)]] 및 코딩 어시스턴트 [[Tool Use]]를 제어하는 거대 신경망의 소스코드 지각 훈련에 필수 기틀로 작용합니다.

## 출처
- [[(2026) From Large AI Models to Agentic AI]]
