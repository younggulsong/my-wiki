# WIKI_GUIDE — 개인 LLM 지식 위키 운영 가이드

이 저장소는 **LLM이 작성·유지하는 개인 지식 위키**다. 사람은 소스를 큐레이션하고 탐색하고 좋은 질문을 던진다. LLM은 요약·교차참조·파일링·부기 등 유지보수 전부를 맡는다. 뷰 레이어는 Obsidian(그래프 뷰·MOC·Dataview)이다.

이 문서가 **단일 진실 소스(single source of truth)**다. `CLAUDE.md`/`AGENTS.md`/`GEMINI.md`는 모두 이 파일을 가리키는 얇은 스텁이며, 어떤 에이전트(Claude Code/Codex/Gemini CLI)든 이 가이드를 읽고 그대로 따른다.

> 설계 배경과 의사결정 근거는 `docs/superpowers/specs/2026-06-26-llm-knowledge-wiki-design.md` 참고.
> 이 가이드는 사용자와 LLM이 함께 진화시킨다. 규칙이 바뀌면 여기만 고친다.
> 이 위키는 Andrej Karpathy의 "LLM Wiki" 패턴([gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f))을 개인용으로 구체화한 것이다.

---

## 1. 3 레이어 구조

1. **`raw/`** — 불변 원본 소스(논문 PDF, LLM 대화 export, 클리핑 글, 코드/git 노트, 이미지). LLM은 읽기만 하고 절대 수정하지 않는다.
2. **`wiki/`** — LLM이 전적으로 소유하는 마크다운. 개념 노트, 소스 노트, MOC, `index.md`, `log.md`.
3. **`WIKI_GUIDE.md`** — 이 가이드(스키마·규칙·워크플로).

폴더는 **페이지 타입**으로만 나눈다(`concepts/`, `sources/`, `moc/`). **도메인은 폴더가 아니라 frontmatter `domain`**으로 분류한다 → 관심사가 바뀌어도 파일을 옮길 필요 없이 태그만 조정한다.

---

## 2. 정리 철학: 원자적(Evergreen) 노트 + MOC

이 위키는 **나무위키형(주제 하나 = 거대 페이지)이 아니라 Zettelkasten/Evergreen형(개념 하나 = 작은 노트)**을 따른다.

- **원자성(atomicity)**: 노트 하나는 *링크할 가치가 있는 단 하나의 개념*을 다룬다. 한 노트가 둘 이상의 독립 개념을 설명하기 시작하면 **쪼갠다**.
- **촘촘한 링크**: 본문에서 다른 개념을 언급하면 `[[표제어]]`로 링크한다. 통찰은 노트가 아니라 *연결*에서 창발한다.
- **분야를 가로지르는 연결이 핵심 가치**: 예) `[[피드백 루프(Feedback Loop)]]` 한 노트가 [[제어 시스템]](자동화) · [[항상성(Homeostasis)]](물리/생물)을 동시에 잇는다. 같은 개념이 여러 도메인에서 재사용·재링크되도록 유지한다.
- **망라적 시야는 상위 노트가 보완**: 개별 개념 노트는 그래프의 *노드*다. "전체 그림"은 **MOC**(도메인별 지도)와 필요 시 **합성/개요 노트**가 제공한다.
- **유지보수는 LLM이 한다**: 쪼개기·링크·리팩터링·교차참조 갱신의 부기 부담은 전적으로 LLM이 진다. 그래서 원자적 방식의 고전적 단점(부기 피로) 없이 장점(풍부한 그래프, 재사용성)만 취한다.

---

## 3. 개념 노트 작성 규칙

개념 노트(`wiki/concepts/`)는 그래프의 노드이자 위키의 99%다. **하이브리드 형식**을 따른다: 자기충족적 산문 + 가벼운 고정 섹션.

### 3.1 자기충족성 원칙 (가장 중요)

