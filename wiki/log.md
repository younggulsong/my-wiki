# Log

> 시간순 append-only 이력. 각 항목 접두사: `## [YYYY-MM-DD] <op> | <제목>`, `op ∈ {ingest, query, lint}`.
> `grep "^## \[" log.md | tail -5` 로 최근 항목 조회. 규칙은 `WIKI_GUIDE.md` §7.2.

## [2026-07-06] query | 아우라(Aura) 및 시뮬라크르(Simulacre) 미학 개념 지식화
- 신규 개념: [[Aura]], [[Simulacre]]
- MOC 갱신: [[Art — MOC]]
- 세부 갱신: 발터 벤야민의 매체 이론인 아우라(원작의 일회성과 현존성, 기술 복제에 의한 붕괴와 전시가치로의 이동) 및 장 보드리야르의 포스트모던 철학인 시뮬라크르(원본 없는 복제, 초과실재의 구축과 시뮬라시옹) 개념을 현대 미학 및 매체 이론의 융합 지도로 편입.
- [[index]] 갱신 완료.

## [2026-07-05] query | TabPFN & PFN 융합 관계 서술 정교화
- 보강 개념: [[AI Co-Physics]], [[AI-Driven Materials Discovery]], [[TabPFN]]
- 세부 갱신: 물리학 및 자율 소재 시뮬레이션 가속에서 TabPFN이 기여하는 구체적 위상(1. TabPFN을 1차 대리 모델로 직접 활용, 2. 기반 구조인 PFN 메타학습 아키텍처를 물리 도메인에 차용)을 구분하여 위키 개념 노트의 엄밀성을 높이고, TabPFN 개념 노트에 "물리 도메인 응용 시 물리 손실(Physics Loss) 주입 우회 메커니즘" 섹션을 추가함.

## [2026-07-05] query | Adaptive Gradient Balancing & NTK 개념 정리 및 지식화
- 신규 개념: [[Adaptive Gradient Balancing]], [[Neural Tangent Kernel]]
- 보강 개념: [[AI Co-Physics]] (역링크 추가 및 서술 보강)
- MOC 갱신: [[AI — MOC]]
- 세부 갱신: 다중 목적 함수를 학습할 때 발생하는 그래디언트 병리(Gradient Pathology) 현상을 해결하기 위해 손실 가중치를 제어하는 적응형 그래디언트 밸런싱과, 무한 폭 신경망의 학습 수렴 및 스펙트럴 편향 분석 도구인 신경 탄젠트 커널(NTK)의 수학적 정의와 역할을 각각 정리하여 원자적 개념 노트로 생성 및 지식화.
- [[index]] 갱신 완료.

## [2026-07-05] query | AI-Driven Materials Discovery & AI Co-Physics 최신 트렌드 지식화
- 신규 개념: [[AI-Driven Materials Discovery]], [[AI Co-Physics]]
- 신규 소스: [[(2023) An autonomous laboratory for the acceleration of materials discovery]], [[(2026) WarpagePINN for thermal-mechanical coupling in advanced packaging]]
- MOC 갱신: [[AI — MOC]], [[Semiconductor — MOC]]
- 세부 갱신: 최근 Nature/Science 등에 게재된 물리·반도체·AI 융합 최신 논문 트렌드(1번: AI 역설계와 로보틱스 자율 합성이 결합한 신소재 발견 패러다임, 4번: 물리학 기반 인공지능 PINN 모델로 반도체 및 패키징의 다중 물리 현상을 가속 예측하는 융합 프레임워크)를 정리하여 원자적 개념 노트로 생성 및 지식화. 개념 노정의 물성 근거를 고정하기 위해 2종의 소스 카드를 작성하여 양방향 링크 구조 완비. WarpagePINN 소스 카드에 열전도 및 기계적 평형 방정식(LaTeX 수식) 등 세부 수치해석 정보를 보강하고, AI Co-Physics 개념 노트에 강점(가속성), 약점(스펙트럴 편향), 주의사항(FEM/CFD 병행) 섹션을 추가 보강.
- [[index]] 갱신 완료.

## [2026-07-05] query | Seal-0 데이터셋 정리 및 지식화
- 신규 개념: [[Seal-0]]
- MOC 갱신: [[Dataset — MOC]]
- 세부 갱신: 검색 증강 대형 언어 모델(SALM) 및 AI 에이전트의 정보 판별 능력을 극단적으로 평가하는 초고난도 벤치마크 데이터셋 Seal-0의 개념 정의와 핵심 특징(실제 웹 노이즈 모사, Deep Research 능력 검증, SealQA 생태계 연계)을 정리 및 위키 지식화. 평가 데이터 예시(인스타그램 상위 계정 분석, NBA 득점 기록 추적) 및 이에 대응하는 에이전트의 추론 복잡성 분석 내용을 보강.
- [[index]] 갱신 완료.

