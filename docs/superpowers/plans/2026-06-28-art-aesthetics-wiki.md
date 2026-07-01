# Art Wiki — Aesthetics 섹션 구현 플랜

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 미학(Aesthetics) 허브 노트 1개 + 핵심 범주 노트 4개를 작성하고, Art — MOC·index.md·log.md를 갱신해 Art 도메인의 첫 실질 콘텐츠를 완성한다.

**Architecture:** 허브-스포크 구조. `Aesthetics.md`가 역사 흐름을 압축하고 나머지 4개 노트(`Mimesis`, `Beauty`, `Sublime`, `Taste`)로 링크를 발산한다. 각 노트는 WIKI_GUIDE §3.2 템플릿 + art 전용 `## 개인 메모` 섹션을 따른다.

**Tech Stack:** Markdown, Obsidian frontmatter (YAML), Obsidian Wikilinks `[[…]]`

## Global Constraints

- 파일명 = `title` frontmatter = H1 헤더 (셋 일치 필수, WIKI_GUIDE §4.1)
- `domain: [art]`, `origin: background` (1차 소스 미확보 상태)
- 본문 산문은 한국어, 표제어는 영어 (분야 표준)
- 리드 정의(blockquote) 필수, `## 관계`, `## 개인 메모`, `## 출처` 필수
- `wiki/concepts/` 아래 평면 배치 (하위 폴더 없음)
- 1차 소스 없으므로 `## 출처`에 인라인 참고문헌(저자·연도) 형식 사용
- dedup: 신규 파일이므로 충돌 없음 (확인 완료)

---

### Task 1: Aesthetics.md — 허브 노트

**Files:**
- Create: `wiki/concepts/Aesthetics.md`

- [ ] **Step 1: 파일 작성**

```markdown
---
type: concept
title: Aesthetics
aliases: [미학, 미학(美學)]
domain: [art]
tags: [미학, 철학]
origin: background
created: 2026-06-28
updated: 2026-06-28
relates_to: ["[[Mimesis]]", "[[Beauty]]", "[[Sublime]]", "[[Taste]]"]
---
# Aesthetics

> 아름다움·예술·감각 경험에 대한 철학적 탐구. "무엇이 아름다운가", "예술이란 무엇인가", "미적 판단은 어떻게 정당화되는가"를 묻는다.

미학(Aesthetics)은 18세기 독일 철학자 바움가르텐(Baumgarten)이 'aesthetica'라는 이름으로 감각 인식론의 한 분과로 정초했으나, 그 질문은 고대 그리스까지 소급한다. 플라톤은 예술이 이데아의 모방의 모방이라며 비판적이었고, 아리스토텔레스는 [[Mimesis]](모방)을 인간의 본성으로 보아 예술을 복권했다. 두 입장의 긴장은 이후 미학사의 기저를 이룬다.

근대 미학의 정점은 칸트(Kant)의 『판단력 비판』(1790)이다. 칸트는 "이것은 아름답다"는 판단이 주관적 감정에 기반하면서도 보편타당성을 요구한다는 역설을 분석했다 — 이것이 [[Taste]](취미판단) 이론이다. 칸트는 미(美, [[Beauty]])와 숭고(崇高, [[Sublime]])를 구분해, 미가 형식의 조화에서 오는 반면 숭고는 형식의 초과나 부재에서 오는 압도감이라고 보았다. 헤겔은 예술을 절대정신의 감각적 현현으로 위치시켰고, 20세기 분석미학은 "예술의 정의" 문제를 중심으로 전개됐다(제도론, 표현론, 형식론).

## 관계
- [[Mimesis]]는 예술의 본질을 모방으로 보는 고대 미학의 핵심 개념이다.
- [[Beauty]]와 [[Sublime]]은 칸트 미학의 두 축으로, 미적 경험의 서로 다른 양태를 가리킨다.
- [[Taste]]는 미적 판단의 논리적 구조를 분석하는 칸트 미학의 핵심 문제다.

## 개인 메모
<!-- 이 개념과 연결되는 개인 경험·작품·감상을 자유롭게 기록 -->

## 출처
- Baumgarten, A. G. (1750). *Aesthetica*.
- Kant, I. (1790). *Kritik der Urteilskraft* (판단력 비판).
- Tatarkiewicz, W. (1980). *A History of Six Ideas*. — 미학 개념사 개관.
```

