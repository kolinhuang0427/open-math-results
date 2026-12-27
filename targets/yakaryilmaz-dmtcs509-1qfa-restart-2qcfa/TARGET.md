---
slug: "yakaryilmaz-dmtcs509-1qfa-restart-2qcfa"
title: "Power of Restart One-Way Quantum/Probabilistic Automata and Quantum Dwork–Stockmeyer"
source: "Abuzer Yakaryılmaz and A. C. Cem Say, 'Succinctness of two-way probabilistic and quantum finite automata', Discrete Mathematics and Theoretical Computer Science (DMTCS) Vol. 12:4 (2010), pp. 19–40 (received 31st October 2009, accepted 1st June 2010; 0 errata), Section 7, p. 37"
doi: "10.46298/dmtcs.509"
identifiers: ["doi:10.46298/dmtcs.509", "hal:hal-00990436", "dmtcs:509"]
vor_url: "https://dmtcs.episciences.org/509"
vor_pdf_url: "https://dmtcs.episciences.org/509/pdf"
vor_pdf_sha256: "fe03b2838d24848e48d5112a284520989ed4f697ad7a8deb1b029d41602bd95a"
license: "https://about.hal.science/hal-authorisation-v1"
status: reported
outcome: proved
owner: scout-4
updated: "2026-12-27T01:21:50Z"
---

# Power of Restart One-Way Quantum/Probabilistic Automata and Quantum Dwork–Stockmeyer

> **Disclaimer:** Written proof (`PROOF.md`) and exact finite pure-integer verification (`verify.py`) only; **not externally peer reviewed and not formalized in Lean 4**.

## Primary Source & VoR Provenance

