---
type: concept
title: Seal-0
aliases: [실제로, SealQA, Seal-0 벤치마크, Seal-0 Dataset]
domain: [ai, dataset]
tags: [데이터셋, 벤치마크, 에이전트평가, 검색증강]
origin: commissioned
created: 2026-07-05
updated: 2026-07-05
builds_on: ["[[RAG]]"]
relates_to: ["[[Agentic AI]]", "[[Tool Use]]", "[[Large Reasoning Model]]"]
sources: []
---
# Seal-0

> 검색 증강 대형 언어 모델(SALM) 및 AI 에이전트의 정보 판별 능력을 극단적으로 평가하기 위해 설계된 고난도 벤치마크 데이터셋.

Seal-0는 검색 엔진이 돌려주는 현실 웹 데이터의 모순(Conflicting), 노이즈(Noisy), 모호성(Ambiguity)을 극복하고 올바른 결론을 도출하는 에이전트의 'Deep Research' 역량을 검증한다. 이름의 '0'은 출시 당시 GPT-4를 포함한 최첨단 프론티어 모델들이 거의 0%에 가까운 제로샷 정확도를 보인 극도의 난이도를 의미한다. 111개의 엄선된 코어 질문 및 이와 연동된 웹 문서 데이터로 구성된다.

## 핵심 특징

- **실제 웹 노이즈 모사**: 단순 상식 질의응답이 아닌, 검색 결과에 모순되거나 신뢰도가 낮은 파편적 정보가 어지럽게 섞여 있는 시나리오를 제공한다.
- **Deep Research 능력 검증**: 에이전트가 여러 출처를 교차 대조하여 다단계(Multi-hop)로 정보를 병합하고, 신뢰성 있는 정답 출처를 선별하여 최적의 판단을 내리는지 스트레스 테스트한다.
- **SealQA 프레임워크와의 연계**: 검색 증강 성능을 범용적으로 평가하는 SealQA 벤치마크군의 핵심 모듈이며, 더 넓은 난이도 질문을 포함한 `Seal-Hard`, 장기 문맥 바늘 찾기(Needle-in-a-haystack) 시나리오를 모사한 `LongSeal` 등과 생태계를 이룬다.

## 평가 데이터 예시

이 데이터셋에 수록된 질문들은 겉보기에는 간단해 보이지만, 실제 검색 엔진을 통해 답을 구하기 위해서는 고도의 교차 검증과 다단계 추론(Multi-hop Reasoning)이 필요하다.

1. **다단계 실시간 국적/기반 정보 추적**:
   - *질문*: "How many of the top 50 most-followed Instagram accounts belong to individuals or entities based in the United States?" (가장 팔로워가 많은 인스타그램 상위 50개 계정 중, 미국에 기반을 둔 개인이나 기업의 계정은 몇 개인가?)
   - *에이전트 챌린지*: 실시간으로 변동하는 팔로워 랭킹 상위 50개 리스트를 수집한 뒤, 각 계정 소유주의 기반 국가를 일일이 2차 검색으로 판별해 내야 한다. 검색 결과에서 인물이 미국 국적이지만 실제 거주는 다른 국가이거나 브랜드 본사 위치가 모호하게 기술된 노이즈 속에서 신뢰성 높은 정제 데이터만을 추출해 최종 집계를 마쳐야 정답을 낼 수 있다.

2. **조건 결합 스포츠 통계 시점 대조**:
   - *질문*: "How many NBA players have scored 60 or more points in a regular season game since 2023?" (2023년 이후 NBA 정규 시즌 경기에서 60점 이상을 득점한 선수는 몇 명인가?)
   - *에이전트 챌린지*: 2023년 이후라는 시간 범위 필터와 60득점 이상이라는 조건을 동시에 충족하는 선수를 찾아야 한다. 이 과정에서 한 선수가 여러 번 기록을 달성한 경우의 중복 제거(Unique count), 플레이오프 경기 데이터가 섞여서 수집되는 노이즈 필터링, 그리고 가장 최근 경기 기록의 누락을 방지하는 실시간 데이터 cross-check 로직이 반드시 수반되어야 한다.

## 관계
- [[RAG]] 및 웹 검색 도구([[Tool Use]])를 사용하는 에이전트의 실질적 정보 수집 및 다단계 추론 성능을 검증하는 척도가 된다.
- [[Large Reasoning Model]]의 테스트 타임 스케일링(Test-time Scaling)이나 심층 사고(Thinking Process)가 현실의 지저분한 외부 데이터와 만났을 때의 강건성(Robustness)을 평가하는 데 필수적으로 쓰인다.

## 출처
- ICLR 발표 논문 및 vtllms/sealqa 공식 벤치마크 리포지토리
