# 🧠 my-wiki

> **An LLM-maintained personal knowledge base.** Atomic [Evergreen notes](https://maggieappleton.com/evergreen-notes) — each one concept, written as self-contained prose and cross-linked into a graph — authored and maintained by [Claude Code](https://claude.com/claude-code) under a strict, version-controlled authoring guide.
>
> **LLM이 직접 작성·유지하는 개인 지식 위키.** 하나의 개념 = 하나의 원자적 노트(Evergreen), 자기충족적 산문으로 서술하고 서로 링크해 지식 그래프를 이룬다. 저술 규칙 전체를 버전 관리되는 단일 가이드로 고정하고, 모든 갱신을 [Claude Code](https://claude.com/claude-code)가 수행한다.

<p>
  <img alt="notes" src="https://img.shields.io/badge/concept_notes-224-2ea44f">
  <img alt="domains" src="https://img.shields.io/badge/domains-AI_·_Art_·_Semiconductor-blue">
  <img alt="format" src="https://img.shields.io/badge/format-Obsidian_compatible-7c3aed">
  <img alt="maintainer" src="https://img.shields.io/badge/maintained_by-Claude_Code-d97706">
</p>

---

## What is this? · 이게 뭔가요?

This is not a blog or a set of documents. It is a **knowledge graph** grown one atomic note at a time. Every note captures a *single* concept, states its essence in one line, explains it in prose that stands on its own, and links to the neighboring ideas that give it meaning. The result is a densely connected web you can enter from any node and traverse by association.

The distinguishing feature is **who maintains it**: an LLM does. Rather than treating the model as a search box, this repo treats it as a *librarian* — it ingests a source (a paper, an article, a conversation, some code), decomposes it into atomic concepts, deduplicates against what already exists, writes each note to a fixed spec, and updates the global index and changelog. The rules that make this reproducible live in [`WIKI_GUIDE.md`](WIKI_GUIDE.md) — the single source of truth.

> 블로그도, 문서 모음도 아니다. **원자적 노트를 한 번에 하나씩 키워 만든 지식 그래프**다. 각 노트는 하나의 개념만 담고, 핵심을 한 줄로 규정하며, 홀로 읽어도 이해되는 산문으로 설명하고, 의미를 부여하는 이웃 개념으로 링크한다. 어느 노드로 들어와도 연상으로 그래프를 탐색할 수 있다.
>
> 핵심 차별점은 **유지 주체가 LLM**이라는 것. 모델을 검색창이 아니라 *사서*로 쓴다 — 소스(논문·글·대화·코드)를 받아 원자적 개념으로 분해하고, 기존 노트와 중복 제거한 뒤, 고정된 규격으로 각 노트를 쓰고, 전역 색인과 변경 로그를 갱신한다. 이 과정을 재현 가능하게 만드는 규칙은 [`WIKI_GUIDE.md`](WIKI_GUIDE.md)에 단일 진실 소스로 존재한다.

## How it works · 작동 방식

```
  source                 Claude Code (per WIKI_GUIDE.md)                wiki/
 ┌────────┐    ingest    ┌──────────────────────────────┐            ┌──────────────┐
 │ paper  │ ──────────▶  │ 1. decompose → atomic concepts│  ────────▶ │ concepts/*.md │
 │ article│              │ 2. dedup against existing notes│           │ moc/*.md      │
 │ chat   │              │ 3. write self-contained prose │            │ index.md      │
 │ code   │              │ 4. cross-link [[wikilinks]]   │            │ log.md        │
 └────────┘              │ 5. update index + changelog   │            └──────────────┘
                         └──────────────────────────────┘
```

Every ingest is atomic and auditable: new concepts are written to spec, existing ones are reinforced (never duplicated), and both [`wiki/index.md`](wiki/index.md) (the full catalog) and [`wiki/log.md`](wiki/log.md) (the dated changelog) are updated in the same pass.

> 모든 ingest는 원자적이고 감사 가능하다. 신규 개념은 규격대로 작성하고, 기존 개념은 중복 없이 보강하며, 같은 작업에서 [`wiki/index.md`](wiki/index.md)(전체 카탈로그)와 [`wiki/log.md`](wiki/log.md)(날짜별 변경 로그)를 함께 갱신한다.

## Domains · 도메인

| Domain | Notes | Coverage |
|---|---:|---|
| **AI** | 135 | Transformers & attention, model families, training paradigms, **causal inference**, **graph AI / GraphRAG**, statistics & tabular ML (TabPFN), explainability, agentic AI |
| **Art** | 55 | Aesthetics (beauty, the sublime, mimesis, taste), movements, artists, landmark artworks |
| **Semiconductor** | 34 | Device scaling (FinFET → CFET), advanced patterning (EUV, ALD/ALE), next-gen memory (HBM, 3D DRAM/NAND), advanced packaging (CoWoS) |
| Healthcare · Physics · Automation | — | Emerging map-of-content stubs, grown as sources arrive |

Each domain has a **Map of Content (MOC)** — a curated reading path through its key notes:
[AI](wiki/moc/AI%20%E2%80%94%20MOC.md) · [Art](wiki/moc/Art%20%E2%80%94%20MOC.md) · [Semiconductor](wiki/moc/Semiconductor%20%E2%80%94%20MOC.md) · [Healthcare](wiki/moc/Healthcare%20%E2%80%94%20MOC.md) · [Physics](wiki/moc/Physics%20%E2%80%94%20MOC.md) · [Automation](wiki/moc/Automation%20%E2%80%94%20MOC.md)

## Repository structure · 저장소 구조

```
wiki/
├── concepts/      224 atomic concept notes (one concept each)
├── moc/           6 Maps of Content (curated reading paths per domain)
├── sources/       provenance notes for ingested papers/articles
├── index.md       full catalog — every note as [[link]] — one-line summary
└── log.md         dated changelog of every ingest / lint / query
WIKI_GUIDE.md      the single source of truth for structure & workflow
docs/              design specs and conventions behind the system
CLAUDE.md          instructions the LLM follows when working here
```

## Design principles · 설계 원칙

- **Atomic & Evergreen** — one concept per note; notes are refined over time, never dumped and forgotten. / 노트당 개념 하나, 시간이 지나며 다듬는다.
- **Self-contained prose** — each note reads on its own, no "see the paper for details." / 각 노트는 홀로 읽힌다.
- **English headwords** — the field-standard term is the title, so notes stay dedup-able and linkable across domains. / 표제어는 분야 표준 영어 용어.
- **Cross-domain links are the value** — one idea (e.g. a feedback loop) reused across control systems, physics, and AI. / 분야를 가로지르는 연결이 핵심 가치.
- **Single source of truth** — all rules live in `WIKI_GUIDE.md`; the wiki is reproducible from it. / 모든 규칙은 `WIKI_GUIDE.md`에.

## Reading it · 읽는 법

The notes use `[[wikilink]]` syntax and are **[Obsidian](https://obsidian.md)-compatible** — open the repo as a vault to get the interactive graph view and backlinks. On GitHub, start from [`wiki/index.md`](wiki/index.md) or any domain MOC above and follow the links.

> 노트는 `[[위키링크]]` 문법을 쓰며 **[Obsidian](https://obsidian.md) 호환**이다 — 저장소를 볼트로 열면 그래프 뷰와 백링크를 쓸 수 있다. GitHub에서는 [`wiki/index.md`](wiki/index.md)나 위 도메인 MOC부터 링크를 따라가면 된다.

## License · 라이선스

Content is licensed under [**CC BY 4.0**](LICENSE) — free to share and adapt with attribution.

> 콘텐츠는 [**CC BY 4.0**](LICENSE)을 따른다 — 출처를 밝히면 자유롭게 공유·수정할 수 있다.

---

<sub>Authored and maintained by an LLM · 사람이 큐레이션하고 LLM이 저술한다.</sub>