> 노트는 몇 달 뒤 **혼자 읽어도** 다시 유도하지 않고 이해되어야 한다. **"무엇"을 이름 붙이는 데 그치지 말고 "왜/어떻게"를 적는다.** 등장하는 용어는 정의하거나 `[[링크]]`한다.

키워드 나열(빈약한 불릿)은 6개월 뒤 다시 검색하게 만든다. 핵심 메커니즘과 직관을 완결된 문장으로 적는 것이 이 위키의 목적(복리로 쌓이는 지식, 재유도 금지)을 달성한다.

### 3.2 템플릿

표제어(`title`)는 그 분야 표준 용어로 정한다(§4) — 기술/학술 개념은 영어, 한국어가 표준인 개념은 한국어. 본문 산문은 한국어로 쓴다.

```markdown
---
type: concept
title: Title                      # 분야 표준 용어 (§4). 영어가 표준이면 영어
aliases: [한국어 대응어, 약어, 변형]
domain: [ai]                      # 복수 가능
tags: [태그1, 태그2]
origin: background                # background | commissioned (ingest/query 이벤트로 생성/보강 시)
created: 2026-06-27
updated: 2026-06-27
# 관계 필드 — 해당될 때만 (기계가 읽음, Dataview/향후 Neo4j용):
builds_on: ["[[선행 개념]]"]
relates_to: []
contradicts: []
sources: ["[[소스 노트]]"]
---
# Title

> 한 줄 정의. "이게 무엇인지" 한 문장. (blockquote)

자기충족적 산문 1~3문단(한국어). 왜/어떻게를 적는다 — 핵심
메커니즘과 직관. 등장하는 개념은 [[링크]]하거나 그 자리에서
정의한다. 진짜 목록형 정보일 때만 불릿을 쓴다.

## 관계
- 그래프 선의 *의미*를 문장으로 설명한다.
  예: [[GPT]]는 이 구조의 디코더만 쓴 변형이다.

## 출처
- [[소스 노트]]
```

### 3.3 규칙

1. **리드 정의(blockquote) 필수** — "무엇"을 한 문장으로.
2. **본문 = 자기충족적 산문** — §3.1. 용어는 링크/정의.
3. **`## 관계`** — 연결의 *의미*를 문장으로 서술해 그래프 선(라벨 없음)을 보완한다. 기계가 읽을 수 있게 frontmatter 관계 필드(`builds_on`/`relates_to`/`contradicts`/`part_of`)에 *중복* 표기하는 것은 선택.
4. **`## 출처` 필수** — 근거가 된 소스 노트를 링크하거나 인라인 근거를 단다.
5. **불릿은 진짜 목록일 때만.** 분량은 화면 1~2개. 넘치면 하위 개념을 별도 노트로 쪼갠다(원자성, §2).

### 3.4 수식

Obsidian은 KaTeX로 LaTeX 수식을 네이티브 렌더링한다. 다른 도구(Codex/Gemini CLI)에선 소스가 그대로 보이지만 무해하다.

- **인라인 수식**: `$...$` — 문장 흐름 안에 자연스럽게 삽입.
  예: 가중치는 $\text{Softmax}(QK^T / \sqrt{d_k})$로 계산한다.
- **블록 수식**: `$$...$$` — 핵심 공식은 별도 줄에.
  ```
  $$\text{Attention}(Q, K, V) = \text{Softmax}\!\left(\frac{QK^T}{\sqrt{d_k}}\right)V$$
  ```
- **기호 정의**: 수식에 등장하는 기호는 수식 바로 앞뒤에서 정의한다 — "왜 이 형태인가"를 한 문장으로.
- **수식만 나열하지 않는다**: 직관 설명 없이 공식만 쓰면 §3.1(자기충족성)을 위반한다.
- **언제 쓰나**: 수식이 직관보다 더 정확하게 메커니즘을 전달할 때만. 간단한 개념에 무조건 수식을 붙이지 않는다.

### 3.5 예시