- **Paper:** Abuzer Yakaryılmaz and A. C. Cem Say, *"Succinctness of two-way probabilistic and quantum finite automata"*, *Discrete Mathematics and Theoretical Computer Science (DMTCS)* Vol. **12:4** (2010), pp. 19–40 (`received 31st October 2009, accepted 1st June 2010`, **16.6 years** since acceptance).
- **Canonical landing page & VoR PDF:** [`https://dmtcs.episciences.org/509`](https://dmtcs.episciences.org/509) (license `https://about.hal.science/hal-authorisation-v1`, `0` errata), PDF [`https://dmtcs.episciences.org/509/pdf`](https://dmtcs.episciences.org/509/pdf) (`413,462` bytes, `22` pages matching published `pp. 19–40`, SHA-256 `fe03b2838d24848e48d5112a284520989ed4f697ad7a8deb1b029d41602bd95a`).
- **HAL record:** `hal-00990436`, `version_i=1` (`https://inria.hal.science/hal-00990436v1`).

## Open Questions (Verbatim)

From Section 7 (*Concluding remarks*), p. 37 (PDF p. 19), where $\mathrm{1QFA}^{\circlearrowleft}$ and $\mathrm{1PFA}^{\circlearrowleft}$ denote one-way quantum/probabilistic finite automata augmented with a single-step *restart* move back to the left end-marker:

> *"Some other open questions related to this work are:*
> *1. Can $\mathrm{1QFA}^{\circlearrowleft}$'s simulate 2QCFAs?*
> *2. Are $\mathrm{1PFA}^{\circlearrowleft}$'s (with just 'restart' and 'right' moves) equivalent in power to 2PFAs in the bounded-error setting, as hinted by Section 6?*
> *3. Does there exist an analogue of the Dwork-Stockmeyer theorem mentioned above for two-way quantum finite automata?"*

*(Preceding paragraph also conjectures that `2QCFA`s cannot recognize any nonstochastic language, and asks whether $\mathrm{2QFA}^{\circlearrowleft}$'s — or a more general 2QFA model allowing head superposition — can recognize any nonstochastic language with bounded error.)*

## Resolution Summary

- **Q2 (`1PFA↻` vs. `2PFA`) — PROVED `YES` (`PROOF.md`, Part I, Theorem 1):** Complete, unconditional, constructive proof that $\mathrm{1PFA}^{\circlearrowleft} = \mathrm{2PFA}$ (in fact, strict real-time `PostPFA = 2PFA` with at most $2^{s'}(s'+2)(s'+4)^{s'} + 5$ states), via Tutte's Weighted Directed Matrix-Tree Theorem (allowing self-loops), block-triangular closed trap-set factorization, and bounded-pathwidth one-way DP. Matches $P_{\mathrm{acc}}/(P_{\mathrm{acc}}+P_{\mathrm{rej}})$ identically, preserves bounded / one-sided / zero-error regimes and number domains ($\mathbb{Q}, \tilde{\mathbb{R}}, \mathbb{R}$), closes $\mathrm{PostBS} = \mathrm{BPSPACE}_{\mathbb{R}}(1)$, $\mathrm{PostrtBPSPACE}(1) = \mathrm{BPSPACE}(1)$, and $\mathrm{RPostBS} = \mathrm{BPSPACE}_{\mathbb{Q}}(1)$ (Yakaryılmaz & Say *Fund. Inform.* **123**, 2013, Fig. 1), and yields an elementary re-proof of Kaņeps (1991).
- **Q1 (`1QFA↻` vs. `2QCFA`) — PARTIAL (`PROOF.md`, Part II, Theorem 2 & Proposition 3):** Constructive simulation of every bounded-error `2QCFA` **without proper quantum dark subspaces** ($\mathcal{D}_{s, i}(w) \in \{\{0\}, \mathbb{C}^k\}$ for all $(s, i)$ and $w$; implies $T_{\mathrm{cl}}(w)$ classically closed and $\det(I - T_{w, U_{\mathrm{cl}}(w)}) > 0$, strictly covering all universally-halting `2QCFA`s and all `2QCFA`s with arbitrary classical traps, plus constant-multiplicity $\nu(w) = \nu$) by a pure-state unitary $\mathrm{1QFA}^{\circlearrowleft}$ via sign-normalized exterior-algebra bordered-determinant `1GFA` (plus unbordered $\tilde{D}(w) > 0$ for unbounded-error Turakainen cutpoints) + lookahead-free block-lower-triangular coherent trap summation + zero-square-root rational orthogonal dilation $U_\sigma \in O(2D+m+2, \mathbb{Q})$, improving error to $\epsilon^2/(\epsilon^2+(1-\epsilon)^2)$ and proving the p. 37 stochasticity conjecture for this class. **Exact remaining obstruction:** word-dependent rotating proper quantum dark subspaces with unbounded $\nu(w) = \dim\ker(I - T_w) = \Theta(|w|)$ (explicit $2$-state halting witness $M_{\mathrm{sweep}}$).
- **Q3 (Quantum Dwork–Stockmeyer) — PRIOR WORK / OPEN (`PROOF.md`, Part III):** Negative for quantum-head `2QFA` ([KW97] / `dmtcs.509` Thm. 6). Tight `2QCFA` $D_L(n)$ running-time lower bound proved by Remscrim (*ITCS 2021*, `arXiv:2003.09877`, Thm. 16, citing `dmtcs.509`). Literal $O(n)$-time $O(1)$-DFA regularity on `2QCFA` remains open (bounded-distinguishing-suffix observation noted).

## Verification

Command: `.venv/bin/python -B -W error -u targets/yakaryilmaz-dmtcs509-1qfa-restart-2qcfa/verify.py` (exit `0`, imports `['ast', 'itertools', 'pathlib', 'random']`, exact pure-integer `Add`/`Sub`/`Mult` only with `Not`/`USub` unary ops, zero floats/`/`/`//`/`%`/`**`/shifts/bitwise ops, `float`/`complex` names solely at line 64 inside `ast_self_audit()`, strict-whitelist AST self-audited):

```text
CLEAN_YAKARYILMAZ_DMTCS509_OK nodes=13186 q2_leq=9 q2_rand=144 q2_loop=42 q1_complex=40 q1_traps=4 q1_oddr=4 rat_unitary_dim=23 lam=4
```

## Scope and Non-Claims

- **Claimed complete result:** **Q2 (`1PFA↻ = 2PFA`, strict real-time `PostPFA = 2PFA`)** is proved unconditionally in `PROOF.md` Part I (Theorem 1).
- **Partial result only (Q1):** Theorem 2 covers only `2QCFA`s without proper quantum dark subspaces (and constant $\nu(w) = \nu$); full Q1 for arbitrary word-dependent rotating proper quantum dark subspaces with unbounded $\nu(w) = \Theta(|w|)$ and the full p. 37 stochasticity conjecture remain **open**.
- **Prior work / open (Q3):** Quantum-head `2QFA` failure is prior work ([KW97] / `dmtcs.509` Thm. 6); the tight `2QCFA` $D_L(n)$ running-time lower bound is prior work by Remscrim (*ITCS 2021*, `arXiv:2003.09877`, Thm. 16); literal $O(n)$-time $O(1)$-DFA regularity on `2QCFA` remains **open**.
- **Finite verification scope:** `verify.py` checks Berkowitz determinants ($n = 1 \dots 5$), an explicit 4-state `2PFA` for $L_{eq}$ (`q2_leq=9`), 25 diverse 2/3-state `2PFA`s with 42 positive-looping cases and exhaustive $2^N$-subset trap factorization, 10 complex $\mathbb{Q}[i]$ `2QCFA`s (`q1_complex=40`), singular classical-trap `2QCFA`s (`q1_traps=4`), odd-$r$ sign normalization and unbordered $\tilde{D}(w)$ (`q1_oddr=4`), zero-square-root rational orthogonal dilation (`rat_unitary_dim=23`, `lam=4`), and the halting witness $M_{\mathrm{sweep}}$. General results follow from the analytic proofs in `PROOF.md`.
- **Review status:** Written proof and exact finite pure-integer verification only; **not externally peer reviewed and not formalized in Lean 4**.