- [ ] **Step 2: 구조 검증**

다음을 확인한다:
- 파일명 `Aesthetics.md` = `title: Aesthetics` = `# Aesthetics` (세 일치)
- blockquote 리드 정의 존재
- `## 관계`, `## 개인 메모`, `## 출처` 섹션 모두 존재
- `[[Mimesis]]`, `[[Beauty]]`, `[[Sublime]]`, `[[Taste]]` 링크 포함

- [ ] **Step 3: 커밋**

```bash
git add wiki/concepts/Aesthetics.md
git commit -m "feat(wiki/art): add Aesthetics hub note"
```

---

### Task 2: Mimesis.md — 모방론

**Files:**
- Create: `wiki/concepts/Mimesis.md`

- [ ] **Step 1: 파일 작성**

```markdown
---
type: concept
title: Mimesis
aliases: [모방론, 미메시스]
domain: [art]
tags: [미학, 플라톤, 아리스토텔레스]
origin: background
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[Aesthetics]]"]
relates_to: ["[[Beauty]]"]
---
# Mimesis

> 예술이 현실을 모방한다는 고대 그리스의 예술론. 플라톤은 이를 근거로 예술을 비판했고, 아리스토텔레스는 같은 개념으로 예술을 옹호했다.

플라톤에게 세계는 3층 구조다. 이데아(원형) → 현실 사물(이데아의 모방) → 예술(현실 사물의 모방). 예술가는 이데아에서 두 단계 떨어진 복사본을 만드는 것이기 때문에, 진리에서 가장 멀다. 나아가 예술은 이성이 아닌 감정을 자극해 영혼의 이성적 부분을 약화한다 — 그래서 플라톤은 『국가』에서 시인을 이상 국가에서 추방한다.

아리스토텔레스는 『시학』에서 플라톤의 결론을 뒤집었다. 모방은 인간의 본능이며, 모방을 통해 배우는 것이 인간의 본성이다. 비극은 연민과 공포를 불러일으키고 그것을 정화(카타르시스, catharsis)함으로써 감정을 오히려 교육한다. 예술이 이데아에서 멀다는 것도 부정했다 — 시는 실제 일어난 일이 아니라 "일어날 법한 일"을 그리므로 역사보다 더 보편적이고 철학적이다.

이 대립 — 예술은 진리를 흐리는가 vs 예술은 진리를 드러내는가 — 은 이후 미학사에서 반복 등장한다. 20세기 재현(representation) 이론, 픽션 이론, 진리론적 미학 모두 이 논쟁의 연장선에 있다.

## 관계
- [[Aesthetics]]는 Mimesis 논쟁을 포함하는 상위 철학 분과다.
- [[Beauty]]는 예술이 재현하는 대상의 성질로서, 모방론과 밀접하게 얽혀 있다.

## 개인 메모
<!-- 이 개념과 연결되는 개인 경험·작품·감상을 자유롭게 기록 -->

## 출처
- Plato. *Republic*, Book X. — 시인 추방론.
- Aristotle. *Poetics*, 기원전 335년경. — 카타르시스·모방의 복권.
- Halliwell, S. (2002). *The Aesthetics of Mimesis*. Princeton UP.
```

- [ ] **Step 2: 구조 검증**

다음을 확인한다:
- 파일명 `Mimesis.md` = `title: Mimesis` = `# Mimesis`
- blockquote 리드 정의 존재
- `[[Aesthetics]]` 링크 포함 (`builds_on` + `## 관계`)

- [ ] **Step 3: 커밋**

```bash
git add wiki/concepts/Mimesis.md
git commit -m "feat(wiki/art): add Mimesis concept note"
```

---

### Task 3: Beauty.md — 미(美)

**Files:**
- Create: `wiki/concepts/Beauty.md`

- [ ] **Step 1: 파일 작성**