```markdown
---
type: concept
title: Transformer
aliases: [트랜스포머, 트랜스포머 모델]
domain: [ai]
tags: [딥러닝, 아키텍처]
origin: background
created: 2026-06-27
updated: 2026-06-27
builds_on: ["[[Attention]]", "[[Positional Encoding]]"]
relates_to: ["[[GPT]]", "[[Mamba]]"]
sources: ["[[Attention Is All You Need]]"]
---
# Transformer

> 순환 없이 오직 [[Attention]]만으로 시퀀스를 모델링하는 신경망 구조 (2017).

Attention은 각 토큰이 다른 모든 토큰을 거리와 무관하게 한 번에
참조하게 한다. 그래서 [[RNN]]의 고질적 문제였던 장거리 의존성
소실이 사라지고, 시퀀스를 병렬로 처리할 수 있어 대규모 학습이
가능해졌다. 다만 Attention 자체는 순서 개념이 없으므로, 토큰 위치를
[[Positional Encoding]]으로 따로 주입한다. 표현력을 키우기 위해
여러 Attention을 동시에 두는 [[Multi-Head Attention]]을 쓴다.

## 관계
- [[GPT]]는 이 구조에서 디코더만 떼어 쓴 자기회귀 변형이다.
- [[Mamba]]는 Attention의 O(n²) 비용을 문제 삼아 상태공간 모델로 도전한다.

## 출처
- [[Attention Is All You Need]]
```

---

## 4. 표제어 · 파일명 · 링크 · dedup

### 4.1 표제어(title)

- **표제어 = 그 분야 1차 문헌의 표준 용어.**
  - AI·반도체·물리·자동화 등 기술/학술 개념 → **영어** (예: `Transformer`, `Attention`, `HBM`, `Reflexivity`).
  - 한국어가 표준이거나 정착된 영어 용어가 없는 개념 → **한국어** (예: `여백의 미`, `한(恨)`).
  - 고유명사(인물·제품·작품) → **원어** 표기.
- `title`(frontmatter) = H1 = 파일명, **셋은 항상 일치**한다.
- 본문 산문은 한국어로 쓴다. 영어 표제어는 한국어 문장 안에 그대로 녹인다(예: "Attention만으로 시퀀스를 처리한다") — 한국어 기술 글쓰기의 자연스러운 방식이다.

### 4.2 aliases

- 한·영 대응어, 약어, 흔한 변형 표기를 모두 `aliases`에 넣어 **양방향 검색·자동완성·alias 링크**를 보장한다.
  - 예: `title: Transformer` → `aliases: [트랜스포머, 트랜스포머 모델]`
  - 예: `title: HBM` → `aliases: [High Bandwidth Memory, 고대역폭 메모리]`

### 4.3 파일명

