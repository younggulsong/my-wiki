# Log

> 시간순 append-only 이력. 각 항목 접두사: `## [YYYY-MM-DD] <op> | <제목>`, `op ∈ {ingest, query, lint}`.
> `grep "^## \[" log.md | tail -5` 로 최근 항목 조회. 규칙은 `WIKI_GUIDE.md` §7.2.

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
- source: [[SHAP-based Explanations are Sensitive to Feature Representation]] (FAccT 2025, raw/papers/3715275.3732105.pdf)
- [[AI — MOC]] 읽는 길에 XAI 줄기 추가. 미해결 스텁: [[Cooperative Game Theory]].

## [2026-06-29] ingest | Causal Inference with Large Language Model — A Survey
- 신규: [[Causal Inference]], [[Structural Causal Model]], [[Ladder of Causation]], [[Causal Discovery]], [[Causal Effect Estimation]], [[Counterfactual Reasoning]], [[LLM for Causal Inference]]
- source: [[Causal Inference with Large Language Model — A Survey]] (Jing Ma, NAACL 2025 Findings, raw/papers/2025.findings-naacl.327.pdf)
- [[AI — MOC]] 읽는 길에 인과 추론 줄기 추가.

## [2026-06-27] lint | LaTeX 수식 및 내용 확장
- WIKI_GUIDE §3.4 수식 규칙 추가 (인라인 `$...$`, 블록 `$$...$$`, 기호 정의 원칙).
- 전체 노트 LaTeX 변환: [[Attention]], [[Multi-Head Attention]], [[Positional Encoding]], [[GPT]], [[Scaling Laws]], [[Fine-tuning]], [[RLHF]], [[Self-Supervised Learning]], [[Embedding]], [[Mixture of Experts]], [[KV Cache]], [[RAG]], [[BERT]], [[Tokenization]], [[In-Context Learning]], [[Chain of Thought]], [[Hallucination]], [[Shapley Value]], [[SHAP]].
- 주요 수식 추가: Attention 공식·Q/K/V 유도, Transformer FFN·Pre/Post-Norm, MHA 투영 행렬·GQA, RoPE 회전 행렬·ALiBi 바이어스, GPT 학습 손실·샘플링 전략, Scaling Laws 멱함수·Chinchilla 최적점, LoRA 저랭크 분해, RLHF PPO 목적함수·KL 페널티·DPO, InfoNCE 대조 손실, Shapley Value 공식·머신러닝 적용, SHAP fidelity.
- 내용 확장: 각 노트에 메커니즘 심화·변형 비교표·최신 연구 추가.

## [2026-06-28] ingest | Agentic AI Systems in the Age of Generative Models + The Role of Agentic AI in Healthcare
- 신규: [[ReAct]], [[Human-in-the-Loop]], [[BDI Model]], [[Agentic AI in Healthcare]]
- 보강: [[Agentic AI]] (3층 자율성 스택, agent vs. agentic 구분)
- source: [[Agentic AI Systems in the Age of Generative Models]] (Alva & Pandey AI Review 2026)
- source: [[The Role of Agentic AI in Healthcare]] (Collaco+ npj Digital Medicine 2026)
- Healthcare 도메인 신설: [[Healthcare — MOC]] 생성.

## [2026-06-28] ingest | From Large AI Models to Agentic AI
- 신규: [[Agentic AI]], [[Large Reasoning Model]], [[Vision Transformer]], [[Diffusion Model]], [[World Model]], [[Multi-Agent System]], [[Context Engineering]], [[Model Context Protocol (MCP)]]
- 보강: [[RAG]] (Graph RAG 섹션 추가)
- source: [[From Large AI Models to Agentic AI]] (Jiang+ IEEE JSAC 2026)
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
- 보강: [[Agentic AI]], [[ReAct]], [[Transformer]], [[SHAP]], [[SHAP-based Explanations are Sensitive to Feature Representation]]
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
- 보강 노트/소스: [[Large Reasoning Model]], [[From Large AI Models to Agentic AI]]
- 내용: LAM을 기능과 데이터 모달리티 및 구동 리소스 환경에 따라 5가지 핵심 유형(LLM, LVM, LMM, LRM, Lightweight)으로 체계화하여 위키 노드로 정립.
- [[index.md]] 갱신 완료.



