---
type: moc
title: AI — MOC
domain: [ai]
created: 2026-06-27
updated: 2026-07-05
---
# AI — MOC

이 분야의 지도. 핵심 개념을 읽는 순서로 엮고, 아래 Dataview가 전체를 자동 목록화한다. (규칙: `WIKI_GUIDE.md` §6)

## 읽는 길 (핵심 줄기)

### 빌딩 블록 (기초)
- 입력 처리: [[Tokenization]] → [[Embedding]]
- 핵심 메커니즘: [[Attention]] → [[Multi-Head Attention]]
- 위치 정보: [[Positional Encoding]]
- 전체 아키텍처: [[Transformer]]
- 순환 기준점: [[RNN]]
- 선형 확장성: [[State Space Model]] → [[Selective SSM]] → [[Mamba]] → [[Associative Scan]]
- 가속 최적화: [[Transformer]] → [[FlashAttention]] ([[GPU Memory Hierarchy]] → [[Tiling]] → [[Online Softmax]])

### 대표 모델 계열
- 파운데이션 모델 분류: [[Large AI Model]] → [[Large Language Model|LLM]] · [[Large Vision Model|LVM]] · [[Large Multimodal Model|LMM]] · [[Large Reasoning Model|LRM]] · [[Lightweight Model|Lightweight]]
- 생성(디코더): [[Transformer]] → [[GPT]]
- 이해(인코더): [[Transformer]] → [[BERT]]
- 비전: [[Transformer]] → [[Vision Transformer]]
- 생성(이미지): [[Diffusion Model]] (+ [[Vision Transformer]] → DiT)
- 효율화: [[Transformer]] → [[Mixture of Experts]]
- 추론 특화: [[Large Reasoning Model]] (DeepSeek R1, o1)
- 차세대 프론티어: [[Frontier AI Models]] → [[Claude]] · [[Gemini]] · [[GPT-5]] · [[Fable]]
- 오픈 가중치 및 하이브리드 추론: [[Qwen]]

### 트리 모델 및 표 형태 데이터 (Tabular AI)
- 트리 기원: [[Decision Tree]] → [[Gradient Boosted Decision Trees]]
- 현대 3대 부스팅 프레임워크: [[Gradient Boosted Decision Trees]] → [[XGBoost]] · [[LightGBM]] · [[CatBoost]]
- 차세대 표 모델 패러다임: [[Gradient Boosted Decision Trees]] ↔ [[Modern Tabular AI]]
- TabPFN 추론 체계: [[Synthetic Prior Generation]] → [[Prior-Data Fitted Networks]] → [[TabPFN]] ([[In-Context Learning]] 기반 제로샷)

### 학습 패러다임
- [[Self-Supervised Learning]] → [[Fine-tuning]] → [[RLHF]] → [[Policy Gradient]] → [[PPO]] → [[GRPO]]
- 정렬 업데이트 신호: [[Advantage Estimation]] → [[GRPO]]
- 규모의 법칙: [[Scaling Laws]]

### 창발 능력 · 프롬프팅 · 신뢰성
- [[In-Context Learning]] → [[Chain of Thought]]
- 신뢰성: [[Hallucination]] (완화: [[RAG]] · [[RLHF]])

### 인과 추론 (Causal Inference)
- 전체 조망: [[Causal Inference]]
- 형식화 & 기초: [[Potential Outcomes Framework]] · [[Structural Causal Model]] → [[Ladder of Causation]] → [[Counterfactual Reasoning]] (Rung 3)
- 인과적 관계성: [[Confounder]] · [[Collider]] · [[Confounder vs Collider]] (비교) · [[Mediator]]
- 이론적 가정: [[Causal Markov Condition]] → [[Faithfulness Condition]]
- 개입 식별 & do-연산: [[Do-Calculus]] ([[Backdoor Criterion]] · [[Frontdoor Criterion]])
- 효과 측정 & 매칭: [[Causal Effect Estimation]] → [[Average Treatment Effect|ATE]] · [[Conditional Average Treatment Effect|CATE]] → [[Propensity Score]] → [[Inverse Probability Weighting|IPW]]
- 준실험 설계: [[Instrumental Variable]] · [[Difference-in-Differences|DiD]] · [[Regression Discontinuity Design|RDD]]
- 머신러닝 결합 추정 ([[Conditional Average Treatment Effect|CATE]] 추정기): [[Double Machine Learning|DML]] · [[Meta-Learners]] · [[Causal Forest]]
- 구조 탐색: [[Causal Discovery]] → [[Constraint-based Causal Discovery]] · [[Score-based Causal Discovery]] · [[Functional Causal Model]]
- LLM 접목: [[LLM for Causal Inference]]

