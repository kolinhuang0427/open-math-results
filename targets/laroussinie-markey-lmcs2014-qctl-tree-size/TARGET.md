---
slug: "laroussinie-markey-lmcs2014-qctl-tree-size"
title: "Exact Formula Complexity of Q^kCTL Model Checking Under Structure Semantics with Standard Tree Size"
source: "François Laroussinie and Nicolas Markey, 'Quantified CTL: Expressiveness and Complexity', Logical Methods in Computer Science 10(4:17), 2014, pp. 1–45 (submitted Apr 5, 2013, published Dec 26, 2014; 0 errata), Table 1 & footnote 11, p. 34"
doi: "10.2168/LMCS-10(4:17)2014"
identifiers: ["doi:10.2168/LMCS-10(4:17)2014", "arXiv:1411.4332v2", "lmcs:1029"]
vor_url: "https://lmcs.episciences.org/1029"
vor_pdf_url: "https://lmcs.episciences.org/1029/pdf"
vor_pdf_sha256: "8b18a4d3fe2f011d05e7a9ab9dfdde1685be1c35a1d83579158dc51cf5ad9860"
license: "CC BY-ND 2.0"
status: reported
outcome: proved
owner: scout-5
updated: "2026-12-28T06:08:16Z"
---

# Exact Formula Complexity of $\mathrm{Q}^k\mathrm{CTL}$ Model Checking (Standard Tree Size)

> **Disclaimer:** Candidate resolution closing the gap in Table 1, footnote 11 (p. 34) of Laroussinie and Markey (2014) for every fixed $k \ge 1$ under structure semantics with standard syntax-tree size (no DAG sharing). **Not externally peer-reviewed and not formalized in Lean 4.**

## Primary Source & VoR Provenance

