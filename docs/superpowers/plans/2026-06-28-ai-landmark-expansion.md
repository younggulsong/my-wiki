# AI Landmark Hybrid Expansion Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Expand the AI knowledge wiki with 5 landmark concepts (GRPO, Mamba, FlashAttention, LIME, Graph RAG) in high-quality Korean prose with LaTeX math formulas, completely integrated with existing concept pages, indexes, logs, and MOCs.

**Architecture:** Each new concept is implemented as an atomic Markdown evergreen note in `wiki/concepts/` adhering to the template in `WIKI_GUIDE.md`. Existing concept files are surgically updated to add cross-links (`[[Concept]]`), and global navigation files (`index.md`, `log.md`, `AI — MOC.md`) are updated to reflect the new nodes.

**Tech Stack:** Markdown, LaTeX/KaTeX, Obsidian/Dataview.

---

### Task 1: Create GRPO Concept and Update RLHF

**Files:**
- Create: `wiki/concepts/GRPO.md`
- Modify: `wiki/concepts/RLHF.md`

- [ ] **Step 1: Write GRPO.md concept note**
  Create the `wiki/concepts/GRPO.md` file using the exact template with Korean prose and LaTeX math:
  ```markdown
  ---
  type: concept
  title: GRPO
  aliases: [Group Relative Policy Optimization, 그룹 상대 정책 최적화]
  domain: [ai]
  tags: [강화학습, 정렬, 추론모델]
  origin: commissioned
  created: 2026-06-28
  updated: 2026-06-28
  builds_on: ["[[RLHF]]", "[[Transformer]]"]
  relates_to: ["[[Scaling Laws]]"]
  sources: []
  ---
  # GRPO

  > 별도의 가치 네트워크(Critic) 없이, 동일 프롬프트에서 생성된 답변 그룹의 상대적 보상만으로 언어 모델을 정렬하는 강화학습 알고리즘.

  기존의 [[RLHF]] 정렬에 사용되는 PPO(Proximal Policy Optimization)는 정책 네트워크(Actor)와 동일한 크기의 가치 네트워크(Critic)를 추가로 유지해야 하므로 메모리와 연산 비용이 매우 컸습니다. GRPO는 이러한 가치 네트워크를 과감히 제거합니다. 대신, 하나의 질문(프롬프트)에 대해 정책 모델로부터 $G$개의 답변(그룹)을 동시에 샘플링한 후, 각 답변에 가산된 보상(Reward)들의 평균($\mu$)과 표준편차($\sigma$)를 계산하여 각 답변의 상대적 강점(Advantage, $A_i$)을 구합니다.

  $$A_i = \frac{r_i - \mu}{\sigma}$$

  이 상대적 보상을 기반으로 경량화된 정책 업데이트를 수행하므로, 가치 네트워크에 할당되던 대규모 GPU 메모리를 세이브할 수 있으며 대규모 추론 모델(Reasoning Model)의 RL 학습을 효율적으로 가속할 수 있습니다.

  ## 관계
  - [[RLHF]]의 기존 표준이었던 PPO의 연산 및 메모리 비효율을 해결하기 위해 고안된 직접적인 발전 형태입니다.
  - DeepSeek-R1 등의 모델이 대규모 강화학습을 거치며 스스로 사고의 전개 방식([[Chain of Thought]])을 깨닫게 만든 핵심 정렬 동력입니다.

  ## 출처
  - DeepSeek-Math: CoT Reasoning in Foundation Models (2024)
  ```

- [ ] **Step 2: Verify GRPO.md file is properly created**
  Read the newly created file using `read_file` to confirm it has no errors or malformed syntax.

- [ ] **Step 3: Modify RLHF.md to link to GRPO**
  Read the end of `wiki/concepts/RLHF.md` and insert a surgical edit under appropriate section (e.g. at the end or in relationships) to mention and link to `[[GRPO]]`.
  ```markdown
  - [[GRPO]]는 가치 네트워크를 없애고 샘플 그룹의 상대적 보상을 활용하는 최신 경량 강화학습 정렬 알고리즘입니다.
  ```

- [ ] **Step 4: Verify the edit on RLHF.md**
  Read `wiki/concepts/RLHF.md` to ensure the link was successfully added.

---

### Task 2: Create Mamba Concept and Update Transformer & KV Cache

**Files:**
- Create: `wiki/concepts/Mamba.md`
- Modify: `wiki/concepts/Transformer.md`
- Modify: `wiki/concepts/KV Cache.md`