## [2026-07-05] query | 소스 카드 웹링크(url) 반영 및 가이드 개정
- MOC/소스 관련 갱신: 기존 11개 소스 카드 파일에 실제 웹 주소(arXiv, DOI, ACL Anthology 등) 일괄 검색하여 frontmatter `url` 필드에 추가.
- 가이드 갱신: [[WIKI_GUIDE.md]]에 로컬 raw 경로 외에도 실제 웹링크(url)를 적극적으로 명시하도록 하는 규칙 추가.

## [2026-07-05] query | qwen 계열 모델 정리
- 신규 개념: [[Qwen]]
- 세부 갱신: 알리바바 클라우드가 개발한 오픈 가중치/API 모델 패밀리인 Qwen의 역사적 진화 단계(Qwen 1.0/1.5, Qwen 2.0/2.5, Qwen 3)와 특화 제품군(QwQ, QvQ, Qwen-VL)의 핵심 기능 및 아키텍처적 공통 특징(GQA, RoPE, SwiGLU)을 정리.
- [[AI — MOC]] 및 [[index]] 갱신 완료.

## [2026-07-05] ingest | Agents-A1
- 신규 개념: [[Agents-A1]], [[Horizon Scaling]]
- 소스: [[(2026) Agents-A1]] (Shanghai AI Lab, InternScience 2026)
- 세부 갱신: 에이전트의 의사결정 시퀀스 깊이를 늘려 1조 파라미터급 모델 수준의 에이전트 태스크 성능을 달성하는 Horizon Scaling 패러다임과 이를 체현한 35B MoE(토큰당 3B 활성) 아키텍처인 Agents-A1의 3단계 학습 파이프라인 및 MTP(Multi-Token Prediction) 가속 구조를 정리.
- [[index]] 갱신 완료.

## [2026-07-04] query | Claude Code 명령어 치트시트 정리
- 신규 개념: [[Claude Code Command Reference]] — 세션/컨텍스트, 모델/설정, 코드 워크플로, 프로젝트/메모리, 멀티 에이전트/플러그인/MCP, 진단/계정 6개 범주로 자주 쓰는 명령어를 정리
- 보강 개념: [[Slash Command]] (신규 레퍼런스 노트 역링크 추가)
- 세부 갱신: `claude-code-guide` 서브에이전트로 code.claude.com/docs/en/commands 전체 표를 재조사(150개 이상 확인) 후, 원자성·분량 원칙에 따라 개념 노트(Slash Command)에 욱여넣지 않고 실용 목적의 별도 레퍼런스 노트로 분리. 각 명령어를 관련 개념(Checkpoint·Auto-Compact·Permission Mode·Hook·Plugin·CLAUDE.md·Subagent·Effort·Claude Pricing·MCP)에 교차 링크.
- [[index]] 갱신 완료.

## [2026-07-04] query | Claude Code 심화 보강 (Hooks·권한 모드·플러그인·Agent SDK·체크포인트·자동 압축)
- 신규 개념: [[Hook (Claude Code)]], [[Permission Mode (Claude Code)]], [[Plugin (Claude Code)]], [[Claude Agent SDK]], [[Checkpoint (Claude Code)]], [[Auto-Compact (Claude Code)]] (총 6종)
- 보강 개념: [[Claude Code]] (신규 6종 링크 및 관계 서술 추가)
- 세부 갱신: `claude-code-guide` 서브에이전트를 이어서(SendMessage) code.claude.com 공식 문서를 재조사 — 훅 이벤트·stdin/stdout JSON 스키마, 권한 규칙 문법·병합 우선순위, plugin.json·마켓플레이스 구조, Claude Agent SDK와 Claude Code의 관계, 체크포인트가 추적하지 않는 범위(Bash 부수효과), CLAUDE.md의 압축 재주입 예외를 정리. AI MOC에 "Claude Code 안전·세션 관리" 읽는 길 추가.
- [[index]] 갱신 완료.

## [2026-07-04] query | Claude Code 문서화 (슬래시 명령어·스킬·CLAUDE.md·멀티 에이전트·요금제)
- 신규 개념: [[Claude Code]], [[Slash Command]], [[Agent Skill]], [[CLAUDE.md]], [[Subagent (Claude Code)]], [[Claude Pricing]], [[Effort (Claude)]] (총 7종)
- 보강 개념: [[Claude]] (Claude Code·Effort·Pricing 역링크 추가)
- 세부 갱신: `claude-code-guide` 서브에이전트로 code.claude.com 공식 문서를 조사해 슬래시 명령어 문법, SKILL.md 계층적 로딩, CLAUDE.md 임포트·우선순위, 서브에이전트 프런트매터, 구독 요금제·effort 파라미터를 정리. AI MOC에 "실전 도구(Claude Code)" 읽는 길 추가.
- [[index]] 갱신 완료.