### 지식 그래프 & 그래프 인공지능 (Knowledge Graph & Graph AI)
- 전체 조망: [[Knowledge Graph]]
- 시맨틱 웹 & 표준: [[Resource Description Framework|RDF]] · [[Web Ontology Language|OWL]] · [[Ontology]] · [[SPARQL]] (대안: [[Property Graph]])
- 표현 기본: [[Adjacency Matrix]] · [[Node Feature Matrix]] · [[Edge Feature]]
- 정보 전파: [[Message Passing]] → [[Message Function]] (의미론: [[Message Semantics]])
- 지식 임베딩: [[Knowledge Graph Embedding|KGE]] → [[TransE]] · [[RotatE]]
- 그래프 신경망: [[Graph Neural Network|GNN]] → [[Graph Convolutional Network|GCN]] · [[Graph Attention Network|GAT]] (학습 방법론: [[GNN Training]])
- 추출 & 정제: [[Entity Extraction]] · [[Entity Resolution]]
- 완성 & 예측: [[Link Prediction]] · [[Community Detection]]
- 지식 검색 응용: [[RAG]] → [[Graph RAG]]
- 추론 최적화: [[KV Cache]]

### 인과 지식 그래프 및 융합 AI (Causal KG & Fusion AI)
- 융합 표현: [[Causal Knowledge Graph|CKG]]
- 인과 전파 & 추론: [[Causal Reasoning over Knowledge Graphs]]
- 그래프 인과 표현학습: [[Causal Representation Learning on Graphs]] · [[Causal Graph Neural Network|Causal GNN]]
- 구조적 간소화: [[Causal Abstraction on Graphs]]
- 차세대 AI 패러다임: [[Neuro-Symbolic Causal AI]]
- 설명가능성 응용: [[Explainable AI using Causal KGs]] (↔ [[Explainable AI]]의 전통 기법들 [[SHAP]] / [[LIME]])
- 물리 융합 가속: [[AI Co-Physics]] (물리학 기반 PINN 모델링) ➔ [[Adaptive Gradient Balancing]] (손실 가중치 동적 조율) ➔ [[Neural Tangent Kernel]] (무한 폭 신경망의 학습 수렴 이론)


### Agentic AI
- 인지 기원: [[BDI Model]] → [[Agentic AI]] (Belief→메모리, Desire→목표, Intention→실행)
- 기반 패러다임: [[In-Context Learning]] → [[Chain of Thought]] → [[ReAct]] → [[Agentic AI]]
- 추론 엔진: [[Large Reasoning Model]] → [[Agentic AI]]의 Planner
- 지식 레이어: [[RAG]] → Agentic AI Knowledge Base
- 행동 층: [[Tool Use]]
- 환경 모델링: [[World Model]]
- 다중 에이전트: [[Agentic AI]] → [[Multi-Agent System]]
- 에이전트 특화 모델: [[Mixture of Experts]] + [[Horizon Scaling]] → [[Agents-A1]] (지평선 확장 MoE 에이전트)
- 안전 & 거버넌스: [[Human-in-the-Loop]] → [[Agent Card]] (명세 및 안전 검증)
- 인프라: [[Context Engineering]] · [[Model Context Protocol (MCP)]]
- 도메인 응용: [[Agentic AI in Healthcare]] · [[AI-Driven Materials Discovery]] (자율 과학 연구)
- 실전 도구(Claude Code): [[Claude]] → [[Claude Code]] ([[Claude Agent SDK]] 기반) → [[Slash Command]]([[Claude Code Command Reference]] 참조표) · [[Agent Skill]] · [[CLAUDE.md]] · [[Subagent (Claude Code)]] (멀티 에이전트: [[Multi-Agent System]]) · [[Claude Pricing]] · [[Effort (Claude)]]
- Claude Code 안전·세션 관리: [[Permission Mode (Claude Code)]] ↔ [[Hook (Claude Code)]] · [[Checkpoint (Claude Code)]] · [[Auto-Compact (Claude Code)]] · [[Plugin (Claude Code)]](배포)

### 설명가능성 (XAI)
- [[Explainable AI]] → [[Model-Agnostic Explanation]] → [[Perturbation]] → [[Surrogate Model]] → [[LIME]]
- [[Explainable AI]] → [[Cooperative Game Theory]] → [[Shapley Value]] → [[SHAP]] → [[Vulnerabilities of SHAP]]
- SHAP의 취약성: [[SHAP]] → [[Vulnerabilities of SHAP]] ([[Bucketization]] → [[Data Engineering Attack]])

## 전체 개념 (자동)
```dataview
TABLE updated, tags
FROM "wiki/concepts"
WHERE contains(domain, "ai")
SORT updated DESC
```

## 최근 갱신 (자동)
```dataview
LIST
FROM "wiki/concepts"
WHERE contains(domain, "ai")
SORT updated DESC
LIMIT 10
```
