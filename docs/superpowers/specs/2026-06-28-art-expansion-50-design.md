# Art Wiki — 50-Note Expansion (사조·예술가·작품) 설계

**날짜**: 2026-06-28  
**상태**: 승인됨  
**전제**: 미학 허브 5개 노트(`Aesthetics`, `Beauty`, `Mimesis`, `Sublime`, `Taste`) 완성 후 확장

---

## 목표

기존 미학 허브에서 가지를 쳐 사조(17) + 예술가(17) + 작품(16) = **총 50개** 개념 노트를 추가한다. 허브-스포크-리프 3층 구조로, 미학 이론 ↔ 사조 ↔ 예술가 ↔ 작품이 촘촘하게 연결된 Art 그래프를 완성한다.

**범위**: 전 문화권(서양·동아시아·비서구), 근현대 집중(19~21세기), 시각예술 한정(회화·조각·건축·사진·디자인)

---

## 구조: 허브-스포크-리프 3층

```
미학 허브 (기존)
  └── 사조 (Layer 2) ──builds_on──▶ 미학 개념
        └── 예술가 (Layer 3) ──part_of──▶ 사조
              └── 작품 (Layer 4) ──part_of──▶ 예술가, relates_to──▶ 사조
```

---

## 노트 목록

### 사조 17개

| # | 파일명 | 주요 연결 미학 노트 |
|---|---|---|
| 1 | `Romanticism.md` | Beauty, Sublime |
| 2 | `Realism.md` | Mimesis |
| 3 | `Impressionism.md` | Beauty, Taste |
| 4 | `Post-Impressionism.md` | Impressionism |
| 5 | `Expressionism.md` | Sublime |
| 6 | `Art Nouveau.md` | Beauty |
| 7 | `Cubism.md` | Mimesis |
| 8 | `Bauhaus.md` | Aesthetics |
| 9 | `Surrealism.md` | Sublime |
| 10 | `Abstract Expressionism.md` | Sublime, Taste |
| 11 | `Pop Art.md` | Aesthetics, Taste |
| 12 | `Minimalism.md` | Beauty, Aesthetics |
| 13 | `Conceptual Art.md` | Aesthetics, Mimesis |
| 14 | `Street Art.md` | Conceptual Art |
| 15 | `수묵화.md` | Beauty, Aesthetics |
| 16 | `Ukiyo-e.md` | Beauty |
| 17 | `Islamic Geometric Art.md` | Beauty, Aesthetics |

### 예술가 17개

| # | 파일명 | 소속 사조 |
|---|---|---|
| 1 | `Leonardo da Vinci.md` | — (르네상스, 사조 노트 없음 → Realism 선행 참조) |
| 2 | `Rembrandt van Rijn.md` | — (바로크) |
| 3 | `Claude Monet.md` | Impressionism |
| 4 | `Vincent van Gogh.md` | Post-Impressionism |
| 5 | `Paul Cézanne.md` | Post-Impressionism |
| 6 | `Gustav Klimt.md` | Art Nouveau |
| 7 | `Wassily Kandinsky.md` | Expressionism |
| 8 | `Pablo Picasso.md` | Cubism |
| 9 | `Salvador Dalí.md` | Surrealism |
| 10 | `Marcel Duchamp.md` | Conceptual Art |
| 11 | `Frida Kahlo.md` | Surrealism |
| 12 | `Jackson Pollock.md` | Abstract Expressionism |
| 13 | `Andy Warhol.md` | Pop Art |
| 14 | `Katsushika Hokusai.md` | Ukiyo-e |
| 15 | `김환기.md` | Abstract Expressionism (한국 추상) |
| 16 | `Yayoi Kusama.md` | Conceptual Art |
| 17 | `Jean-Michel Basquiat.md` | Street Art |

### 작품 16개

| # | 파일명 | 예술가 | 사조 |
|---|---|---|---|
| 1 | `Mona Lisa.md` | Leonardo da Vinci | — |
| 2 | `The Night Watch.md` | Rembrandt van Rijn | — |
| 3 | `Water Lilies.md` | Claude Monet | Impressionism |
| 4 | `The Starry Night.md` | Vincent van Gogh | Post-Impressionism |
| 5 | `Mont Sainte-Victoire.md` | Paul Cézanne | Post-Impressionism |
| 6 | `The Kiss.md` | Gustav Klimt | Art Nouveau |
| 7 | `Composition VIII.md` | Wassily Kandinsky | Expressionism |
| 8 | `Guernica.md` | Pablo Picasso | Cubism |
| 9 | `The Persistence of Memory.md` | Salvador Dalí | Surrealism |
| 10 | `Fountain.md` | Marcel Duchamp | Conceptual Art |
| 11 | `The Two Fridas.md` | Frida Kahlo | Surrealism |
| 12 | `No. 31.md` | Jackson Pollock | Abstract Expressionism |
| 13 | `Campbell's Soup Cans.md` | Andy Warhol | Pop Art |
| 14 | `The Great Wave off Kanagawa.md` | Katsushika Hokusai | Ukiyo-e |
| 15 | `어디서 무엇이 되어 다시 만나랴.md` | 김환기 | Abstract Expressionism |
| 16 | `Infinity Mirror Rooms.md` | Yayoi Kusama | Conceptual Art |

