# Index

> 위키 전체 카탈로그. 각 페이지 = `[[링크]] — 한 줄 요약`. **ingest마다 갱신**한다.
> 형식·규칙은 `WIKI_GUIDE.md` §7.1 참고.
> 도메인 지도: [[AI — MOC]] · [[Healthcare — MOC]] · [[Semiconductor — MOC]] · [[Automation — MOC]] · [[Physics — MOC]] · [[Investing — MOC]] · [[Art — MOC]]

## 개념 — AI

### 빌딩 블록 · 아키텍처
- [[Tokenization]] — 텍스트를 서브워드 토큰 ID 시퀀스로 변환하는 전처리
- [[Embedding]] — 이산 객체(토큰·문장)를 고차원 밀집 벡터로 표현하는 기법
- [[Attention]] — 시퀀스 내 모든 토큰이 서로를 직접 참조해 가중합을 구하는 메커니즘
- [[Multi-Head Attention]] — Attention을 h개 병렬로 실행해 다양한 관점을 동시에 포착하는 구조
- [[Positional Encoding]] — Transformer에 토큰 순서 정보를 주입하는 기법
- [[Transformer]] — Attention만으로 시퀀스를 처리하는 신경망 구조 (Vaswani et al., 2017)
- [[RNN]] — 이전 시점 hidden state를 다음 시점으로 넘기며 순차적으로 시퀀스를 처리하는 순환 신경망
- [[Mamba]] — 입력 데이터에 의존해 선택적으로 기억을 보존하는 선형 시간($O(N)$) 상태공간 아키텍처
- [[State Space Model]] — 입력 시퀀스를 고정 크기 hidden state의 동역학으로 압축하는 시퀀스 모델링 형식
- [[Selective SSM]] — 입력 토큰에 따라 상태공간 파라미터를 바꿔 기억과 망각을 선택하는 SSM 방식
- [[Associative Scan]] — 결합법칙이 성립하는 recurrence를 병렬 prefix 연산으로 계산하는 패턴

### 대표 모델
- [[Large AI Model]] — 대규모 사전학습을 기반으로 다운스트림 과제를 수행하는 기반 인공지능 모델
- [[Large Language Model]] — 텍스트 이해 및 문장 생성을 담당하는 대형 언어 모델
- [[Large Vision Model]] — 이미지·비디오의 시각적 패턴 분석 및 생성을 전담하는 대형 비전 모델
- [[Large Multimodal Model]] — 텍스트·시각·음성 등 다중 모달리티를 통합 이해 및 생성하는 대형 멀티모달 모델
- [[Lightweight Model]] — 제한된 컴퓨팅 및 온디바이스 환경에 최적화된 경량화 AI 모델
- [[GPT]] — Transformer 디코더 기반 자기회귀 언어 모델 계열
- [[BERT]] — Transformer 인코더 기반 양방향 사전학습 언어 모델
- [[Mixture of Experts]] — 입력마다 일부 전문가 서브네트워크만 활성화하는 희소 아키텍처
- [[Frontier AI Models]] — 최상위 지능, 복합 추론, 멀티모달리티 및 자율성을 제공하는 최첨단 AI 모델 군
- [[Claude]] — 안전성 정렬, 우수한 추론 및 컴퓨터 활용 능력을 갖춘 Anthropic의 프론티어 AI 모델 계열
- [[Gemini]] — Native 멀티모달성 및 초대형 컨텍스트 윈도우를 지원하는 Google의 프론티어 AI 모델 계열
- [[GPT-5]] — 옴니 멀티모달리티와 강화학습 기반 심층 추론을 결합한 OpenAI의 플래그십 프론티어 모델
- [[Fable]] — 에이전트 기반 스토리텔링 및 가상 시뮬레이션 특화 AI 엔진 및 시스템 계열
- [[Qwen]] — 알리바바 클라우드가 개발하고 지속적으로 업데이트하는 대형 언어 및 멀티모달 모델 패밀리


### 학습 패러다임
- [[Self-Supervised Learning]] — 레이블 없는 데이터를 감독 신호로 삼아 표현을 학습하는 패러다임
- [[Fine-tuning]] — 사전학습 모델을 소량 데이터로 과제 적응시키는 방법
- [[RLHF]] — 인간 선호 피드백으로 LLM을 강화학습 정렬하는 기법
- [[GRPO]] — 가치 네트워크 Critic을 없애고 샘플 그룹 내 상대 보상으로 작동하는 효율적 RLHF 알고리즘
- [[Policy Gradient]] — 기대 보상이 커지는 방향으로 정책 파라미터를 직접 업데이트하는 강화학습 방법
- [[PPO]] — 정책 확률비를 clipping해 큰 업데이트를 제한하는 안정적 Policy Gradient 알고리즘
- [[Advantage Estimation]] — 행동이 상태의 평균 기대보다 얼마나 나은지 추정해 정책 업데이트를 조절하는 신호
- [[Scaling Laws]] — 신경망 성능이 파라미터·데이터·컴퓨팅의 멱함수로 예측 가능하게 향상된다는 경험 법칙

### 창발 능력 · 프롬프팅
- [[In-Context Learning]] — 기울기 갱신 없이 프롬프트 예시만으로 새 과제를 수행하는 LLM 능력
- [[Chain of Thought]] — 중간 추론 단계를 명시해 LLM 다단계 추론 성능을 향상시키는 프롬프팅 기법

