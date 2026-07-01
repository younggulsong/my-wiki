# 🧠 my-wiki

> A personal knowledge base that an LLM writes and maintains. Every idea lives in its own small note — one concept, explained in plain prose and linked to the ideas around it — and together they form a graph you can wander through by association.
>
> LLM이 직접 쓰고 가꾸는 개인 지식 베이스. 개념 하나는 작은 노트 하나에 담기고 — 평이한 산문으로 설명하고 주변 개념과 링크로 잇는다 — 그 노트들이 모여 연상으로 거닐 수 있는 지식 그래프가 된다.

![Knowledge graph of the wiki: three linked clusters — Semiconductor, AI, and Art](assets/knowledge-graph.png)

<p>
  <img alt="notes" src="https://img.shields.io/badge/concept_notes-224-2ea44f">
  <img alt="domains" src="https://img.shields.io/badge/domains-AI_·_Art_·_Semiconductor-blue">
  <img alt="format" src="https://img.shields.io/badge/format-Obsidian_compatible-7c3aed">
  <img alt="maintainer" src="https://img.shields.io/badge/written_by-Claude_Code-d97706">
</p>

**🌐 Browse it online → [younggulsong.github.io/my-wiki](https://younggulsong.github.io/my-wiki)** — interactive graph, backlinks, and full-text search.

**🌐 웹에서 보기 → [younggulsong.github.io/my-wiki](https://younggulsong.github.io/my-wiki)** — 인터랙티브 그래프·백링크·전문 검색.

---

## What it is · 무엇인가

Most note apps end up as a graveyard of clippings. This one aims for the opposite: a living **knowledge graph**, built one atomic note at a time. Each note covers a single concept, opens with a one-line definition, explains it well enough to stand on its own, and links out to the neighboring ideas that give it context. Start from any node and follow the links wherever they lead.

What makes it unusual is that an **LLM does the writing and the upkeep**. The model isn't a search box here — it works like a librarian. Hand it a source (a paper, an article, a conversation, some code) and it breaks the material into atomic concepts, checks them against what's already in the vault to avoid duplicates, writes each note to a fixed template, and updates the master index and changelog in the same pass. The rules that keep all of this consistent and repeatable live in a single file, [`WIKI_GUIDE.md`](WIKI_GUIDE.md).

> 대부분의 노트 앱은 결국 스크랩 무덤이 된다. 이 위키는 정반대를 지향한다 — 원자적 노트를 하나씩 쌓아 올린, 살아 있는 **지식 그래프**다. 각 노트는 개념 하나만 다루고, 한 줄 정의로 시작해, 홀로 읽어도 이해되도록 설명한 뒤, 맥락을 주는 이웃 개념으로 링크를 뻗는다. 어느 노드에서 출발하든 링크를 따라 원하는 곳까지 옮겨 다닐 수 있다.
>
> 특이한 점은 **쓰고 관리하는 주체가 LLM**이라는 것이다. 여기서 모델은 검색창이 아니라 사서처럼 일한다. 소스(논문·글·대화·코드)를 건네면 내용을 원자적 개념으로 쪼개고, 이미 있는 노트와 대조해 중복을 피하고, 정해진 템플릿으로 각 노트를 쓴 다음, 같은 작업에서 전체 색인과 변경 로그까지 갱신한다. 이 모든 걸 일관되고 재현 가능하게 붙잡아 두는 규칙은 [`WIKI_GUIDE.md`](WIKI_GUIDE.md) 한 파일에 모여 있다.

## How it works · 작동 방식

```
  source                Claude Code  (follows WIKI_GUIDE.md)             wiki/
 ┌────────┐   ingest    ┌───────────────────────────────────┐         ┌──────────────┐
 │ paper  │ ─────────▶  │ 1. break into atomic concepts     │  ─────▶ │ concepts/*.md │
 │ article│             │ 2. dedup against existing notes   │         │ moc/*.md      │
 │ chat   │             │ 3. write self-contained prose     │         │ index.md      │
 │ code   │             │ 4. cross-link with [[wikilinks]]  │         │ log.md        │
 └────────┘             │ 5. update index + changelog       │         └──────────────┘
                        └───────────────────────────────────┘
```

Every ingest is one clean, auditable step: new concepts are written to spec, existing ones are reinforced rather than duplicated, and both the catalog ([`wiki/index.md`](wiki/index.md)) and the dated changelog ([`wiki/log.md`](wiki/log.md)) are brought up to date in the same commit.

> 한 번의 ingest는 깔끔하고 추적 가능한 한 단계다. 새 개념은 규격대로 쓰고, 기존 개념은 복제 대신 보강하며, 카탈로그([`wiki/index.md`](wiki/index.md))와 날짜별 변경 로그([`wiki/log.md`](wiki/log.md))를 같은 커밋에서 최신으로 맞춘다.

## Domains · 도메인

| Domain | Notes | What's inside |
|---|---:|---|
| **AI** | 135 | Transformers & attention, model families, training paradigms, **causal inference**, **graph AI / GraphRAG**, statistics & tabular ML (TabPFN), explainability, agentic AI |
| **Art** | 55 | Aesthetics (beauty, the sublime, mimesis, taste), movements, artists, landmark works |
| **Semiconductor** | 34 | Device scaling (FinFET → CFET), advanced patterning (EUV, ALD/ALE), next-gen memory (HBM, 3D DRAM/NAND), advanced packaging (CoWoS) |
| Healthcare · Physics · Automation | — | Early stubs, grown as new sources come in |

Each domain has a **Map of Content (MOC)** — a hand-curated reading path through its key notes:
[AI](wiki/moc/AI%20%E2%80%94%20MOC.md) · [Art](wiki/moc/Art%20%E2%80%94%20MOC.md) · [Semiconductor](wiki/moc/Semiconductor%20%E2%80%94%20MOC.md) · [Healthcare](wiki/moc/Healthcare%20%E2%80%94%20MOC.md) · [Physics](wiki/moc/Physics%20%E2%80%94%20MOC.md) · [Automation](wiki/moc/Automation%20%E2%80%94%20MOC.md)

> 도메인마다 **MOC(Map of Content)** 가 있다 — 핵심 노트를 읽는 순서로 엮은 큐레이션 경로다.

## Repository layout · 저장소 구조

```
wiki/
├── concepts/      224 atomic notes — one concept each
├── moc/           6 Maps of Content — a reading path per domain
├── sources/       provenance notes for the papers/articles ingested
├── index.md       the full catalog — every note as [[link]] + a one-line summary
└── log.md         a dated changelog of every ingest, lint, and query
WIKI_GUIDE.md      the single source of truth for structure and workflow
docs/              the design specs and conventions behind the system
CLAUDE.md          the house rules the LLM follows when working here
```

## Principles · 원칙

- **Atomic and evergreen** — one concept per note, refined over time instead of dumped and forgotten. / 노트당 개념 하나, 버리지 않고 계속 다듬는다.
- **Self-contained** — each note reads on its own; no "see the paper for the rest." / 각 노트는 홀로 읽힌다.
- **English headwords** — the field-standard term is the title, so notes stay easy to dedup and link across domains. / 표제어는 분야 표준 영어 용어.
- **Links are the payoff** — one idea (say, a feedback loop) reused across control systems, physics, and AI. / 분야를 가로지르는 연결이 핵심 가치.
- **One source of truth** — every rule lives in `WIKI_GUIDE.md`; the wiki is reproducible from it. / 모든 규칙은 `WIKI_GUIDE.md`에.

## Reading it · 읽는 법

The notes use `[[wikilink]]` syntax and are **[Obsidian](https://obsidian.md)-ready** — open the repo as a vault for the interactive graph and backlinks. On GitHub, start from [`wiki/index.md`](wiki/index.md) or any of the domain MOCs above and follow the links.

> 노트는 `[[위키링크]]` 문법을 쓰며 **[Obsidian](https://obsidian.md)에서 바로 열린다** — 저장소를 볼트로 열면 인터랙티브 그래프와 백링크를 쓸 수 있다. GitHub에서는 [`wiki/index.md`](wiki/index.md)나 위 도메인 MOC부터 링크를 따라가면 된다.

## Credits · 크레딧

The pattern behind this wiki — an LLM that **incrementally builds and maintains** a persistent, interlinked knowledge base, instead of re-deriving everything from raw documents via RAG — comes from Andrej Karpathy's **[LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)** idea file. This repo is one personal instantiation of that idea.

> 이 위키의 바탕이 된 패턴 — RAG로 매번 원본에서 답을 다시 만들지 않고, LLM이 상호링크된 지식 베이스를 **점진적으로 쌓고 유지**한다는 아이디어 — 은 Andrej Karpathy의 **[LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)** 아이디어 파일에서 왔다. 이 저장소는 그 아이디어를 개인용으로 구체화한 하나의 사례다.

## License · 라이선스

The notes and text are licensed under [**CC BY 4.0**](LICENSE) — share and adapt freely, just credit the source.

> 노트와 본문은 [**CC BY 4.0**](LICENSE)을 따른다 — 출처만 밝히면 자유롭게 공유·수정할 수 있다.

---

<sub>Curated by a human, written by an LLM. · 사람이 큐레이션하고, LLM이 쓴다.</sub>
