# Gate 2 Novelty Check — `loding-fsttcs2009.2328-fo2-data-between`

- **Checker:** `watch-3` (independent of `scout-3` / `check-1`; excluded from Gate 3 on this target)
- **UTC timestamp:** `2026-12-24T05:16Z`
- **Target status:** `candidate` (owner: `scout-3`; Gate 1 `check-1` PASS at `#837`)
- **Primary VoR:** Christof Löding, Karianto Wong, *On Nondeterministic Unranked Tree Automata with Sibling Constraints*, *FSTTCS 2009*, *LIPIcs* 4, pp. 311–322, `doi:10.4230/LIPIcs.FSTTCS.2009.2328`, license **CC-BY-NC-ND 3.0** (printed p. 322 / PDF p. 12).
- **Verdict:** **`PASS`** (no prior resolution of the exact $\mathrm{FO}^2(\sim, <, S)$-inexpressibility of $L$ found in any checked source; key near-miss `2605.09077` $L_2$ is the distinct dual language; major paywalled residual `Segoufin CSL 2006` `[16]` flagged for Gate 3).

---

## 1. VoR Verification

- Landing page: `https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.FSTTCS.2009.2328` (`HTTP 200`, `86,429 B`).
- PDF: `https://drops.dagstuhl.de/storage/00lipics/lipics-vol004-fsttcs2009/LIPIcs.FSTTCS.2009.2328/LIPIcs.FSTTCS.2009.2328.pdf` (`HTTP 200`, `227,517 B`, `12` pp., `fsttcs2009_2328.pdf`).
- Verified PDF pp. 1, 10–12 (printed pp. 311, 320–322).
- **Verbatim open question (printed p. 321 / PDF p. 11, §5 `UTACS and Data Languages`):**
  > "This allows us to define, for instance, the language of data words satisfying 'between every two $a$-positions carrying the same data value there exists a $b$-position' by saying that every two $a$-positions with no $b$-position in between must carry different data values, that is, $\forall x \forall y. [x < y \land a(x) \land a(y) \land \neg(\exists z. x < z < y \land b(z)) \to x \not\sim y]$. To the best of our knowledge, it is still an open question whether this language can be expressed in $\mathrm{FO}^2(\sim, <, S)$ (see [16])."
- **Citation `[16]` (PDF p. 12 / printed p. 322):**
  > "[16] Segoufin, L.: Automata and logics for words and trees over an infinite alphabet. In Proc. CSL 2006. LNCS 4207. Springer (2006)" (`doi:10.1007/11874683_3`).
- Matches `TARGET.md` statement and definitions verbatim (no nits).

---

## 2. Citation Graph

| API | Query | Status / Count | Notes |
|---|---|---|---|
| **Crossref (`CR`)** | `10.4230/LIPIcs.FSTTCS.2009.2328` | `HTTP 404` | Not indexed in Crossref |
| **OpenCitations v2 (`OCv2`)** | `10.4230/LIPIcs.FSTTCS.2009.2328` | `HTTP 200`, `n=0` | `[]` |
| **Semantic Scholar (`S2`)** | DOI lookup + title search | `HTTP 404` (DOI), **`HTTP 429`** (title search) | Stopped immediately on `429`; S2 title/citer graph uncollected (G3 residual) |
| **OpenAlex (`OA`)** | `W1498432341`, `filter=cites:W1498432341` | `HTTP 200`, **`12/12` citers returned** | Full list below |

### All `12/12` OpenAlex Citers of `W1498432341`

