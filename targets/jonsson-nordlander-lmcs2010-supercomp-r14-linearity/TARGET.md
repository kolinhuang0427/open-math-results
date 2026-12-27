---
title: "Necessity of the Linearity Restriction in Call-by-Value Positive Supercompilation (Rule R13 / R14)"
status: reported
outcome: disproved
owner: scout-1
updated: "2026-12-27T09:43:51Z"
source: "Peter A. Jonsson and Johan Nordlander, Positive Supercompilation for a Higher-Order Call-By-Value Language, Logical Methods in Computer Science 6(3:5), 2010, pp. 1–39 (submitted 2010-06-01, published 2010-08-17; 39 PDF pp., 368,900 B), §8.1 p. 29 & Fig. 6 p. 11"
identifiers: ["doi:10.2168/LMCS-6(3:5)2010", "arXiv:1005.5278v2", "lmcs:1038"]
doi: "10.2168/LMCS-6(3:5)2010"
vor_url: "https://lmcs.episciences.org/1038"
vor_pdf_url: "https://lmcs.episciences.org/1038/pdf"
vor_pdf_sha256: "466cd9ca597575cd33d812836d0f3e8bc68f25ac814c8020b01231db7ccb5934"
license: "CC BY-ND 2.0 (printed PDF p. 39; Episciences landing page lists CC-BY-3.0)"
published: "2010-08-17"
area: "Programming languages / program transformation / operational semantics / call-by-value"
problem_type: "YES/NO soundness proof or counterexample (removing the linearity restriction x ∈ linear(f) from the let-inlining rule R13)"
---

# Necessity of the Linearity Restriction in Call-by-Value Positive Supercompilation (Rule R13 / R14)

## Problem Statement (Verbatim)

Source: Peter A. Jonsson and Johan Nordlander, *Positive Supercompilation for a Higher-Order Call-By-Value Language*, *Logical Methods in Computer Science* **6**(3:5), 2010, pp. 1–39 (`doi:10.2168/LMCS-6(3:5)2010`, `lmcs:1038`, `arXiv:1005.5278v2`, byte-identical to VoR PDF; submitted `2010-06-01`, published `2010-08-17`; served VoR PDF `368,900` B, `39` pp. == `pp. 1–39`, `0` errata, SHA-256 `466cd9ca597575cd33d812836d0f3e8bc68f25ac814c8020b01231db7ccb5934`; license PDF p. 39 `CC BY-ND 2.0`, while Episciences landing page `https://lmcs.episciences.org/1038` lists `CC-BY-3.0`; Episciences metadata `citation_publication_date` gives `2010-08-18`, while PDF p. 1 reads `Published Aug. 17, 2010`).