- [ ] **Step 1: Write Mamba.md concept note**
  Create the `wiki/concepts/Mamba.md` file:
  ```markdown
  ---
  type: concept
  title: Mamba
  aliases: [맘바, 상태공간모델, SSM]
  domain: [ai]
  tags: [딥러닝, 아키텍처, SSM]
  origin: commissioned
  created: 2026-06-28
  updated: 2026-06-28
  builds_on: ["[[Transformer]]"]
  relates_to: ["[[KV Cache]]"]
  sources: []
  ---
  # Mamba

  > 입력 데이터에 따라 동적으로 가중치가 변하는 선택적 상태공간 모델(Selective SSM) 기반의 선형 시간 신경망 아키텍처.

  [[Transformer]]는 시퀀스 길이 $N$에 대해 $O(N^2)$의 연산량과 메모리(KV Cache)가 필요하여 긴 문맥 처리에 치명적인 한계가 있습니다. Mamba는 이를 해결하기 위해 상태공간 모델(SSM)을 도입합니다. 연속 시간 상태공간 방정식을 이산 시간으로 변환하는 수식은 영차홀드(Zero-Order Hold, ZOH) 방식을 사용합니다:

  $$A_k = \exp(\Delta A), \quad B_k = (\Delta A)^{-1}(\exp(\Delta A) - I) \cdot \Delta B$$

  Mamba의 핵심 기여는 기존 선형 시간 SSM과 달리 파라미터 $\Delta$, $B$, $C$를 입력 데이터 $x$에 의존하는 dynamic 함수(Selective SSM)로 만들어 불필요한 정보를 버리고(forgetting) 필요한 정보만 기억할 수 있게 설계한 점입니다. 또한, 하드웨어 친화적으로 설계되어 GPU의 SRAM 온칩 메모리 레벨에서 Associative Scan을 병렬 연산함으로써 병목을 해결하고 극적인 가속을 얻습니다.

  ## 관계
  - [[Transformer]]의 $O(N^2)$ 복잡도를 극복하여 선형 시퀀스 처리를 가능하게 한 경쟁적인 아키텍처입니다.
  - 추론 시 고정된 크기의 상태 벡터만 유지하므로 [[KV Cache]]를 저장할 거대한 메모리가 원천적으로 필요치 않습니다.

  ## 출처
  - Mamba: Linear-Time Sequence Modeling with Selective State Spaces (Albert Gu & Tri Dao, 2023)
  ```

- [ ] **Step 2: Modify Transformer.md to link to Mamba**
  Add a brief link in `wiki/concepts/Transformer.md` under its `## 관계` or body section to indicate `[[Mamba]]` as a prominent linear $O(N)$ alternative.

- [ ] **Step 3: Modify KV Cache.md to contrast with Mamba**
  Add a brief paragraph in `wiki/concepts/KV Cache.md` to note that `[[Mamba]]` bypasses KV Cache completely since its recurrent hidden state size is constant regardless of sequence length.

- [ ] **Step 4: Verify files and links**
  Verify the edits in both files to ensure correct markdown links.

---

### Task 3: Create FlashAttention Concept and Update Transformer & KV Cache

**Files:**
- Create: `wiki/concepts/FlashAttention.md`
- Modify: `wiki/concepts/Transformer.md`
- Modify: `wiki/concepts/KV Cache.md`

- [ ] **Step 1: Write FlashAttention.md concept note**
  Create the `wiki/concepts/FlashAttention.md` file:
  ```markdown
  ---
  type: concept
  title: FlashAttention
  aliases: [플래시어텐션]
  domain: [ai]
  tags: [딥러닝, 최적화, 하드웨어]
  origin: commissioned
  created: 2026-06-28
  updated: 2026-06-28
  builds_on: ["[[Attention]]", "[[Transformer]]"]
  relates_to: ["[[KV Cache]]"]
  sources: []
  ---
  # FlashAttention

  > GPU 메모리 위계(HBM과 SRAM)를 인지하고 타일링 및 온라인 소프트맥스 기법을 활용하여 대역폭 한계(Memory-bound) 문제를 극복한 고속 Attention 알고리즘.

  전형적인 [[Attention]] 연산은 가중치 행렬 $S$와 $P$를 GPU의 느린 외부 메모리(HBM)에 썼다 읽는 I/O 병목이 주원인입니다. FlashAttention은 중간 결과물인 $O(N^2)$ 크기의 어텐션 가중치 행렬을 HBM에 생성하지 않고, 온칩 SRAM($100\times$ 빠름)에서 직접 연산하도록 만듭니다. 이를 위해 두 가지 핵심 기술을 씁니다:

  1. **타일링(Tiling)**: 블록 단위로 Q, K, V를 나누어 로컬 메모리 SRAM으로 로드 후 점진적으로 결과를 업데이트.
  2. **온라인 소프트맥스(Online Softmax)**: 전체 행렬을 보지 않고도 소프트맥스의 분모/분자 누적값을 안전하게 업데이트하여 타일 단위 연산을 가능하게 함.

  추가로, 역전파(Backward Pass) 단계에서 포워드 때의 어텐션 맵을 저장하는 대신 SRAM 내에서 다시 재계산(Recomputation)하는 방식을 써서 메모리 풋프린트를 극적으로 줄였습니다.

  ## 관계
  - [[Attention]]의 메커니즘 자체는 바꾸지 않고도 물리 연산 속도를 2~4배 가속하고 메모리를 극적으로 세이브하여 현대 [[Transformer]] 훈련과 서빙의 표준이 되었습니다.
  - 디코드 단계에서 추론 속도를 높여주는 [[KV Cache]]와는 달리, 프리필(Prefill) 단계의 대규모 연산 효율을 높이는 데 최적화되어 있습니다.

  ## 출처
  - FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness (Tri Dao et al., 2022)
  ```

