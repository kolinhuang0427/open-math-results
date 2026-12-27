---
slug: "boudet-dmtcs270-permuted-term-undec"
title: "Decidability of Variable-Permutation Invariance Modulo an Equational Theory"
source: "Alexandre Boudet, 'Unification of Higher-order Patterns modulo Simple Syntactic Equational Theories', Discrete Mathematics and Theoretical Computer Science (DMTCS) Vol. 4 (2000), pp. 011–030 (received Dec 6, 1999, revised Jan 11, 2000, accepted Mar 15, 2000; 0 errata), Section 6, p. 26 & Section 7, p. 27"
doi: "10.46298/dmtcs.270"
identifiers: ["doi:10.46298/dmtcs.270", "hal:hal-00958942", "dmtcs:270"]
vor_url: "https://dmtcs.episciences.org/270"
vor_pdf_url: "https://dmtcs.episciences.org/270/pdf"
vor_pdf_sha256: "0100ba524b6dd107e25e2ac18f61e234095c09a09a8970c20f159dc84f09ba92"
license: "https://about.hal.science/hal-authorisation-v1"
status: reported
outcome: proved
owner: scout-4
updated: "2026-12-27T02:45:07Z"
---

# Decidability of Variable-Permutation Invariance Modulo an Equational Theory

> **Disclaimer:** Written proof (`PROOF.md`) and exact finite pure-integer verification (`verify.py`) only; **not externally peer reviewed and not formalized in Lean 4**.

## Primary Source & VoR Provenance

