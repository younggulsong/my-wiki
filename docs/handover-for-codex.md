# Codex용 AI 지식 위키 확장 작업 인수인계서 (Handover Guide)

이 문서는 AI 지식 위키에 **5대 핵심 패러다임(GRPO, Mamba, FlashAttention, LIME, Graph RAG)**을 성공적으로 확장하기 위해, 설계부터 구체적인 구현 계획까지 모든 콘텍스트를 정밀하게 정리한 인수인계서입니다. **Codex** 또는 다른 LLM 에이전트가 이 문서를 읽고 바로 완벽하게 작업을 실행할 수 있도록 구성되어 있습니다.

---

## 1. 프로젝트 현재 상태 (Current Context)

- **저장소 성격**: 이 저장소는 Obsidian 기반의 개인 AI 지식 위키입니다.
- **단일 진실 소스**: 위키 작성/유지보수의 모든 규칙은 **`WIKI_GUIDE.md`**에 기록되어 있습니다. (이 가이드의 규칙을 반드시 100% 준수해야 합니다.)
- **정리 철학**: 한 노트가 단 하나의 원자적 개념을 설명하는 **Evergreen Note(Zettelkasten)** 구조이며, 본문은 한국어로 작성하되 표제어와 파일명은 분야 표준 영어 용어로 지정합니다.
- **폴더 구조**:
  - `wiki/concepts/` — 원자적 개념 노드들 (모두 평면 배치)
  - `wiki/sources/` — 얇은 소스 포인터 문서들
  - `wiki/moc/` — 도메인별 지도 (Map of Content)
  - `wiki/index.md` — 전체 마크다운 검색용 실제 인덱스 파일 (RAG 대체용)
  - `wiki/log.md` — 시간순 변경 이력 로그 (Append-only)

---

## 2. 작업 목표 (Objective)

기존에 확보된 기초 빌딩 블록(Transformer, Attention, RLHF 등) 위에, 2026년 기준 가장 핵심적인 AI 5대 분야의 랜드마크 개념을 하이브리드 방식으로 이식합니다.

### 대상 5대 랜드마크 개념:
1. **`GRPO`** (정렬/강화학습) — Critic 네트워크 없는 효율적인 강화학습 알고리즘
2. **`Mamba`** (아키텍처) — $O(N)$ 선형 시간 복잡도의 선택적 상태공간 모델(Selective SSM)
3. **`FlashAttention`** (추론/하드웨어) — GPU 메모리 위계를 고려한 I/O 인식 어텐션 고속화 기법
4. **`LIME`** (XAI) — 국소적 선형 대리 모델을 통한 블랙박스 예측 사후 설명 기법
5. **`Graph RAG`** (에이전트/검색) — 지식 그래프 커뮤니티 요약을 활용한 거시적 글로벌 RAG 패턴

---

## 3. 상세 설계 가이드 (Design Specifications for Codex)

각 신규 개념 마크다운 파일(`wiki/concepts/<표제어>.md`)은 아래 템플릿과 세부 한국어 콘텐츠 양식을 **그대로 복사하여 작성**해야 합니다.

### 3.1 `wiki/concepts/GRPO.md`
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

### 3.2 `wiki/concepts/Mamba.md`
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

### 3.3 `wiki/concepts/FlashAttention.md`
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

### 3.4 `wiki/concepts/LIME.md`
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

### 3.5 `wiki/concepts/Graph RAG.md`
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

---

## 4. 기존 문서 수정 설계 (Surgical Edits on Existing Docs)

위키의 유기적 연결성을 완성하기 위해 기존 개념들의 본문에 새 개념으로 향하는 단방향/양방향 링크(`[[Concept]]`)를 정확히 이식해야 합니다.

