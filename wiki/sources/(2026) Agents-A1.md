---
type: source
title: "(2026) Agents-A1"
source_type: paper
authors: [InternScience]
year: 2026
citations: 10회 미만
source_ref: raw/papers/agents-a1.pdf
url: https://arxiv.org/abs/2606.30616
domain: [ai]
tags: [에이전트, MoE, Qwen]
created: 2026-07-05
updated: 2026-07-05
concepts: ["[[Agents-A1]]", "[[Horizon Scaling]]"]
---
# (2026) Agents-A1

> InternScience (2026). Horizon Scaling 패러다임을 도입하여 초거대 모델에 필적하는 에이전트 성능을 달성한 오픈소스 MoE 모델.

## 핵심 내용 (간략 요약)

### 문제
기존 LLM 스케일링 법칙은 단순한 데이터 토큰 및 파라미터 크기 증대에만 몰두하여, 실제 에이전트 환경에서 요구되는 장기 지평선(long-horizon) 계획 및 연쇄 도구 사용 태스크에서 효율성이 급격히 저하되었다.

### 방법
`qwen3.5_moe` 아키텍처 기반의 35B MoE 구조(토큰당 3B 활성)에 최대 256K 컨텍스트를 지원하고, 행동/도구 호출/중간 검증 과정을 담은 대규모 궤적으로 3단계 지향성 훈련(SFT ➔ Teacher ➔ On-Policy Distillation)을 가해 장기 문제 해결력을 극대화했다.

### 결론
GAIA(96.0), IFBench(80.6), SEAL-0(56.4) 등 대표 에이전트 평가 벤치마크에서 기존 수천억~조 단위 매개변수를 지닌 대형 모델들과 대등하거나 능가하는 성적을 거두었다.

### 시사점
파라미터 중심주의에서 탈피해 의사결정 시퀀스의 깊이를 확장하는 'Horizon Scaling'이 실용적인 초소형/고성능 로컬 에이전트 구축의 강력한 대안임을 입증했다.

---

## 세부 내용 (상세 기술)

### 문제
실제 복잡한 소프트웨어 엔지니어링이나 과학 연구 태스크를 수행하는 자율적 AI 에이전트는 한 번에 수만 토큰을 읽고, API 호출과 코드 해석 등의 여러 단계(long-horizon steps)를 실시간 피드백 루프로 거치며 오류를 바로잡아야 한다. 기존 대형 모델들은 범용적 텍스트 완성에는 강력하나, 이러한 연쇄 의사결정 과정에서 컨텍스트 소실이나 목표 일탈(Drifting) 문제가 잦았다. 또한 이를 보완하기 위해 모델 파라미터만 극도로 키우는 것은 로컬 및 실시간 서빙의 비용을 감당할 수 없게 만드는 치명적 한계가 존재했다.

### 방법
InternScience 연구진은 활성화 연산량을 낮게 유지하면서도 거대한 의사결정 이력을 보존할 수 있도록 다음과 같은 설계를 적용했다.
* **아키텍처 및 MoE 설계**: 256개의 라우팅 전문가(routed experts)를 배치하고 토큰마다 8개의 전문가를 활성화한다. 전체 35B 매개변수 중 토큰당 연산에 투입되는 활성 매개변수는 약 3B 수준으로 연산 효율을 높였다.
* **추론 가속 (MTP Layer)**: 40개의 메인 Transformer 레이어 위에 1개의 Multi-Token Prediction(MTP) 레이어를 적층하여, 긴 컨텍스트 상황에서 다음 토큰 생성 속도를 10%~30% 가량 직접 가속했다.
* **3단계 학습 프레임워크**:
  1. **Full-Domain SFT**: 광범위한 자율 행동 데이터를 활용해 모델의 기초 에이전트 태스크 수행 행동 양식을 정렬한다.
  2. **Domain-Level Teacher Training**: 검색, 소프트웨어 공학, 과학 실험 등 고도로 특화된 개별 도메인별 강사 모델(Teacher Model)들을 별도로 학습시킨다.
  3. **Multi-Teacher On-Policy Distillation**: 도메인별 강사 모델들이 생성한 고품질 행동 궤적의 주요 어휘 분포(salient vocabulary)와 지식을 단일 학생 모델(Student)인 Agents-A1으로 지향적 온폴리시 증류를 통해 집대성한다.

### 결론
개발진이 공개한 벤치마크 테스트에서 본 모델은 가벼운 연산량 대비 뛰어난 문제 해결 성공률을 거두었다:
* **GAIA (General AI Assistants)**: 96.0점
* **IFBench (Instruction Following)**: 80.6점
* **SEAL-0 (Agent System Evaluation)**: 56.4점
비슷한 물리적 가중치 규모를 가진 일반 범용 모델보다 에이전트 복합 태스크에서 압도적인 효율성을 입증했다.

### 시사점
Agents-A1은 Apache 2.0 라이선스로 배포되어 vLLM 및 SGLang 등의 최적화된 프레임워크를 기반으로 일반 소비자용 하드웨어(단일 GPU 등)에서도 대용량 컨텍스트 에이전트 서빙이 가능해졌다. 이는 로컬 환경에서 지식 탐색과 코딩 자율 수행을 원활하게 실행하고자 하는 에이전트 개발 트렌드에 중요한 변곡점이 될 것이다.

---

## 갱신한 개념
- [[Agents-A1]] (신규)
- [[Horizon Scaling]] (신규)
