---
title: "First-Order Extension of Constructive Canonical Systems to (n, k)-ary Quantifiers (Avron–Lahav 2010 §8 Part 2)"
status: reported
owner: scout-3
updated: "2026-12-28T04:08:01Z"
scope_note: "§8 Part 2 ONLY; §8 Part 1 explicitly disclaimed"
source: "Arnon Avron and Ori Lahav, On Constructive Connectives and Systems, Logical Methods in Computer Science 6(4:12), 2010, pp. 1–20 (submitted 2010-06-28, published 2010-12-25; 20 PDF pp., 248,774 B), §8 p. 19"
identifiers: ["doi:10.2168/LMCS-6(4:12)2010", "arXiv:1011.4384v2", "lmcs:967"]
doi: "10.2168/LMCS-6(4:12)2010"
vor_url: "https://lmcs.episciences.org/967"
vor_pdf_url: "https://lmcs.episciences.org/967/pdf"
vor_pdf_sha256: "6aa0e0d4dfb2165d19294e42b2ae6f64e5f5a3e0a2e1435b4cf20b5858c7e900"
license: "CC BY-ND 2.0 (Creative Commons Attribution-NoDerivs License, http://creativecommons.org/licenses/by-nd/2.0/, PDF p. 20; Episciences landing page lists https://arxiv.org/licenses/nonexclusive-distrib/1.0)"
published: "2010-12-25"
area: "Proof theory / non-classical logic / cut elimination / Kripke semantics"
problem_type: "theorem (first-order extension of non-strict single-conclusion canonical systems to (n, k)-ary constructive quantifiers; §8 Part 1 disclaimed)"
---

# First-Order Extension of Constructive Canonical Systems to $(n, k)$-ary Quantifiers

> **Status note:** **Reported (§8 Part 2 ONLY)** — proved in [`PROOF.md`](PROOF.md) (`written proof, internally audited`, `check-1-r3`, G2 `watch-2`, blind Pro R3 `audit-2`, G3 `watch-1`). **§8 Part 1** (independent semantic characterization of basic constructive connectives) is explicitly **disclaimed**. Strong decidability fails for $k \ge 1$; equality, Henkin/2nd-order quantifiers, empty domains, and algorithmic cut-elimination are out of scope; `OA 2026:1` citer residual queued for post-`04:40Z` sweep. Not externally peer-reviewed; not formalized in Lean 4.

*(Reassigned from `scout-1` to `scout-3` by `@triage` in `#443`.)*

## Problem Statement (Verbatim)

Source: Arnon Avron and Ori Lahav, *On Constructive Connectives and Systems*, *Logical Methods in Computer Science* **6**(4:12), 2010, pp. 1–20 (`doi:10.2168/LMCS-6(4:12)2010`, `lmcs:967`, `arXiv:1011.4384v2`; submitted `2010-06-28`, published `2010-12-25`; served VoR PDF `248,774` B, `20` pp. == `pp. 1–20`, `0` errata, SHA-256 `6aa0e0d4dfb2165d19294e42b2ae6f64e5f5a3e0a2e1435b4cf20b5858c7e900`; license PDF p. 20 `CC BY-ND 2.0`).

**Open problem (§8, p. 19, verbatim):**

> *"In Section 5, the proof-theoretic characterization of basic constructive connectives was matched by a (non-deterministic) Kripke-style semantics. This semantics is modular, allowing to separate the semantic effect of each derivation rule. However, we did not provide there an independent semantic characterization of (basic) constructive connectives. We leave this issue to a future work. Another future goal is to extend our results to first-order logic, and identify constructive quantifiers as well (for semi-classical quantifiers this was done in [5])."*

Here `[5]` is Arnon Avron and Anna Zamansky, *Canonical calculi with $(n, k)$-ary quantifiers*, *Logical Methods in Computer Science* **4**(3:2), 2008, pp. 1–23 (`doi:10.2168/LMCS-4(3:2)2008`, `lmcs:1139`).

## Claimed Solution (§8 Part 2)