### 인과 추론 (Causal Inference)
- [[Causal Inference]] — 관찰 데이터 뒤의 인과 메커니즘을 발견하고 개입·반사실 예측을 수행하는 분야
- [[Structural Causal Model]] — 변수·구조 방정식·외생 노이즈로 인과 구조를 형식화하는 Pearl의 SCM 프레임워크
- [[Ladder of Causation]] — 연관 → 개입 → 반사실의 3단계 인과 추론 위계 (Pearl)
- [[Causal Discovery]] — 관찰 데이터에서 인과 방향 그래프(DAG)를 복원하는 과제
- [[Causal Effect Estimation]] — 특정 개입이 결과에 미치는 인과 효과 크기를 추정하는 과제 (ATE, CATE 등)
- [[Counterfactual Reasoning]] — "다르게 했다면?" 가설적 사고 — Ladder of Causation 최상위 Rung 3
- [[LLM for Causal Inference]] — LLM의 상식·도메인 지식을 인과 추론에 접목하는 연구 방향
- [[Potential Outcomes Framework]] — 개입의 효과를 가상의 잠재적 결과들의 차이로 정의하는 인과 추론 프레임워크
- [[Confounder]] — 원인과 결과 모두에 영향을 미쳐 허위 상관관계를 만들어내는 교란 변수
- [[Collider]] — 두 변수의 공통 결과 변수로, 통제할 경우 두 원인 변수 간의 가짜 연관성을 유발하는 충돌 변수
- [[Confounder vs Collider]] — 교란변수와 합류변수의 조건부화 작동 원리 비교 및 대조
- [[Mediator]] — 원인과 결과 사이의 경로 상에 위치하여 인과 효과를 전달하는 매개 변수
- [[Causal Markov Condition]] — 인과 그래프에서 노드가 부모 노드들의 조건 하에 자신의 비자손 노드들과 조건부 독립이라는 가정
- [[Faithfulness Condition]] — 관측된 데이터의 모든 조건부 독립성이 오직 인과 그래프의 구조(d-separation)에 의해서만 결정된다는 가정
- [[Average Treatment Effect]] — 대상 집단 전체에서 특정 개입이나 처치가 가져오는 평균적인 인과 효과 (ATE)
- [[Conditional Average Treatment Effect]] — 공변량으로 정의된 특정 서브그룹에서의 평균 개입 효과 (CATE)
- [[Backdoor Criterion]] — 인과 그래프에서 교란 경로를 차단하여 개입 효과를 식별하기 위해 통제해야 할 변수 집단을 선택하는 기준
- [[Frontdoor Criterion]] — 관측되지 않은 교란 변수가 존재할 때, 매개 변수를 이용해 개입 효과를 유일하게 식별하는 기준
- [[Do-Calculus]] — 개입 하의 확률 분포(do-연산)를 관찰 확률 분포로 변환하기 위해 조작하는 세 가지 공리적 연산 규칙
- [[Propensity Score]] — 관측된 공변량들이 주어졌을 때 개입(처치) 집단에 할당될 조건부 확률
- [[Inverse Probability Weighting]] — 성향 점수의 역수를 가중치로 가하여 처치 선택 편향이 보정된 의사 집단을 구성하는 추정 기법 (IPW)
- [[Instrumental Variable]] — 미관측 교란 변수와 무관하면서 처치에만 영향을 주는 제3의 변수를 이용해 인과 효과를 식별하는 기법
- [[Difference-in-Differences]] — 처치 집단과 통제 집단의 개입 전후 변화량을 비교하여 인과 효과를 추정하는 이중차분법 (DiD)
- [[Regression Discontinuity Design]] — 특정 임계값을 기준으로 처치 여부가 결정되는 불연속적 경계를 활용해 인과 효과를 추정하는 유사실험 설계 (RDD)
- [[Constraint-based Causal Discovery]] — 데이터 내의 조건부 독립성 검정을 통해 인과 그래프(DAG) 구조를 탐색하는 알고리즘군 (PC, FCI 등)
- [[Score-based Causal Discovery]] — 정의된 베이지안 스코어 등의 수학적 지표를 극대화하는 인과 그래프를 탐색하는 최적화 기법 (GES, NOTEARS 등)
- [[Functional Causal Model]] — 변수 간의 함수적 관계와 독립적 외생 노이즈를 가정하여 인과 그래프의 방향성을 식별하는 모델 (LiNGAM, ANM 등)
- [[Double Machine Learning]] — 기계학습 모델로 편향을 제거한 잔차를 이용해 고차원 데이터에서 인과 효과를 추정하는 방법론 (DML)
- [[Meta-Learners]] — 개별 처치 효과(CATE)를 추정하기 위해 기성 머신러닝 지도학습 모델을 래핑하는 프레임워크 (S, T, X-Learner 등)
- [[Causal Forest]] — 무작위 포레스트를 변형하여 노드 분할 시 인과 효과의 이질성(Heterogeneity)을 극대화하도록 설계된 모델

### 대표 모델 (확장)
- [[Vision Transformer]] — 이미지를 패치 시퀀스로 처리하는 Transformer 기반 비전 모델 (ViT)
- [[Diffusion Model]] — 노이즈 추가→제거 프로세스로 고품질 샘플을 생성하는 확률적 생성 모델
- [[Large Reasoning Model]] — 강화학습 기반 다단계 추론 특화 모델 (DeepSeek R1, o1)

### 트리 모델 · 표 형태 AI
- [[Decision Tree]] — 축에 평행한 초평면으로 특성 공간을 분할하는 규칙 기반 머신러닝 모델
- [[Gradient Boosted Decision Trees]] — 약한 의사결정나무를 순차 결합하고 잔차 그래디언트를 부스팅하는 앙상블 아키텍처 (GBDT)
- [[XGBoost]] — 2차 테일러 근사, L1/L2 규제, 캐시 최적화를 도입한 고성능 GBDT 프레임워크
- [[LightGBM]] — GOSS 샘플링과 EBF 번들링으로 대규모 데이터에서 고속 훈련하는 GBDT 프레임워크
- [[CatBoost]] — Ordered Target Encoding으로 범주형 변수의 타겟 누수 및 편향을 차단하는 GBDT 프레임워크
- [[Modern Tabular AI]] — GBDT 강세 속 TabPFN 사전학습 딥러닝과 LLM 하이브리드 결합으로 진행하는 표 데이터 AI 패러다임
- [[TabPFN]] — 합성 데이터 사전학습으로 표 데이터의 베이즈 사후 예측 분포를 제로샷 추론하는 Transformer 모델
- [[Prior-Data Fitted Networks]] — 확률적 사전 분포의 베이즈 추론을 Transformer 전진 패스로 근사하는 머신러닝 프레임워크 (PFN)
- [[Synthetic Prior Generation]] — 구조적 인과 모델(SCM)과 무작위 인과 그래프로 무수한 합성 표 데이터셋을 생성하는 기법

### Agentic AI
- [[Agentic AI]] — LAM이 자율 계획·실행·자기최적화하는 능동적 패러다임 (3층 자율성 스택)
- [[Agents-A1]] — Horizon Scaling 패러다임 기반의 35B Mixture-of-Experts 에이전트 모델
- [[Horizon Scaling]] — 파라미터 크기보다 장기 행동 궤적 학습량을 늘리는 에이전트 전용 스케일링 패러다임
- [[Agent Card]] — AI 에이전트의 스펙, 자율성 한계, 가드레일을 정리하는 표준 문서 규격
- [[BDI Model]] — Belief-Desire-Intention, 에이전트 인지 아키텍처의 고전 기반 (1990s)
- [[ReAct]] — 추론(Thought)과 도구 실행(Action)을 교차 반복하는 에이전트 패턴
- [[Tool Use]] — LLM이 검색·계산·API 호출 같은 외부 도구를 선택적으로 실행해 행동을 확장하는 능력
- [[World Model]] — 에이전트가 환경 미래 상태를 예측·시뮬레이션하는 내부 모델
- [[Multi-Agent System]] — 복수 에이전트가 협력·경쟁해 복잡한 작업을 처리하는 아키텍처
- [[Human-in-the-Loop]] — AI 루프에 사람의 검증·개입을 통합하는 안전 패턴 (HITL)
- [[Context Engineering]] — 에이전트 의사결정 향상을 위해 컨텍스트를 동적으로 구성하는 기법
- [[Model Context Protocol (MCP)]] — 에이전트 간 정보 교환·협조를 표준화하는 프로토콜
- [[AI-Driven Materials Discovery]] — AI 역설계와 로보틱스 자율 실험을 결합하여 신소재 개발 주기를 가속하는 패러다임


