---
type: concept
title: LLM for Causal Inference
aliases: [LLM 인과 추론, 대규모 언어 모델 인과 추론, causal LLM]
domain: [ai]
tags: [인과관계, LLM, 프롬프팅, 서베이, causal reasoning]
origin: commissioned
created: 2026-06-30
updated: 2026-06-30
builds_on: ["[[Causal Inference]]", "[[In-Context Learning]]", "[[Chain of Thought]]"]
relates_to: ["[[Causal Discovery]]", "[[Causal Effect Estimation]]", "[[Counterfactual Reasoning]]", "[[Hallucination]]", "[[RAG]]", "[[Fine-tuning]]", "[[Causal Knowledge Graph]]", "[[Neuro-Symbolic Causal AI]]"]
sources: ["[[(2025) Causal Inference with Large Language Model — A Survey]]"]
---
# LLM for Causal Inference

> 대규모 언어 모델(LLM)이 사전 학습 단계에서 내재화한 상식적 도메인 지식과 텍스트 맥락 파악력을 바탕으로 인과 발견, 인과 효과 추정, 반사실적 추론 등의 인과 관련 과제를 수행하거나 기존 통계적 인과 알고리즘과 결합하여 시너지를 창출하는 일련의 연구 방향.

LLM for Causal Inference는 기계학습 분야에서 가장 뜨거운 쟁점 중 하나인 '상관관계 모델링 시스템이 인과 관계를 추론할 수 있는가'라는 질문에 실용적 해답을 제시하는 연구 분야이다. 전통적인 인과 추론 방법론은 순수 통계 데이터 분석을 기반으로 진행되어 왔으나, 실세계의 혼재된 교란 변수들을 정렬하고 데이터 속에 나타나지 않는 잠재적 변수의 인과 경로를 통제하는 데 극심한 어려움을 겪었다. LLM은 사전 학습 코퍼스에 축적된 방대한 과학 문헌, 의료 데이터, 일상 상식 등을 사전에 인코딩하고 있어, 통계적 수치 분포 뒤에 숨은 개념적 의미 맥락(Contextual Semantics)을 포착하고 암묵적 인과 고리를 제안하는 독보적인 강점을 갖는다.

현재 이 분야의 연구는 특히 **인과 발견(Causal Discovery)** 단계에서 LLM을 강력한 인과적 사전 지식 정보원(Commonsense Prior)으로 활용하는 방향에 집중하고 있다. 예컨대, 변수 개수가 많은 도메인에서 PC 알고리즘이나 FCI 알고리즘과 같은 고전적 그래프 탐색을 실행할 때, LLM에게 "담배와 폐암 사이의 인과적 선후 관계가 어떠한가?"라고 질문하여 비논리적이거나 역방향인 엣지들을 탐색 공간에서 사전에 차단(Pruning)함으로써 연산 효율성과 인과 방향의 정밀성을 획기적으로 개선한다. 또한 [[In-Context Learning]] 하에서 [[Chain of Thought]](CoT) 프롬프팅을 거쳐 인과 관계를 단계별 논증 구조로 도출하거나, 인과 지식을 주입받아 특화 튜닝된 LoRA 계열 파인튜닝 기법 등이 두루 쓰인다.

그러나 이러한 성과 뒤에는 근본적인 한계와 비판이 공존한다. 가장 핵심적인 논쟁은 LLM이 진정한 인과 관계의 물리 법칙을 이해하는지, 아니면 단지 빈번히 등장한 언어 패턴의 연관 확률을 흉내 내어 출력하는 복잡한 **'인과 앵무새(Causal Parrot)'**에 불과한가에 대한 의문이다. 실제로 인과 사다리의 하위 레벨인 관측 지식 도출에는 강점을 보이지만, 수식 계산과 엄밀한 절단 수술이 들어간 개입(do-연산)이나 고차원의 반사실적 추론(Counterfactual Reasoning) 영역으로 진입할수록 LLM의 추론 안정성은 급격하게 붕괴하며 [[Hallucination]]에 쉽게 노출된다. 

이 문제를 해결하기 위해 최근에는 LLM 단독 추론 형태를 벗어나, LLM의 개념 식별 및 엣지 제안 능력과 기호 논리 및 SCM의 엄밀한 계산기를 통합하는 [[Neuro-Symbolic Causal AI]] 아키텍처 및 대규모 [[Causal Knowledge Graph]] 연동 시스템으로의 진화가 시급히 도모되고 있다.

## 관계
- [[Causal Inference]]의 정형적인 수학적 프레임워크와 LLM의 실세계 상식 및 사전 확률(Prior) 분포 능력을 연결한다.
- [[Causal Discovery]] 과정에서 고전적 제약 기반 알고리즘의 엣지 탐색 공간을 줄여주는 강력한 가이드 노릇을 한다.
- [[Causal Knowledge Graph]]를 정적으로 설계하거나 텍스트 코퍼스로부터 엣지를 1차적으로 고안할 때 LLM의 언어적 포착 능력이 중용된다.
- [[Neuro-Symbolic Causal AI]]의 뉴럴 파트(Neural Part)에서 핵심 기저 모델로 탑재되어 비정형 논의들을 파싱하고 생성하는 역할을 대행한다.

## 출처
- Kiciman, E. et al. (2023). "Causal reasoning and large language models: Opening a new frontier for causality". arXiv preprint.
- [[(2025) Causal Inference with Large Language Model — A Survey]]