- 파일명 = 표제어 + `.md` (예: `Transformer.md`, `여백의 미.md`).
- `concepts/` 아래 **평면 배치**(하위 폴더 없음). 도메인 구분은 frontmatter `domain`이 담당한다.
- 파일시스템·Obsidian 안전 문자만 사용한다. 공백은 허용하되 `:` `/` `\` 등 금지 문자는 피한다.

### 4.4 링크

- 본문에서 다른 개념을 **처음 의미 있게 언급할 때** `[[표제어]]`로 링크한다(매 등장마다 반복 링크하지 않는다).
- 일반 단어가 아니라 **개념**만 링크한다.
- alias로도 링크가 연결된다(`[[트랜스포머]]` → `Transformer`). 한국어 표시가 문장 흐름상 꼭 필요하면 별칭 표시 `[[Transformer|트랜스포머]]`를 쓸 수 있으나, 보통은 영어 표제어를 그대로 쓰는 편이 깔끔하다.

### 4.5 dedup (중복 방지) — 핵심 규칙

- **파일명(정규화된 표제어)이 개념의 유일 키다.** 새 개념을 적기 전 반드시 기존 노트·`index.md`·기존 `aliases`를 확인한다.
- 같은 개념이 변형 표기로 재등장하면 **새 파일을 만들지 않고** 기존 노트에 내용·링크를 통합하고, 변형 표기를 `aliases`에 추가한다.
- 표제어 정규화: 대소문자·복수형·약어를 분야 표준형으로 통일한다. 약어와 정식 명칭 중 분야에서 더 통용되는 쪽을 표제어로, 나머지를 alias로 둔다(예: `HBM`이 표제어, `High Bandwidth Memory`는 alias).
- 한 노트가 둘 이상의 독립 개념을 설명하기 시작하면 쪼갠다(원자성, §2). 반대로 한 개념이 여러 파편으로 흩어졌으면 하나로 병합한다.

---

## 5. 소스 노트

소스 노트(`wiki/sources/`)는 중요한 소스(논문·대화·글·코드)마다 만드는 **얇은 포인터** — 출처 고정 + 진입점이다. **지식 자체는 개념 노트가 단일 진실 소스(SoT)다.** 소스 노트는 그걸 다시 요약하지 않고, (1) 서지정보, (2) 핵심 내용 요약, (3) 이 소스가 생성/갱신한 개념 노트 링크만 담는다. 가벼운 자료는 소스 노트 없이 `log.md`와 개념 노트 인용으로만 처리한다.

### 5.1 템플릿 (논문)

논문(`source_type: paper`)은 `## 핵심 내용`을 **문제 → 방법 → 결론 → 시사점** 4개 소섹션으로 구조화한다. 각 소섹션은 1~3문장 산문으로 쓴다(불릿 나열 금지). 이 구조가 "왜 읽었고 무엇을 얻었는가"를 빠르게 파악하게 한다.

```markdown
---
type: source
title: Attention Is All You Need
source_type: paper          # paper | conversation | article | code
authors: [Vaswani et al.]
year: 2017
source_ref: raw/papers/attention-is-all-you-need.pdf
domain: [ai]
tags: [트랜스포머, 어텐션]
created: 2026-06-27
updated: 2026-06-27
concepts: ["[[Transformer]]", "[[Attention]]", "[[Multi-Head Attention]]"]
---
# Attention Is All You Need

> Vaswani et al. (2017). Transformer를 처음 제안한 논문.

## 핵심 내용

### 문제
RNN·LSTM은 시퀀스를 순차 처리해 병렬화가 불가능하고, 장거리 의존성이 소실된다.

### 방법
순환과 합성곱을 완전히 제거하고 Self-Attention만으로 인코더-디코더를 구성한다. Multi-Head Attention으로 여러 표현 부분공간을 병렬 포착하고, Positional Encoding으로 순서 정보를 주입한다.

### 결론
WMT 영→독 번역에서 당시 SOTA를 BLEU 2점 초과 달성하면서 훈련 비용은 대폭 절감했다.

### 시사점
Transformer가 NLP의 지배적 아키텍처가 되는 기반이 됐다. Attention의 O(n²) 비용은 긴 시퀀스에서 병목이 되어 이후 효율화 연구([[Mamba]] 등)를 촉발했다.

## 갱신한 개념
- [[Transformer]] (신규) · [[Attention]] (보강) · [[Multi-Head Attention]] (신규)

## 메모
- [[Mamba]]와 효율성 비교 필요.
```

### 5.2 source_type별 변형 필드 및 본문 구조

- **paper**: `authors`, `year`, `source_ref`(PDF 경로), `url`(선택). 본문은 `## 핵심 내용` (문제/방법/결론/시사점 4개 소섹션).
- **conversation**: `agent`(claude|gemini|codex), `date`, `source_ref`(raw/conversations/ 경로). `authors`/`year` 생략. 본문은 `## 핵심 takeaway` (불릿, 주장과 확인된 사실 구분).
- **article**: `author`(선택), `url`, `source_ref`(raw/articles/ 경로). 본문은 `## 핵심 takeaway` (불릿).
- **code**: `repo`, `commit`/`range`, `source_ref`(raw/code-notes/ 경로). 본문은 `## 핵심 takeaway` (불릿).

### 5.3 규칙