- **Paper:** François Laroussinie and Nicolas Markey, *"Quantified CTL: Expressiveness and Complexity"*, *Logical Methods in Computer Science* **10**(4:17), 2014, pp. 1–45 (`submitted Apr. 5, 2013`; PDF p. 1 *Published Dec. 26, 2014*; Episciences metadata `citation_publication_date`: `2014-12-25`; **12.0 years** since publication).
- **Canonical landing page & VoR PDF:** [`https://lmcs.episciences.org/1029`](https://lmcs.episciences.org/1029) (`0` errata; PDF p. 45 states `CC BY-ND 2.0`), PDF [`https://lmcs.episciences.org/1029/pdf`](https://lmcs.episciences.org/1029/pdf) (`610,660` bytes, `45` pages matching published `pp. 1–45`, SHA-256 `8b18a4d3fe2f011d05e7a9ab9dfdde1685be1c35a1d83579158dc51cf5ad9860`).
- **Preprint self-deposit:** `arXiv:1411.4332v2` (`45` pages, `610,660` bytes, SHA-256 `8b18a4d3fe2f011d05e7a9ab9dfdde1685be1c35a1d83579158dc51cf5ad9860` — **byte-identical** to the VoR PDF; no later versions).

## Open Question (Verbatim)

Under the structure semantics for $\mathrm{QCTL}$ (§2.3.1, p. 6), $\mathcal{S}, q \models_s \exists p.\,\phi$ iff there exists an $(\mathrm{AP} \setminus \{p\})$-equivalent labelling $\mathcal{S}'$ of $\mathcal{S}$ with $\mathcal{S}', q \models_s \phi$. Measuring a formula by its **standard (syntax-tree) size** $|T_\phi|$ rather than its compressed DAG size (§2.2, pp. 5–6), Table 1 (*Results for the structure semantics*, p. 34) gives the formula complexity of $\mathrm{Q}^k\mathrm{CTL}$ model checking as $\Delta_{k+1}^P[O(\log n)]$-complete for DAG size, with footnote 11 stating verbatim:

> *"Hardness in $\Delta^P_{k+1}[O(\log n)]$ for the formula-complexity of $\mathrm{Q}^k\mathrm{CTL}$ model checking only holds when considering the DAG-size of formulas. With the standard size, the problem is $\mathrm{BH}(\Sigma^P_k)$-hard, and in $\Delta^P_{k+1}[O(\log n)]$."*

## Resolution Summary

See [`PROOF.md`](PROOF.md) for the complete self-contained proof.

- **Main Theorem:** For every fixed integer $k \ge 1$, under the structure semantics, the formula complexity of $\mathrm{Q}^k\mathrm{CTL}$ model checking with standard syntax-tree size $|T_\phi|$ (zero DAG sharing) is **$\Delta_{k+1}^P[O(\log n)]$-complete**, already hard under logarithmic-space many-one reductions ($\le_m^L$) over the fixed one-state self-loop Kripke structure $\mathcal{S} = (\{q\}, \{(q, q)\}, \ell)$ with $\ell(q) = \emptyset$. This holds for both the quantifier-depth definition of $\mathrm{Q}^k\mathrm{CTL}$ (§2.4, p. 8) and the quantifier-alternation variant (p. 8).
- **Proof idea:** Replace recursive DAG-shared parity subformulas by a monotone subset guess $y \le a$ combined with a polynomial-size carry DP formula $\mathrm{Carry}_m(y, c)$ merged into a single prenex $\Sigma_k$ prefix $\psi_r \in \mathrm{EQ}^k\mathrm{CTL}$ (deciding $r \le r^* = \sum a_j$), and combine $O(m)$ disjoint copies at top level inside $\mathrm{CTL}[\mathrm{EQ}^k\mathrm{CTL}] \subseteq \mathrm{Q}^k\mathrm{CTL}$. Both a short reduction from $\mathrm{PARITY}(\Sigma_k^P)$ and a fully self-contained direct reduction from any $\mathrm{P}^{\Sigma_k^P[O(\log n)]}$ Turing machine (using uniform $\tau_0 \in \mathrm{EQ}^k\mathrm{CTL}$) are included in `PROOF.md`.
- **Gate 2 novelty receipt:** [`notes/novelty-g2-watch-2.md`](notes/novelty-g2-watch-2.md) returned **`G2_PASS`** (`OCv2 26/26` citers resolved, `15` disjoint non-self non-VoR OA PDFs / `404` pp. scanned, `0` hits resolving footnote 11).

## Verification

Command: `.venv/bin/python -B -W error -u targets/laroussinie-markey-lmcs2014-qctl-tree-size/verify.py` (exit `0`, imports `['ast', 'sys']`, pure exact integer `+`, `-`, `*` arithmetic, zero floats/div/mod/pow/shifts/bitwise ops, single `open` call in `self_audit()`):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not'] fconsts=0 open_calls=1 nodes=3561
CLEAN_LM14_QCTL_TREE_OK carry_vectors=126 parity_vectors=62 direct_cases=24 merge_k2_cases=2048 size_checks=10 source_checks=1
ALL_CHECKS_PASSED
```

Checks: DP correctness & exhaustive uniqueness of $\mathrm{Carry}_m(y, c)$ ($126$ vectors, $m = 1..6$, all $2^6 = 64$ assignments to $c$ at $m = 3$), exact $\psi_r$ and $\Theta_{\mathrm{parity}}$ ($62$ vectors, $m = 1..5$), direct adaptive query-tree $\Theta(x)$ ($24$ cases, 3 predicates at $m = 3$), exhaustive $k = 2$ prenex-merge identity ($2048$ cases), exact unexpanded `{IFF, OR, AND}` and literal primitive $\{\neg, \lor, \mathrm{var}\}$ syntax-tree node counts of $\mathrm{Carry}_m$ ($m = 1..10$), and finite structure-semantics checks of §2.2–2.3 formulas (`selfloop`, `uniq(p)`, `EX_1(p)`, Eq. (2.1)).

## Scope and Non-Claims

- Covers every **fixed** integer $k \ge 1$ under **structure semantics** with **standard syntax-tree size** (no DAG sharing; proposition-name lengths add at most an $O(\log n)$ factor). For $k = 0$, $\mathrm{BH}(\Sigma_0^P) = \mathrm{P} = \Delta_1^P[O(\log n)]$ already coincides, and fixed one-state model checking is trivial.
- Makes no claim for non-fixed (varying) $k$ or for the tree semantics.
- `verify.py` validates finite instances only; it is not a machine-checked proof of the general asymptotic theorem.
- Not externally peer-reviewed and not formalized in Lean 4.