## [2026-07-04] ingest | AI 학습용 데이터셋 아카이브 구축
- 신규 개념: [[Common Crawl]], [[The Pile]], [[C4]], [[Stanford Alpaca]], [[UltraFeedback]], [[MS MARCO]], [[The Stack]], [[HumanEval]], [[GSM8K]], [[MATH]], [[SWE-bench]], [[ImageNet]], [[MS-COCO]], [[LAION-5B]], [[MNIST & CIFAR-10]], [[Objaverse]], [[KITTI]], [[LibriSpeech]], [[LJ Speech]], [[AudioSet]], [[VoxCeleb]], [[WebArena]], [[Open X-Embodiment]], [[MovieLens]], [[RT-1 / RT-2]], [[MIMIC-IV]], [[C-MAPSS]], [[PDB (Protein Data Bank)]], [[PubMed]] (총 29종)
- 신규 MOC: [[Dataset — MOC]]
- 세부 갱신: AI 데이터셋의 세계를 총망라하는 목차 및 읽는 길을 구성하고, 개별 데이터셋의 태스크, 스키마, 원문 예시 및 한계를 정량 기술하였습니다. WIKI_GUIDE에 데이터셋 동적 수집/생성 규칙을 신설했습니다.
- [[index]] 갱신 완료.

## [2026-07-04] ingest | Levels of AGI + The Shift to Agentic AI + Exploring Agentic Visual Analytics
- 보강 개념: [[Agentic AI]] (구글 딥마인드의 5단계 AGI 레벨 및 6단계 자율성 레벨 추가), [[Multi-Agent System]] (시각분석 에이전트 4대 역할 정형화 추가)
- source: [[(2024) Levels of AGI]] (DeepMind 2024, raw/papers/levels-of-agi-operationalizing-progress-on-the-path-to-agi.pdf)
- source: [[(2026) The Shift to Agentic AI]] (Johnston+ OpenAI 2026, raw/papers/the-shift-to-agentic-ai-evidence-from-codex.pdf)
- source: [[(2026) Exploring Agentic Visual Analytics]] (Luo+ TVCG 2026, raw/papers/exploring-agentic-visual-analytics.pdf)

## [2026-07-04] ingest | Agentic AI in Engineering and Manufacturing + Agentic AI for Intent-Based Industrial Automation
- 신규 개념: [[Intent-Based Automation]]
- 보강 개념: [[Agentic AI]] (전통적 AI Agent와의 다차원적 차이 비교표 수록)
- source: [[(2026) Agentic AI in Engineering and Manufacturing]] (Edwards+ 2026, raw/papers/agentic-ai-in-engineering-and-manufacturing.pdf)
- source: [[(2025) Agentic AI for Intent-Based Industrial Automation]] (Romero+ 2025, raw/papers/agentic-ai-for-intent-based-industrial-automation.pdf)

## [2026-07-03] ingest | The 2025 AI Agent Index
- 신규 개념: [[Agent Card]]
- 보강 개념: [[Agentic AI]] (실배치 3대 인터페이스 분류 및 거버넌스 투명성 보강)
- source: [[(2026) The 2025 AI Agent Index]] (FAccT 2026, raw/papers/the-2025-ai-agent-index.pdf)

## [2026-07-01] lint | AI MOC 연결성 검토 및 수정
- index.md 구조 버그 수정: `### 응용 · 신뢰성 · 효율화`, `### 설명가능성 (XAI)` 섹션이 `## 개념 — Semiconductor` 아래 잘못 배치되어 있던 것을 `## 개념 — AI` 하위로 이동 및 재구성 (지식 그래프·인과 KG·최적화·신뢰성·XAI로 분리)
- AI MOC 보강: [[Hallucination]] (신뢰성 항목), [[Counterfactual Reasoning]] (Rung 3 명시), [[Confounder vs Collider]] (비교 노트) 3개 누락 개념 추가
- 인과 추론 ML 추정기 연결성 수정: [[Causal Forest]], [[Meta-Learners]], [[Double Machine Learning]], [[Conditional Average Treatment Effect]] 간 `relates_to` 양방향 링크 및 `## 관계` 서술 보강; Meta-Learners.md의 잘못된 링크(`[[Causal Effect Estimation|CATE]]`) 수정
- GNN Training.md: `sources:` frontmatter 필드 추가

## [2026-07-01] query | Confounder와 Collider 조건부화 원리 문서화
- 신규 개념: [[Confounder vs Collider]]
- 보강 개념: [[Confounder]], [[Collider]]
- 세부 내용: 교란변수와 합류변수의 조건부화(통제) 처리에 따른 조건부 독립성 변화 메커니즘을 SCM 구조 및 결합 확률 분포 수식, Explaining Away 효과 및 배우 집단 예시를 토대로 대조 정리.
- [[index]] 갱신 완료.