---

## 노트 타입별 구조

### 사조 노트 템플릿

```markdown
---
type: concept
title: Impressionism
aliases: [인상주의, 인상파]
domain: [art]
tags: [사조, 회화, 19세기]
origin: background
created: 2026-06-28
updated: 2026-06-28
builds_on: ["[[Aesthetics]]", "[[Beauty]]", "[[Taste]]"]
relates_to: ["[[Post-Impressionism]]", "[[Claude Monet]]"]
---
# Impressionism

> 한 줄 정의 (blockquote)

본문: 언제/어디서/왜 등장했나, 핵심 시각적·철학적 특징, 역사적 의의

## 관계
- [[Beauty]]/[[Taste]] 등 미학 개념과의 연결을 문장으로

## 개인 메모
<!-- 개인 감상·연결 -->

## 출처
- 인라인 참고문헌
```

### 예술가 노트 템플릿

```markdown
---
type: concept
title: Claude Monet
aliases: [모네, 클로드 모네]
domain: [art]
tags: [예술가, 인상주의, 프랑스]
origin: background
created: 2026-06-28
updated: 2026-06-28
part_of: ["[[Impressionism]]"]
relates_to: ["[[Vincent van Gogh]]", "[[Water Lilies]]"]
---
# Claude Monet

> 한 줄 정의

본문: 생애 압축, 작업 방식, 미학적 기여

## 관계
- 사조·동시대 예술가와의 연결

## 대표작
- [[Water Lilies]]
- [[...]]]

## 개인 메모
<!-- 개인 감상 -->

## 출처
```

### 작품 노트 템플릿

```markdown
---
type: concept
title: Water Lilies
aliases: [수련, Nymphéas]
domain: [art]
tags: [작품, 회화, 인상주의]
origin: background
created: 2026-06-28
updated: 2026-06-28
part_of: ["[[Claude Monet]]"]
relates_to: ["[[Impressionism]]", "[[Beauty]]"]
---
# Water Lilies

> 한 줄 정의

본문: 무엇을/어떻게/왜 이 작품이 중요한가 — 제작 맥락, 기법, 미학적 의의

## 관계
- 예술가·사조·미학 개념과의 연결

## 개인 메모
<!-- 개인 감상 -->

## 출처
```

---

## 표제어 규칙

- 서양 사조·작품: 영어 원어 (`Impressionism`, `Guernica`)
- 서양 예술가: 원어 이름 (`Claude Monet`, `Rembrandt van Rijn`)
- 한국·동아시아 개념/예술가/작품: 원어 우선 (`수묵화`, `김환기`, `어디서 무엇이 되어 다시 만나랴`)
- 일본: 헵번 로마자 표기 (`Ukiyo-e`, `Katsushika Hokusai`)

---

## Art — MOC 갱신

기존 읽는 길에 사조 줄기를 추가:

```markdown
## 읽는 길 (핵심 줄기)
- 미학 기초: [[Aesthetics]] → [[Mimesis]] → [[Beauty]] → [[Sublime]] → [[Taste]]
- 서양 사조: [[Romanticism]] → [[Realism]] → [[Impressionism]] → [[Post-Impressionism]]
  → [[Expressionism]] / [[Cubism]] / [[Surrealism]] → [[Abstract Expressionism]]
  → [[Pop Art]] / [[Minimalism]] / [[Conceptual Art]] → [[Street Art]]
- 동아시아: [[수묵화]] · [[Ukiyo-e]]
- 비서구: [[Islamic Geometric Art]]
```

---

## 완료 기준

- [ ] 사조 17개 노트 생성
- [ ] 예술가 17개 노트 생성
- [ ] 작품 16개 노트 생성
- [ ] Art — MOC 읽는 길 갱신
- [ ] `wiki/index.md` 갱신 (사조/예술가/작품 소섹션 추가)
- [ ] `wiki/log.md` append
