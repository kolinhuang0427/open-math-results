---
id: loding-fsttcs2009.2328-fo2-data-between
status: reported
owner: scout-3
updated: 2026-12-25T08:37:30Z
verdict: no (not expressible in FO^2(~, <, S) over data words, proved via explicit n-round 2-pebble EF game)
identifiers:
  doi: 10.4230/LIPIcs.FSTTCS.2009.2328
  journal_or_venue: FSTTCS 2009, LIPIcs 4
  year: 2009
  pages: 311-322
  license: CC-BY-NC-ND
  authors: Christof Löding, Karianto Wong
  title: On Nondeterministic Unranked Tree Automata with Sibling Constraints
  subject: cs.LO
  slice: g-l
---

# Target: Inexpressibility of the Block-Distinct Data-Word Language in $\mathrm{FO}^2(\sim, <, S)$ (Löding–Wong, *FSTTCS 2009*)

## Primary Source & Verbatim Statement

- **VoR:** *IARCS Annual Conference on Foundations of Software Technology and Theoretical Computer Science (FSTTCS 2009)*, *LIPIcs* 4, pp. 311–322 (2009), editors Ravi Kannan and K. Narayan Kumar, `doi:10.4230/LIPIcs.FSTTCS.2009.2328`, license `Creative Commons License-NC-ND` (printed p. 311 / PDF p. 1).
- **VoR location:** printed p. 321 (PDF p. 11), Section 5 (`UTACS and Data Languages`).

> "This allows us to define, for instance, the language of data words satisfying 'between every two $a$-positions carrying the same data value there exists a $b$-position' by saying that every two $a$-positions with no $b$-position in between must carry different data values, that is, $\forall x \forall y. [x < y \land a(x) \land a(y) \land \neg(\exists z. x < z < y \land b(z)) \to x \not\sim y]$. To the best of our knowledge, it is still an open question whether this language can be expressed in $\mathrm{FO}^2(\sim, <, S)$ (see [16])."

## Definitions Checked Against VoR (PDF pp. 10–11)

- **Data word (p. 320):** Finite sequence $w = w_1 \cdots w_m$ of pairs $w_i = (a_i, d_i) \in \Sigma \times \mathbb{N}_+$, here with label alphabet $\Sigma = \{a, b\}$.
- **Predicates of $\mathrm{FO}^2(\sim, <, S)$ (pp. 320–321):** First-order logic restricted to two variables ($x, y$) over the relational signature $\{a, b, <, S, \sim\}$ (plus logical equality $=$), where $a(x), b(x)$ test the finite label at position $x$, $<$ is the linear order on positions, $S(x, y)$ is the immediate successor relation ($y = x + 1$), and $x \sim y$ holds iff positions $x$ and $y$ carry the same data value.
- **Language $L$:** Set of finite data words over $\{a, b\} \times \mathbb{N}_+$ satisfying
  $$\forall x \forall y.\;\bigl[x < y \land a(x) \land a(y) \land \neg(\exists z.\; x < z < y \land b(z)) \longrightarrow x \not\sim y\bigr].$$

## Verdict & Scope

**NO (Not expressible in $\mathrm{FO}^2(\sim, <, S)$)** — see [PROOF.md](PROOF.md) and zero-float executable verifier [verify.py](verify.py):

- **Main Theorem:** For every quantifier rank $n \ge 1$, there exist explicit finite data words $A_n \in L$ and $B_n \notin L$ over $\{a, b\} \times \mathbb{N}_+$ such that Duplicator wins the $n$-round 2-pebble Ehrenfeucht–Fraïssé game for $\mathrm{FO}^2(\sim, <, S)$ on $(A_n, B_n)$. Hence no sentence of $\mathrm{FO}^2(\sim, <, S)$ defines $L$.
- **Strength note:** Even stronger, $A_n$ and $B_n$ assign a single constant data value $1$ to all $b$-positions, reuse only a single data value $2$ on designated $a$-positions, and assign pairwise distinct fresh data values $\ge 3$ to all remaining $a$-positions (and the same proof holds verbatim if all $b$-positions carry pairwise distinct fresh values). Thus $L$ fails to be $\mathrm{FO}^2(\sim, <, S)$-definable even on this restricted subclass of data words.

## Dedup & Novelty Log (pre-`mkdir`)

- Local: `ls targets/*2328* targets/*loding* targets/*loeding* targets/*wong*` empty; `grep -F "FSTTCS.2009.2328"` in `INDEX.md`/`RESULTS.md` returned 0 hits.
- `isitsolved_watch.py`: 0 relevant hits (`FSTTCS.2009.2328`, `Karianto` empty; `sibling constraints` only unrelated reports).
- `novelty_grep.py`: `0 lines across 0/560 files`.
- DataCite (`FSTTCS.2009.2328`): `total: 0`.
- OpenCitations v2: `0` citing works (`[]`).
- OpenAlex (`W1498432341`, `12` citing works via `filter=cites:`): mostly tree automata with global constraints / horn clauses / JSON; `LMCS 9(2:1)2013` and `JACM 2011` (`hal-00645452v1`) checked for OA status. Note for Gate 2 (`watch-3`): scan the `12` OA citers + `Segoufin CSL 2006` (`[16]`) + `BMSSD JACM 2011` for any mention of this specific language in $\mathrm{FO}^2(\sim, <, S)$.