### Claude Code (에이전트 도구)
- [[Claude Code]] — Anthropic의 터미널 기반 자율 코딩 에이전트, Claude 모델을 두르는 CLI 하네스
- [[Slash Command]] — `/`로 시작해 미리 정의된 동작을 즉시 실행시키는 대화형 인터페이스 패턴
- [[Claude Code Command Reference]] — Claude Code 내장 명령어 중 자주 쓰는 것들을 범주별로 정리한 참조표
- [[Agent Skill]] — 절차·지식·자원을 폴더 단위로 패키징해 필요할 때만 컨텍스트에 불러오는 확장 단위
- [[CLAUDE.md]] — Claude Code가 세션마다 자동으로 읽어 들이는 프로젝트 영속 지시문 파일
- [[Subagent (Claude Code)]] — 독립된 컨텍스트를 가진 별도 Claude 세션을 위임·병렬 실행하는 기능
- [[Claude Pricing]] — Claude.ai·Claude Code의 사용량·모델 접근권을 나누는 구독 등급 체계
- [[Effort (Claude)]] — 응답의 사고·행동 깊이를 low~max로 조절하는 파라미터
- [[Hook (Claude Code)]] — 생애주기 이벤트마다 셸 명령을 실행시켜 승인·차단·컨텍스트 주입을 강제하는 자동화
- [[Permission Mode (Claude Code)]] — 도구 호출 전 사용자 승인 여부를 모드·규칙 두 층으로 결정하는 게이트
- [[Plugin (Claude Code)]] — 스킬·서브에이전트·훅·MCP를 하나의 배포 단위로 묶는 패키징 형식
- [[Claude Agent SDK]] — Claude Code와 같은 에이전트 엔진을 라이브러리로 제공하는 개발자 SDK
- [[Checkpoint (Claude Code)]] — 프롬프트마다 자동 생성돼 `/rewind`로 코드·대화를 되돌리는 스냅숏
- [[Auto-Compact (Claude Code)]] — 컨텍스트 한계 도달 시 대화를 요약하되 CLAUDE.md는 재주입하는 압축 메커니즘

### 지식 그래프 & 그래프 AI
- [[RAG]] — 외부 문서를 검색해 프롬프트에 주입하는 지식 보완 아키텍처 패턴 (Graph RAG 포함)
- [[Graph RAG]] — 지식 그래프의 다계층 커뮤니티 요약을 통해 글로벌 요약 질문에 강한 RAG 패턴
- [[Knowledge Graph]] — 엔티티를 노드로, 관계를 엣지로 표현해 지식을 구조화한 그래프
- [[Ontology]] — 특정 도메인의 지식을 구성하는 개념, 범주, 속성 및 규칙들을 정형적으로 표현한 데이터 명세
- [[Resource Description Framework]] — 웹 상의 자원을 주어-서술어-목적어(Triple) 구조로 표현하는 W3C 시맨틱 웹 표준 데이터 모델
- [[Web Ontology Language]] — RDF보다 고도화된 클래스 관계 정의와 기호적 논리 추론 규칙을 제공하는 웹 온톨로지 기술 표준 (OWL)
- [[SPARQL]] — RDF 형식으로 표현된 그래프 지식 데이터베이스에 대한 질의와 데이터 검색을 수행하는 표준 쿼리 언어
- [[Property Graph]] — 노드와 엣지 자체에 속성(Property)을 키-값 쌍 형태로 직접 부여할 수 있는 유연한 그래프 데이터 모델
- [[Knowledge Graph Embedding]] — 지식 그래프의 엔티티와 관계를 저차원의 연속적인 벡터 공간으로 변환하여 학습하는 기법 (KGE)
- [[TransE]] — 관계를 두 엔티티 벡터 사이의 기하학적 평행 이동(Translation)으로 표현하는 대표적인 지식 그래프 임베딩 기법
- [[RotatE]] — 관계를 복소수 벡터 공간 내에서의 회전(Rotation)으로 표현하여 관계의 대칭성 및 역관계를 반영하는 KGE 기법
- [[Adjacency Matrix]] — 그래프 내 노드 간 연결 관계를 표현하는 대수적 격자 행렬
- [[Node Feature Matrix]] — 노드들의 속성 정보를 행 단위로 집계한 입력 행렬
- [[Edge Feature]] — 연결선(엣지)이 갖는 다차원의 속성 및 특성 벡터
- [[Message Passing]] — 이웃 간 정보 교환과 상태 갱신을 수행하는 GNN의 학습 패러다임
- [[Message Function]] — 메시지 패싱 과정에서 엣지별 전송 정보 벡터를 빌딩하는 국소 매핑 함수
- [[Message Semantics]] — 노드 간 전송되는 메시지가 대변하는 기하적·물리적·인과적 의미 정보
- [[Graph Neural Network]] — 그래프 구조 위에서 노드 간의 메시지 패싱(Message Passing)을 통해 그래프 표현을 학습하는 신경망 (GNN)
- [[Graph Convolutional Network]] — 이웃 노드들의 특징 정보를 가중 평균하여 노드 특징 벡터를 업데이트하는 기본적인 GNN 모델 (GCN)
- [[Graph Attention Network]] — 셀프 어텐션 메커니즘을 적용하여 이웃 노드들의 메시지 가중치를 동적으로 조절하는 GNN 모델 (GAT)
- [[GNN Training]] — 노드·엣지·그래프 수준의 목적 함수와 결합하여 GNN을 최적화하는 학습 방법론
- [[Entity Extraction]] — 텍스트에서 엔티티와 관계를 식별해 구조화 데이터로 바꾸는 정보추출 과정
- [[Entity Resolution]] — 서로 다른 데이터 소스에서 동일한 현실 객체를 가리키는 엔티티들을 식별하여 정렬 및 병합하는 작업 (Entity Alignment)
- [[Link Prediction]] — 지식 그래프 내에서 엔티티 간에 존재할 가능성이 높은 누락된 관계나 연결을 예측하는 작업
- [[Community Detection]] — 그래프에서 내부 연결이 조밀한 노드 군집을 찾아 하위 구조로 나누는 방법

### 인과 지식 그래프 & 융합 AI
- [[Causal Knowledge Graph]] — 변수나 개념 간의 인과관계를 나타내는 방향성 엣지와 인과 강도를 명시적으로 나타낸 지식 그래프 (CKG)
- [[Causal Reasoning over Knowledge Graphs]] — 지식 그래프의 구조적 정보에 개입 및 반사실 연산을 도입하여 다단계 인과 경로를 추론하는 기술
- [[Causal Representation Learning on Graphs]] — 그래프 내 관측되지 않은 잠재 인과 변수를 식별하고 분포 외(OOD) 일반화가 가능하도록 인과적 특징을 학습하는 기법
- [[Causal Graph Neural Network]] — 이웃 메시지 전파 과정에서의 교란 편향이나 허위 상관관계를 인과 조정을 통해 보정하도록 설계된 GNN (Causal GNN)
- [[Causal Abstraction on Graphs]] — 거대한 마이크로 인과 그래프를 인과 일관성이 보존되는 간단한 매크로 인과 그래프로 압축 및 매핑하는 기법
- [[Neuro-Symbolic Causal AI]] — 신경망의 고성능 패턴 인식과 지식 그래프 및 구조적 인과 모델의 기호적 추론을 결합하는 인공지능 패러다임
- [[Explainable AI using Causal KGs]] — 의사결정 모델의 판단 근거를 인과 지식 그래프 상의 실질적 인과 체인을 추적하여 설명하는 투명한 설명 프레임워크