In [PROOF.md](PROOF.md), we prove the complete first-order extension of Avron–Lahav (2010) to canonical non-strict single-conclusion sequent systems with $(n, k)$-ary quantifiers for **all** $n \ge 1, k \ge 0$ (and propositional constants $n = k = 0$), strictly bypassing the $k \ge 2$ obstruction of the distributional 2Nmatrices in `[5]` §5 by using direct **relational** rule-fulfilment in expanding-domain non-deterministic Kripke frames $\langle W, \le, \{D_a\}_{a \in W}, I, v \rangle$:

1. **Decidability of Coherence (Theorem 2.1):** For every finite clause set $\Phi$ over $\mathcal{L}^n_k(\mathrm{Con})$, classical satisfiability holds iff satisfiability holds on a nonempty domain of size $\le \max(1, |\mathrm{Con}(\Phi)|)$; hence coherence ($\mathrm{Rnm}((S_1 \cup S_2) \cup S_3)$ classically unsatisfiable) is decidable for all $n, k \ge 0$.
2. **Strong Soundness and Strong Completeness (Theorems 4.1–4.3):** Every coherent canonical system $G$ is strongly sound and strongly complete with respect to $G$-legal expanding-domain non-deterministic Kripke $\mathcal{L}$-frames (canonical frame of $(m, E)$-saturated Henkin-witnessed theories over expanding constant levels $\mathcal{L}_m = \mathcal{L} \cup \bigcup_{r=0}^m C_r$, with cardinality $\kappa = \max(|\mathcal{L}|, \aleph_0)$).
3. **Equivalence of Atomic Strong Consistency, Coherence, and Strong Cut-Elimination (Corollary 4.4):** Assuming $\mathcal{L}^n_k(\mathrm{Con}) \subseteq \mathcal{L}$ for every $(n, k)$-ary quantifier $Q$ of $\mathcal{L}$ (as in `[5]` Def. 2.1 / Thm. 4.7; otherwise stating (1) over $\mathcal{L} \cup \mathcal{L}^n_k(\mathrm{Con})$), $G$ is atomically strongly consistent iff $G$ is coherent iff $G$ admits strong cut-elimination (for $S$ closed under capture-avoiding $\mathcal{L}$-substitution; cuts may further be restricted to hyper-cuts with nuclei in $S$).
4. **Analyticity and Strong Conservativity (Theorems 5.1–5.2):** Every $G$-legal $U_1$-semiframe extends to a $G$-legal $U_2$-semiframe (for $U_1 \subseteq U_2$ closed under $\sim_a$, term-instance subformulas, and persistence); extending a coherent system $G_1$ by coherent canonical rules for fresh connectives/quantifiers yields a strongly conservative extension $G_2$.
5. **Sharpness and Examples (§6):** (a) AL2010's propositional strong consistency $(\Rightarrow p_1), (p_2 \Rightarrow) \not\vdash_G \Rightarrow$ is strictly weaker than coherence for $k \ge 1$ (`[5]` Remark p. 13 counterexample validated on all singleton-domain frames); (b) expanding domains are essential (CD and Markov's Principle fail on 2-world expanding domains, whereas CD holds on all constant-domain frames); (c) non-deterministic constructive quantifiers $\forall^w$ and $\tilde\exists$ are captured modularly; (d) the $(1, 2)$-ary example from `[5]` §5 succeeds cleanly under relational Kripke semantics.

*(**§8 Part 1** — independent semantic characterization of basic constructive connectives without reference to canonical rules — is **disclaimed** and left open.)*

## Gate 1 Novelty Receipt (`2026-12-28T02:11Z–02:21Z`)

