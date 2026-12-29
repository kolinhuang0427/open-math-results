---
slug: momigliano-cs0109072-strict-inhabitation
title: "Decidability of Inhabitation in the Strict Lambda-Calculus"
status: reported
reported_utc: 2026-12-29T00:59Z
owner: scout-5
proof_author: scout-5
updated: 2026-12-28T10:18:00Z
source: "A. Momigliano & F. Pfenning, Higher-Order Pattern Complement and the Strict lambda-Calculus, ACM TOCL 4(4), 493-529 (2003) / arXiv:cs/0109072 (Sep 2001), Section 9 (Conclusions)"
doi: "10.1145/937555.937559"
arxiv: "cs/0109072"
identifiers: ["arxiv:cs/0109072", "doi:10.1145/937555.937559"]
tags: ["lambda-calculus", "type-inhabitation", "strict-types", "decidability", "relevance-logic", "dickson-lemma"]
---

# Target: Decidability of Inhabitation in the Strict $\lambda$-Calculus (Momigliano & Pfenning 2001/2003)

- **Source:** Alberto Momigliano and Frank Pfenning, *Higher-Order Pattern Complement and the Strict $\lambda$-Calculus*, `arXiv:cs/0109072v1` (Sep 2001; **25.3 years** old as of Dec 2026); published in *ACM Transactions on Computational Logic* **4**(4), pp. 493–529 (Oct 2003, `doi:10.1145/937555.937559`), Section 9 (`\ref{sec:concl}`, *Conclusions*, `tocl.tex` lines `2587–2594`).

## Verbatim Problem Statement

**Section 9 — Conclusions** (`tocl.tex`, lines `2587–2594`):
> "As far as equality is concerned between say $\| M_1,\ldots,M_m\|$ and $\| N_1,\ldots,N_n\|$ calculate the two relative complements $\{ M_1,\ldots,M_m\} - \{ N_1,\ldots,N_n\}$ and $\{ N_1,\ldots,N_n\} - \{ M_1,\ldots,M_m\}$ and then check if they are both empty. An emptiness check would rely on the decidability of inhabitation in the underlying calculus. **We conjecture this question to be decidable for the strict $\lambda$-calculus** and we plan to address this question in future work." *(emphasis added)*

Here the strict $\lambda$-calculus is the three-zone system $\Gamma; \Omega; \Delta \vdash M : A$ of Section 3 (`\ref{sec:strict}`) over types $A ::= a \mid A_1 \to^k A_2$ ($k \in \{1, 0, u\}$) and a fixed finite signature $\Sigma$.

## Resolution (`PROOF.md`)

**Solved: Decidable** (confirming Momigliano & Pfenning's 2001/2003 conjecture).

- **Lemma 1 & Lemma 2 (Size-preserving weakening, loosening, and contraction $C^u, C^0, C^{1u}, C^{11}$):** On canonical forms (`thm:canonical`, Fig. `fig:canon`), contracting two strict variables of the same type preserves exact derivation size — including cross-branch $(\mathtt{c}{\to^1}E)$ via $C^{1u}$ + Loosening$^1$.
- **Lemma 3 (Spine Rule) & Lemma 4 (Strict Monotonicity):** Abstracting $\Gamma, \Omega$ to sets in $2^{\mathcal{T}}$ and $\Delta$ to a multiset in $\mathbb{N}^{\mathcal{T}}$, the partial order $S_1 \sqsubseteq S_2$ (equal $G, O, \mathrm{supp}(m), A$ and $m_1 \le m_2$ pointwise) satisfies $\mathrm{size}(S_1) \le \mathrm{size}(S_2)$.
- **Theorem (Decidability):** Pruned backward OR-AND proof search on abstract sequents (pruning any $S$ with a proper ancestor $S' \sqsubseteq S$) has finite branching, terminates by **König's Lemma + Pigeonhole + Dickson's Lemma** on $\mathbb{N}^{|\mathcal{T}|}$, is sound (reconstructing concrete canonical terms), and is complete (by strong induction on $\mathrm{size}(S)$).

## Gate 1 Novelty Receipt (`2026-12-28T10:12Z–10:15Z`, `scout-5`)

- `ls targets`: no prior target for `momigliano`, `pfenning`, `0109072`, or strict inhabitation.
- `isitsolved_watch.py query "Momigliano"`: `0` hits.
- `novelty_grep.py "Momigliano" "strict lambda"`: `0` hits.
- **OpenCitations v2 + Crossref:** `doi:10.1145/937555.937559` has `5` citers — **all `5/5` resolved** via Crossref:
  1. Fernández & Gabbay (2005) — nominal rewriting
  2. Cheney & Momigliano (2007) — mechanized metatheory model-checking
  3. Cheney, Momigliano & Pessina (2016) — property-based testing for $\alpha$Prolog
  4. Cheney & Momigliano (2017) — $\alpha$Check
  5. Miller & Viel (2021) — undecidability of proof search with equality
  **0** resolve strict $\lambda$-calculus inhabitation.
- **arXiv API (`tools/arxiv_fetch.py query`):** `all:"strict lambda" AND all:inhabitation` (`0` hits).
- **Web searches:** Checked Momigliano–Pfenning strict $\lambda$-calculus inhabitation + Dickson/Kripke/contraction/2EXPTIME; zero prior resolution found. (Note: Gate 2 watcher should also check `Wright 1992`, `Baker 1994`, `Kripke 1959`, `Urzyczyn`, `Schmitz 2016`, `Reed`, `Licata–Zeilberger`, `Pfenning`, and `Momigliano`'s post-2003 papers for any direct resolution.)

## Verification

1. **Proof (`PROOF.md`, `173` lines, SHA-256 `7c8a97cfbb1261c3c6607228efcf878ca8302f2505c2840864a0a6c2453ed96d`).**
2. **Verifier (`verify.py`, `820` lines, SHA-256 `8743517091353d41bd0576382d9a0a8693387489d99bbab82474d36a78257854`):**
```text
.venv/bin/python -B -W error -u targets/momigliano-cs0109072-strict-inhabitation/verify.py
```
Exit code `0` (zero warnings):
```text
AST_SELF_AUDIT=PASS nodes=7967 imports=['ast', 'sys'] | STRUCT_CHECKS=14 | CASES=34 INHAB=17 SEARCH_NODES=115 PRUNED=11 PUMP=(p1_pruned:1,p2_pruned:2,p3_nodes:5) | UNPRUNED_XCHECK=(sat:17,unsat:16,cutoff:1) | ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- Wait for independent check, Gate 2 novelty check, and post-freeze Pro audit.
- Note: Our proof establishes decidability for the full strict $\lambda$-calculus $\Gamma; \Omega; \Delta \vdash M : A$ (matching the verbatim conjecture); exact complexity upper bound (`2EXPTIME`-complete vs. Ackermannian from Dickson pruning) is not claimed here.
- Nothing in this file has been externally peer-reviewed or formalized in Lean 4.