### 최적화 & 추론 가속
- [[FlashAttention]] — 온칩 GPU SRAM 활용 및 재계산으로 메모리 병목을 극복한 고속 Attention 기법
- [[KV Cache]] — Attention의 Key·Value를 재사용해 자기회귀 추론 속도를 높이는 최적화
- [[GPU Memory Hierarchy]] — GPU 메모리를 HBM, SRAM, register 같은 속도·용량 계층으로 보는 성능 모델
- [[Tiling]] — 큰 텐서를 작은 블록으로 나누어 온칩 메모리 재사용을 높이는 최적화 기법
- [[Online Softmax]] — 블록을 순차적으로 보면서도 안정적인 전역 Softmax 정규화를 유지하는 방법
- [[Adaptive Gradient Balancing]] — 다중 목적 손실 함수의 그래디언트 불균형을 실시간 조율하는 최적화 기법
- [[Neural Tangent Kernel]] — 무한 폭 신경망의 학습 거동을 선형 ODE 및 커널 회귀로 분석하는 프레임워크

### 신뢰성 & 정렬
- [[Hallucination]] — LLM이 사실과 다른 내용을 자신감 있게 생성하는 현상

### 설명가능성 (XAI)
- [[Explainable AI]] — AI 판단 근거를 사람이 이해하게 드러내는 분야 (XAI)
- [[LIME]] — 입력 데이터 주변의 국소 가중 선형 대리 모델로 블랙박스를 설명하는 포스트혹 기법
- [[Surrogate Model]] — 복잡한 원 모델의 예측 행동을 해석 가능한 단순 모델로 근사하는 설명용 대체 모델
- [[Perturbation]] — 입력 일부를 의도적으로 바꿔 모델 예측 변화와 민감도를 관찰하는 분석 방법
- [[Model-Agnostic Explanation]] — 모델 내부 구조 없이 입력과 출력 관계만으로 예측 근거를 설명하는 XAI 접근
- [[Cooperative Game Theory]] — 여러 참가자의 협력 이득을 공정하게 배분하는 게임 이론의 분기
- [[SHAP]] — Shapley Value로 각 특성의 예측 기여도를 계산하는 사후 설명 기법
- [[Vulnerabilities of SHAP]] — SHAP의 연산 복잡도, 표본 왜곡, 적대적 데이터 전처리 조작 취약점
- [[Shapley Value]] — 협력 게임에서 각 참가자의 기여 몫을 공정 배분하는 값
- [[Bucketization]] — 연속·순서형 값을 구간으로 묶는 전처리 (비닝/이산화)
- [[Data Engineering Attack]] — 전처리로 특성 표현만 바꿔 사후 설명을 조작하는 공격

## 개념 — Healthcare
- [[Agentic AI in Healthcare]] — 임상 환경에서의 Agentic AI 응용 (종양학·방사선과·응급·재활)
- [[Human-in-the-Loop]] — 임상 안전성의 핵심 요건 (AI MOC에도 등재)

## 개념 — Semiconductor

### 소자 스케일링 · 트랜지스터
- [[MOSFET]] — 게이트 전압으로 반전층을 제어하여 드레인 전류를 조절하는 현대 반도체 기초 스위칭 소자
- [[Short-Channel Effects]] — 채널 길이가 축소될 때 게이트 제어력이 상실되고 2D 전계 효과가 지배해지는 물리 현상군
- [[DIBL]] — 높은 드레인 전압의 수평 전계가 소스 측 전위 장벽을 낮추어 턴오프 누설 전류를 유발하는 현상
- [[Subthreshold Swing]] — 턴오프 영역에서 드레인 전류를 10배 변화시키는 데 필요한 게이트 전압 변화량 (상온 한계 60 mV/dec)
- [[FinFET]] — 채널을 3차원 입체 핀 모양으로 만들어 게이트가 3면을 감싸게 한 3차원 트랜지스터
- [[GAAFET]] — 게이트가 채널 4개 면을 완전히 둘러싸 정전기적 제어력과 서브스레쇼운드 스윙을 극대화한 3차원 트랜지스터
- [[CFET]] — nFET과 pFET 채널을 단일 수직 칼럼 상에 3차원으로 직접 적층하여 표준 셀 면적을 50% 축소하는 상보형 트랜지스터
- [[2D Materials]] — 원자 한 두개 두께의 단층 구조를 가져 Sub-1nm 채널에서도 극상의 정전기적 제어력을 유지하는 신소재
- [[TFET]] — 캐리어의 열 이온 방출 대신 밴드 대 밴드 양자 터널링(BTBT) 현상을 이용해 60 mV/dec 한계를 깨는 급경사 소자
- [[FeFET]] — 게이트 절연막에 강유전체 물질을 도입하여 비휘발성 메모리 특성 및 음의 커패시턴스(NC) 현상을 구현하는 소자

### 선단 미세 공정 · 패턴화
- [[EUV]] — 13.5nm 파장의 극자외선 광원을 이용하여 7nm 이하 미세 회로를 투영 패터닝하는 노광 기술
- [[High-NA EUV]] — 개구수를 0.55로 올려 아나모픽 광학계 기반 단일 노광으로 8nm급 분해능을 구현하는 차세대 EUV
- [[Multi-Patterning]] — 노광 분해능 한계를 극복하기 위해 노광, 증착, 식각 공정을 수회 반복(SADP/SAQP)하여 회로 밀도를 배가시키는 기술
- [[DSA]] — 블록공중합체(BCP) 고분자의 자발적 미세상 분리를 가이드 패턴으로 유도해 나노 회로를 만드는 기술
- [[ALD]] — 전구체와 반응 가스를 시차 주입하여 원자 한 층 단위의 정밀한 두께 제어와 100% 단차 도포성을 제공하는 증착 공정
- [[ALE]] — 표면 반응과 이온 탈착을 단계별로 분리해 원자 한 층 단위로 재료를 선택 조절 식각하는 공정
- [[HAR Etching]] — 수평 폭 대비 깊이가 50:1~100:1에 달하는 극단적 고종횡비 수직 구멍을 굴착하는 건식 식각 기술
- [[HKMG]] — 게이트 절연막을 고유전율 물질로 대체하고 폴리실리콘을 금속 전극으로 전환해 누설 전류를 통제하는 게이트 구조
- [[Ruthenium Interconnect]] — 구리 배선의 스케일링 한계를 넘기 위해 라이너 없이 10nm 이하 피치에서 극소 저항과 EM 저항성을 제공하는 배선 금속
- [[BSPDN]] — 전력 공급 배선망을 웨이퍼 후면으로 이전하여 신호 병목과 IR Drop을 해소하는 2nm 이하 로직 배선 아키텍처