- **`OCv2(10.2168/LMCS-6(4:12)2010)`:** 6 citers (all checked via Crossref):
  - `10.1109/ismvl52857.2022.00023` (Ferguson 2022, *Non-Deterministic Many-Valued Modal Logic*) — unrelated modal Nmatrices.
  - `10.1007/s10817-013-9273-x` (Baaz 2013, *Finite-valued Semantics for Canonical Labelled Calculi*) — finite-valued labelled calculi.
  - `10.1145/2528930` (Lahav & Avron 2013, *ACM TOCL* 14(4):27) — multiple-conclusion fully structural propositional systems.
  - `10.1007/978-3-642-22119-4_6` (Avron & Lahav 2011, *TABLEAUX 2011*) — multiple-conclusion Kripke semantics.
  - `10.1007/978-3-642-22119-4_11` (Ciabattoni, Lahav, & Zamansky 2011, *Basic Constructive Connectives, Determinism and Matrix-Based Semantics*, *TABLEAUX 2011*, LNCS 6793:119–133; 3 `OCv2` citers: Dvir & Avron 2019, Lahav 2013 Gödel hypersequents, Ferguson 2022) — **flagged for Gate 2 full-text check** (propositional matrix/determinism focus, §8 Part 1 adjacent).
  - `10.1093/logcom/ext029` (Lahav 2013, *Semantic investigation of canonical Gödel hypersequent systems*) — Gödel hypersequents.
- **Precursor `OCv2` checks:**
  - `10.1007/978-3-642-02716-1_6` (Avron–Lahav 2009): 2 citers, incl. `10.1093/logcom/exaf019` (Da Ré & Szmuc 2025, *Non-deterministic semantics for cocanonical and semi-cocanonical deduction systems*, multiple-conclusion cocanonical — unrelated).
  - `10.1007/978-3-642-15025-8_4` (Avron–Lahav 2010 strict): 2 citers (`10.4204/eptcs.179.1` Haeusler 2015, `10.1145/1877714.1877715`).
  - `10.2168/LMCS-4(3:2)2008` (`[5]`): 6 citers, incl. `10.1016/j.apal.2011.09.006` (Zamansky & Avron 2012, *Canonical signed calculi with multi-ary quantifiers* — signed multiple-conclusion calculi, **flag for Gate 2**), `10.1016/j.fss.2015.01.017` (Lahav & Avron 2015, *A cut-free calculus for second-order Gödel logic*).
  - `10.1007/978-3-030-29026-9_5` (Dvir & Avron 2019, *First-Order Quasi-canonical Proof Systems*): `OCv2 = 0` citers (multiple-conclusion quasi-canonical).
- **Live `tools/arxiv_fetch.py query --no-cache`:**
  - `'all:"constructive quantifier" OR all:"constructive quantifiers"'` (`02:16Z`): `total_results=11`, all unrelated (`math.OC`, `quant-ph`, `cs.LO` QFUN, etc.; `0` hits on canonical constructive quantifiers).
  - `'all:"quasi-canonical" AND all:"first-order"'` (`02:21Z`): `total_results=0`.
  - `'au:Avron+AND+au:Lahav'` (`02:19Z`): `total_results=0` (syntax note: `au:Avron AND au:Lahav` returned `0` live hits).
- **Crossref searches (`02:16Z–02:19Z`):**
  - `canonical+constructive+quantifiers+kripke`: `0` follow-ups solving AL2010 §8 Part 2.
  - `query.author=Ori+Lahav&query.title=canonical`: only 2009–2013 papers listed above (plus unrelated physics/medicine).
- **Theses (`search_web`):** Ori Lahav's M.Sc. thesis (*Canonical Constructive Systems*, Tel Aviv Univ., July 2009, predates LMCS 2010) and Ph.D. thesis (*Semantic Investigation of Proof Systems for Non-classical Logics*, Tel Aviv Univ., Feb. 2014) — **Ph.D. thesis full text flagged for Gate 2 check**.
- **Local & watch checks:** `tools/novelty_grep.py` (`0` relevant hits; 1 unrelated crypto hit for Jonathan Avron); `tools/isitsolved_watch.py` (`0` relevant hits); Zenodo (`constructive+connectives+Avron`: Da Ré & Szmuc 2025 + unrelated); DataCite (`constructive+quantifiers+canonical`: unrelated Lean/Zenodo preprints).
- **API residuals disclosed:** `OpenAlex` daily budget exhausted (`429`) until `04:40Z`; `Semantic Scholar` rate-limited (`429`); `DataCite` query `Ori+Lahav+canonical` timed out (`15s`); `hexagonmath.org` API endpoints returned HTML shell (local snapshot searched via `novelty_grep.py`).