### 4.1 `wiki/concepts/RLHF.md`
- **수정 위치**: PPO의 연산 비효율이나 한계를 다루는 단락 하단
- **추가 내용**:
  ```markdown
  - [[GRPO]]는 가치 네트워크를 없애고 샘플 그룹의 상대적 보상을 활용하는 최신 경량 강화학습 정렬 알고리즘입니다.
  ```

### 4.2 `wiki/concepts/Transformer.md`
- **수정 위치**: `## 관계` 섹션 하단
- **추가 내용**:
  ```markdown
  - [[Mamba]]는 Attention의 $O(N^2)$ 연산 복잡도를 개선하기 위해 선형 시간($O(N)$)으로 시퀀스를 모델링하는 대표적인 상태공간 모델입니다.
  - [[FlashAttention]]은 GPU 메모리 병목을 하드웨어 레벨에서 우회하여 Attention의 연산 효율과 공간 효율을 극대화한 필수 최적화 기술입니다.
  ```

### 4.3 `wiki/concepts/KV Cache.md`
- **수정 위치**: `## 관계` 또는 본문 비교 단락 하단
- **추가 내용**:
  ```markdown
  - [[FlashAttention]]은 프리필(Prefill) 단계의 연산을 GPU SRAM 수준에서 극적으로 가속하는 반면, KV Cache는 디코드(Decode) 단계의 중복 연산을 제거합니다.
  - [[Mamba]] 아키텍처의 경우 recurrent hidden state의 크기가 항상 고정되어 시퀀스 길이가 늘어나도 KV Cache 저장용 거대 메모리가 불필요합니다.
  ```

### 4.4 `wiki/concepts/SHAP.md`
- **수정 위치**: `## 관계` 섹션 하단
- **추가 내용**:
  ```markdown
  - 국소적 영역에서 무작위 변조를 거쳐 선형 근사를 구하는 [[LIME]]과 달리, SHAP은 협력 게임 이론의 공정 배분 공식을 기반으로 하여 더 견고한 수학적 일관성을 제공합니다.
  ```

### 4.5 `wiki/concepts/Explainable AI.md`
- **수정 위치**: 사후 설명 기법 종류 리스트
- **추가 내용**:
  ```markdown
  - [[LIME]] — 입력 포인트 주변에서 변조 샘플을 구하고 국소 선형 모델을 학습시키는 아그노스틱 사후 설명법
  ```

### 4.6 `wiki/concepts/RAG.md`
- **수정 위치**: `## 관계` 또는 응용 단락 하단
- **추가 내용**:
  ```markdown
  - 단순 벡터 검색 청크에 의존하는 일반 RAG와 달리, [[Graph RAG]]는 전체 지식 그래프의 커뮤니티 요약을 기반으로 작동해 거시적 글로벌 질의에 강합니다.
  ```

### 4.7 `wiki/concepts/Hallucination.md`
- **수정 위치**: 완화 전략 또는 관계 단락 하단
- **추가 내용**:
  ```markdown
  - [[Graph RAG]]는 지식의 구조적 엔티티-관계를 논리적으로 추적하므로 왜곡된 응답 생성을 유의미하게 억제하는 완화 기법입니다.
  ```

---

## 5. 전역 네비게이션 및 메타데이터 갱신 (Global Metadata Updates)

### 5.1 `wiki/index.md` 갱신
새 개념 5종을 한 줄 요약과 함께 분류에 맞추어 끼워 넣습니다.
- `### 빌딩 블록 · 아키텍처` 섹션 아래:
  - `[[Mamba]] — 입력 데이터에 의존해 선택적으로 기억을 보존하는 선형 시간($O(N)$) 상태공간 아키텍처`
- `### 학습 패러다임 · 정렬` 섹션 아래:
  - `[[GRPO]] — 가치 네트워크 Critic을 없애고 샘플 그룹 내 상대 보상으로 작동하는 효율적 RLHF 알고리즘`