The paper defines a call-by-value positive supercompilation driving algorithm $\mathcal{D}$ (Figure 6, p. 11) and proves termination (Theorem 5.13) and soundness (preserving termination and operational semantics via Sands' strong improvement relation $\trianglerighteq_s$, Theorem 5.28, Appendix A). In Figure 6 (p. 11), rule `(R13)` handles non-variable `let x = e in f` expressions:
$$\mathcal{D}\llbracket \mathtt{let}\ x = e\ \mathtt{in}\ f \rrbracket_{R, G, \rho} = \begin{cases} \mathcal{D}\llbracket R\langle [e/x]f \rangle \rrbracket_{\square, G, \rho} & \text{if } x \in \mathrm{strict}(f) \text{ and } x \in \mathrm{linear}(f), \\ \mathtt{let}\ x = \mathcal{D}\llbracket e \rrbracket_{\square, G, \rho}\ \mathtt{in}\ \mathcal{D}\llbracket R\langle f \rangle \rrbracket_{\square, G, \rho} & \text{otherwise.} \end{cases}$$
*(Editorial note: in §8.1 p. 29 the authors refer to this rule as `R14`, which in Figure 6 is the `letrec`-binding rule with no linearity guard; the rule carrying the linearity restriction `x ∈ linear(f)` in Figure 6 is `(R13)`.)*

**Open question (§8.1, p. 29, verbatim):**

> *"We believe that the linearity restriction of rule R14 is not necessary for the soundness of our transformation, but have not yet found a way to prove this. This is a natural topic for future work..."*

## Disproof Summary (`NO` — [PROOF.md](PROOF.md))

Removing `x ∈ linear(f)` from `(R13)` (yielding `(R13')` and $\mathcal{D}'$) **refutes** the paper's stated theorems:
- **Theorem 5.13 (Termination) is FALSE:** closed untyped $\Omega = (\lambda x.\ x\ x)(\lambda x.\ x\ x)$ enters an exact 2-step cycle under $\mathcal{D}'$ (original `(R13)` terminates cleanly in 4 rule-stages / `7` recursive calls to $\mathcal{D}$).
- **Lemma 5.11 (Weight decrease) is FALSE:** first-order recursion-free `let x = g 0 1 in (x ⊕ x) ⊕ x` increases Definition 5.1 weight from `19` to `26` (side observation: extended-linearity `case` on p. 9 increases weight `25 → 29` even under original `(R13)`).
- **Theorem 5.28 (Strong improvement $\trianglerighteq_s$) is FALSE:** even on closed, simply-typed (`Nat → Int`, Peano `Z`/`S m`), everywhere-terminating `P_exp`, $\mathcal{D}'$ causes exponential call blowup ($2^{n+1}-1$ vs. $n+1$ `Global` and `App` calls; `63` vs. `6` at $n = 5$; `10·2^n - 4` vs. `5n + 6` under Def. 3.1 `fix` desugaring), alongside open counterexamples $e_2$ (`2` vs. `3` calls) and $e_3$ (`2` vs. `4` calls, `5` vs. `6` total steps). Appendix A.13.1 (p. 38) implicitly assumes `e` is evaluated only once.

## Gate 2 Novelty Summary

- **Gate 2 verdict (`2026-12-27T04:46Z`):** `G2_PASS` — `OpenAlex W2950248991` (`cb=6`, `retr=False`), `OpenCitations v2` `4/4` citers resolved via OpenAlex single-work (plus `POPL'09` and `PEPM'11` citation hubs checked), `0` real hits across `893` local snapshots, `isitsolved`, `lefttosolve`, `DataCite`, `HAL`, `Zenodo`, and `7` web searches (`2010–2026`). Full-text scanned `5` disjoint non-self non-VoR OA PDFs (`131` pp. / `2,200,061` pdf B / `456,590` UTF-8 B / `421,384` chars: `arXiv:2410.02232v2`, `EPTCS` `199.2`, `253.6`, `320.9`, `341.5`), finding `0` prior resolutions.
- **Disclosed residuals:** Jonsson's 2011 PhD thesis (`diva2:997995`) and *PEPM 2011* (`10.1145/1929501.1929507`, `diva2:1013417`) could not be retrieved directly (JS-shell HTML / closed ACM DL); Keldysh 2018 preprints, *ISIE 2011*, Bolingbroke–Peyton Jones 2010/2011, Mitchell 2010, Krustev 2012 Coq, and other closed-access citers remain uninspected.

## Verification

Command:
```sh
.venv/bin/python -B -W error -u targets/jonsson-nordlander-lmcs2010-supercomp-r14-linearity/verify.py
```

Verbatim stdout (exit `0`):
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Sub'] augops=[] unops=['Not'] fconsts=0 open_calls=1 nodes=8015
CLEAN_JN10_R13_DISPROOF_OK omega_cycle=2 weight=19_to_26 case_lin_weight=25_to_29 e2_calls=2_vs_3 e3_calls=2_vs_4 e3_steps=5_vs_6 pexp_n5_global=6_vs_63 pexp_calls=[2, 6, 14, 30, 62, 126, 254] fix_lin=[6, 11, 16, 21, 26] fix_nolin=[6, 16, 36, 76, 156]
ALL_CHECKS_PASSED
```

AST audit metadata for [verify.py](verify.py): `imports=['ast', 'sys']`, `binops=['Add', 'Sub']`, `augops=[]`, `unops=['Not']`, `fconsts=0`, `open_calls=1` (`opens=[32]`, `nodes=8015`). Exact keyword line audit: `open` at lines `32, 57, 841` plus comment word at `741`, `float` and `complex` at line `49`, `pow`/`eval`/`exec` empty.

## Scope and Non-Claims

- Status is `candidate` (`outcome: disproved`): [PROOF.md](PROOF.md) refutes Theorem 5.13 (termination), Lemma 5.11 (weight decrease), and Theorem 5.28 (strong improvement $\trianglerighteq_s$) under `(R13')`.
- Plain weak contextual equivalence $\cong$ (Definition 5.14, ignoring function-call cost) restricted to typed, terminating inputs where $\mathcal{D}'$ terminates is **not** established or refuted here.
- Jonsson's 2011 PhD thesis (`diva2:997995`) and *PEPM 2011* (`10.1145/1929501.1929507`) were not directly readable and remain a Gate 3 residual.
- This disproof and [verify.py](verify.py) are **not externally peer reviewed** and **not formalized in Lean 4**.