## [2026-07-01] ingest | GNN 학습 및 태스크별 최적화 방법론 정립
- 신규 개념: [[GNN Training]]
- 세부 갱신: 메시지 패싱 함수의 신경망 파라미터화 및 노드·엣지·그래프 수준별 목적 함수(Objective)에 따른 데이터 $X, Y$의 구체적 형태와 최적화(준지도/직관적/귀납적 학습, Negative Sampling, Readout 풀링) 기법 상세 정립.
- [[AI — MOC]] 및 [[index]] 갱신 완료.

## [2026-07-01] ingest | GNN 메시지의 의미론(Semantics) 정립
- 신규 개념: [[Message Semantics]]
- 세부 갱신: 노드 간 전달되는 메시지가 표상하는 기하학적 힘의 벡터, 도메인별 물리 상호작용량, 그리고 인과 추론에서의 교란 편향이 제거된 인과적 직접 자극의 Semantics 분석 및 정리.
- [[AI — MOC]] 및 [[index]] 갱신 완료.

## [2026-07-01] ingest | 그래프 정보 전파 메커니즘 구축 (메시지 패싱, 메시지 함수)
- 신규 개념: [[Message Passing]], [[Message Function]]
- 세부 갱신: 이웃 노드의 특징을 다차원 공간 상에서 집계 및 전파하여 상태를 업데이트하는 메시지 패싱 루프와 각 엣지별 전달 정보 벡터를 구체화하는 메시지 함수 개념 정립.
- [[AI — MOC]] 및 [[index]] 갱신 완료.

## [2026-06-30] ingest | 그래프 표현 기본 요소 구축 (인접행렬, 노드/엣지 특징)
- 신규 개념: [[Adjacency Matrix]], [[Node Feature Matrix]], [[Edge Feature]]
- 세부 갱신: 그래프 구조의 대수적 표현인 인접 행렬과 노드 특징 행렬의 곱 연산($AX$), 그리고 단순 스칼라 관계를 고차원 텐서와 벡터 데이터로 확장하는 엣지 특징 개념 상세 정립.
- [[AI — MOC]] 및 [[index]] 갱신 완료.

## [2026-06-30] ingest | Causal Inference & Knowledge Graph 통합 지식 네트워크 구축
- 신규 개념: [[Potential Outcomes Framework]], [[Confounder]], [[Collider]], [[Mediator]], [[Causal Markov Condition]], [[Faithfulness Condition]], [[Average Treatment Effect]], [[Conditional Average Treatment Effect]], [[Backdoor Criterion]], [[Frontdoor Criterion]], [[Do-Calculus]], [[Propensity Score]], [[Inverse Probability Weighting]], [[Instrumental Variable]], [[Difference-in-Differences]], [[Regression Discontinuity Design]], [[Constraint-based Causal Discovery]], [[Score-based Causal Discovery]], [[Functional Causal Model]], [[Double Machine Learning]], [[Meta-Learners]], [[Causal Forest]], [[Ontology]], [[Resource Description Framework]], [[Web Ontology Language]], [[SPARQL]], [[Property Graph]], [[Knowledge Graph Embedding]], [[TransE]], [[RotatE]], [[Graph Neural Network]], [[Graph Convolutional Network]], [[Graph Attention Network]], [[Link Prediction]], [[Entity Resolution]], [[Causal Knowledge Graph]], [[Causal Reasoning over Knowledge Graphs]], [[Causal Representation Learning on Graphs]], [[Causal Graph Neural Network]], [[Causal Abstraction on Graphs]], [[Neuro-Symbolic Causal AI]], [[Explainable AI using Causal KGs]]
- 보강 개념: [[Causal Inference]], [[Structural Causal Model]], [[Ladder of Causation]], [[Causal Discovery]], [[Causal Effect Estimation]], [[Knowledge Graph]], [[Entity Extraction]], [[Community Detection]], [[Graph RAG]], [[LLM for Causal Inference]]
- 세부 갱신: 총 52개의 개념 노드를 통해 인과 관계 추론과 지식 그래프의 기초(RDF, SCM, Potential Outcomes)부터 최신 융합 아키텍처(Causal GNN, Neuro-Symbolic AI, Explainable AI)까지 상호 교차 링크 및 LaTeX 수식 반영 완료.
- [[AI — MOC]] 읽는 길과 [[index]] 전면 갱신 완료.

## [2026-06-27] init | 위키 스캐폴딩 생성
- WIKI_GUIDE.md(§1~§12)·디렉토리 스켈레톤·6개 도메인 MOC·설정 스텁 생성.
- 첫 소스 ingest 대기 중.