### 차세대 메모리 아키텍처
- [[DRAM]] — 트랜지스터 1개와 캐패시터 1개(1T1C)로 셀을 구성하여 전하 저장을 통해 데이터를 기억하는 휘발성 주기억장치
- [[3D DRAM]] — 셀 트랜지스터 채널을 수직으로 세우거나 3차원으로 적층하여 Sub-10nm 풋프린트 한계를 돌파하는 차세대 DRAM
- [[HBM]] — 수직 적층한 DRAM 다이를 TSV로 연결하여 1024-bit 수평 광대역폭을 구현한 AI 초고속 메모리 서브시스템
- [[HBM4]] — 인터페이스 버스를 2048-bit로 확장하고 베이스 다이에 파운드리 첨단 로직 공정을 도입하는 6세대 HBM 규격
- [[3D NAND]] — 평면 셀을 수직 방향으로 쌓아 올리고 3차원 원통형 게이트 구조를 형성하여 초고밀도를 구현하는 비휘발성 플래시 메모리
- [[STT-MRAM]] — MTJ 소자의 전자 스핀 자화 방향을 전류 스핀전달토크로 반전시켜 데이터를 저장하는 무한 내구성의 비휘발성 메모리
- [[ReRAM]] — 금속 산화물 박막 내 산소 공공 필라멘트의 생성과 소멸을 통해 저항 상태를 전환하는 차세대 멤리스터 메모리
- [[CXL]] — PCIe 물리층 기반으로 호스트 프로세서와 악셀러레이터, 메모리 간의 일관성 있는 초고속 메모리 공유 및 풀링을 제공하는 인터커넥트

### 첨단 패키징 · 이종 집적
- [[Silicon Interposer]] — 로직 다이와 HBM 메모리 사이를 실리콘 기판 기반 초미세 배선과 TSV로 결합하는 2.5D 이종 집적 매개체
- [[CoWoS]] — 칩을 웨이퍼 상에 먼저 통합 적층한 후 패키지 기판에 실장하는 TSMC의 2.5D/3D 첨단 이종 집적 패키징 플랫폼
- [[Foveros]] — 로직 타일을 수평이 아닌 수직으로 직접 3D 적층하여 다이 간 전력 및 데이터 통신 병목을 극복하는 인텔의 패키징 플랫폼
- [[Hybrid Bonding]] — 범프 없이 유전체와 구리 패드를 분자 수준에서 직접 접합해 1µm 미만 파인 피치를 구현하는 3D 본딩 기술
- [[UCIe]] — 서로 다른 파운드리 공정과 제조사에서 만든 칩렛들을 패키지 내부에서 플러그 앤 플레이로 상호 연결하는 개방형 업계 표준
- [[Glass Substrate]] — 유기 수지 기판의 변형과 열 한계를 극복하고 실리콘 인터포저급의 극미세 라우팅과 평탄도를 제공하는 차세대 유리 기판
- [[AI Co-Physics]] — 물리 법칙(PINN)을 AI 모델과 결합하여 반도체 다중 물리 시뮬레이션을 실시간 가속화하는 융합 프레임워크


## 개념 — Art

### 미학 (Aesthetics)
- [[Aesthetics]] — 아름다움·예술·감각 경험에 대한 철학적 탐구
- [[Mimesis]] — 예술이 현실을 모방한다는 고대 그리스의 예술론
- [[Beauty]] — 감각적 형식의 조화에서 오는 미적 쾌감의 대상 또는 성질
- [[Sublime]] — 형식을 초과하는 거대함이나 압도적 힘 앞에서 생기는 미적 경험
- [[Taste]] — "이것은 아름답다"는 판단의 논리적 구조를 분석하는 칸트 미학의 핵심 문제
- [[Aura]] — 발터 벤야민이 제안한 예술 작품 고유의 일회성과 물리적 현존성이 뿜어내는 고유한 분위기
- [[Simulacre]] — 장 보드리야르가 제안한 원본이 존재하지 않거나 소멸했음에도 독자적 실재를 획득한 기호적 가상

### 사조 (Movements)
- [[Romanticism]] — 이성보다 감성·자연·숭고를 중심에 둔 19세기 초 예술 운동
- [[Realism]] — 현실을 이상화 없이 있는 그대로 재현하려는 19세기 미술 운동
- [[Impressionism]] — 빛의 순간적 인상을 색면과 짧은 붓터치로 포착한 19세기 프랑스 회화 운동
- [[Post-Impressionism]] — 인상주의를 출발점으로 색채·형태·감정 표현을 각자 방식으로 심화한 사조들의 총칭
- [[Expressionism]] — 외부 현실보다 내면 감정을 색채와 형태 왜곡으로 표현한 20세기 초 독일 중심 운동
- [[Art Nouveau]] — 자연 형태와 유기적 곡선을 디자인·건축·회화에 통합한 1890~1910 장식 예술 운동
- [[Cubism]] — 대상을 여러 시점에서 동시에 분석하고 평면에 재조합한 20세기 초 혁명적 회화 양식
- [[Bauhaus]] — 예술과 공예·공업 디자인의 통합을 추구한 1919~1933 독일 디자인 학교 겸 운동
- [[Surrealism]] — 무의식과 꿈의 논리를 시각 언어로 구현한 1920~1940년대 초현실주의 예술 운동
- [[Abstract Expressionism]] — 캔버스를 행위의 장으로 삼아 감정을 추상 형태로 직접 투사한 전후 뉴욕 운동
- [[Pop Art]] — 광고·만화·대중 소비재 이미지를 고급 예술의 어휘로 전용한 1950~60년대 운동
- [[Minimalism]] — 최소한의 형태·색·재료만으로 순수한 시각적 경험을 추구한 1960년대 미술 운동
- [[Conceptual Art]] — 시각적 형태보다 아이디어와 언어를 예술의 핵심 재료로 삼는 1960년대 이후 운동
- [[Street Art]] — 도시 공공 공간을 캔버스로 삼아 그래피티·스텐실·설치로 사회를 발화하는 예술 형식
- [[수묵화]] — 먹의 농담과 여백으로 자연과 내면을 표현하는 동아시아 전통 회화
- [[Ukiyo-e]] — 에도 시대 일본에서 번성한 목판화·회화 장르, 일상·풍경·미인을 주제로 함
- [[Islamic Geometric Art]] — 기하학적 반복 패턴으로 무한과 신성을 시각화하는 이슬람 예술 전통