1. **중복 금지**: 지식 설명은 개념 노트에. 소스 노트는 요약·링크·메모만.
2. **양방향 링크**: 소스 노트의 `concepts:`와 개념 노트의 `sources:`가 서로를 가리키게 유지한다.
3. 소스 노트는 `## 갱신한 개념`에 (신규)/(보강) 표시를 달아, 그 소스가 위키에 무엇을 더했는지 한눈에 보이게 한다.

---

## 6. MOC (Map of Content)

MOC(`wiki/moc/`)는 도메인별 지도이자 항해 레이어다. 원자적 노트(§2)는 "전체 그림"이 없으므로, MOC가 **읽는 순서·위계·서사**를 제공한다. 구성은 **손으로 엮은 큐레이션 + Dataview 자동 목록**의 조합이다.

### 6.1 템플릿

```markdown
---
type: moc
title: AI — MOC
domain: [ai]
created: 2026-06-27
updated: 2026-06-27
---
# AI — MOC

이 분야의 지도. 핵심 개념을 읽는 순서로 엮고, 아래 Dataview가 전체를 자동 목록화한다.

## 읽는 길 (핵심 줄기)
- 기초: [[Attention]] → [[Transformer]] → [[GPT]]
- 효율화 경쟁: [[Transformer]] ↔ [[Mamba]]
- 학습 패러다임: [[Self-Supervised Learning]] → [[Scaling Laws]]

## 전체 개념 (자동)
​```dataview
TABLE updated, tags
FROM "wiki/concepts"
WHERE contains(domain, "ai")
SORT updated DESC
​```

## 최근 갱신 (자동)
​```dataview
LIST
FROM "wiki/concepts"
WHERE contains(domain, "ai")
SORT updated DESC
LIMIT 10
​```
```
> 위 dataview 코드블록의 백틱은 실제 파일에서 일반 ```` ``` ````(앞에 영문자 `dataview`)로 쓴다.

### 6.2 규칙

1. **도메인당 MOC 1개.** 초기 6개: AI, 반도체(Semiconductor), 자동화(Automation), 물리(Physics), 예술(Art), 헬스케어(Healthcare). 관심사가 바뀌면 MOC를 추가/통합한다.
2. **`## 읽는 길`은 손으로 엮는다** — 원자 노트엔 없는 위계·순서·서사. 새 개념을 ingest할 때 핵심 줄기에 해당하면 여기에 끼워 넣는다.
3. **Dataview 블록은 frontmatter `domain`으로 자동 목록화** — 전체 개념 + 최근 갱신. 유지보수 0.
4. Dataview는 Obsidian 플러그인에서만 렌더된다. 다른 도구(Codex/Gemini)에선 코드블록으로 남지만 무해하다.
5. MOC 자체도 노드다 — 개념 노트에서 도메인 MOC로 `[[AI — MOC]]`를 링크해도 좋다(허브 형성).

---

## 7. index.md 와 log.md

`wiki/` 루트의 두 특수 파일이 위키 항해와 이력을 담당한다.

### 7.1 index.md — 콘텐츠 카탈로그

전체 페이지를 `[[링크]] — 한 줄 요약`으로 나열한 **머티리얼라이즈드(실제 텍스트) 카탈로그**다. **Dataview를 쓰지 않는다** — 에이전트(Claude/Codex/Gemini)가 질의 시 이 파일을 raw 텍스트로 읽고 관련 페이지를 찾기 때문이다(임베딩 RAG 대체). LLM이 **ingest마다 갱신**한다.

```markdown
# Index

> 위키 전체 카탈로그. 각 페이지 = [[링크]] — 한 줄 요약. ingest마다 갱신.
> 도메인 지도는 [[AI — MOC]] · [[Semiconductor — MOC]] · … 참고.

## 개념 — AI
- [[Transformer]] — Attention만으로 시퀀스를 처리하는 신경망 구조
- [[Attention]] — 토큰 간 직접 참조 메커니즘

## 개념 — 반도체
- [[HBM]] — 적층·광대역폭 메모리

## 소스
- [[Attention Is All You Need]] — Vaswani+ 2017, Transformer 제안
```