- `### 응용 · 신뢰성 · 효율화` 섹션 아래:
  - `[[FlashAttention]] — 온칩 GPU SRAM 활용 및 재계산으로 메모리 병목을 극복한 고속 Attention 기법`
  - `[[Graph RAG]] — 지식 그래프의 다계층 커뮤니티 요약을 통해 글로벌 요약 질문에 강한 RAG 패턴`
- `### 설명가능성 (XAI)` 섹션 아래:
  - `[[LIME]] — 입력 데이터 주변의 국소 가중 선형 대리 모델로 블랙박스를 설명하는 포스트혹 기법`

### 5.2 `wiki/moc/AI — MOC.md` 갱신
`AI — MOC.md` 파일의 `## 읽는 길 (핵심 줄기)` 섹션 아래에 다음과 같이 화살표(`→`) 또는 대안표시(`↔`) 형태로 새 개념들을 추가합니다.
- **학습 패러다임 줄기**:
  `- [[Self-Supervised Learning]] → [[Fine-tuning]] → [[RLHF]] → [[GRPO]]`
- **아키텍처 줄기**:
  `- 선형 확장성: [[Transformer]] ↔ [[Mamba]]`
  `- 가속 최적화: [[Transformer]] → [[FlashAttention]]`
- **설명가능성 줄기**:
  `- [[Explainable AI]] → [[LIME]] / [[Shapley Value]] → [[SHAP]]`
- **RAG 줄기**:
  `- [[RAG]] → [[Graph RAG]]`

### 5.3 `wiki/log.md` 갱신
기록용 로그 하단에 아래 형식으로 append-only 로그 한 블록을 추가합니다.
```markdown
## [2026-06-28] ingest | AI 5대 핵심 패러다임 확장 (접근방식 3)
- 신규 개념: [[GRPO]], [[Mamba]], [[FlashAttention]], [[LIME]], [[Graph RAG]]
- 기존 연계 개념 보강 및 교차 링크 완료: [[RLHF]], [[Transformer]], [[KV Cache]], [[SHAP]], [[Explainable AI]], [[RAG]], [[Hallucination]]
- [[index.md]] 및 [[AI — MOC.md]]의 읽는 길 갱신 완료.
```

---

## 6. Codex를 위한 다음 단계 실행 프로토콜 (Execution Protocol for Codex)

Codex가 작업을 위임받으면 다음과 같은 흐름으로 수행하도록 프롬프트 하십시오:

1. **신규 개념 노트 작성**: `wiki/concepts/` 디렉토리 밑에 `GRPO.md`, `Mamba.md`, `FlashAttention.md`, `LIME.md`, `Graph RAG.md` 총 5개 마크다운 파일을 생성 및 작성합니다. (수식과 한글 설명이 완벽히 채워져야 함.)
2. **기존 개념 노트 업데이트 (Surgical Edit)**: 위에 기술된 7개 기존 개념 노트(`RLHF.md`, `Transformer.md`, `KV Cache.md`, `SHAP.md`, `Explainable AI.md`, `RAG.md`, `Hallucination.md`)를 열고 새 노트를 연결하는 위키링크 `[[표제어]]`를 자연스럽게 이식합니다.
3. **전역 카탈로그 및 네비게이션 동기화**: `wiki/index.md`, `wiki/moc/AI — MOC.md`, `wiki/log.md` 세 파일을 열고 신규 개념들이 촘촘하게 노출되도록 업데이트합니다.
4. **검증 (Health Linting)**:
   - 파일명과 `title` 메타데이터가 정확히 대소문자까지 일치하는지 확인합니다.
   - 대괄호 쌍 `[[...]]` 형태의 모든 링크가 가리키는 실제 파일이 존재하여 Obsidian 그래프에서 활성화되는지 최종 검증합니다.
   - **주의**: Git 커밋은 사용자가 명시적으로 요청하기 전까지는 절대로 스테이징하거나 커밋하지 않아야 합니다. (작업 내용을 워크트리에 그대로 둡니다.)