### 예술가 (Artists)
- [[Leonardo da Vinci]] — 르네상스의 보편적 인간, 스푸마토와 공기원근법으로 자연 탐구와 회화를 통합
- [[Rembrandt van Rijn]] — 바로크 네덜란드, 키아로스쿠로와 자화상으로 빛과 내면을 탐구
- [[Claude Monet]] — 인상주의 창시자, 빛의 순간적 변화를 색면과 붓터치로 포착
- [[Vincent van Gogh]] — 후기 인상주의, 색채와 붓터치를 감정 표현의 직접 도구로 전환
- [[Paul Cézanne]] — 후기 인상주의, 색면으로 구조를 재구성해 큐비즘의 토대를 놓음
- [[Gustav Klimt]] — 빈 아르누보 분리파, 금박·장식·성애적 상징으로 관능적 절정 구현
- [[Wassily Kandinsky]] — 표현주의, 순수 추상 회화와 색채-감정 이론의 선구자
- [[Pablo Picasso]] — 큐비즘 창시, 단일 시점 원근법을 해체한 20세기 최대 혁신가
- [[Salvador Dalí]] — 초현실주의, 편집증적 비판 방법으로 꿈 이미지를 극사실적으로 묘사
- [[Marcel Duchamp]] — 개념미술 선구자, 레디메이드로 예술의 정의 자체를 작품화
- [[Frida Kahlo]] — 초현실주의 교류, 신체적 고통과 멕시코 정체성을 자화상으로 구현
- [[Jackson Pollock]] — 추상표현주의 액션 페인팅, 드리핑으로 신체 행위를 회화로
- [[Andy Warhol]] — 팝 아트, 대중 소비 이미지의 반복으로 예술-상업 경계를 해체
- [[Katsushika Hokusai]] — 우키요에 판화가, 후지산 연작과 자포니즘을 통해 동서양 미술 연결
- [[김환기]] — 한국 추상미술 1세대, 점화 시리즈로 서양 추상과 한국 서정을 결합
- [[Yayoi Kusama]] — 개념미술·설치미술, 무한 반복 패턴과 거울 방으로 자아 소멸을 시각화
- [[Jean-Michel Basquiat]] — 스트리트 아트·신표현주의, 그래피티에서 갤러리로 이행하며 인종·자본 비판

