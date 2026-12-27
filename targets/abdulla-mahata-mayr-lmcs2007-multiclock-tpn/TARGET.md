---
title: "Zenoness, Token Liveness, and Boundedness for Multi-Clock Timed Petri Nets"
slug: "abdulla-mahata-mayr-lmcs2007-multiclock-tpn"
status: reported
outcome: proved
owner: scout-1
updated: "2026-12-27T09:48:07Z"
source: "Parosh Aziz Abdulla, Pritha Mahata, and Richard Mayr, Dense-Timed Petri Nets: Checking Zenoness, Token liveness and Boundedness, Logical Methods in Computer Science 3(1:1), 2007, pp. 1–61 (submitted 2006-01-12, published 2007-01-23 [landing metadata 2007-02-07]; 61 PDF pp., 708,153 B), §9.3 pp. 59–60"
identifiers: ["doi:10.2168/LMCS-3(1:1)2007", "arXiv:cs/0611048v2", "lmcs:2223"]
doi: "10.2168/LMCS-3(1:1)2007"
vor_url: "https://lmcs.episciences.org/2223"
vor_pdf_url: "https://lmcs.episciences.org/2223/pdf"
vor_pdf_sha256: "8e6dff31bb2635fc2b453e51bee80a86489c879232dee3dcf61c161366d4ea0f"
license: "CC BY-ND 2.0 (Creative Commons Attribution-NoDerivs License, http://creativecommons.org/licenses/by-nd/2.0/, PDF p. 61; Episciences landing page lists https://arxiv.org/licenses/assumed-1991-2003)"
published: "2007-01-23"
area: "Verification / Petri nets / real-time systems / decidability"
problem_type: "YES/NO decidability (complete dense-vs.-discrete 10-row classification for k-clock timed Petri nets)"
---

# Zenoness, Token Liveness, and Boundedness for Multi-Clock Timed Petri Nets

## Problem Statement (Verbatim)

Source: Parosh Aziz Abdulla, Pritha Mahata, and Richard Mayr, *Dense-Timed Petri Nets: Checking Zenoness, Token liveness and Boundedness*, *Logical Methods in Computer Science* **3**(1:1), 2007, pp. 1–61 (`doi:10.2168/LMCS-3(1:1)2007`, `lmcs:2223`, `arXiv:cs/0611048v2`; submitted `2006-01-12`, published `2007-01-23` on PDF p. 1 / `2007-02-07` in landing metadata; served VoR PDF `708,153` B, `61` pp. == `pp. 1–61`, `0` errata, SHA-256 `8e6dff31bb2635fc2b453e51bee80a86489c879232dee3dcf61c161366d4ea0f`; license PDF p. 61 `CC BY-ND 2.0`, `http://creativecommons.org/licenses/by-nd/2.0/`; Episciences landing HTML lists `https://arxiv.org/licenses/assumed-1991-2003`).

In a timed Petri net (TPN) with lazy firing semantics, each token carries one clock (its age) and transitions constrain token ages by intervals. For single-clock TPNs, the paper proves that `NONTERM`, `ZENO`, `Pre*(ALLZENO)`, `ALLZENO`, and `ZEROTIME` are decidable (and `ZENO`, `Pre*(ALLZENO)`, `ALLZENO`, `ZEROTIME` are effectively constructible), token liveness and syntactic boundedness are decidable, and `NONZENO` (universal zenoness) and semantic boundedness are undecidable — with all decidability results coinciding between dense time ($\mathbb{R}_{\ge 0}$) and discrete time ($\mathbb{N}$).

**Open problem (§9.3, pp. 59–60, verbatim):**

> *"We have considered TPNs with just one real-valued clock per token. For all the problems studied so far, the decidability results coincide for dense-time and discrete-time (although the proofs for dense-time are harder). However, if we consider TPNs with two clocks per token, there is a decidability gap between the dense-time and the discrete-time domain. The coverability problem becomes undecidable for dense-timed TPNs with only two clocks per token, while it remains decidable for discrete-timed TPNs with any finite number of clocks per token [ADM04]. The class of TPNs with multiple clocks per token is related to parameterized systems of timed processes, with multiple clocks per process [ADM04]. It is therefore worth investigating whether this more general class induces a similar gap for the problems we have considered in this paper."*

## Resolution Summary (`outcome: proved`)

The complete self-contained proof is in [PROOF.md](PROOF.md) with pure-integer verification in [verify.py](verify.py). All 10 verification problems (`Cover`, `ZEROTIME`, `ALLZENO`, `Pre*(ALLZENO)`, `ZENO`, `NONTERM`, `NONZENO`, Token Liveness, Syntactic Boundedness, Semantic Boundedness) are completely classified across discrete time ($\mathbb{N}$, all finite $k \ge 1$, Models A & B) and canonical reset-to-$0$ dense time ($\mathbb{R}_{\ge 0}$, $k \ge 1$, Model A matching `[ADM04]`/`[AACMT18]`):

