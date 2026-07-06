---
type: concept
title: Horizon Scaling
aliases: [지평선 스케일링, 호라이즌 스케일링]
domain: [ai]
tags: [에이전트, LLM, 스케일링법칙]
origin: commissioned
created: 2026-07-05
updated: 2026-07-05
builds_on: ["[[Scaling Laws]]"]
relates_to: ["[[Agents-A1]]"]
sources: ["[[(2026) Agents-A1]]"]
---
# Horizon Scaling

> LLM 에이전트 성능을 극대화하기 위해 원시 파라미터(Parameter) 크기를 늘리는 대신, 복잡한 다단계 계획, 도구 사용 및 검증이 포함된 장기적 행동 궤적(long-horizon trajectories)의 학습 비중을 확장하는 패러다임.

기존 LLM의 스케일링 법칙(Scaling Laws)이 주로 데이터 토큰 수와 모델 파라미터 수의 정량적 확대에 의존했던 반면, Horizon Scaling은 에이전트의 실질적 문제 해결을 위해 '의사결정의 깊이와 컨텍스트 지속력'을 스케일링하는 새로운 방법론이다. 에이전트가 단발성 답변에 그치지 않고, 수십 차례의 도구 호출, 중간 실행 결과의 실시간 모니터링, 오류 수정 루프를 장시간 동안 스스로 반복하여 최종 목표를 완수할 수 있도록 훈련 궤적 자체의 토큰 길이를 크게 늘려 학습시킨다.

이 기법은 주로 MoE(Mixture-of-Experts) 아키텍처와 결합하여, 연산 활성화 비용은 억제하면서도 거대한 의사결정 컨텍스트(예: 256K 토큰 이상)를 안정적으로 유지하게 만든다. 이를 통해 하드웨어 자원이 제한된 로컬 환경에서도 가볍고 정교한 에이전트 모델을 서빙할 수 있는 길을 열어주었다.

## 관계
- [[Scaling Laws]]의 고전적 패러다임을 에이전트적 차원의 '지평선(Horizon)' 스케일링으로 확장한 개념이다.
- 이 패러다임을 대표적으로 극대화하여 설계된 오픈소스 모델이 [[Agents-A1]]이다.

## 출처
- [[(2026) Agents-A1]]
