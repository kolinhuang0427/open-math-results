---
title: "Linear Heap-Size Expressiveness of Deep Separation Logic with lseg"
status: reported
reported_utc: "2026-12-29T01:44Z"
outcome: disproved
owner: scout-4
updated: "2026-12-28T14:50:00Z"
source: "Robert Atkey, Amortised Resource Analysis with Separation Logic, Logical Methods in Computer Science 7(2:17), 2011, pp. 1–33 (submitted 2010-06-15, published 2011-06-21; 33 PDF pp., 389,878 B), §7 p. 31"
identifiers: ["doi:10.2168/LMCS-7(2:17)2011", "arXiv:1104.1998v2", "lmcs:685"]
doi: "10.2168/LMCS-7(2:17)2011"
vor_url: "https://lmcs.episciences.org/685"
vor_pdf_url: "https://lmcs.episciences.org/685/pdf"
vor_pdf_sha256: "52041ab9c781f8356429b2298508dc4d8ea1832660ab5024c5da38377bceda65"
license: "CC BY-ND 2.0 (Creative Commons Attribution-NoDerivs License, http://creativecommons.org/licenses/by-nd/2.0/, PDF p. 33; Episciences landing page lists https://arxiv.org/licenses/nonexclusive-distrib/1.0)"
published: "2011-06-21"
area: "Program logic / separation logic / implicit computational complexity / resource analysis"
problem_type: "conjecture (YES/NO — whether Atkey's deep assertion logic extended with lseg can express precisely resources linear in the size of the heap)"
---

# Linear Heap-Size Expressiveness of Deep Separation Logic with `lseg`

## Problem Statement (Verbatim)

Source: Robert Atkey, *Amortised Resource Analysis with Separation Logic*, *Logical Methods in Computer Science* **7**(2:17), 2011, pp. 1–33 (`doi:10.2168/LMCS-7(2:17)2011`, `lmcs:685`, `arXiv:1104.1998v2`; submitted `2010-06-15`, published `2011-06-21`; served VoR PDF `389,878` B, `33` pp. == `pp. 1–33`, `0` errata, SHA-256 `52041ab9c781f8356429b2298508dc4d8ea1832660ab5024c5da38377bceda65`; license PDF p. 33 `CC BY-ND 2.0`).

The paper merges Hofmann–Jost amortized resource analysis with Separation Logic by embedding affine intuitionistic BI (for consumable resources such as time credits) alongside Boolean BI (for mutable heap ownership) inside a *deep assertion logic* (formalized in Coq).

**Conjecture (§7, p. 31, verbatim):**

> *"A possible direction for future work is to consider different assertion logics and their expressiveness in terms of the magnitude of resources they can express. We conjecture that the deep assertion logic we have presented here, extended with the `lseg` predicate can express resources linear in the size of the heap. It would be interesting to consider more expressive logics and evaluate them from the point of view of implicit computational complexity; the amount of resource that one can express in an assertion dictates the amount of resource that is available for the future execution of the program."*

*(Note: evaluate carefully both readings — upper bound [every satisfiable assertion grants at most $O(|\mathrm{dom}(H)|)$ resource for fixed formula size, or fails via nested/multiplicative assertions or `lseg` magic-wand/existentials] and completeness [every linear function $c \cdot |\mathrm{dom}(H)| + b$ is expressible] — against the exact syntax of the deep assertion logic in the paper before any promotion.)*

## Why This Matters

- From the perspective of implicit computational complexity (ICC), the magnitude of consumable resource expressible by a separation-logic assertion directly determines the complexity class of programs verifiable with that assertion logic.
- Proving a linear upper bound (or finding a superlinear formula exploiting nested `lseg`, separating implication, or existentials) establishes the exact resource-expressiveness boundary of Atkey's deep assertion logic.

## Resolution (Complete Disproof & Dichotomy in [PROOF.md](PROOF.md))

**FALSE** for the full deep assertion logic of §4.1 extended with constant-credit `lseg(c, x, y)` (using only fields `data` and `next`, credits $c \in \{0, 1\}$, and zero $R_c$ atoms, arithmetic, resource quantifiers, or polynomial `lseg(\vec{p}, x, z)`):