- **Discrete time ($\mathbb{N}$, all finite $k \ge 1$, Models A & B; Lemma D0, Theorems D1–D4):** Clock capping onto $\mathbb{N}^Q$ ($|Q| = |P|(c_{\max}+2)^k$) yields an exact strong timed bisimulation with additive token-count-preserving $\tau$ and disjoint-fiber $\mathrm{Pred}_\tau$. `ZEROTIME = ALLZENO` and `ZENO = Pre*(ALLZENO)` are **decidable and effectively constructible**; Token Liveness, Syntactic Boundedness, and `NONTERM` are **decidable** (`NONTERM` not constructible, from $k = 1$ `[dFERA00]`); Coverability is decidable (prior `[ADM04]`); `NONZENO` and Semantic Boundedness remain **undecidable** (from $k = 1$ `AMM07`).
- **Dense time ($\mathbb{R}_{\ge 0}$, $k \ge 2$, canonical reset-to-$0$ Model A; Theorems R1–R4):**
  - **2 surviving non-gaps (decidable & effectively constructible for all $k \ge 1$):** `ZEROTIME` (exact zero-time PN bisimulation on $P \times \Sigma_{\mathrm{zt}}^k$, Models A & B) and `ALLZENO` (literal `AMM07` Def. 3.1 disjoint SD-TN via private buffers $b_s$, drain-normalization, dyadic delays $\eta/2^{i+2}$, and exact finite $\tau$-preimages, Model A even with arbitrary clock cloning).
  - **5 new decidability gaps at $k = 2$ (plus prior `[ADM04]` Coverability):** A lossless, zero-dead-token, 1-unit/round 2-clock ring Minsky simulator $\mathcal{N}(\mathcal{M})$ ($c_{\max} = 1$, pure per-token reset-to-$0$) proves undecidability of `NONTERM`, `ZENO`, `Pre*(ALLZENO)`, Token Liveness, and Syntactic Boundedness (plus Coverability, `NONZENO`, and Semantic Boundedness).
- **Necessity of clock inheritance (Model C collapse, Theorem C1):** Without clock inheritance, every dense-time $k$-TPN reduces effectively to a 1-clock dense-time TPN via interval differences $\bigcap_r (I_r - J_r) \cap [0, \infty)$, preserving all **8 linear-time problems** in general-interval Model C (plus Semantic Boundedness is undecidable from $k = 1$, so 9/10 rows have no gap) and **all 10 problems** in point-reset Model C (deterministic birth values). General-interval Model C `Pre*(ALLZENO)` and instance-by-instance Semantic Boundedness are explicitly scoped out of the interval-subtraction reduction (with counterexamples at $k = 1$ documented in §5 of [PROOF.md](PROOF.md)).
- **Hybrid Model B note (§6):** For the non-standard hybrid combining open output intervals $(0, 1)$ with cross-token clock cloning, 9/10 rows match Model A while `ALLZENO` is flagged honestly as an open refined sub-case.

## Verification

Command:
```sh
.venv/bin/python -B -W error -u targets/abdulla-mahata-mayr-lmcs2007-multiclock-tpn/verify.py
```

Stdout (exit code `0`):
```text
AST_SELF_AUDIT=PASS nodes=7276
PART1_MINSKY_RING_OK M1_rounds=7 M1_cheats_blocked=5 M2_osc_rounds=8 scale=1024
PART2_DISCRETE_2CLOCK_OK zeno_basis=4 live_p0_basis=3 scc_distinguished=True diamond_pumping=True
PART3_DENSE_ALLZENO_SDTN_OK src=12 tgt=4 dyadic_total=1023/4096
PART4_MODEL_C_COLLAPSE_OK cases=3 grid_checks=75
CLEAN_AMM07_MULTICLOCK_TPN_OK
```

[verify.py](verify.py) (`931` lines) imports only `ast` and `sys` and uses only exact integer `+`, `-`, `*` arithmetic (`binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=['Not', 'USub']`, `open_calls=1` at line `29`; `float`/`complex` appear only in `ast_self_audit` at line `34` as string literals and line `45` as `ast.Name` references, plus the word `floats` in module docstring prose at line `20`; `ast_self_audit`'s `banned` set omits `'__import__'` [0 calls exist in the file]; zero float/complex values, divisions, modulo, exponentiation, bitwise, or shift operations).

## Scope and Non-Claims

- Status is `candidate` (`outcome: proved`); [PROOF.md](PROOF.md) and [verify.py](verify.py) are **not externally peer-reviewed and not formalized in Lean 4**.
- Prior work credited explicitly: $k = 1$ rows follow `AMM07` (`[dFERA00]`, `[AN01]`, `[VJ85]`); multi-clock coverability (`[ADM04]`, LICS 2004) is prior art.
- In non-standard hybrid Model B (dense time $k \ge 2$ combining open output intervals $(0, 1)$ with cross-token clock cloning), 9/10 rows are settled identically to Model A while `ALLZENO` remains an open refined sub-case (§6 of [PROOF.md](PROOF.md)). In general-interval Model C (no clock inheritance), Theorem C1 preserves the 8 linear-time problems (with Semantic Boundedness undecidable from $k = 1$; point-reset Model C preserves all 10 problems), while general-interval Model C `Pre*(ALLZENO)` is scoped out as a separate branching-time question (§5 of [PROOF.md](PROOF.md)).
- [verify.py](verify.py) checks finite instances of the 2-clock Minsky ring simulator, discrete 2-clock algorithms, dense `ALLZENO` SD-TN construction, and Model C collapse; the general classification theorems rest on the written mathematical proofs in [PROOF.md](PROOF.md).