- **그룹**: `개념 — <도메인>`별로 묶고, 마지막에 `소스` 그룹. (MOC는 상단 안내 줄에 링크.)
- **한 줄 요약**은 개념 노트의 리드 정의(blockquote)에서 따온다(단일 출처).
- 한 개념이 여러 도메인이면 주 도메인 그룹에만 한 번 넣는다.

### 7.2 log.md — 시간순 이력

무슨 일이 언제 있었는지 **append-only**로 기록한다. 각 항목은 일관 접두사로 시작해 unix 도구로 파싱 가능하게 한다: `grep "^## \[" log.md | tail -5`.

```markdown
# Log

## [2026-06-27] ingest | Attention Is All You Need
- 신규: [[Transformer]], [[Attention]], [[Multi-Head Attention]]
- 보강: [[RNN]]
- source: [[Attention Is All You Need]]

## [2026-06-27] query | 트랜스포머 vs Mamba 효율성
- 답변을 [[Transformer vs Mamba]] 비교 노트로 파일링.

## [2026-06-28] lint | 주간 점검
- 고아: [[Positional Encoding]] (인바운드 0) → [[Transformer]]에서 링크 추가
- 모순 없음.
```

- **접두사 형식**: `## [YYYY-MM-DD] <op> | <제목>`, `op ∈ {ingest, query, lint}`.
- 본문은 무엇이 신규/보강/파일링됐는지 짧게. 길게 쓰지 않는다(지식은 노트에).

---

## 8. 수집(Ingest) 워크플로

새 소스를 위키에 통합하는 절차다. **기본은 대화형으로 한 건씩** 처리한다(품질·통제 우선). 사용자가 지시하면 배치 처리도 가능하다.

### 8.1 공통 흐름

1. 소스를 `raw/<타입>/`에 넣는다(LLM은 `raw/`를 수정하지 않는다, §1).
2. LLM이 소스를 읽는다(PDF는 필요 시 텍스트 변환, §11).
3. **사용자와 핵심 takeaway를 논의**한다 — 사용자가 강조점·관점을 지시한다.
4. 개념 노트를 생성/갱신한다 — **dedup을 먼저 확인**(§4.5)하고, 자기충족적 산문으로 쓴다(§3).
5. 중요한 소스면 **얇은 소스 노트**(§5)를 만들고 개념 노트와 양방향 링크한다.
6. 관계 필드·`## 관계`·해당 도메인 MOC의 `읽는 길`을 갱신한다.
7. **`index.md`를 갱신**하고 **`log.md`에 append**한다: `## [YYYY-MM-DD] ingest | <제목>`.

> 단일 소스가 개념 노트 여러 개를 건드릴 수 있다(신규 생성 + 기존 보강). 그게 정상이다.

### 8.2 소스 타입별 차이

- **논문** (`raw/papers/`): PDF → (필요 시 변환) → 읽기. 소스 노트 `source_type: paper`(`authors`/`year`).
- **LLM 대화** (`raw/conversations/`, **현재 수동**): Claude/Gemini/Codex 대화를 붙여넣기/export 해서 넣는다 → 개념·관계를 추출해 개념 노트로. 소스 노트 `source_type: conversation`(`agent`/`date`). 대화는 한쪽이 LLM이므로, *주장*과 *확인된 사실*을 구분해 기록한다. 자동 추출 파이프라인은 `docs/automation-spec.md`로 분리(향후).
- **코드/git** (`raw/code-notes/`): diff·`git log`·코드 조각을 넣거나 경로를 지정한다 → 설계 결정·패턴·교훈을 프로젝트 노트(또는 개념 노트)로 요약한다. 소스 노트 `source_type: code`(`repo`/`commit`). 코드 자체가 아니라 *그 코드가 체현한 개념*을 위키화한다.

### 8.3 규칙