```markdown
---
type: concept
title: Beauty
aliases: [미, 미(美), 아름다움]
domain: [art]
tags: [미학, 칸트]
origin: background
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[Aesthetics]]"]
relates_to: ["[[Sublime]]", "[[Taste]]", "[[Mimesis]]"]
---
# Beauty

> 감각적 형식의 조화에서 오는 미적 쾌감의 대상 또는 성질. 칸트는 이를 주관적 보편성과 무관심적 쾌로 분석했다.

미(美)에 대한 가장 오래된 입장은 객관주의다. 플라톤에게 미는 이데아 세계에 실재하는 객관적 형상이며, 아름다운 사물은 그 형상에 참여하는 정도만큼 아름답다. 중세에는 신의 완전성에서 흘러나오는 광채(claritas)가 미의 근거였다. 이 전통에서 미는 발견하는 것이지 창조하거나 판단하는 것이 아니다.

근대의 전환점은 칸트다. 칸트는 "이것은 아름답다"는 판단이 쾌감이라는 주관적 감정에 근거하지만, 동시에 모든 사람의 동의를 요구한다는 점에 주목했다 — "나에게 맛있다"와 달리 "이것은 아름답다"는 보편 동의를 요청하는 주장이다. 이 주관적 보편성이 [[Taste]] 이론의 핵심이다. 또한 칸트는 미적 쾌를 **무관심적 쾌(disinterested pleasure)**로 정의했다: 대상의 실용적 유용성이나 도덕적 선함과 무관하게, 순수하게 형식만을 바라볼 때 생기는 쾌감. 그래서 칸트에게 미는 "목적 없는 합목적성(purposiveness without purpose)" — 어떤 목적을 위해 만들어진 것이 아닌데 마치 목적을 위해 만들어진 것처럼 조화롭게 보이는 성질이다.

[[Sublime]](숭고)은 미와 대조적이다. 미가 형식의 조화와 한정성에서 오는 반면, 숭고는 형식을 초과하는 거대함이나 힘에서 온다.

## 관계
- [[Sublime]]은 미와 대조되는 미적 범주로, 형식의 조화 대신 형식의 초과에서 오는 경험이다.
- [[Taste]]는 "이것은 아름답다"는 판단의 논리적 구조를 분석하는 칸트의 이론이다.
- [[Aesthetics]]는 Beauty 개념을 포괄하는 상위 분과다.

## 개인 메모
<!-- 이 개념과 연결되는 개인 경험·작품·감상을 자유롭게 기록 -->

## 출처
- Kant, I. (1790). *Kritik der Urteilskraft*, §§1–22. — 미의 분석론.
- Plato. *Symposium*, *Phaedrus*. — 미의 이데아.
- Eco, U. (2004). *Storia della Bellezza*. — 미의 역사 개관.
```

- [ ] **Step 2: 구조 검증**

- 파일명 `Beauty.md` = `title: Beauty` = `# Beauty`
- `[[Sublime]]`, `[[Taste]]`, `[[Aesthetics]]` 링크 포함

- [ ] **Step 3: 커밋**

```bash
git add wiki/concepts/Beauty.md
git commit -m "feat(wiki/art): add Beauty concept note"
```

---

### Task 4: Sublime.md — 숭고

**Files:**
- Create: `wiki/concepts/Sublime.md`

- [ ] **Step 1: 파일 작성**