## [2026-06-27] ingest | SHAP-based Explanations are Sensitive to Feature Representation
- 신규 개념: [[SHAP]], [[Shapley Value]], [[Explainable AI]], [[Bucketization]], [[Data Engineering Attack]]
- source: [[(2025) SHAP-based Explanations are Sensitive to Feature Representation]] (FAccT 2025, raw/papers/3715275.3732105.pdf)
- [[AI — MOC]] 읽는 길에 XAI 줄기 추가. 미해결 스텁: [[Cooperative Game Theory]].

## [2026-06-29] ingest | Causal Inference with Large Language Model — A Survey
- 신규: [[Causal Inference]], [[Structural Causal Model]], [[Ladder of Causation]], [[Causal Discovery]], [[Causal Effect Estimation]], [[Counterfactual Reasoning]], [[LLM for Causal Inference]]
- source: [[(2025) Causal Inference with Large Language Model — A Survey]] (Jing Ma, NAACL 2025 Findings, raw/papers/2025.findings-naacl.327.pdf)
- [[AI — MOC]] 읽는 길에 인과 추론 줄기 추가.

## [2026-06-27] lint | LaTeX 수식 및 내용 확장
- WIKI_GUIDE §3.4 수식 규칙 추가 (인라인 `$...$`, 블록 `$$...$$`, 기호 정의 원칙).
- 전체 노트 LaTeX 변환: [[Attention]], [[Multi-Head Attention]], [[Positional Encoding]], [[GPT]], [[Scaling Laws]], [[Fine-tuning]], [[RLHF]], [[Self-Supervised Learning]], [[Embedding]], [[Mixture of Experts]], [[KV Cache]], [[RAG]], [[BERT]], [[Tokenization]], [[In-Context Learning]], [[Chain of Thought]], [[Hallucination]], [[Shapley Value]], [[SHAP]].
- 주요 수식 추가: Attention 공식·Q/K/V 유도, Transformer FFN·Pre/Post-Norm, MHA 투영 행렬·GQA, RoPE 회전 행렬·ALiBi 바이어스, GPT 학습 손실·샘플링 전략, Scaling Laws 멱함수·Chinchilla 최적점, LoRA 저랭크 분해, RLHF PPO 목적함수·KL 페널티·DPO, InfoNCE 대조 손실, Shapley Value 공식·머신러닝 적용, SHAP fidelity.
- 내용 확장: 각 노트에 메커니즘 심화·변형 비교표·최신 연구 추가.

## [2026-06-28] ingest | Agentic AI Systems in the Age of Generative Models + The Role of Agentic AI in Healthcare
- 신규: [[ReAct]], [[Human-in-the-Loop]], [[BDI Model]], [[Agentic AI in Healthcare]]
- 보강: [[Agentic AI]] (3층 자율성 스택, agent vs. agentic 구분)
- source: [[(2026) Agentic AI Systems in the Age of Generative Models]] (Alva & Pandey AI Review 2026)
- source: [[(2026) The Role of Agentic AI in Healthcare]] (Collaco+ npj Digital Medicine 2026)
- Healthcare 도메인 신설: [[Healthcare — MOC]] 생성.

## [2026-06-28] ingest | From Large AI Models to Agentic AI
- 신규: [[Agentic AI]], [[Large Reasoning Model]], [[Vision Transformer]], [[Diffusion Model]], [[World Model]], [[Multi-Agent System]], [[Context Engineering]], [[Model Context Protocol (MCP)]]
- 보강: [[RAG]] (Graph RAG 섹션 추가)
- source: [[(2026) From Large AI Models to Agentic AI]] (Jiang+ IEEE JSAC 2026)
- [[AI — MOC]] 읽는 길에 Agentic AI·비전·생성모델 줄기 추가.

## [2026-06-27] ingest | AI 핵심 개념 일괄 작성
- 신규 (아키텍처·빌딩 블록): [[Attention]], [[Transformer]], [[Multi-Head Attention]], [[Positional Encoding]]
- 신규 (대표 모델): [[GPT]], [[BERT]], [[Mixture of Experts]]
- 신규 (입력 처리): [[Tokenization]], [[Embedding]]
- 신규 (학습 패러다임): [[Self-Supervised Learning]], [[Fine-tuning]], [[RLHF]], [[Scaling Laws]]
- 신규 (창발·프롬프팅): [[In-Context Learning]], [[Chain of Thought]]
- 신규 (응용·신뢰성·효율화): [[RAG]], [[KV Cache]], [[Hallucination]]
- [[AI — MOC]] 읽는 길 전면 재구성 (5개 줄기로 확장).
- [[index]] 전면 갱신 (섹션별 정리).

## [2026-06-28] ingest | AI 5대 핵심 패러다임 확장
- 신규 개념: [[GRPO]], [[Mamba]], [[FlashAttention]], [[LIME]], [[Graph RAG]]
- 보강: [[RLHF]], [[Transformer]], [[KV Cache]], [[SHAP]], [[Explainable AI]], [[RAG]], [[Hallucination]], [[Large Reasoning Model]]
- [[index]] 및 [[AI — MOC]]의 읽는 길 갱신 완료.