- [ ] **Step 2: Modify Transformer.md and KV Cache.md to link to FlashAttention**
  Surgically update `Transformer.md` and `KV Cache.md` to link to `[[FlashAttention]]`.

- [ ] **Step 3: Verify the changes**
  Read changed portions to verify.

---

### Task 4: Create LIME Concept and Update SHAP

**Files:**
- Create: `wiki/concepts/LIME.md`
- Modify: `wiki/concepts/SHAP.md`
- Modify: `wiki/concepts/Explainable AI.md`

- [ ] **Step 1: Write LIME.md concept note**
  Create the `wiki/concepts/LIME.md` file:
  ```markdown
  ---
  type: concept
  title: LIME
  aliases: [Local Interpretable Model-agnostic Explanations, 국소 설명 모델]
  domain: [ai]
  tags: [XAI, 설명가능성, 머신러닝]
  origin: commissioned
  created: 2026-06-28
  updated: 2026-06-28
  builds_on: ["[[Explainable AI]]"]
  relates_to: ["[[SHAP]]"]
  sources: []
  ---
  # LIME

  > 임의의 블랙박스 예측 모델 주변에 인위적인 변형(Perturbation) 데이터를 만들어, 가중 선형 모델 같은 단순한 대리 모델(Surrogate Model)을 국소적으로 학습시켜 개별 학습 데이터의 예측 근거를 설명하는 모델 아그노스틱 기법.

  LIME은 전체 도메인에서 모델을 설명하기 어렵다는 가정 하에, 설명하고자 하는 특정 데이터 포인트 $x$ 주변의 "국소적 영역(Local region)"에 집중합니다. 대상 포인트 $x$ 주변에서 변조된 샘플들을 뽑고 블랙박스 모델 $f$의 예측 결과를 구한 뒤, $x$와의 거리에 비례하는 유사도 가중치 $\pi_x(z)$를 활용해 설명용 대리 모델 $g$를 학습시킵니다.

  $$\text{Explanation}(x) = \arg\min_{g \in G} \mathcal{L}(f, g, \pi_x) + \Omega(g)$$

  여기서 $\mathcal{L}(f, g, \pi_x)$는 유사도 가중치 환경 하에서 원본 모델 $f$와 대리 모델 $g$ 간의 예측 차이(국소 불충실도)를 의미하고, $\Omega(g)$는 설명 모델의 복잡도(예: 선형 모델의 비제로 가중치 개수)를 제한하는 페널티입니다.

  ## 관계
  - [[Explainable AI]]의 가장 대중적인 사후(Post-hoc) 설명 기법입니다.
  - 게임 이론 기반으로 기여도를 균등 분배하는 [[SHAP]]과 달리, 국소적 선형 근사를 채택하여 연산이 직관적이고 빠르지만, 섭동 샘플 추출의 무작위성 때문에 설명의 일관성 및 안정성이 떨어진다는 단점이 있습니다.

  ## 출처
  - "Why Should I Trust You?": Explaining the Predictions of Any Classifier (Marco Tulio Ribeiro et al., 2016)
  ```

- [ ] **Step 2: Modify SHAP.md to compare with LIME**
  Surgically edit `wiki/concepts/SHAP.md` to add a comparative note linking to `[[LIME]]`.

- [ ] **Step 3: Modify Explainable AI.md to include LIME**
  Add `[[LIME]]` to the list of core Post-hoc explanation techniques.

---

### Task 5: Create Graph RAG Concept and Update RAG & Hallucination

**Files:**
- Create: `wiki/concepts/Graph RAG.md`
- Modify: `wiki/concepts/RAG.md`
- Modify: `wiki/concepts/Hallucination.md`