```markdown
---
type: concept
title: Sublime
aliases: [숭고, 숭고(崇高), 숭고미]
domain: [art]
tags: [미학, 칸트, 버크]
origin: background
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[Aesthetics]]"]
relates_to: ["[[Beauty]]", "[[Taste]]"]
---
# Sublime

> 형식의 한계를 초과하는 거대함이나 압도적 힘 앞에서 생기는 미적 경험. 공포와 경이가 뒤섞이며, 칸트에게 이는 결국 인간 이성의 우월성을 확인하는 경험이다.

에드먼드 버크(Edmund Burke)는 1757년 『숭고와 미의 관념의 기원에 관한 철학적 탐구』에서 숭고와 미를 체계적으로 대비했다. 미(Beauty)는 작고, 부드럽고, 조화롭고, 쾌감을 준다. 숭고는 크고, 어둡고, 거칠며, 공포와 고통의 변형에서 온다 — 단, 안전 거리가 확보된 공포여야 한다(절벽 끝에 서는 것이 아니라 절벽을 바라보는 것). 버크의 숭고는 심리·생리적 설명에 머물렀다.

칸트는 이를 인식론적으로 재구성했다. 칸트의 숭고는 두 종류다. **수학적 숭고(mathematical sublime)**: 산이나 우주처럼 감각으로 한 번에 파악되지 않는 크기에 압도될 때. **역학적 숭고(dynamical sublime)**: 폭풍·지진처럼 압도적인 힘 앞에서 느끼는 공포. 둘 다 처음에는 상상력이 굴복하는 경험이지만, 역설적으로 이 패배에서 이성의 위대함이 드러난다 — 아무리 거대한 자연도 인간 이성의 도덕 개념(무한, 절대)에는 미치지 못한다. 숭고의 진정한 원천은 자연이 아니라 인간 이성 자신이다.

미와의 핵심 차이: [[Beauty]]는 형식의 한정성과 조화에서 쾌감을 얻지만, 숭고는 형식이 초과되거나 부재할 때의 충격에서 출발한다. 미가 순수 쾌라면, 숭고는 불쾌를 경유한 고양감이다.

## 관계
- [[Beauty]]는 숭고와 대조적인 미적 범주다. 형식의 조화 대 형식의 초과.
- [[Aesthetics]]는 숭고를 포함하는 상위 분과다.
- [[Taste]]는 미적 판단의 보편성 구조를 다루는데, 숭고 판단도 유사한 구조를 가진다.

## 개인 메모
<!-- 이 개념과 연결되는 개인 경험·작품·감상을 자유롭게 기록 -->

## 출처
- Burke, E. (1757). *A Philosophical Enquiry into the Origin of Our Ideas of the Sublime and Beautiful*.
- Kant, I. (1790). *Kritik der Urteilskraft*, §§23–29. — 숭고의 분석론.
- Nye, A. (1999). *The Sublime and Modern Architecture*. — 숭고 개념의 현대 적용.
```

- [ ] **Step 2: 구조 검증**

- 파일명 `Sublime.md` = `title: Sublime` = `# Sublime`
- `[[Beauty]]`, `[[Aesthetics]]`, `[[Taste]]` 링크 포함

- [ ] **Step 3: 커밋**

```bash
git add wiki/concepts/Sublime.md
git commit -m "feat(wiki/art): add Sublime concept note"
```

---

### Task 5: Taste.md — 취미판단

**Files:**
- Create: `wiki/concepts/Taste.md`

- [ ] **Step 1: 파일 작성**

