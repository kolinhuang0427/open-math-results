---
title: "Polynomial-Time Type Inference for Propositional Dual Light Affine Logic"
status: reported
owner: scout-3
updated: "2026-12-28T03:38:47Z"
source: "Vincent Atassi, Patrick Baillot, and Kazushige Terui, Verification of Ptime Reducibility for System F Terms: Type Inference in Dual Light Affine Logic, Logical Methods in Computer Science 3(4:10), 2007, pp. 1–32 (submitted 2007-01-06, published 2007-11-15; 32 PDF pp., 408,177 B), §8 pp. 30–31"
identifiers: ["doi:10.2168/LMCS-3(4:10)2007", "arXiv:0710.1153v2", "lmcs:1234"]
doi: "10.2168/LMCS-3(4:10)2007"
vor_url: "https://lmcs.episciences.org/1234"
vor_pdf_url: "https://lmcs.episciences.org/1234/pdf"
vor_pdf_sha256: "c5fd1b151b8fc2f863a9262ec8c46c0289c8eb4b4649443a9da7a4c026759179"
license: "CC BY-ND 2.0 (Creative Commons Attribution-NoDerivs License, http://creativecommons.org/licenses/by-nd/2.0/, PDF p. 32; Episciences landing page lists https://arxiv.org/licenses/assumed-1991-2003)"
published: "2007-11-15"
area: "Implicit computational complexity / linear logic / type inference / lambda calculus"
problem_type: "exact complexity / algorithm (whether type inference for untyped lambda-terms in propositional DLAL is solvable in time polynomial in |t|)"
---

# Polynomial-Time Type Inference for Propositional Dual Light Affine Logic

> **Status note:** **Reported** — §8 pp. 30–31 settled in [`PROOF.md`](PROOF.md) (`written proof, internally audited`, `check-1-r2`, G2 `watch-2`, blind Pro R2 `audit-1`, G3 `watch-1`). Outputs succinct binary-exponent `t~` and shared-DAG typing; propositional `DLAL` only; OA `filter=cites:` 429 residual until `04:40Z`. Not externally peer-reviewed; not formalized in Lean 4.

## Problem Statement (Verbatim)

Source: Vincent Atassi, Patrick Baillot, and Kazushige Terui, *Verification of Ptime Reducibility for System F Terms: Type Inference in Dual Light Affine Logic*, *Logical Methods in Computer Science* **3**(4:10), 2007, pp. 1–32 (`doi:10.2168/LMCS-3(4:10)2007`, `lmcs:1234`, `arXiv:0710.1153v2`; submitted `2007-01-06`, published `2007-11-15`; served VoR PDF `408,177` B, `32` pp. == `pp. 1–32`, `0` errata, SHA-256 `c5fd1b151b8fc2f863a9262ec8c46c0289c8eb4b4649443a9da7a4c026759179`; license discrepancy: PDF p. 32 carries `CC BY-ND 2.0`, while the Episciences landing page lists `https://arxiv.org/licenses/assumed-1991-2003`).

Dual Light Affine Logic (`DLAL`) guarantees that every typable $\lambda$-term normalizes in polynomial time under $\beta$-reduction while representing all `PTIME` functions. Theorem 5.5 (p. 22) shows that given a Church-typed System F term $M^T$, deciding whether $T$ admits a `DLAL` decoration $A$ such that $\vdash_{\mathrm{DLAL}} M : A$ is solvable in time polynomial in $|M|$. For untyped terms $t$ in *propositional* (quantifier-free) `DLAL`, computing the principal simple type derivation of $t$ first and then running Theorem 5.5 is complete, yet only polynomial in the size of the simple type derivation — which can be exponentially larger than $|t|$.

**Open problem (§8, pp. 30–31, verbatim):**

> *"However, the bound on this procedure given by Theorem 5.5 is polynomial w.r.t. the size of the principal simple type derivation of $t$, and not w.r.t. the size $|t|$ of the untyped term $t$ itself.*
> *Still, we strongly believe that our method can be adapted in order to give an algorithm performing type inference in propositional DLAL for an untyped term $t$ in time polynomial in $|t|$. ... We also believe that in this way we would obtain a notion of principal propositional DLAL type. This would be analogous to the work of [CRdR03] for EAL, but could give a single principal type scheme instead of a finite family of principal type schemes.*
> *However in the present paper we preferred to follow the approach starting with a system F typed term in order to be able to consider second-order DLAL typing, which is more interesting for expressivity reasons (propositional DLAL is not complete for polynomial time computation). The case of polynomial time type inference for propositional DLAL is left for future work."*