- [ ] **Step 1: Write Graph RAG.md concept note**
  Create the `wiki/concepts/Graph RAG.md` file:
  ```markdown
  ---
  type: concept
  title: Graph RAG
  aliases: [그래프알에이지, 지식그래프RAG]
  domain: [ai]
  tags: [RAG, 지식그래프, 에이전트]
  origin: commissioned
  created: 2026-06-28
  updated: 2026-06-28
  builds_on: ["[[RAG]]"]
  relates_to: ["[[Hallucination]]"]
  sources: []
  ---
  # Graph RAG

  > 텍스트에서 엔티티 및 관계를 추출해 지식 그래프(Knowledge Graph)를 구축한 뒤, 이를 커뮤니티 단위로 요약하여 문서 전체에 대한 거시적·글로벌 질문에 답하게 해주는 발전된 검색 증강 생성 아키텍처.

  기존의 단순 벡터 유사도 기반 [[RAG]]는 "문서 전체의 핵심 메시지가 무엇인가?" 혹은 "이 데이터셋에서 언급되는 주요 트렌드 3가지를 말해줘" 같은 거시적(Global) 질문에 매우 취약합니다. 왜냐하면 특정 키워드 주변의 파편화된 로컬 청크만을 가져오기 때문입니다. Graph RAG는 이를 극복합니다:

  1. **그래프 구축**: 문서에서 LLM을 사용해 노드(엔티티)와 엣지(관계)를 정교하게 추출하여 지식 그래프를 만듭니다.
  2. **커뮤니티 분할**: 라이덴(Leiden) 알고리즘 같은 커뮤니티 탐지 기법을 이용해 그래프를 다계층 구조로 조밀하게 분할합니다.
  3. **요약 생성**: 각 계층의 커뮤니티별로 LLM이 사전 요약 보고서를 작성해 둡니다.
  4. **질의 응답**: 사용자의 거시적 질문이 들어오면, 관련 있는 커뮤니티 요약 보고서들을 종합하여 글로벌 답변을 실시간으로 합성합니다.

  ## 관계
  - 기존의 로컬 청킹 검색 위주의 [[RAG]]가 가진 거시 질문 취약점을 완전히 해소하는 고급 RAG 아키텍처 패턴입니다.
  - LLM이 사실 정보의 정합성을 추적하여 그래프를 토대로 답하므로 사실 왜곡 현상인 [[Hallucination]]을 효과적으로 억제합니다.

  ## 출처
  - From Local to Global: A Graph RAG Approach to Query-Focused Summarization (Darren Edge et al., Microsoft Research, 2024)
  ```

- [ ] **Step 2: Modify RAG.md and Hallucination.md to link to Graph RAG**
  Surgically insert links to `[[Graph RAG]]` in both `wiki/concepts/RAG.md` (as a global-query extension) and `wiki/concepts/Hallucination.md` (as a reliable mitigation strategy).

---

### Task 6: Update Catalog, MOC, and Append to History Log

**Files:**
- Modify: `wiki/index.md`
- Modify: `wiki/moc/AI — MOC.md`
- Modify: `wiki/log.md`

- [ ] **Step 1: Update wiki/index.md**
  Add the 5 new concepts under their appropriate sections:
  - `[[GRPO]]` under `### 학습 패러다임 · 정렬`
  - `[[Mamba]]` under `### 빌딩 블록 · 아키텍처` or `### 대표 모델`
  - `[[FlashAttention]]` under `### 응용 · 신뢰성 · 효율화`
  - `[[LIME]]` under `### 설명가능성 (XAI)`
  - `[[Graph RAG]]` under `### 응용 · 신뢰성 · 효율화`

- [ ] **Step 2: Update wiki/moc/AI — MOC.md**
  Integrate the new landmarks into the respective read paths:
  - Add `→ [[GRPO]]` to RLHF line.
  - Add `↔ [[Mamba]]` to the linear scalability discussion.
  - Add `→ [[FlashAttention]]` under efficiency/hardware attention.
  - Add `→ [[LIME]]` next to SHAP under XAI.
  - Add `→ [[Graph RAG]]` next to RAG.

- [ ] **Step 3: Append to wiki/log.md**
  Add a log entry for the landmark expansion on today's date:
  ```markdown
  ## [2026-06-28] ingest | AI 5대 핵심 패러다임 확장 (접근방식 3)
  - 신규 개념: [[GRPO]], [[Mamba]], [[FlashAttention]], [[LIME]], [[Graph RAG]]
  - 기존 연계 개념 보강 및 교차 링크 완료: [[RLHF]], [[Transformer]], [[KV Cache]], [[SHAP]], [[Explainable AI]], [[RAG]], [[Hallucination]]
  - [[index.md]] 및 [[AI — MOC.md]]의 읽는 길 갱신 완료.
  ```

- [ ] **Step 4: Comprehensive validation of all links and structures**
  Verify there are no broken wiki links or formatting errors in the entire set of modified files. Check git status to verify untracked/modified files are clean.
