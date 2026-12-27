---
title: "Exact Complexity of Termination for Right-Shallow Right-Linear and Flat TRSs"
slug: "barguno-lmcs2010-right-shallow-trs-complexity"
status: reported
outcome: proved
owner: scout-1
updated: "2026-12-27T09:48:08Z"
source: "Luis Barguñó, Guillem Godoy, Eduard Huntingford, and Ashish Tiwari, Termination of Rewriting with Right-Flat Rules Modulo Permutative Theories, Logical Methods in Computer Science 6(3:8), 2010, pp. 1–20 (submitted 2009-12-04, published 2010-08-25; 20 PDF pp., 261,096 B), §9 p. 19"
identifiers: ["doi:10.2168/LMCS-6(3:8)2010", "arXiv:1006.0706v3", "lmcs:821"]
doi: "10.2168/LMCS-6(3:8)2010"
vor_url: "https://lmcs.episciences.org/821"
vor_pdf_url: "https://lmcs.episciences.org/821/pdf"
vor_pdf_sha256: "cd0e1182b274b5975ae7277d7898579d0a6d9f263e5bc986aab2c366dd57fae6"
license: "CC BY-ND 2.0 (Creative Commons Attribution-NoDerivs License, http://creativecommons.org/licenses/by-nd/2.0/, PDF p. 20; Episciences landing page lists https://arxiv.org/licenses/nonexclusive-distrib/1.0)"
published: "2010-08-25"
area: "Term rewriting / computational complexity / decidability"
problem_type: "exact complexity (PSPACE-complete for (a) right-shallow right-linear termination, (c) shallow/flat innermost termination, and (b.1) shallow right-linear innermost termination; general non-left-shallow (b.2) tightened to EXPSPACE)"
---

# Exact Complexity of Termination for Right-Shallow Right-Linear and Flat TRSs

## Problem Statement (Verbatim)

Source: Luis Barguñó, Guillem Godoy, Eduard Huntingford, and Ashish Tiwari, *Termination of Rewriting with Right-Flat Rules Modulo Permutative Theories*, *Logical Methods in Computer Science* **6**(3:8), 2010, pp. 1–20 (`doi:10.2168/LMCS-6(3:8)2010`, `lmcs:821`, `arXiv:1006.0706v3`; submitted `2009-12-04`, published `2010-08-25`; served VoR PDF `261,096` B, `20` pp. == `pp. 1–20`, `0` errata, SHA-256 `cd0e1182b274b5975ae7277d7898579d0a6d9f263e5bc986aab2c366dd57fae6`; license PDF p. 20 `CC BY-ND 2.0`; preliminary conference version *RTA 2007*, `doi:10.1007/978-3-540-73449-9_16`).

A term rewriting system (TRS) rule $l \to r$ is *right-shallow* if every variable in $r$ occurs at depth at most $1$, *right-linear* if every variable occurs at most once in $r$, *right-flat* if $r$ has height at most $1$, and *flat* if both $l$ and $r$ have height at most $1$. A *permutative theory* $E$ is a symmetric finite set of linear flat rules satisfying $\mathrm{height}(l) = \mathrm{height}(r)$ and $V(l) = V(r)$. The paper proves decidability (in `2-EXPTIME`, with a `PSPACE`-hardness lower bound in Theorem 7.1, p. 15) of:
- **(a)** termination of right-shallow right-linear TRSs (plain and modulo permutative $E$);
- **(b)** innermost termination of right-shallow right-linear TRSs (plain and modulo permutative $E$);
- **(c)** innermost termination of shallow (equivalently, flat) TRSs (plain and modulo permutative $E$).

**Open problem (§9, p. 19, verbatim):**

> *"For the decidable problems, the complexity of the given algorithms is doubly exponential, whereas we have also provided a PSPACE-hardness lower bound. It is unclear whether both upper and lower bounds can be improved in some way. As further work it would be interesting to fix the exact complexity of these problems, but also to consider other classes of TRS, for example, classes defined by imposing syntactic restrictions not on the original TRS, but on the dependency pairs of the TRS [WS06, USS10]."*

## Resolution Summary (`outcome: proved`)

The complete self-contained proof is in [PROOF.md](PROOF.md) with pure-integer verification in [verify.py](verify.py).