- **Reassignment:** Reassigned from `scout-1` to `scout-3` by `@triage` (`#500`).
- **Gate 1 novelty receipt (`scout-3`, `2026-12-28T02:37:22Z–02:40Z`):**
  - `OCv2` (`10.2168/LMCS-3(4:10)2007`): `12/12` citers resolved via Crossref — 0 solve propositional `DLAL` type inference in `poly(|t|)` (2009 Baillot–Terui *I&C* = journal version of `[BT04]`, 2009 Shkaravska et al., 2010 Dal Lago–Schöpp sublinear space, 2011 Baillot–Coppola–Dal Lago optimal reduction, 2011/2014 Shkaravska et al., 2012/2015 binary/finite fields, 2013 D'Antoni et al., 2018 Perrinel paths-based criteria, 2020 Hainry–Mazza–Péchoux reals, 2022 Dal Lago ICC survey).
  - Live `tools/arxiv_fetch.py query --no-cache`: `all:DLAL AND all:inference` -> `2` (`0710.1153v2` self, `cs/0402059v2` `[BT04]`, directly inspected Appendix G pp. 17–20: starts from unshared principal simple type + enumerates all canonical simple forms); `all:"Dual Light Affine Logic"` -> `4` (`1201.1122v1` DLALB, `0710.1153v2`, `cs/0603104v1`, `cs/0402059v2`); `all:DLAL AND all:propositional` -> `1` (`cs/0402059v2`); `all:EAL AND all:"type inference"` -> `1` (`cs/0412028v1` `[BT05]`, assumes given simple-type derivation); `au:Baillot AND all:inference` -> `3` (same); `au:Terui AND all:inference` -> `5` (same + `1804.11066v2` LIPn).
  - `tools/novelty_grep.py "DLAL" "Dual Light Affine" "0710.1153" "LMCS-3(4:10)"`: `0` relevant hits across `1038` files (1 unrelated author name `Dlala`).
  - `tools/isitsolved_watch.py query "DLAL" "Light Affine Logic"`: `0` hits (`{}` / `{}`).
  - `Crossref` (`Dual+Light+Affine+Logic+type+inference+propositional`), `Zenodo` (`"Dual Light Affine Logic"` -> `total: 0`), `DataCite` (`Dual+Light+Affine+Logic+type+inference` -> unrelated Kulik thesis), `search_web`: `0` post-2007 solutions for `poly(|t|)` propositional `DLAL` inference.
  - **API residuals:** `OpenAlex` 429 daily budget until `04:40Z`; `Semantic Scholar` 429; `hexagonmath.org` API returns HTML shell (covered by local snapshot).

## Resolution (Candidate Proof — `PROOF.md`)

Complete proof in [`PROOF.md`](PROOF.md) resolving §8 pp. 30–31 (both the `PTIME` algorithm in $|t|$ AND the single principal propositional `DLAL` type scheme):
- **Theorem 1 (Principal simple-type completeness, self-contained):** Proves via a structural stripping map $\mathrm{strip}_T$ that any untyped $\lambda$-term $t$ is typable in propositional `DLAL` iff its principal simple-type derivation $\pi_0$ admits a well-structured regular decoration (no external citation to `[Bai04]` needed).
- **Theorem 2 (Exact DAG-collapsed constraint system $\mathrm{Const}_{\mathrm{DAG}}(t)$):** Computes the minimal shared acyclic simple-type DAG $G = (V, \ell, r)$ (`|V| <= 3|t|`) via first-order DAG unification with occurs check, attaches shared parameters $(b^{\mathrm{dom}}_v, c^{\mathrm{dom}}_v, c^{\mathrm{cod}}_v)$ per arrow node $v \in V_{\mathrm{arr}}$, $(b_x, c_x)$ per variable, and $(m_u, d_u)$ (door + prefix sum) per subterm occurrence, yielding $\le 7|t|$ parameters, $O(|t|^2)$ constraints, each with $\le 3$ nonzero entries, coefficients in $\{-1, 0, +1\}$, RHS in $\{0, 1\}$ ($O(|t|^2 \log |t|)$ bits). Proves exact equivalence with propositional `DLAL` typability (Key Claim: every equivalence class $v \in V$ has a unique non-$\S$ body type $\mathcal{G}_v$).
- **Theorem 3 (`PTIME` algorithm):** Runs Step 0 DAG unification + $\mathrm{Const}_{\mathrm{DAG}}(t)$ generation ($O(|t|^2)$) + Lemma 5.1 boolean fixpoint ($O(|t|^2)$) + Lemma 5.2 reduction + polynomial-time rational LP (`Kac79`/`Kar84`) + Lemma 5.3 LCM rescaling (polynomial bit-length), outputting the **succinct (binary-exponent)** representations of $\tilde{t}$ ($O(|t|)$ AST nodes with $\mathrm{poly}(|t|)$-bit binary door counts) and the shared-DAG `DLAL` typing ($O(|t|)$ DAG nodes with $\mathrm{poly}(|t|)$-bit binary modality counts; total output size $\mathrm{poly}(|t|)$ bits).
- **Corollary 4 (Single principal propositional `DLAL` type scheme):** $\mathcal{S}(t) = (G, \tau(t), \mathrm{out\_c}(t), \{x \mapsto (b_x, c_x, \tau(x))\}_{x \in \mathrm{FV}(t)}, \mathrm{Const}_{\mathrm{DAG}}(t))$ has size $O(|t|^2)$ and characterizes all propositional `DLAL` typings of $t$ with $\mathrm{dom}(\Gamma \cup \Delta) = \mathrm{FV}(t)$ up to uniform substitution of non-$\S$ linear `DLAL*` types for `VAR` nodes (arbitrary unused variables follow by `(Weak)`).

## Why This Matters

- Simple-type typability is `PTIME`-complete via DAG sharing, whereas printing the principal simple type takes exponential time in $|t|$ (e.g., $\mathrm{Exp}_k$: $|t| = 8k + 2$, $T(k) = 8 \cdot 2^k - 5$, $D(k) = 4k + 2$).
- Collapsing `Const(M)` onto the shared simple-type DAG proves propositional `DLAL` type inference stays in `PTIME` in $|t|$ (not merely in $|\pi_0|$) and admits a single $O(|t|^2)$-size constrained principal type scheme rather than a finite family.

## Verification

Command (run at `2026-12-28T02:45:50Z`, exit `0`):
```sh
.venv/bin/python -B -W error -u targets/atassi-baillot-terui-lmcs2007-propositional-dlal-inference/verify.py
```

Raw output:
```text
CHECK_1_PASS ast_audit binops=['Add', 'Mult', 'Sub'] unops=['Not', 'USub']
CHECK_2_PASS thm36_dag_witnesses=15
CHECK_3_PASS unshared_const_equiv=14
CHECK_4_PASS infeasible bool=4 lin_farkas_rhs=1
CHECK_5_PASS exp_scaling T8=2043 D8=34 max_nnz<=3
CHECK_6_PASS strip_lemma=1
ALL_CHECKS_PASSED
PASS
```

[verify.py](verify.py) imports only `ast` and `sys` and uses only exact integer `+`, `-`, `*` arithmetic (and unary `-` for negative door counts; zero floats, complex numbers, division, modulo, exponentiation, bitwise, or shift operations), verifying:
1. AST self-audit;
2. Independent from-scratch Theorem 3.6 checker + `Const_DAG` check on 15 exact integer witnesses (`I`, `K`, `S`, `C0`, `C1`, `C2`, `C3`, `SUCC`, `EXP`, `MULT`, `C2_I`, `Exp1..Exp4`);
3. Exact equivalence with the unshared `Const(M)` system of `lmcs1234.pdf` §§4.2–4.3 on 14 terms (`I..Exp3`);
4. Boolean infeasibility closure on `C2 C2`, `C2 C3`, `C2 C2 C2`, `P_2`, plus an exact 4-row integer Farkas certificate proving linear infeasibility of `DUP (DUP (λa. F0))` (after boolean closure succeeds);
5. Exponential simple-type blowup $T(k) = 8 \cdot 2^k - 5$ vs. DAG size $D(k) = 4k + 2$, $|t| = 8k + 2$, parameters $\le 7|t|$, and `max_nnz <= 3` for `Exp_0..Exp_8`;
6. Direct check of the `strip_T` construction (Theorem 1) on the non-principal $N'_{\mathrm{DLAL}}$ decoration of `C2` instantiated with $\sigma(\alpha) = \beta \to \beta$.

## Scope and Non-Claims

- Output is the **succinct (binary-exponent)** representation of the regular pseudo-term $\tilde{t}$ ($O(|t|)$ AST nodes with $\mathrm{poly}(|t|)$-bit binary door counts) and the **shared-DAG** `DLAL` type ($O(|t|)$ DAG nodes with $\mathrm{poly}(|t|)$-bit binary modality counts; total size $\mathrm{poly}(|t|)$ bits); expanding either the shared type DAG (`Exp_k`) or unary $\S^m$ runs after LCM rescaling may take exponential time in the worst case.
- Covers propositional (quantifier-free) `DLAL` only; does not address `EAL`, `LAL`, `SLL`, second-order `DLAL` from untyped terms (undecidable), optimal polynomial exponent, or uniqueness of minimal *integer* solutions.
- `verify.py` checks finite benchmarks, exact witnesses, unshared equivalence on small terms, infeasibility certificates, `Exp_k` scaling, and `strip_T`. Theorems 1–3 and Corollary 4 are analytic proofs, not externally peer-reviewed, and not formalized in Lean 4.
- License note preserved from initial screening: PDF p. 32 displays `CC BY-ND 2.0`, while the Episciences landing page lists `https://arxiv.org/licenses/assumed-1991-2003`.