1. **dedup 우선**(§4.5): 노트를 만들기 전 기존 노트·`index.md`·`aliases`를 확인한다.
2. **raw 불변**: 원본은 읽기만. 정리·해석은 `wiki/`에만.
3. 매 ingest는 반드시 `index.md` 갱신 + `log.md` 항목으로 끝낸다(추적성).

---

## 9. Query (질의)

사용자가 위키에 질문하면:

1. **`index.md`를 먼저 읽어** 관련 노트를 찾는다(임베딩 RAG 대신, §7.1).
2. 관련 노트를 읽고 **인용과 함께 종합 답변**한다. 답변 형식은 질문에 맞춰: 마크다운 / 비교표 / (향후) 차트·슬라이드.
3. **되먹임(file back)**: 답변이 비교·분석·새로 발견한 연결처럼 가치가 있으면, LLM이 **"이걸 `[[…]]` 노트로 파일링할까요?"라고 제안**하고 사용자가 확인하면 저장한다(개념/합성 노트로). 저장 시 `index.md`·`log.md`(`## [날짜] query | …`)도 갱신한다. → 탐색이 ingest처럼 복리로 쌓인다.

## 10. Lint (건강검진)

요청 시(또는 주기적으로) 위키를 점검한다:

- **모순**: 노트 간 상충하는 주장.
- **낡은 주장**: 새 소스가 갱신했어야 할 옛 내용.
- **고아 노트**: 인바운드 링크가 0인 노트 → 적절한 곳에서 링크 추가.
- **누락 개념**: 여러 노트가 언급하지만 자기 노트가 없는 개념 → 생성 제안.
- **누락 교차링크**: 연결돼야 할 노트끼리 안 이어진 경우.
- **데이터 공백**: 웹 검색으로 메울 수 있는 빈틈.

결과는 `log.md`에 `## [YYYY-MM-DD] lint | <요약>`으로 기록하고, 후속 질문·소스를 제안한다.

## 11. 도구별 차이

위키는 도구 중립이지만, 에이전트 능력차는 이 가이드로 흡수한다.

- **PDF**: Claude Code는 PDF를 네이티브로 읽는다. Codex/Gemini는 텍스트 추출(예: `pdftotext`) 후 ingest한다. 변환 텍스트는 `raw/papers/`에 함께 둔다.
- **Dataview**: Obsidian 플러그인에서만 렌더된다. 따라서 **MOC에만** 쓰고(§6), 에이전트가 읽어야 하는 `index.md`엔 쓰지 않는다(§7.1).
- **이미지 및 시각 자료**:
  - **시각화 원칙**: 복잡한 메커니즘, 아키텍처, 데이터 흐름은 **Mermaid 텍스트 다이어그램**(` ```mermaid `)을 우선 활용하여 개념 및 소스 노트에 직접 작성한다(LLM이 수정·리팩터링 가능).
  - **이미지 파일 관리**: 논문 차트, 외부 시각 자료, 생성된 개념 도해 등 파일 형태의 이미지는 원본 불변 원칙에 따라 `raw/images/` 폴더에 보관하고, 마크다운 이미지 링크(`![설명](path)`)로 첨부한다.
- **검색**: 초기엔 `index.md` 스캔으로 충분하다. 규모가 커지면 별도 검색 도구(qmd 등)를 도입하되, 그때 이 가이드에 추가한다.

---

## 12. 빠른 체크리스트 (에이전트용)

**Ingest 시**: raw 확인 → 읽기 → takeaway 논의 → **dedup 확인** → 개념 노트(자기충족적 산문) → 소스 노트(얇게, 양방향 링크) → 관계·MOC 갱신 → **index.md + log.md**.

**노트 작성 시**: 표제어=분야 표준 용어(§4) · 리드 정의(blockquote) · 왜/어떻게(§3.1) · 개념은 `[[링크]]` · `## 관계` · `## 출처` · `origin` 표기(ingest/query 이벤트로 생성/보강 시 `commissioned`, 그 외 `background`).

**항상**: raw 불변 · 파일명=제목=링크 일치 · 한 노트 한 개념(넘치면 분할).
