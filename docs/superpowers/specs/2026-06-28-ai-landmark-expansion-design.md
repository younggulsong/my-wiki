# Spec: AI Landmark Hybrid Expansion (Approach 3)

- **Date**: 2026-06-28
- **Author**: Gemini CLI
- **Status**: Proposed

---

## 1. Objective
Expand the AI knowledge domain in the wiki by adding five landmark, cutting-edge concepts representing major paradigms in AI as of 2026. This follows **Approach 3: Landmark Hybrid Expansion**, establishing high-impact reference points across multiple sub-domains, rather than expanding one sub-domain linearly.

The five landmark concepts are:
1. **`GRPO`** (Post-training & Alignment)
2. **`Mamba`** (Alternative Architectures)
3. **`FlashAttention`** (Inference & Hardware Optimization)
4. **`LIME`** (Explainable AI / Evaluation)
5. **`Graph RAG`** (Agentic Workflow & Advanced Retrieval)

---

## 2. Core Constraints & Standards (from WIKI_GUIDE.md)
- **Language**: Core title and filenames in English (standard domain terms); prose in Korean.
- **Surgical Changes**: Touch only necessary files. Match existing formatting and tone.
- **Self-Contained Prose**: Explain *how* and *why*, not just *what*. Minimize bullet points in favor of analytical prose.
- **LaTeX Math Support**: Use inline `$...$` and block `$$...$$` where mathematical clarity is needed, defining all variables immediately.
- **Links & Dedup**: Ensure unidirectional and bidirectional links are valid. Use regularized file names. Avoid duplicates.
- **Metadata Consistency**: Each new node must update:
  - `wiki/index.md` (catalog under respective headings)
  - `wiki/log.md` (chronological append-only history)
  - `wiki/moc/AI — MOC.md` (integrated into the "읽는 길" path and automatically populated by Dataview)

---

## 3. Detail Specifications for New Concepts

### 3.1 `wiki/concepts/GRPO.md`
- **Definition**: A reinforcement learning algorithm that removes the need for a separate value network (Critic) by calculating Advantage using the relative rewards within a sampled group of outputs.
- **Mathematical Formula**:
  $$A_i = \frac{r_i - \mu}{\sigma}$$
  Where $G$ outputs $\{o_1, o_2, ..., o_G\}$ are sampled for prompt $q$, rewards are $\{r_1, r_2, ..., r_G\}$, and $\mu, \sigma$ are the mean and standard deviation of those rewards.
- **Key Connections**:
  - Builds on: `[[RLHF]]`, `[[Transformer]]`
  - Relates to: `[[Scaling Laws]]` (test-time compute / training scaling)
  - Sources: DeepSeek-Math (2024)

### 3.2 `wiki/concepts/Mamba.md`
- **Definition**: A sequence modeling architecture built on Selective State Space Models (Selective SSM) that achieves $O(N)$ linear scaling over sequence length while maintaining content-aware reasoning.
- **Mathematical Formula**:
  Continuous-time SSM to discrete-time SSM using zero-order hold (ZOH) discretization:
  $$A_k = \exp(\Delta A), \quad B_k = (\Delta A)^{-1}(\exp(\Delta A) - I) \cdot \Delta B$$
  Where parameters $\Delta, B, C$ are selective (input-dependent) functions: $B(x), C(x), \Delta(x)$.
- **Key Connections**:
  - Relates to: `[[Transformer]]` (alternative with linear scale), `[[KV Cache]]` (Mamba does not require KV Cache because state size is fixed)
  - Sources: Gu & Dao (2023)

### 3.3 `wiki/concepts/FlashAttention.md`
- **Definition**: An IO-aware, hardware-efficient attention algorithm that avoids writing intermediate attention matrices ($S, P$) to slow High Bandwidth Memory (HBM) by utilizing tiling and recomputation in fast SRAM.
- **Key Mechanisms**:
  - **Tiling**: Splitting Q, K, V into blocks to compute attention locally in GPU SRAM.
  - **Online Softmax**: Safe incremental Softmax computation across blocks without materializing the full exponent matrix.
  - **Recomputation**: Re-calculating the attention matrix during the backward pass rather than saving it, saving massive memory.