- **Paper:** Alexandre Boudet, *"Unification of Higher-order Patterns modulo Simple Syntactic Equational Theories"*, *DMTCS* Vol. **4** (2000), pp. 011–030 (`received December 6, 1999, revised January 11, 2000, accepted March 15, 2000`, **26.8 years** since acceptance).
- **Canonical landing page & VoR PDF:** [`https://dmtcs.episciences.org/270`](https://dmtcs.episciences.org/270) (license `https://about.hal.science/hal-authorisation-v1`, `0` errata), PDF [`https://dmtcs.episciences.org/270/pdf`](https://dmtcs.episciences.org/270/pdf) (`186,869` bytes, `20` pages matching published `pp. 011–030`, SHA-256 `0100ba524b6dd107e25e2ac18f61e234095c09a09a8970c20f159dc84f09ba92`).
- **HAL record:** `hal-00958942`, `version_i=1` (`status_i=11`, no `v2+`).

## Open Question (Verbatim)

From Section 6 (*Frozen equations*), p. 26 (PDF p. 16):

> *"Actually, we do conjecture that it is not decidable in general, given a theory $E$ with decidable first-order unification, whether an equation of the form $\lambda \overline{x}.F(\overline{x}) = \lambda \overline{x}.F(\overline{x^\pi})$, where $\overline{x^\pi}$ is a permutation of $\overline{x}$, has a non-trivial $E$-solution, that is a solution which is not a solution modulo the empty theory."*

And restated in Section 7 (*Conclusion*), p. 27 (PDF p. 17):

> *"Does there exist a first-order term with $n$ variables which is invariant modulo $E$ when some variables are permuted?"*
>
> *"We believe that this problem is undecidable in general for theories with decidable unification, but we will try and provide ad-hoc solutions for some familiar theories."*

*(Context from Section 6, p. 26: a solution is **trivial** if it is also a solution modulo the empty theory, i.e., syntactically invariant under $\pi$ up to $\alpha$-equivalence. By Proposition 2, if every function symbol of $E$ is decomposable—as in left-distributivity—no non-trivial $E$-solution exists. The proof in `PROOF.md` settles the strongest form simultaneously across all four term universes and for finite, regular, size-preserving, simple, syntactic equational theories $E_{M,\pi}$ with decidable general first-order $E_{M,\pi}$-unification.)*

## Resolution Summary

- **Verdict — PROVED (Undecidable, `PROOF.md`, Main Theorem):** Boudet's undecidability conjecture is **true** in full strength. For **every** $n \ge 2$ and **every** fixed non-identity permutation $\pi \in S_n \setminus \{\mathrm{id}\}$ (in particular, the $2$-variable swap $\pi = (x \; y)$), there is a computable reduction $M \mapsto E_{M,\pi}$ from halting of deterministic $2$-counter Minsky machines $(q_0, 0, 0) \to^* (q_f, 0, 0)$ to non-trivial $\pi$-invariance modulo $E_{M,\pi}$ such that:
  1. **Finite, regular, size-preserving, simple, syntactic ($1$-$\Lambda$-step resolvent) theory (`PROOF.md`, Lemmas 1–2 & Theorem 3):** Using $\mathbb{Z}/k\mathbb{Z}$-charge tags $\mathbf{S}_0, \dots, \mathbf{S}_{k-1}$ ($k = \mathrm{ord}(\pi)$) on a right-nested spine with four finite axiom schemes `(Top)`, `(Step)`, `(Bot)`, and `(Escape)`, every $E_{M,\pi}$-equality proof requires at most one $\Lambda$-step at the root and admits an exact recursive spine characterization $=_{E_{M,\pi}} \;=\; \sim$.
  2. **Decidable *general* first-order $E_{M,\pi}$-unification (`PROOF.md`, Theorem 5):** A 3-stage Class-DAG construction (spine-alignment closure $|\mathcal{C}_1| \le v \cdot 2^{v-1}$, configuration-transition witness closure $|\mathcal{C}_2| \le v \cdot 2^{v-1} + 6v^2 \cdot 2^{2v-2} + 3$, and bottom-up evaluation mapping free classes to $\bot$) yields an explicit bounded-height unifier theorem $H(v) := v \cdot 2^{v-1} + 6v^2 \cdot 2^{2v-2} + 2$ over arbitrary extensions $\Sigma_{M,\pi} \cup \Sigma_{\mathrm{free}}$.
  3. **All four term universes equivalent (`PROOF.md`, Theorem 4):** $M$ halts at $(q_f, 0, 0)$ $\iff$ linear constant-preserving $\Sigma_{M,\pi}$-term containing all $n$ variables $\iff$ arbitrary first-order term over $\Sigma_{M,\pi} \cup \Sigma_{\mathrm{free}}$ (possibly with extra variables and free symbols) $\iff$ simply-typed higher-order $\eta$-long $\beta$-normal solution of $\lambda \overline{x}. F(\overline{x}) =_{\eta\beta E_{M,\pi}} \lambda \overline{x}. F(\overline{x^\pi})$.

## Verification

Command: `.venv/bin/python -B -W error -u targets/boudet-dmtcs270-permuted-term-undec/verify.py` (exit `0`, `881` lines, `imports=['ast', 'sys']`, `nodes=7235`, strict-whitelist pure exact integer arithmetic `Add`/`Sub`/`Mult` only, `AugAssign`: none, `UnaryOp`: `Not` [whitelist `USub`/`Not`], zero floats/divisions/mods/powers/shifts/bitwise ops, `open` solely at line 27, `float`/`complex` `Name` refs at line 52 [error message line 53] and string literals at lines 56–57 inside `ast_self_audit()`):

```text
AST_SELF_AUDIT=PASS nodes=7235
D2_CHECK_OK machine=M_halt axioms=9 bfs_pairs=116 max_lambda=1 witness_invariant=True
D2_CHECK_OK machine=M_loop axioms=9 bfs_pairs=92 max_lambda=1 witness_invariant=False
D3_CHECK_OK machine=M_halt axioms=36 class_size=243 max_lambda=1 witness_invariant=True
D3_CHECK_OK machine=M_loop axioms=36 class_size=27 max_lambda=1 witness_invariant=False
MLOOP_SMALL_SOUNDNESS_OK terms_checked=7014 nontriv_hits=0
STAGES_123_OK A(c1=3,c2=5,h=2) B(c1=7,c2=11,h=5) C(c1=9,c2=14,h=4) D(c1=6,c2=11,h=4)
ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- **Claimed result:** Undecidability of Boudet's variable-permutation invariance problem (2000, §6 p. 26 & §7 p. 27) in full strength: for every $n \ge 2$ and every fixed non-identity permutation $\pi \in S_n \setminus \{\mathrm{id}\}$, over finite, regular, size-preserving, simple, syntactic ($1$-$\Lambda$-step resolvent) equational theories $E_{M,\pi}$ with decidable *general* first-order $E_{M,\pi}$-unification, and equivalent across all four term universes (linear constant-preserving $\Sigma_{M,\pi}$-terms containing all $n$ variables, arbitrary first-order terms over $\Sigma_{M,\pi} \cup \Sigma_{\mathrm{free}}$, and simply-typed higher-order $\eta$-long $\beta$-normal solutions).
- **No claim beyond stated scope:** Does not settle the strictly narrower subclass of simple syntactic theories on which Boudet's unpruned Figure-1 `Mutate` rule terminates on every input without pruning; does not settle ad-hoc decidability for specific familiar theories such as $A$, $AC$, or $D_L$; and does not claim optimality of $|E_{M,\pi}|$ or the height bound $H(v)$.
- **Finite verification scope:** `verify.py` verifies concrete $d = 2$ and $d = 3$ instances (`M_halt`, `M_loop` with unreachable `qd -> qf`), raw BFS vs. analytic equivalence $\sim$, `max_lambda=1` syntacticness, an exhaustive `7,014`-term soundness check on `M_loop`, and Stage 1–3 Class-DAG bounded-height shrinking on `4` adversarial unification problems. General undecidability and decidability of general $E_{M,\pi}$-unification follow from the analytic proofs in `PROOF.md`.
- **Review status:** Written proof and exact finite pure-integer verification only; **not externally peer reviewed and not formalized in Lean 4**.