## [2026-06-28] ingest | AI 5대 패러다임 하위 개념 15개 확장
- [[GRPO]] 하위 신규: [[Policy Gradient]], [[PPO]], [[Advantage Estimation]]
- [[Mamba]] 하위 신규: [[State Space Model]], [[Selective SSM]], [[Associative Scan]]
- [[FlashAttention]] 하위 신규: [[GPU Memory Hierarchy]], [[Tiling]], [[Online Softmax]]
- [[LIME]] 하위 신규: [[Surrogate Model]], [[Perturbation]], [[Model-Agnostic Explanation]]
- [[Graph RAG]] 하위 신규: [[Knowledge Graph]], [[Entity Extraction]], [[Community Detection]]
- 보강: [[GRPO]], [[Mamba]], [[FlashAttention]], [[LIME]], [[Graph RAG]], [[RLHF]], [[SHAP]], [[KV Cache]]
- [[index]] 및 [[AI — MOC]] 읽는 길 갱신 완료.

## [2026-06-28] ingest | RNN, Tool Use, Cooperative Game Theory 보강
- 신규 개념: [[RNN]], [[Tool Use]], [[Cooperative Game Theory]]
- 보강: [[Agentic AI]], [[ReAct]], [[Transformer]], [[SHAP]], [[(2025) SHAP-based Explanations are Sensitive to Feature Representation]]
- [[index]] 및 [[AI — MOC]]에 순환·도구·공정배분 기준점 추가.

## [2026-06-28] ingest | Art — Aesthetics 섹션 초기 구축
- 신규: [[Aesthetics]], [[Mimesis]], [[Beauty]], [[Sublime]], [[Taste]]
- Art — MOC 읽는 길 추가
- [[index]] 갱신 (개념 — Art 섹션 추가)

## [2026-06-28] lint | MOC 및 index 전체 점검 및 보완
- 누락 항목 갱신: [[index]]에 [[Tool Use]] 추가, [[AI — MOC]] 읽는 길에 [[Cooperative Game Theory]] 및 [[Agentic AI in Healthcare]] 반영.
- 전수 검사 결과: 63개 전체 개념 노트가 index.md 및 해당 도메인 MOC 읽는 길에 100% 정합성을 가지고 반영됨을 검증.

## [2026-06-28] ingest | SHAP의 한계와 취약점 전용 개념 노트 분리 작성
- 신규 개념: [[Vulnerabilities of SHAP]]
- 보강: [[SHAP]] (독립 노드로의 교차 링크 및 한계 섹션 연결)
- [[index]] 및 [[AI — MOC]] 읽는 길 갱신 완료.

## [2026-06-28] lint | 핵심 AI 개념 노트 5종 심화 내용 보강
- 보강 노트: [[RNN]], [[State Space Model]], [[Selective SSM]], [[World Model]], [[GPU Memory Hierarchy]]
- 세부 갱신: 각 노트에 LaTeX 미분방정식·이산화 수식, BPTT 기울기 소실 유도, H100 메모리 계층 스펙 비교표, Roofline 연산 강도, SRAM 온칩 커널 융합 메커니즘 추가 (자기충족성 100% 달성).

## [2026-06-28] lint | 약어/줄임말 본문 원문(Full Name) 명시 표기 수정
- 약어 표기 보강 노트(18종): [[GPT]], [[BERT]], [[RAG]], [[Graph RAG]], [[RLHF]], [[GRPO]], [[PPO]], [[LIME]], [[SHAP]], [[KV Cache]], [[Model Context Protocol (MCP)]], [[RNN]], [[State Space Model]], [[Selective SSM]], [[Vision Transformer]], [[Explainable AI]], [[Mixture of Experts]], [[ReAct]]
- 세부 갱신: 본문 시작(리드 정의 및 첫 문장)에 약어의 풀네임(Full English Name)과 한글 정식 명칭을 명시하여 가독성 및 가치 복리 증진.

## [2026-06-28] ingest | 트리 기반 모델 3대 프레임워크 및 현대 표 데이터 AI 구축
- 신규 개념: [[Decision Tree]], [[Gradient Boosted Decision Trees]], [[XGBoost]], [[LightGBM]], [[CatBoost]], [[Modern Tabular AI]]
- 세부 내용: 지니/엔트로피 불순도, 2차 테일러 전개 손실 수식($g_i, h_i$), GOSS/EBF 알고리즘, Ordered Target Encoding, TabPFN In-Context Learning 및 LLM-TreeSHAP 하이브리드 반영.
- [[index]] 및 [[AI — MOC]] 읽는 길 갱신 완료.