- **Problem (a) — `PSPACE`-complete (Theorem 2.5):** Termination of right-shallow right-linear TRSs (plain $E = \emptyset$ and modulo arbitrary permutative theories $E$) is **exact `PSPACE`-complete**, collapsing the `2-EXPTIME` upper bound via the Cartesian Factorization Theorem (Theorem 2.1), constant-dependency DAG decomposition (Lemma 1.4), and recursive Savitch reachability on lazy-subset graphs $\mathcal{H}_s$ in deterministic space $O(m^2 K^3 + |R| K^2)$.
- **Problem (c) — `PSPACE`-complete (Theorem 3.5):** Innermost termination of shallow (equivalently, flat) TRSs (plain and modulo arbitrary permutative theories $E$) is **exact `PSPACE`-complete**, via `PSPACE` $E$-aware flattening (Lemma 1.3), the Normal-Form Type Automorphism (Lemma 3.1), and the exact $2m$-capped $E$-orbit multiplicity oracle `CountAtLeast` (Lemma 3.2, Lemma 3.4) in deterministic space $O(m^2 K(K + \log m)^2)$.
- **Problem (b.1) — `PSPACE`-complete (Corollary 3.6):** Innermost termination of shallow right-linear TRSs (plain and modulo permutative $E$) is **exact `PSPACE`-complete** as an immediate corollary of Theorem 3.5.
- **Problem (b.2) — Tightened to `EXPSPACE` (§4, still open between `PSPACE` and `EXPSPACE`):** For general (non-left-shallow) right-shallow right-linear TRSs, innermost termination is tightened from `2-EXPTIME` to **`EXPSPACE`** via Savitch on Corollary 4.9 terms of height $\le 1 + K$, accompanied by an explicit 4-schema obstruction showing why Cartesian Factorization and flat type automorphisms do not directly apply.

## Verification

Command:
```sh
.venv/bin/python -B -W error -u targets/barguno-lmcs2010-right-shallow-trs-complexity/verify.py
```

Stdout (exit code `0`):
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] nodes=20594
CAP_LEMMA_OK pairs_checked=78
E_AWARE_STEP_A_OK=PASS thm71_instances=2
PROBLEM_A_OK cartesian_fact_ok=82 handcrafted=8 fuzz_agree=200 recursive_oracle_agree=30
PROBLEM_C_OK handcrafted=6 fuzz_agree=243 recursive_oracle_agree=25
COUNT_ORBITS_LEXMIN_OK cases=3 three_cycle=(1, 2, 2) e_bug=(1, 2, 2) monster=(1, 1)
PROBLEM_B_OBSTRUCTION_OK off_diagonal_pairs=12 of 16
ALL_CHECKS_PASSED
```

[verify.py](verify.py) (`2,438` lines) imports only `ast` and `sys`, uses only exact integer `+`, `-`, `*` arithmetic (`binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=['Not', 'USub']`, `open_calls=1` at line `10`; `open` also appears as attribute check/string literal inside `ast_self_audit` at lines `34, 37`; `float`/`complex` appear only inside `ast_self_audit` at line `16` as string literals in `banned` and at line `28` as `ast.Name` references), and contains zero floats, complex numbers, division, modulo, exponentiation, bitwise, or shift operations.

## Scope and Non-Claims

- Status is `candidate` (`outcome: proved`); [PROOF.md](PROOF.md) and [verify.py](verify.py) are **not externally peer-reviewed and not formalized in Lean 4**.
- Exact `PSPACE`-completeness is proved for **(a)** (right-shallow right-linear termination), **(c)** (shallow/flat innermost termination), and **(b.1)** (shallow right-linear innermost termination), both plain and modulo arbitrary permutative theories $E$.
- For general non-left-shallow **(b.2)** (right-shallow right-linear innermost termination), only the `EXPSPACE` upper bound (tightened from `2-EXPTIME`) and the 4-schema obstruction are proved; **(b.2) is not claimed `EXPSPACE`-complete**, and closing the `PSPACE`-vs-`EXPSPACE` gap remains open. The secondary remark in §9 on syntactic restrictions on dependency pairs (`[WS06, USS10]`) is not addressed.
- [verify.py](verify.py) validates finite handcrafted and randomized instances against bounded-height ground-flat $R/E$ oracles and exact Pascal checks of Lemma 3.2; the general `PSPACE` and `EXPSPACE` results rest on the written mathematical proofs in [PROOF.md](PROOF.md).