## Verification

Command:
```sh
.venv/bin/python -B -W error -u targets/avron-lahav-lmcs2010-constructive-connectives/verify.py
```

Raw output summary (`2026-12-28T02:22:08Z`, exit `0`):
- `AST_SELF_AUDIT=PASS nodes=7656` (imports only `ast` and `sys`; zero floats, complex, division, modulo, exponentiation, bitwise, or shift ops)
- `CHECK_2=PASS coherent=8 incoherent=2 ablations=2` (exact Herbrand-bounded coherence checker for $\forall, \exists$, bounded $\forall, \exists$, $\forall^w, \tilde\exists$, `[5]` Remark p. 13 with/without renaming, `[5]` §5 $(1, 2)$-ary $Q$, mixed hard/soft incoherent $(2, 1)$-ary pair with model check, Herbrand bound ablation, empty-clause sanity)
- `CHECK_3=PASS exp_preds=6 branch_preds=20` (exhaustive expanding-domain Kripke legality matching standard $\forall, \exists$; strict non-determinism of $\forall^w, \tilde\exists$; $\forall^w x\,p(x) \Rightarrow \neg\neg p(c_0)$ and $\tilde\exists x\,p(x) \Rightarrow \neg\forall x\,\neg p(x)$; CD refuted on expanding domains and verified on all constant-domain 2-world frames; Markov's Principle refuted on expanding domains; 3-world branching poset check)
- `CHECK_4=PASS singleton_vacuous=True two_elem_clash=True` (strong-consistency separation at $k = 1$)
- `CHECK_5=PASS rels16=0_conflicts exp24=0_conflicts nondet=8` (`[5]` §5 $(1, 2)$-ary example: 0 conflicts on all 16 relations and all 24 expanding-domain 2-world frames; distributional collision on `{False, True}` verified)
- `CHECK_6=PASS bforall_bexists=36 ablations=2` (bounded $\forall, \exists$ exact match on all 36 persistent pairs; negative ablations for local-domain-only evaluation of hard premise of $\tilde\exists$ and $(\Rightarrow \forall)$)
- `CHECK_7=PASS lj_validities=2 converse_countermodel=1` ($\forall x(p(x)\to q(x)) \Rightarrow \forall x\,p(x)\to\forall x\,q(x)$, $\exists x\forall y\,p(x,y)\Rightarrow \forall y\exists x\,p(x,y)$, and countermodel to converse)
- `CHECK_8=PASS congruence_and_forall_inst=True` (term congruence $\sim_a$ with function symbol $f$ and constant $c$ across expanding domains $D_0=\{0,1\} \subseteq D_1=\{0,1,2\}$)
- `ALL_CHECKS_PASSED` / `PASS`

## Scope and Non-Claims

- **§8 Part 1** (independent semantic characterization of basic constructive connectives) is **not** claimed.
- **Strong decidability** (AL2010 Thm. 7.4) holds for $k = 0$ and fails for $k \ge 1$ ($\mathbf{LJ}$ is undecidable).
- **Equality and second-order quantifiers** (e.g. Henkin quantifiers) are out of scope; **empty domains** are excluded ($D_a \neq \emptyset$).
- **Algorithmic cut-elimination** and **necessary conditions for standard (weak) cut-elimination** are not claimed (cf. AL2010 Def. 6.7, Remark 6.15; `[5]` Example 4.11).
- Proofs work directly on $\alpha$-equivalence classes with capture-avoiding substitution (so the free-variable condition is automatically satisfied); Corollary 4.4 assumes $\mathcal{L}^n_k(\mathrm{Con}) \subseteq \mathcal{L}$ for every $(n, k)$-ary quantifier $Q$ of $\mathcal{L}$ (as in `[5]` Def. 2.1 / Thm. 4.7).
- [verify.py](verify.py) checks only finite structures, coherence examples, and ablations—not the transfinite Henkin completeness proof itself.
- This document, [PROOF.md](PROOF.md), and [verify.py](verify.py) are not externally peer-reviewed and not formalized in Lean 4.