- **Key Connections**:
  - Builds on: `[[Attention]]`
  - Relates to: `[[KV Cache]]` (further optimization), `[[Transformer]]` (execution bottleneck solver)
  - Sources: Dao et al. (2022)

### 3.4 `wiki/concepts/LIME.md`
- **Definition**: A model-agnostic local surrogate explanation method that explains individual black-box predictions by training an interpretable model (e.g., linear regression) on perturbed samples in the vicinity of the input.
- **Mathematical Formula**:
  $$\text{Explanation}(x) = \arg\min_{g \in G} \mathcal{L}(f, g, \pi_x) + \Omega(g)$$
  Where $f$ is the black-box model, $g$ is the interpretable model (surrogate), $\pi_x$ is the proximity measure around input $x$, $\mathcal{L}$ is local infidelity, and $\Omega(g)$ is complexity penalization.
- **Key Connections**:
  - Builds on: `[[Explainable AI]]`
  - Relates to: `[[SHAP]]` (local vs. cooperative game theory), `[[Bucketization]]` (sensitivity to feature representations)
  - Sources: Ribeiro et al. (2016)

### 3.5 `wiki/concepts/Graph RAG.md`
- **Definition**: A retrieval-augmented generation architecture that builds a structural knowledge graph from unstructured text and generates global-level multi-document syntheses using hierarchical community detection.
- **Key Steps**:
  - Entity-Relation Extraction (via LLM) $\rightarrow$ Leiden community detection $\rightarrow$ Community summary generation $\rightarrow$ Global query routing over summaries.
- **Key Connections**:
  - Builds on: `[[RAG]]`
  - Relates to: `[[Hallucination]]` (reduction), `[[In-Context Learning]]`
  - Sources: Microsoft Research (2024)

---

## 4. Surgical Modifications to Existing Concepts (Cross-Linking)

To ensure the new nodes are fully integrated, we will inject hyperlinks into the following pre-existing files:
1. **`wiki/concepts/RLHF.md`**: Inject link to `[[GRPO]]` in the section discussing PPO and post-training scaling.
2. **`wiki/concepts/Transformer.md`**: Inject link to `[[Mamba]]` (as an alternative $O(N)$ architecture) and `[[FlashAttention]]` (as a vital hardware-level attention acceleration).
3. **`wiki/concepts/KV Cache.md`**: Inject link to `[[FlashAttention]]` (since FlashAttention speeds up the prefill phase, whereas KV cache optimizes decode). Contrast with `[[Mamba]]` (which bypasses KV Cache completely due to constant recurrent state size).
4. **`wiki/concepts/SHAP.md`**: Inject link to `[[LIME]]` comparing the axiomatic Game Theory approach of SHAP with LIME's local surrogate approach.
5. **`wiki/concepts/RAG.md`**: Inject link to `[[Graph RAG]]` as the premier global-level synthesis pattern overcoming vector retrieval limits.

---

## 5. Verification Checklist

We will run a series of manual static linting checks to guarantee complete compliance:
- [ ] **Check 1: File Existence & Match**: Verify filenames (`GRPO.md`, `Mamba.md`, `FlashAttention.md`, `LIME.md`, `Graph RAG.md`) exactly match YAML titles.
- [ ] **Check 2: WIKI_GUIDE compliance**: Check that all 5 files contain YAML `type: concept`, `title`, `domain`, `tags`, blockquote lead definition, 한국어 prose with appropriate LaTeX math blocks, relationships, and sources sections.
- [ ] **Check 3: Syntax & LaTeX check**: Ensure no unescaped or invalid LaTeX syntax is present.
- [ ] **Check 4: Cross-links validity**: Ensure `[[GRPO]]`, `[[Mamba]]`, `[[FlashAttention]]`, `[[LIME]]`, `[[Graph RAG]]` are successfully linked from their respective target files (and vice versa).
- [ ] **Check 5: Index & Log**: Verify that `index.md` has the new entries under appropriate sections and `log.md` contains an append-only entry of the ingest operation with correct formatting.
- [ ] **Check 6: MOC Update**: Ensure `wiki/moc/AI — MOC.md` has the new paths integrated into "읽는 길".
- [ ] **Check 7: Git status**: Confirm git repository has the files as untracked/modified but **DO NOT STAGE OR COMMIT** unless explicitly asked.