### 작품 (Artworks)
- [[Mona Lisa]] — 레오나르도 다 빈치의 스푸마토 초상화, 서양 미술사 최대 아이콘 (1503~17년경)
- [[The Night Watch]] — 렘브란트 반 레인의 집단 초상화, 빛과 움직임으로 바로크 절정 (1642)
- [[Water Lilies]] — 클로드 모네가 지베르니 연못을 250점 이상 연작으로 그린 인상주의 대표작
- [[The Starry Night]] — 빈센트 반 고흐가 소용돌이 하늘로 밤의 감정을 극화한 후기 인상주의 걸작 (1889)
- [[Mont Sainte-Victoire]] — 폴 세잔이 색면으로 구조를 해석해 큐비즘을 예고한 연작
- [[The Kiss]] — 구스타프 클림트의 금박 포옹 장면, 아르누보 관능미의 절정 (1907~08)
- [[Composition VIII]] — 바실리 칸딘스키의 기하학적 추상, 색채-형태의 음악적 화성 탐구 (1923)
- [[Guernica]] — 파블로 피카소가 스페인 내전 학살을 큐비즘으로 고발한 반전 기념비 (1937)
- [[The Persistence of Memory]] — 살바도르 달리의 흘러내리는 시계로 꿈의 시간 감각을 구현 (1931)
- [[Fountain]] — 마르셀 뒤샹이 기성품 소변기를 예술로 제출해 예술의 정의를 전복한 레디메이드 (1917)
- [[The Two Fridas]] — 프리다 칼로가 두 자아의 심장을 연결·절단으로 표현한 초현실 자화상 (1939)
- [[No. 31]] — 잭슨 폴록의 대형 드리핑 회화, 신체 행위가 그대로 화면이 된 추상표현주의 정점 (1950)
- [[Campbell's Soup Cans]] — 앤디 워홀이 32개 수프 캔 반복 나열로 소비 사회를 예술화한 팝 아트 선언 (1962)
- [[The Great Wave off Kanagawa]] — 호쿠사이가 후지산 연작에서 바다 파도를 극화한 우키요에 판화 (1831년경)
- [[어디서 무엇이 되어 다시 만나랴]] — 김환기가 점의 반복으로 우주적 서정을 구현한 점화 대표작 (1970)
- [[Infinity Mirror Rooms]] — 야요이 쿠사마가 거울과 조명으로 무한 반복 공간을 구현한 설치 연작 (1965~)

## 개념 — Investing

### 시장 이론
- [[Efficient Market Hypothesis]] — 시장 가격은 모든 정보를 즉각 반영해 초과 수익이 불가능하다는 이론 (EMH)
- [[Reflexivity]] — 투자자 인식이 가격을 바꾸고, 가격이 펀더멘탈을 바꾸는 양방향 피드백 (소로스)
- [[Risk Premium]] — 위험 자산이 무위험 자산보다 높은 수익을 내는 보상
- [[Behavioral Finance]] — 투자자의 인지 편향으로 시장 이상 현상을 설명하는 분야
- [[Alpha]] — 시장 리스크 통제 후 남는 전략의 고유한 초과 수익

### 포트폴리오 이론
- [[Modern Portfolio Theory]] — 기대 수익·공분산으로 최적 포트폴리오를 도출하는 Markowitz 이론 (MPT)
- [[Diversification]] — 서로 다르게 움직이는 자산 분산 투자로 포트폴리오 변동성을 낮추는 원리
- [[Correlation]] — 두 자산 수익률이 얼마나 비슷하게 움직이는지를 -1~+1로 측정
- [[Asset Allocation]] — 전체 자산을 자산군별로 어떤 비율로 배분할지 결정하는 프레임워크
- [[Shannon's Demon]] — 저상관 자산을 리밸런싱하면 단순 보유보다 장기 수익이 높아지는 현상
- [[Rebalancing]] — 목표 비중에서 벗어난 포트폴리오를 되돌리는 행위 — "오른 것을 팔고 내린 것을 산다"

### 투자 전략
- [[Value Investing]] — 내재 가치보다 낮은 자산을 매수해 수렴을 기다리는 철학 (그레이엄·버핏)
- [[Growth Investing]] — 미래 성장률에 베팅하는 투자 방식 (GARP 포함)
- [[Momentum Investing]] — 최근 수익률 좋은 자산이 계속 좋을 경향을 활용하는 전략
- [[Trend Following]] — 이동평균·채널 돌파 신호로 추세 방향에 기계적으로 포지션을 잡는 전략
- [[Factor Investing]] — 가치·퀄리티·성장·모멘텀 팩터로 종목을 선별하는 정량 투자
- [[Volatility Breakout]] — 전 기간 변동성의 k배 돌파 시 진입하는 추세 추종 전략 (암호화폐)
- [[Mean Reversion]] — 극단적으로 오르내린 자산이 장기적으로 역사적 평균으로 돌아오는 경향

### 밸류에이션
- [[Intrinsic Value]] — 기업의 미래 현금 창출 능력을 현재 가치로 환산한 내재 가치
- [[Discounted Cash Flow]] — 미래 현금 흐름을 할인율로 현재 가치화하는 밸류에이션 방법 (DCF)
- [[Free Cash Flow]] — 영업 현금에서 자본 지출을 뺀 기업이 실제 자유롭게 쓸 수 있는 현금 (FCF)
- [[Price-to-Earnings Ratio]] — 주가를 주당 순이익으로 나눈 대표 밸류에이션 지표 (PER/PEG)
- [[Return on Equity]] — 주주 자본 대비 순이익 비율 — 자본 효율성의 핵심 측정 (ROE)

### 기업 분석
- [[Economic Moat]] — 경쟁자 진입을 막는 지속적 경쟁 우위 (네트워크 효과·전환 비용·브랜드 등)
- [[Capital Allocation]] — 기업이 FCF를 재투자·배당·자사주매입 중 어디에 배분할지 결정하는 행위
- [[Market Capitalization]] — 주가 × 발행 주식 수 — 소형주·대형주 구분 기준 (시가총액)

### 성과 지표
- [[Maximum Drawdown]] — 특정 기간 고점 대비 최대 손실 폭 (MDD)
- [[Calmar Ratio]] — CAGR / MDD, 리스크 조정 수익률의 실전 기준
- [[Sharpe Ratio]] — 초과 수익을 표준편차로 나눈 리스크 조정 성과 지표
- [[Real Return]] — 명목 수익률에서 인플레이션을 제거한 실질 구매력 기준 성과

### 리스크 관리
- [[Beta]] — 개별 자산이 시장 전체와 얼마나 동조해 움직이는지 측정하는 계수
- [[Volatility (Finance)]] — 자산 가격의 변동 폭 — 리스크의 기본 정량화
- [[Drawdown Protection]] — 포트폴리오가 임계 낙폭 도달 시 신규 매수를 차단하는 방어 메커니즘
- [[Market Regime Filter]] — 이동평균 기반으로 Bull/Bear를 구분해 Bear 국면에서 진입을 차단
- [[Stop Loss]] — 개별 포지션의 최대 손실을 미리 정해 자동 청산하는 규칙 (손절)
- [[Value Trap]] — PER·PBR 지표상 저평가처럼 보이지만 실제 가치가 하락 중인 함정 종목
- [[Leverage]] — 차입금으로 자기 자본 이상 투자 — 수익과 손실을 동시에 증폭
- [[Liquidity]] — 가격 충격 없이 원하는 크기의 거래를 실행할 수 있는 시장 능력

### 포지션 관리
- [[Position Sizing]] — 개별 거래에 얼마나 투자할지 결정하는 방법론
- [[Kelly Criterion]] — 장기 복리를 수학적으로 최대화하는 최적 배팅 비율 공식

### 행동 경제학
- [[Loss Aversion]] — 손실 고통이 이익 기쁨의 2배 — 처분 효과의 심리적 원인
- [[Herding]] — 다수의 행동을 따라가는 군집 경향 — 버블·패닉의 자기강화 메커니즘
- [[Overconfidence]] — 자신의 지식·예측 능력을 실제보다 과대평가하는 인지 편향

### 매크로
- [[Business Cycle]] — 경제 활동의 확장·정점·수축·저점 순환 패턴 (4~7년)
- [[Interest Rate]] — 자금 비용 — 모든 자산 가치에 영향을 주는 가장 중요한 단일 변수
- [[Inflation]] — 물가 수준의 지속적 상승 — 실질 수익률을 잠식하는 핵심 변수
- [[Yield Curve]] — 만기별 채권 수익률 곡선 — 역전은 경기 침체의 강력한 선행 신호
- [[Market Cycle]] — 주식 시장이 Bull·Bear를 반복하는 패턴 — 심리와 Reflexivity가 증폭

### 장기 투자 원칙
- [[Compound Interest]] — 이익에 다시 이익이 붙는 기하급수적 성장 — 장기 투자의 핵심 엔진
- [[Real Return]] — 인플레이션 차감 실질 수익률
- [[Dollar Cost Averaging]] — 정기 분할 매수로 타이밍 위험을 낮추는 방법 (DCA)
- [[Margin of Safety]] — 내재 가치보다 충분히 낮게 매수하는 원칙 — 추정 오류와 악재의 완충

### 데이터 · 백테스트 설계
- [[Backtesting]] — 과거 데이터로 전략을 시뮬레이션해 수익성·리스크를 추정하는 방법론
- [[Publication Lag]] — 재무 결과 확정에서 실제 공시까지의 지연 — 룩어헤드 편향의 주요 원인

### 기타 전략
- [[Short Selling]] — 주식을 빌려 팔고 하락 후 되사는 하락 베팅 전략 (공매도)

## 개념 — Automation
- [[Intent-Based Automation]] — 사용자가 절차를 정의하지 않고 자연어로 상위 목표만 전달하면 자율적으로 도구를 제어하는 패러다임

## 개념 — Dataset
- [[Common Crawl]] — 전 세계 인터넷 상의 수십억 개 웹 페이지를 정기적으로 크롤링하여 제공하는 페타바이트급 초대형 원시 웹 데이터셋
- [[The Pile]] — EleutherAI가 22개의 상이한 고품질 도메인 텍스트를 병합하여 구축한 825GB 규모의 대형 언어 모델 사전학습용 오픈소스 다양성 데이터셋
- [[C4]] — Google이 T5 모델 학습을 위해 Common Crawl의 원시 데이터를 정교한 휴리스틱 알고리즘으로 청소하여 구축한 750GB 규모의 고품질 영어 웹 텍스트 데이터셋
- [[Stanford Alpaca]] — 스탠포드 대학교 연구진이 text-davinci-003 API를 활용해 Self-Instruct 방식으로 자동 생성한 52,000개의 지시어-응답 페어 정렬용 데이터셋
- [[UltraFeedback]] — 다양한 LLM의 생성 답변 후보에 대해 GPT-4가 다차원 평점 및 피드백을 부여해 구축한 64,000개 규모의 정렬 및 선호도 학습용 데이터셋
- [[MS MARCO]] — Microsoft가 Bing 검색 엔진의 익명 검색 쿼리와 검색 결과 웹 단락을 활용해 구축한 RAG 및 정보검색 훈련/평가용 대규모 벤치마크 데이터셋
- [[Seal-0]] — 검색 증강 대형 언어 모델(SALM) 및 AI 에이전트의 정보 판별 능력을 극단적으로 평가하기 위해 설계된 고난도 벤치마크 데이터셋
- [[The Stack]] — Hugging Face와 ServiceNow가 허용되는 오픈소스 라이선스를 준수하며 구축한 6TB 규모의 대규모 프로그래밍 소스코드 사전학습 데이터셋
- [[HumanEval]] — OpenAI가 코딩 전문 LLM의 파이썬 코드 작성 역량을 평가하기 위해 직접 손으로 수작업해 배포한 164개의 독창적인 코딩 테스트 문제 벤치마크 데이터셋
- [[GSM8K]] — OpenAI가 대형 언어 모델의 단계별 수학적 논리 추론 성능을 측정하기 위해 직접 작성하여 릴리즈한 8,500개의 초등학교 수준 서술형 수학 문제 데이터셋
- [[MATH]] — UC 버클리 연구진이 대형 언어 모델의 학술적 한계 수학 추론 성능을 검증하기 위해 고등학교 수학 경시 대회 난이도로 구축한 12,500개의 LaTeX 기반 수학 문제 데이터셋
- [[SWE-bench]] — 실제 오픈소스 GitHub 리포지토리의 이슈와 풀 리퀘스트를 수집해 자율 소프트웨어 엔지니어링 에이전트의 복잡한 다중 파일 버그 해결 능력을 검증하는 벤치마크 데이터셋
- [[ImageNet]] — 프린스턴 대학교 페이페이 리 교수팀이 WordNet 명사 계층 구조에 맞추어 수집하고 라벨링한 1,400만 장 이상의 세계 최대 컴퓨터 비전 사전학습용 이미지 데이터베이스
- [[MS-COCO]] — Microsoft가 주도하여 일상적인 복잡한 다중 객체 환경 내 사물들의 위치 감지, 정밀 분할, 그리고 자연어 설명 캡션 훈련을 위해 구축한 비전 및 멀티모달 데이터셋
- [[LAION-5B]] — 비영리 단체 LAION이 오픈 프로젝트로 웹에서 수집한 58억 5천만 개의 이미지-텍스트 페어 멀티모달 사전학습용 오픈소스 데이터셋
- [[MNIST & CIFAR-10]] — 딥러닝과 합성곱 신경망 연구 초기 단계에서 모델의 분류 동작 원리와 벤치마킹 성능을 평가하기 위해 널리 쓰인 기틀적 기초 데이터셋 그룹
- [[Objaverse]] — 앨런 인공지능 연구소가 3D 생성형 AI 모델 훈련을 위해 수집하여 개방한 80만 개 이상의 고품질 3D 메쉬 및 그래픽 에셋 오브젝트 데이터셋
- [[KITTI]] — 자율주행 차량에 스테레오 카메라, 3D LiDAR, GPS/IMU 센서를 탑재하고 도로에서 수집한 자율주행 인지 알고리즘 표준 벤치마크 데이터셋
- [[LibriSpeech]] — LibriVox 프로젝트의 퍼블릭 도메인 오디오북 음원에서 추출하여 구축한 1,000시간 분량의 고품질 영어 음성 및 동기화된 텍스트 코퍼스 데이터셋
- [[LJ Speech]] — 단일 여성 화자가 영어 논픽션 도서를 낭독한 약 24시간 분량의 고품질 오디오 클립 및 정렬 텍스트로 구성된 음성 합성 표준 데이터셋
- [[AudioSet]] — Google이 YouTube 동영상에서 추출한 200만 개 이상의 10초 오디오 클립과 632개 위계적 클래스로 구성된 대규모 오디오 이벤트 감지 데이터셋
- [[VoxCeleb]] — 옥스퍼드 대학교 VGG 연구팀이 YouTube 인터뷰에서 추출한 2,000명 이상의 유명인 목소리 세그먼트 및 얼굴 비디오 화자 인식 데이터셋
- [[WebArena]] — 자율 웹 오퍼레이팅 에이전트의 실생활 웹 환경 제어 성능을 정밀 평가하기 위해 가상 샌드박스로 구축한 인터랙티브 웹 조작 벤치마크 데이터셋
- [[Open X-Embodiment]] — Google DeepMind와 글로벌 기관들이 협력해 22개 이상의 이종 로봇 플랫폼에서 수집한 100만 개 이상의 로봇 행동 에피소드 통합 데이터셋
- [[MovieLens]] — 미네소타 대학교 연구 그룹이 기계학습 추천 알고리즘 학습 및 검증을 위해 배포한 영화 평점 및 사용자 행동 이력 데이터셋
- [[RT-1 / RT-2]] — Google DeepMind가 주방 및 사무실 환경에서 로봇의 다단계 물체 조작과 시각-언어-행동 자율 통합 제어를 학습시키기 위해 수집한 로봇 궤적 데이터셋
- [[MIMIC-IV]] — MIT와 BIDMC가 공동 구축한, 실제 중환자실 입원 환자 수십만 명의 전자의무기록을 비식별화하여 연구용 개방한 골드 표준 의료 데이터셋
- [[C-MAPSS]] — NASA가 터보팬 제트엔진의 작동 조건 및 센서 열화 상태를 모사하여 생성한 기계 장비의 잔여 수명 예측 및 예방 정비 알고리즘 평가용 데이터셋
- [[PDB (Protein Data Bank)]] — 전 세계 연구진이 실험으로 직접 규명한 20만 개 이상의 단백질 및 핵산 3D 입체 분자 구조 데이터베이스
- [[PubMed]] — 미국 국립의학도서관에서 제공하는 의학, 생명과학, 보건 의료 분야의 수천만 건의 저널 논문 초록 및 메타데이터 데이터베이스

## 소스
- [[(2025) Causal Inference with Large Language Model — A Survey]] — Jing Ma, NAACL 2025, LLM×인과 추론 서베이
- [[trend_sensor — auto_trader]] — KRX·Upbit 퀀트 백테스트·실전 운용 시스템 코드 분석
- [[(2025) SHAP-based Explanations are Sensitive to Feature Representation]] — Hwang+ FAccT 2025, 전처리로 SHAP 설명 조작
- [[(2026) From Large AI Models to Agentic AI]] — Jiang+ IEEE JSAC 2026, LAM→Agentic AI 튜토리얼
- [[(2026) Agentic AI Systems in the Age of Generative Models]] — Alva & Pandey AI Review 2026, 모듈형 Agentic AI 프레임워크
- [[(2026) The Role of Agentic AI in Healthcare]] — Collaco+ npj Digital Medicine 2026, 헬스케어 Agentic AI 스코핑 리뷰
- [[(2026) The 2025 AI Agent Index]] — Staufer+ FAccT 2026, 실배치 AI 에이전트 30종 정량 분석 및 인덱스
- [[(2026) Agentic AI in Engineering and Manufacturing]] — Edwards+ 2026, 제조/엔지니어링 AI 도입 실태 및 한계 실증 분석
- [[(2025) Agentic AI for Intent-Based Industrial Automation]] — Romero+ 2025, LLM 에이전트와 의도 기반 제어 융합 프레임워크
- [[(2024) Levels of AGI]] — Morris+ DeepMind 2024, AGI 성능 5단계 및 자율성 6단계 수준 정의
- [[(2026) The Shift to Agentic AI]] — Johnston+ OpenAI 2026, Codex 사용 로그 기반 에이전틱 전환 정량 실증
- [[(2026) Exploring Agentic Visual Analytics]] — Luo+ TVCG 2026, 데이터 분석 에이전트 55종 벤치마크 및 4대 역할 정의
- [[(2026) Agents-A1]] — InternScience 2026, Horizon Scaling 패러다임 MoE 에이전트 제안
- [[(2023) An autonomous laboratory for the acceleration of materials discovery]] — Merchant+ LBNL/DeepMind 2023, A-Lab 자율 합성 로봇 실험실 검증
- [[(2026) WarpagePINN for thermal-mechanical coupling in advanced packaging]] — Chen+ 2026, PINN 반도체 패키징 변형 실시간 시뮬레이션 가속