```markdown
---
type: concept
title: Taste
aliases: [취미판단, 미적 판단, 취미(趣味)]
domain: [art]
tags: [미학, 칸트]
origin: background
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[Aesthetics]]", "[[Beauty]]"]
relates_to: ["[[Sublime]]"]
---
# Taste

> "이것은 아름답다"는 판단의 논리적 구조를 분석하는 칸트 미학의 핵심 문제. 판단은 주관적 쾌감에 기반하지만, 동시에 모든 사람의 동의를 요구한다는 역설을 가진다.

칸트는 『판단력 비판』(1790) 제1부에서 취미판단(Geschmacksurteil, judgment of taste)을 네 계기로 분석했다. **(1) 무관심성(disinterestedness)**: 미적 판단은 대상의 실존이나 유용성에 관심이 없다 — "이것이 존재하면 좋겠다"나 "이것이 쓸모 있다"는 판단이 아니라, 순수하게 형식만을 바라본다([[Beauty]] 참조). **(2) 주관적 보편성(subjective universality)**: "이것은 아름답다"는 판단은 "나에게 좋다(agreeable)"와 달리 모든 사람의 동의를 요청한다. 그러나 이 요청은 개념으로 증명될 수 없다 — 설득이 아니라 공감 호소다. **(3) 목적 없는 합목적성(purposiveness without purpose)**: 대상이 어떤 특정 목적을 가진 것처럼 보이지 않는데도 마치 목적을 위해 설계된 것처럼 조화롭다. **(4) 주관적 필연성(subjective necessity)**: 취미판단은 "이것은 아름답다"고 느껴야 한다는 필연성을 띠지만, 그 근거는 개념이 아니라 '공통감각(sensus communis)'이다.

sensus communis는 칸트의 핵심 개념이다. 인간이 공유하는 미적 감수성의 공동 기반으로, 논리적 증명이 불가능한 취미판단의 보편성 요구를 뒷받침하는 선험적 가정이다. 칸트는 이것이 실재한다고 전제하지 않고, 취미판단이 "이것이 있다는 듯이" 요청한다고 본다.

취미판단의 역설은 미학의 핵심 긴장이다: 아름다움은 주관적 경험이면서 동시에 공유 가능해야 한다. 이 긴장 위에 20세기 미학의 상당 부분이 전개됐다.

## 관계
- [[Beauty]]는 취미판단의 주요 대상이다. 무관심적 쾌·주관적 보편성이 미를 설명하는 데 쓰인다.
- [[Sublime]]도 유사한 구조의 판단을 낳지만, 불쾌를 경유한다는 점에서 다르다.
- [[Aesthetics]]는 취미판단 이론을 포함하는 상위 분과다.

## 개인 메모
<!-- 이 개념과 연결되는 개인 경험·작품·감상을 자유롭게 기록 -->

## 출처
- Kant, I. (1790). *Kritik der Urteilskraft*, §§1–22, §40 (sensus communis).
- Guyer, P. (1997). *Kant and the Claims of Taste*. Cambridge UP.
```

- [ ] **Step 2: 구조 검증**

- 파일명 `Taste.md` = `title: Taste` = `# Taste`
- `[[Beauty]]`, `[[Sublime]]`, `[[Aesthetics]]` 링크 포함

- [ ] **Step 3: 커밋**

```bash
git add wiki/concepts/Taste.md
git commit -m "feat(wiki/art): add Taste concept note"
```

---

### Task 6: Art — MOC, index.md, log.md 갱신

**Files:**
- Modify: `wiki/moc/Art — MOC.md`
- Modify: `wiki/index.md`
- Modify: `wiki/log.md`

- [ ] **Step 1: Art — MOC.md 읽는 길 추가**

`## 읽는 길 (핵심 줄기)` 섹션의 주석을 다음으로 교체한다:

```markdown
## 읽는 길 (핵심 줄기)
- 미학 기초: [[Aesthetics]] → [[Mimesis]] → [[Beauty]] → [[Sublime]] → [[Taste]]
```

- [ ] **Step 2: index.md에 `개념 — Art` 섹션 추가**

`## 소스` 섹션 바로 위에 다음을 삽입한다:

```markdown
## 개념 — Art

### 미학 (Aesthetics)
- [[Aesthetics]] — 아름다움·예술·감각 경험에 대한 철학적 탐구
- [[Mimesis]] — 예술이 현실을 모방한다는 고대 그리스의 예술론
- [[Beauty]] — 감각적 형식의 조화에서 오는 미적 쾌감의 대상 또는 성질
- [[Sublime]] — 형식을 초과하는 거대함이나 압도적 힘 앞에서 생기는 미적 경험
- [[Taste]] — 칸트의 취미판단 이론. 미적 판단의 주관적 보편성 구조
```

- [ ] **Step 3: log.md에 항목 append**

`log.md` 맨 아래에 추가한다:

```markdown
## [2026-06-28] ingest | Art — Aesthetics 섹션 초기 구축
- 신규: [[Aesthetics]], [[Mimesis]], [[Beauty]], [[Sublime]], [[Taste]]
- Art — MOC 읽는 길 추가
```

- [ ] **Step 4: 최종 커밋**

```bash
git add "wiki/moc/Art — MOC.md" wiki/index.md wiki/log.md
git commit -m "feat(wiki/art): update MOC, index, log for aesthetics section"
```
