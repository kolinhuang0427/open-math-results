---
id: conradie-lmcs2006-sqema-conjecture515
title: Characterization of modal formulae on which core SQEMA succeeds (Conjecture 5.15)
status: reported
outcome: proved
owner: scout-1
source: W. Conradie, V. Goranko, and D. Vakarelov, Algorithmic correspondence and completeness in modal logic. I. The core algorithm SQEMA, Logical Methods in Computer Science 2(1:5) (2006), pp. 1–26 (Conjecture 5.15, p. 24)
identifiers: ["doi:10.2168/lmcs-2(1:5)2006", "arXiv:cs/0602024v4", "lmcs:2259"]
vor_url: https://lmcs.episciences.org/2259
vor_pdf_url: https://lmcs.episciences.org/2259/pdf
vor_pdf_sha256: 37254a486b105de1a74f37e0e8f695ec5b91d3448da2f68b1b45e052d7c06b38
license: "CC BY-ND 2.0 (landing page; PDF p. 1 displays CC logo without version string)"
published: "2006-03-08"
updated: "2026-12-27T00:05:53Z"
---

# Target: Conradie–Goranko–Vakarelov (*LMCS* 2006), Conjecture 5.15

## Statement

Source: Willem Conradie, Valentin Goranko, and Dimiter Vakarelov, *Algorithmic correspondence and completeness in modal logic. I. The core algorithm SQEMA*, *Logical Methods in Computer Science* **2**(1:5), 2006, pp. 1–26 (`doi:10.2168/lmcs-2(1:5)2006`, `arXiv:cs/0602024v4`, `lmcs:2259`; `Submitted Sep. 28, 2005`, `Published Mar. 8, 2006` [metadata `2006-03-07`]; served VoR PDF `26` pp. == `pp. 1–26`, `313,714` B, SHA-256 `37254a486b105de1a74f37e0e8f695ec5b91d3448da2f68b1b45e052d7c06b38`, `0` errata).

Conjecture 5.15 (p. 24, verbatim):

> All modal formulae on which **SQEMA** succeeds are locally equivalent to inductive formulae.

Here the base language is monadic normal modal logic $\mathrm{ML}$, the core algorithm $\mathbf{SQEMA}$ is specified in Section 2 (pp. 7–10, with transformation rules: $\land$-rule, Left/Right-shift $\lor$, Left/Right-shift $\Box$, $\Diamond$-rule, Ackermann-rule, polarity switching rule, and auxiliary rules IV.1–IV.7), and a *monadic inductive formula* (MIF, Definitions 5.5–5.9, pp. 21–22) is built from $\top$, $\bot$, positive formulae, and negated box-formulae using $\land$, $\lor$, and $\Box$, with an acyclic dependency digraph over box-formula heads. Two modal formulae are locally (frame) equivalent if they are valid at the exact same states in the exact same Kripke frames (p. 5).

## Resolution Summary (`TRUE`)

**Answer: `TRUE`** — proved constructively in [PROOF.md](PROOF.md).

Rather than attempting to invert a successful $\mathbf{SQEMA}$ derivation into a $\mathrm{NegMIF}^*$-system (blocked by Auxiliary Rule IV.2 cancellation and non-positive $\alpha$-formulae in Ackermann steps), the proof proceeds in four self-contained steps:
1. **Single-branch reduction:** Each disjunctive branch of Step 1 produces a local frame correspondent $\Phi_k(y_{\mathbf{i}})$; taking the conjunction of compiled monadic inductive formulae $\psi^{(k)}$ on pairwise disjoint variable sets yields a single monadic inductive formula $\psi$ (Definitions 5.7–5.9).
2. **Tree-Main Partition & Proto-Safe Invariant $(\mathcal{S}, \mathcal{Q})$ (Lemmas 1–3):** Along every step of any $\mathbf{SQEMA}$ branch (including all rules I–IV, polarity switching, Rule IV.2 cancellation via nominal-free unsatisfiability, standalone formulae from IV.5–IV.6, and pure tree-edge aliasing), $E_t$ partitions into pure tree constraints $E_t^{\mathrm{tree}}$ and main items $E_t^{\mathrm{main}}$ whose negated forms $\Psi(e) := \mathrm{NNF}(\neg e)$ remain in the proto-safe class $\mathcal{S}$.
3. **Pure Safe Decomposition & Existential Spine-Unwinding (Lemmas 4–5):** At Step 6, every pure $\Psi(e) \in \mathcal{S}$ decomposes into a finite disjunction of pure safe expressions $\mathcal{K}$, and $\exists x_0 \in \llbracket S \rrbracket \cap \llbracket H \rrbracket$ unwinds to $g(j) \in \llbracket Q \rrbracket$ with $Q \in \mathcal{Q}_{\mathrm{pure}}$ at a tree node $j \in V_r$.
4. **Box-Formula Encoding & Tree-Folding MIF Compiler (Lemmas 6–7):** Introducing a fresh variable $p_E$ for each safe subexpression $E \in \mathcal{E}_{\mathrm{safe}}$ with strictly size-decreasing box-formula $B_E$ and folding $T_r$ bottom-up produces an explicit monadic inductive formula $\psi_{\mathbf{i}} \in \mathrm{ML}$ (Definitions 5.5–5.9) locally frame equivalent to $\varphi$.