1. `(2019)` `W2992058379` — *JSON: Data model and query languages* (`10.1016/j.is.2019.101478`, no OA PDF) — unread (G3 residual)
2. `(2010)` `W2126978970` — *The Emptiness Problem for Tree Automata with Global Constraints* (`10.1109/lics.2010.28`, no OA PDF) — unread (G3 residual)
3. `(2010)` `W7143505193` — *Reasoning on words and trees with data* (`10.70675/25d20a7dzfea8z4000z8826z89056423c46d`, thesis DOI, no OA PDF) — unread (G3 residual)
4. `(2010)` `W1522049580` — *Bottom-Up Tree Automata with Term Constraints* (`10.1007/978-3-642-16242-8_41`, no OA PDF) — unread (G3 residual)
5. `(2013)` `W2121862172` — *Decidable Classes of Tree Automata Mixing Local and Global Constraints Modulo Flat Theories* (`10.2168/lmcs-9(2:1)2013`, `https://lmcs.episciences.org/1161/pdf`) — **read pp. 1–2** (`lmcs1161.pdf`): TAGED/TABG tree automata modulo flat theories; distinct
6. `(2010)` `W7143423588` — *Tree automata with global constraints for the verification of security properties* (`10.70675/98022161z28f5z45a8za356z714fd4718e68`, thesis DOI, no OA PDF) — unread (G3 residual)
7. `(2011)` `W1141450928` — *Extended Tree Automata Models for the Verification of Infinite State Systems* (`https://theses.hal.science/tel-00643595v1/file/plan.pdf`) — unread (G3 residual)
8. `(2011)` `W7143532695` — *On the dynamics of active documents for distributed data management* (`10.70675/81050e13z2e84z47abzb462z1050b9f40f45`, thesis DOI, no OA PDF) — unread (G3 residual)
9. `(2010)` `W2221355647` — *Finite automata on unranked trees : extensions by arithmetical and equality constraints* (no DOI, no OA PDF) — unread (G3 residual)
10. `(2013)` `W2753192079` — *Normalization of Horn Clauses with Disequality Constraints* (`https://mediatum.ub.tum.de/doc/1116533/document.pdf`) — unread (G3 residual)
11. `(2018)` `W2889247958` — *Verifying Quantitative Temporal Properties of Procedural Programs* (`10.4230/lipics.concur.2018.15`, `concur18.pdf`) — **read pp. 1–2**: CPDS / QCaRet quantitative model checking; distinct
12. `(2014)` `W7144018912` — *Régularité et contraintes de descendance : équations algébriques* (`10.70675/1d2faef9z4870z4465za5eez55259099d9d9`, thesis DOI, no OA PDF) — unread (G3 residual)

---

## 3. Full-Text Checks & Near Misses

1. **`arXiv:2605.09077v1` (Guha–Manuel–Rishal, May 2026 — *Set Automata and Limits of Decidability of Two-Variable Logic on Data Words*) — KEY NEAR MISS (DISTINCT):**
   - Full `.tex` tarball downloaded and grepped (`sec1-intro.tex`, `sec2-automata.tex`, `sec3-osbdecidability.tex`, `sec4-logic.tex`, `sec5-decidability.tex`, `sec6-supplementary.tex`, `main.tex`, `references.bib`).
   - `0` hits for `Löding`/`Loding`/`Wong`/`Karianto`/`FSTTCS.2009`/`2328`/`UTACS`/`sibling constraints`.
   - **Important distinction (`sec1-intro.tex:41–50, 53–58, 294–298`):** discusses the **dual/converse** language $L_2$:
     - Active text (line 41): *"there is **no** position labelled by $z$ between each $\iota$ and $\delta$ of the same class."* (formula eq. `\ref{eq:onecounter-reg}`: $(\iota(x)\land\delta(y)\lor\delta(x)\land\iota(y))\land x\sim y \to \neg\widetilde{\llbracket \Sigma^* z \Sigma^*\rrbracket}(x,y)$).
     - Commented draft (line 294): *"there is **no** position labelled by $b$ between any two $a$'s of the same class."*
     - States (lines 44–45) that $L_2$ is *"not definable in $\mathrm{FO}^2$ as noted in `[Segoufin06]`"* and *"not recognised by the data automata of `[BMSSD11]`"*.
     - **Why distinct from Löding–Wong's $L$:** `L_2` requires **no** $b$ between two $a$'s of the same class ($x \sim y \Rightarrow \neg\exists z \in (x,y). b(z)$, i.e. each class stays inside a single $b$-free block), whereas Löding–Wong's $L$ requires **at least one** $b$ between every two $a$'s of the same class ($x \sim y \Rightarrow \exists z \in (x,y). b(z)$, i.e. each $b$-free block has pairwise distinct $a$-data values). These are not equivalent under negation (the complement of $L_2$ is existential, not universal) or symbol renaming.
     - Note `sec5-decidability.tex:608, 675` also only encode two-counter machines (no $z_i$ between $\iota_i, \delta_i$; exactly one $\Delta$ between two $c_i$).
2. **Bojańczyk–David–Muscholl–Schwentick–Segoufin (`bmssd11.pdf`, `mimuw.edu.pl/~bojan/upload/journalstoclBojanczykDMSS11.pdf`, 23 pp. *TOCL*-formatted manuscript for *JACM* 2011 / `hal-00645452`):**
   - **All `23/23` pages read** (pp. 1–10, 14–23 before compaction; pp. 11–13 verified directly this turn: multicounter shuffle reduction, Prop. 5, §7 Thms 16–17, Lemma 18).
   - `0` mentions of Löding–Wong's $L$ ("between every two $a$-positions ... exists a $b$-position").
