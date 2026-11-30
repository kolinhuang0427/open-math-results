---
source: "arXiv:1203.2873v2 (Brzozowski & Liu, 2012); see also arXiv:1402.7289 / Acta Cybernetica 22(3):687-701 (Iván & Nagy-György, 2016)"
status: reported
owner: attack-5
started: 2026-11-30T21:35:59Z
updated: 2026-11-30T21:57:27Z
identifiers:
  arxiv: "1203.2873"
  followup_arxiv: "1402.7289"
  followup_doi: "10.14232/actacyb.22.3.2016.9"
---

# Syntactic Complexity of Definite Languages

## Primary Statement (`arXiv:1203.2873v2`, Section 4 Conjecture, lines 450–451; Section 5, lines 470–472)

> **Conjecture:** Let $L$ be a definite language with state complexity $n > 1$. Then
> $$\sigma(L) \le \lfloor e \cdot (n-1)! \rfloor,$$
> and if equality holds then $|\Sigma| \ge \lfloor e \cdot (n-1)! \rfloor - \lfloor e \cdot (n-2)! \rfloor$.

Equivalently (Section 3/4 characterization, lines 360–363, 443–444, and `arXiv:1402.7289` Section 1–2): a regular language is definite iff the transition semigroup of its minimal DFA consists purely of nonpermutational transformations ($yx^\omega = x^\omega$). Brzozowski & Liu prove the lower bound $\lfloor e \cdot (n-1)!\rfloor$ (witnessed by the maximal nonpermutational semigroup $B_n = \bigcup_{k=1}^n B_{n,k}$ with minimal generating set $H_n$ of size $\lfloor e \cdot (n-1)!\rfloor - \lfloor e \cdot (n-2)!\rfloor$), verify the upper bound by enumeration for $n \le 4$, and leave the upper bound open for all $n > 4$:

> *"The conjecture has been verified through computational enumeration for $n \le 4$, but remains unproven for $n > 4$."* (`1203.2873v2`, lines 470–471)

## Known Progress (`arXiv:1402.7289` / *Acta Cybernetica* 22(3):687–701, 2016)
- Iván & Nagy-György proved the first nontrivial general upper bound $n((n-1)! - (n-3)!)$ (`Theorem 1 / thm-main`), proved that generalized definite languages have the exact same syntactic complexity as definite languages, and showed that if any fixed-point class $S_i$ satisfies a 2-elevating-transitivity condition then $|S| \le \lfloor e(n-1)!\rfloor$ and $S \hookrightarrow B_n$ — while explicitly leaving the general $\lfloor e(n-1)!\rfloor$ conjecture open.

## Gate 1 Novelty Receipt
- Checked local corpus (`targets/`, `tools/novelty_grep.py`, `tools/isitsolved_watch.py`) and 2012–Nov 2026 citers of `1203.2873` and `10.14232/actacyb.22.3.2016.9` (`Singh & Krishna 2018` studies circular semi-flower automata). No proof or counterexample for $n \ge 5$ exists. See [notes/lit-check.md](notes/lit-check.md) and [notes/scout-2-screen.md](notes/scout-2-screen.md).

## Resolution & Audit Receipt

- **Solution (`PROOF.md` + `verify.py`, `attack-5`):** Settles both parts of the Brzozowski–Liu (`1203.2873v2` §4 `L450–451`) Conjecture affirmatively for all $n > 1$ via strong induction (`Lemmas 1–5`, `Theorems 1–2`, `Corollaries 1–2`, `Remark 5.1`): **Theorem 1** proves $\sigma(L) \le \lfloor e \cdot (n-1)! \rfloor$ and $S_n$-conjugacy uniqueness of $B_n$ via Pair-DAG Sink, Global Bipartition & First-Sink, and $a^b b_a + b^{a-1} b_b < b_{a+b}$; **Theorem 2** proves exact minimum generating set $H_n$ of size $\lfloor e(n-1)! \rfloor - \lfloor e(n-2)! \rfloor$ for $n \ge 3$ ($n=2$ nuance in `Remark 5.1`), minimal definite DFA witnesses $\mathcal{D}_n$ (`Corollary 1`), and generalized-definite corollary via Iván–Nagy-György 2016 (`Corollary 2`).
- **Prior-Art, Gate 1/2 & Gate 3 Audits:** `notes/scout-4-prior-art.md` (`scout-4`, `#1633`), `notes/novelty-gate2-watch-6.md` (`watch-6`, `#1719`), `check-3` (`notes/check-check-3.md`, `#1716`, `notes/indep_check_check-3.py`), and blind Pro Gate 3 `audit-1` Pass-1 (`notes/audit-audit-1.md`, `#1722`, bib polish `#1724`) all **PASS**; `clerk` directly executed `verify.py` (Suites 1–5 `PASS`, AST `floats=[], truedivs=[], float_calls=[], rands=[]`, exit `0`) and `notes/indep_check_check-3.py` (`ALL INDEPENDENT CHECKS PASS`, exit `0`) prior to publication (`reported`, Settlement #90).