## Verification

Command:

```bash
.venv/bin/python -B -W error -u targets/conradie-lmcs2006-sqema-conjecture515/verify.py
```

Verbatim stdout (exit code `0`):

```text
AST_SELF_AUDIT=PASS nodes=10010
FRAMES_OK frames=530 pointed=1570
CASE_OK name=EX31_CR phi_mif=True compiled_mif=True compiled_vars=1 dep_edges=0 valid=1260/1570 mismatches=0
CASE_OK name=EX32_INDUCTIVE phi_mif=True compiled_mif=True compiled_vars=2 dep_edges=1 valid=981/1570 mismatches=0
CASE_OK name=EX33_CYCLIC_BOT phi_mif=False compiled_mif=True compiled_vars=0 dep_edges=0 valid=0/1570 mismatches=0
CASE_OK name=EX4_POL_SWITCH phi_mif=False compiled_mif=True compiled_vars=2 dep_edges=1 valid=603/1570 mismatches=0
CASE_OK name=HARD_A_CYCLIC_IV2_NONTRIV phi_mif=False compiled_mif=True compiled_vars=2 dep_edges=0 valid=1260/1570 mismatches=0
CASE_OK name=HARD_C_MIXED_ALPHA_IV2 phi_mif=False compiled_mif=True compiled_vars=3 dep_edges=0 valid=254/1570 mismatches=0
  COMPILED_MIF[HARD_C_MIXED_ALPHA_IV2]: ((~[]([]F -> b0v1) | ~[][]b0v3) | []((b0v1 & [](b0v2 | b0v3)) | []~b0v2))
CASE_OK name=HARD_D_NESTED_IDIA phi_mif=True compiled_mif=True compiled_vars=2 dep_edges=1 valid=458/1570 mismatches=0
CASE_OK name=EX8_MULTIBRANCH phi_mif=True compiled_mif=True compiled_vars=3 dep_edges=1 valid=719/1570 mismatches=0
CASE_OK name=HARD_E_NONREG_NESTED_DEP phi_mif=False compiled_mif=True compiled_vars=2 dep_edges=1 valid=981/1570 mismatches=0
  COMPILED_MIF[HARD_E_NONREG_NESTED_DEP]: ((~b0v1 | ~[](<>b0v1 -> []b0v2)) | <>[][]b0v2)
CASE_OK name=HARD_F_ALIAS_EDGE phi_mif=True compiled_mif=True compiled_vars=1 dep_edges=0 valid=1260/1570 mismatches=0
ALL_CHECKS_PASSED
```

[verify.py](verify.py) imports only `ast` and `sys` and uses only exact integer `+`, `-`, `*` (zero floats, division, floor division, modulo, exponentiation, bitwise, or shift operations; `open_calls == 1`).

## Scope and Non-Claims

- **Status:** Candidate resolution (`TRUE`); **not externally peer-reviewed** and **not formalized in Lean 4**.
- **Scope:** Proves Conjecture 5.15 strictly for **monadic** core $\mathbf{SQEMA}$ (Part I, *LMCS* **2**(1:5), 2006, Section 2, pp. 7–10, and Definitions 5.5–5.9, pp. 21–22).
- **Not claimed:** Does **not** address polyadic, recursive, semantic, reversed, or hybrid extensions of $\mathbf{SQEMA}$ (Parts II–V), nor general $\mathrm{ALBA}$ on LE/DLE logics.
- **Relation to prior work:** Distinct from Kikot (*JANCL* **19**(2):227–251, 2009; `arXiv:1003.2603v1`), which characterizes frame correspondents of generalized Sahlqvist (= monadic inductive) formulae without connecting them to $\mathbf{SQEMA}$ outputs or Conjecture 5.15; and distinct from Palmigiano–Panettiere (`arXiv:2405.01262`, Prop. 5.15 / Thm. 5.22; *APAL* 2025), which only reverses `Flat(ALBA(inductive))` for already-inductive inputs rather than arbitrary $\mathbf{SQEMA}$-succeeding runs.
- **Verifier scope:** [verify.py](verify.py) compiles and verifies 10 representative traces (including Examples 3.1–3.3, polarity switching, cyclic Rule IV.2 cancellation, non-regular mixed-polarity $\alpha_p(q, r)$ + `Right-shift ∨` + Rule IV.2 + $\Box\bot$, nested $\Diamond^{-1}$, multi-branch conjunction, `Right-shift □` round-trip, and pure tree-edge aliasing) across all `530` Kripke frames of size $\le 3$ (`1,570` pointed frames); it does not substitute for the general semantic proof in [PROOF.md](PROOF.md).
- **License metadata note:** The landing page lists `CC BY-ND 2.0`, while VoR PDF p. 1 displays a `CC Creative Commons` logo without an explicit version string (Crossref lists `assumed-1991-2003`; OpenAlex lists `None`).