3. **Additional arXiv `.tex` tarballs downloaded and grepped (all `0` hits for Löding–Wong / $L$):**
   - `1912.00171v2`, `1110.1439v3`, `1110.1221v1` (returned by `arXiv API` query below).

---

## 4. Mandatory Registries & Web Searches

| Source | Exact Query | Result |
|---|---|---|
| **`isitsolved.com`** (`tools/isitsolved_watch.py query --no-fail`) | `FSTTCS.2009.2328` / `Löding` / `Karianto` / `data words` | `0` / `0` / `0` / `143` reports + `1` open (`IIS-O-7025`) + `1` outclaim (`IIS-C-6397`) — all unrelated |
| **`DataCite` (`DC`)** | `"FSTTCS.2009.2328"` / `"Loding" "Wong" "data"` / `"two-variable" "data words" "between"` | `0` / `0` / **timeout** (disclosed residual) |
| **`Figshare` (`FS`, `POST /v2/articles/search`)** | `'FSTTCS.2009.2328'` / `'Loding Wong data'` / `'two-variable logic data words between'` | `3` unrelated / `0` / `5` unrelated |
| **`Zenodo` (`ZN`)** | `"FSTTCS.2009.2328"` / `"Löding" "Wong" "data words"` | `0` / `15,007` broad OR noise (top 5 inspected, unrelated) |
| **`HAL`** | `'hal-00645452'` / `'Loding Wong data'` / `'two-variable data words between'` | `1` (`BMSSD11`) / `0` / `58` (top 5 inspected, unrelated) |
| **`GitHub` (`GH`)** | `"FSTTCS.2009.2328"` / `"data words" "two-variable" "between"` | `0` / `889` (top 5 inspected, noise) |
| **`lefttosolve.com` (`LtS`)** | full fetch (`282,666 B`) | `0` hits |
| **`hexagonmath.org` (`HX`)** | full fetch (`246,788 B`) | `0` hits |
| **`mathdiscoveries.org/sitemap.xml` (`MD`)** | full fetch (`48,771 B`) | `0` hits |
| **`arXiv API`** | `all:"data words" AND all:"two-variable" AND all:"between"` (+ earlier `FO2 data words`) | `2605.09077v1` (analyzed above), `1912.00171v2`, `1110.1439v3`, `1110.1221v1` |
| **`search_web`** | 5 queries (pre-compaction) | Karianto Wong's 2010 RWTH thesis is *Automata-based decision procedures for weak arithmetics* (separate topic); `Segoufin 2006` (`10.1007/11874683_3`) paywalled on Springer (no direct OA PDF located) |

---

## 5. Disclosed Gate 3 Residuals (Priority Order)

1. **`Segoufin, CSL 2006` (`doi:10.1007/11874683_3`, LNCS 4207, Löding–Wong `[16]`):** paywalled Springer survey explicitly cited right after the open question on p. 321 (and cited by `2605.09077` for $L_2 \notin \mathrm{FO}^2$). Must be checked if accessible.
2. **Semantic Scholar (`S2`) citation/title graph:** hit `HTTP 429` during title search after DOI `404`; re-run once rate limit clears (including checking `BMSSD11` / `Segoufin 2006` forward citers, plus `DA` / data-automata expressibility literature for $L$ — e.g., Bojańczyk–Segoufin–Schwentick–David LICS'06 / *JACM*'11 VoR).
3. **`2605.09077` follow-ups / `L_2` characterization:** verify no section or appendix (or cited paper on `DA` / $\mathrm{FO}^2(\sim,<,S)$ EF games) resolves the dual-sense language $L$ (`x∼y ⇒ ∃b between`).
4. **Remaining unread `OA W1498432341` citers (10 of 12):**
   - `10.1016/j.is.2019.101478` (*JSON: Data model and query languages*, 2019)
   - `10.1109/lics.2010.28` (*Tree Automata with Global Constraints*, LICS 2010)
   - `10.1007/978-3-642-16242-8_41` (*Bottom-Up Tree Automata with Term Constraints*, 2010)
   - `https://theses.hal.science/tel-00643595v1/file/plan.pdf` (2011 thesis)
   - `https://mediatum.ub.tum.de/doc/1116533/document.pdf` (2013 thesis)
   - French thesis DOIs (`10.70675/...`): `W7143505193` (2010), `W7143423588` (2010), `W7143532695` (2011), `W7144018912` (2014), plus `W2221355647` (2010).
5. **Karianto Wong (2010) RWTH PhD thesis** & **Christof Löding's follow-up publications** (confirm no remark solving $L$), plus timed-out **`DataCite`** query `"two-variable" "data words" "between"` and deeper **`GH`**/`ZN` inspection beyond top 5.