## [2026-06-28] ingest | TabPFN 심화 개념 및 베이즈 근사 프레임워크 구축
- 신규 개념: [[TabPFN]], [[Prior-Data Fitted Networks]], [[Synthetic Prior Generation]]
- 세부 내용: TabPFN v1/v2 스펙 비교표, PPD(사후 예측 분포) 적분 근사 수식, SCM 기반 인과 데이터셋 인공 합성 메커니즘 구축.
- [[index]] 및 [[AI — MOC]] 읽는 길 갱신 완료.

## [2026-06-28] ingest | Art — 사조 17개 개념 노트 구축
- 신규: [[Romanticism]], [[Realism]], [[Impressionism]], [[Post-Impressionism]], [[Expressionism]], [[Art Nouveau]], [[Cubism]], [[Bauhaus]], [[Surrealism]], [[Abstract Expressionism]], [[Pop Art]], [[Minimalism]], [[Conceptual Art]], [[Street Art]], [[수묵화]], [[Ukiyo-e]], [[Islamic Geometric Art]]
- [[Art — MOC]] 읽는 길에 서양 사조·동아시아·비서구 줄기 추가
- [[index]] 갱신 (개념 — Art 섹션에 사조 서브섹션 추가)

## [2026-06-28] ingest | Art — 작품 16개 개념 노트 구축
- 신규: [[Mona Lisa]], [[The Night Watch]], [[Water Lilies]], [[The Starry Night]], [[Mont Sainte-Victoire]], [[The Kiss]], [[Composition VIII]], [[Guernica]], [[The Persistence of Memory]], [[Fountain]], [[The Two Fridas]], [[No. 31]], [[Campbell's Soup Cans]], [[The Great Wave off Kanagawa]], [[어디서 무엇이 되어 다시 만나랴]], [[Infinity Mirror Rooms]]
- [[index]] 갱신 (개념 — Art 섹션에 작품 서브섹션 추가)

## [2026-06-28] ingest | Art — 예술가 17인 개념 노트 구축
- 신규: [[Leonardo da Vinci]], [[Rembrandt van Rijn]], [[Claude Monet]], [[Vincent van Gogh]], [[Paul Cézanne]], [[Gustav Klimt]], [[Wassily Kandinsky]], [[Pablo Picasso]], [[Salvador Dalí]], [[Marcel Duchamp]], [[Frida Kahlo]], [[Jackson Pollock]], [[Andy Warhol]], [[Katsushika Hokusai]], [[김환기]], [[Yayoi Kusama]], [[Jean-Michel Basquiat]]
- 사조별 분포: 르네상스·바로크·인상주의·후기 인상주의·아르누보·표현주의·큐비즘·초현실주의·개념미술·추상표현주의·팝 아트·우키요에·스트리트 아트
- [[index]] 갱신 (개념 — Art 섹션에 예술가 서브섹션 추가)

## [2026-06-28] lint | Art — MOC 읽는 길 입체적 구조화
- [[Art — MOC]] 읽는 길 전면 보강: 5대 미학 개념([[Aesthetics]], [[Mimesis]], [[Beauty]], [[Sublime]], [[Taste]])을 중심축으로 미술사적 사조(Movements), 대표 작가(Artists), 거장들의 작품(Artworks)을 4개 융합 테마(재현의 변용, 숭고와 무한, 조화와 장식, 취향과 무의식)로 유기적 연결.

## [2026-06-28] lint | 미학 5대 핵심 개념 노트 교차 연결 보강
- 보강 노트: [[Aesthetics]], [[Mimesis]], [[Sublime]], [[Beauty]], [[Taste]]
- 세부 갱신: 각 개념 노트의 본문 산문과 `## 관계` 섹션에 해당 미학 개념이 실제 미술사에서 어떻게 사조([[Realism]], [[Cubism]], [[Romanticism]], [[Pop Art]], [[Conceptual Art]] 등), 작가, 대표 작품과 결합하여 전개되었는지 교차 링크 및 설명 문장 추가.

## [2026-06-28] ingest | trend_sensor — auto_trader (퀀트 투자 시스템)
- 신규 개념: [[Factor Investing]], [[Maximum Drawdown]], [[Calmar Ratio]], [[Shannon's Demon]], [[Volatility Breakout]], [[Market Regime Filter]], [[Drawdown Protection]], [[Value Trap]], [[Publication Lag]], [[Backtesting]]
- source: [[trend_sensor — auto_trader]] (KRX·Upbit 퀀트 백테스트·실전 운용 시스템)
- [[Investing — MOC]] 읽는 길 신설 (퀀트 전략 구축·복합 포트폴리오 줄기)
- [[index]] 갱신 (개념 — Investing 섹션 신설)

## [2026-06-28] ingest | 투자 전반 지식 대규모 확장 (40개 신규)
- **시장 이론**: [[Efficient Market Hypothesis]], [[Reflexivity]], [[Risk Premium]], [[Behavioral Finance]], [[Alpha]]
- **포트폴리오 이론**: [[Modern Portfolio Theory]], [[Asset Allocation]], [[Diversification]], [[Correlation]], [[Rebalancing]]
- **전략 계보**: [[Value Investing]], [[Growth Investing]], [[Momentum Investing]], [[Trend Following]], [[Mean Reversion]], [[Shannon's Demon]] (연결 보강)
- **밸류에이션**: [[Intrinsic Value]], [[Discounted Cash Flow]], [[Free Cash Flow]], [[Price-to-Earnings Ratio]], [[Return on Equity]]
- **기업 분석**: [[Economic Moat]], [[Capital Allocation]], [[Market Capitalization]]
- **성과 지표**: [[Sharpe Ratio]], [[Real Return]]
- **리스크 관리**: [[Beta]], [[Volatility (Finance)]], [[Stop Loss]], [[Leverage]], [[Liquidity]]
- **포지션 관리**: [[Position Sizing]], [[Kelly Criterion]]
- **행동 경제학**: [[Loss Aversion]], [[Herding]], [[Overconfidence]]
- **매크로**: [[Business Cycle]], [[Interest Rate]], [[Inflation]], [[Yield Curve]], [[Market Cycle]]
- **장기 원칙**: [[Compound Interest]], [[Dollar Cost Averaging]], [[Margin of Safety]]
- **기타**: [[Short Selling]]


## [2026-06-28] ingest | Semiconductor 28개 전 개념 노트 대규모 확장 구축 (100% 노드 완비)
- **소자 스케일링**: [[MOSFET]], [[Short-Channel Effects]], [[DIBL]], [[Subthreshold Swing]], [[FinFET]], [[2D Materials]], [[TFET]], [[FeFET]]
- **선단 미세 공정**: [[EUV]], [[Multi-Patterning]], [[DSA]], [[ALD]], [[ALE]], [[HAR Etching]], [[HKMG]], [[Ruthenium Interconnect]]
- **차세대 메모리**: [[DRAM]], [[3D DRAM]], [[HBM]], [[3D NAND]], [[STT-MRAM]], [[ReRAM]], [[CXL]]
- **첨단 패키징**: [[Silicon Interposer]], [[CoWoS]], [[Foveros]], [[UCIe]], [[Glass Substrate]]
- 세부 내용: 4대 세부 분야별 28개 미작성 노드를 물리/공학적 직관, 수식, 현업 양산 챌린지를 포함한 완결된 자기충족적 산문으로 전면 생성 완료.
- [[Semiconductor — MOC]] 및 [[index]] (4대 서브섹션 분류) 전면 갱신 완료.

## [2026-06-29] query | 최최신 프론티어 AI 모델 정리
- 신규 개념 노트 작성: [[Frontier AI Models]], [[Claude]], [[Gemini]], [[GPT-5]], [[Fable]]
- 내용: Opus/Sonnet/Haiku 티어, Native Multimodal, 초대형 컨텍스트, o-시리즈 연동 GPT-5, 특화 에이전트 미디어 생성 시스템 정리.
- [[index]] 갱신 완료.

## [2026-06-29] query | TabPFN 작동 메커니즘 상세화 및 직관 보강
- 보강 노트: [[TabPFN]]
- 내용: 처음부터 학습하는 학생 vs 문맥을 이해하는 시험 천재 비유 추가, 사전학습부터 이중 어텐션(Row & Column Attention) 및 단일 전진 패스까지 4단계 작동 메커니즘을 상세하고 쉽게 정리.

## [2026-06-29] query | Prior-Data Fitted Networks 메타학습 및 사후예측분포 훈련 보강
- 보강 노트: [[Prior-Data Fitted Networks]]
- 내용: 일반 지도학습(샘플 1개 단위)과 PFN 메타학습(데이터셋 1개 단위)의 근본적 훈련 차이 설명, 음의 로그 가능도(NLL) 손실 함수를 통한 베이즈 사후 예측 분포 수렴 메커니즘 및 직관적 비교표 추가.

## [2026-06-29] ingest | LAM 5가지 유형 체계화 (From Large AI Models to Agentic AI 기반)
- 신규 개념 노트: [[Large AI Model]], [[Large Language Model]], [[Large Vision Model]], [[Large Multimodal Model]], [[Lightweight Model]]
- 보강 노트/소스: [[Large Reasoning Model]], [[(2026) From Large AI Models to Agentic AI]]
- 내용: LAM을 기능과 데이터 모달리티 및 구동 리소스 환경에 따라 5가지 핵심 유형(LLM, LVM, LMM, LRM, Lightweight)으로 체계화하여 위키 노드로 정립.
- [[index.md]] 갱신 완료.