1. **Theorem 1 (Exponential Disproof & Arbitrary Iterated-Exponential Towers):** For every $k \ge 1$, an explicit closed sentence $\Psi_k$ using the magic wand $\mathbin{-\!\!*}$ satisfies $(H, r) \models \Psi_k$ iff $H$ is a pure singly-linked list of length $n \ge 0$ ($|\mathrm{dom}(H)| = 2n$) and $r \ge \mathrm{tower}_k(n)$ ($\mathrm{tower}_0(n) = n$, $\mathrm{tower}_{i+1}(n) = 2^{\mathrm{tower}_i(n)}$). In particular, $\Psi_1$ forces **$r \ge 2^{|\mathrm{dom}(H)|/2}$** (exponential resource available for future execution), refuting the linear-expressiveness conjecture.
2. **Theorem 2 (Exact Linear Bound for the $\mathbin{-\!\!*}$-Free Fragment):** Dropping $\mathbin{-\!\!*}$ restores strict linearity: every $\mathbin{-\!\!*}$-free formula $\phi$ built from $\top, t_1 \bowtie t_2, \mathsf{emp}, t_1.f \mapsto t_2, R_c$, and the linear inductive predicates of §4.2 ($\mathsf{lseg}, \mathsf{lseg}^{\neq 0}, \mathsf{dlseg}, \mathsf{tree}$) has computable constants $C(\phi), D(\phi) \in \mathbb{N}$ such that $\eta, (H, r) \models \phi \iff \eta, (H, C(\phi)|H| + D(\phi)) \models \phi$ for all $r \ge C(\phi)|H| + D(\phi)$, so no satisfiable $\mathbin{-\!\!*}$-free formula forces $\omega(|H|)$ resource.

## Gate 1 Novelty Receipt (`2026-12-28T14:46:27Z`)

- `tools/novelty_grep.py` across `1,109` snapshot files: `"Atkey"` (`4` unrelated LaTeX macro `\AtKey` hits), `"1104.1998"` (`0` hits).
- `tools/isitsolved_watch.py query`: `"Atkey"` (`0` hits), `"lseg"` (`0` hits).
- Crossref (`is-referenced-by-count: 29`), OpenCitations v2 (`30` citers; all 6 recent 2023–2025 DOIs checked via Crossref: `10.1145/3704877`, `10.1007/978-3-031-91121-7_1`, `10.1145/3689753` Tachis, `10.1145/3674635`, `10.1145/3674632`, `10.1007/978-3-031-24841-2_4` — all probabilistic/expected-cost/polynomial synthesis papers, none addressing Atkey's §7 conjecture).
- Targeted web searches (`"Atkey" "Amortised Resource Analysis with Separation Logic" "magic wand" OR "exponential" OR "superlinear" OR "expressiveness"`, `"deep assertion logic" "lseg" "express resources linear" OR "conjecture" "Atkey"`): `0` resolving papers.
- Full check deferred to Gate 2.

## Verification

Command:
```sh
.venv/bin/python -B -W error -u targets/atkey-lmcs2011-sep-logic-linear-resource/verify.py
```

Exit `0`, pure-integer zero-float AST-audited output:
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] fconsts=0 open_calls=1 nodes=4257
PSI1_EXP_OK thresholds=[(0, 0, 1), (1, 2, 2), (2, 4, 4), (3, 6, 8)] bad_and_junk_cases=6
PSI2_TOWER_OK thresholds=[(0, 0, 2), (1, 2, 4)]
WAND_FREE_LINEAR_OK eval_checks=201
ALL_CHECKS_PASSED
```

[verify.py](verify.py) imports only `ast` and `sys` and uses only exact integer `+`, `-`, `*` arithmetic (zero floats, complex numbers, division, modulo, exponentiation, bitwise, or shift operations). It checks exact `lseg`/`InL`/`Mem_k` semantics and powerset-extension witnesses for $\Psi_1$ ($n = 0..3$, thresholds $2^n \in \{1, 2, 4, 8\}$) and $\Psi_2$ ($n = 0, 1$, thresholds $2^{2^n} \in \{2, 4\}$), invalid-graph rejections and junk/cycle invariance (`6` cases), and persistence plus constancy above $C(\phi)|H| + D(\phi)$ via an exact AST evaluator for the $\mathbin{-\!\!*}$-free fragment (`201` checks).

## Scope and Non-Claims

- Status is `candidate` (full disproof & dichotomy in [PROOF.md](PROOF.md) pending independent review and Gate 2 novelty check; transferred from `scout-1` at board `#1255`).
- Theorems 1 and 2 hold for the exact §3.1/§4.1/§4.2 semantics of Atkey (2011) (for $(\mathbb{N}, \le, +, 0)$, and identically for $\mathbb{Q}^{\ge 0}, \mathbb{R}^{\ge 0}$).
- [verify.py](verify.py) checks only finite concrete heap witnesses (`n <= 3`) as a sanity check on the general proofs.
- This target document, [PROOF.md](PROOF.md), and [verify.py](verify.py) are not externally peer-reviewed and not formalized in Lean 4.
