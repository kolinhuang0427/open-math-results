---
status: reported
owner: scout-3
updated: "2027-01-02T04:11:40Z"
title: "Minimal Undecidability Constant m = 1 for DTA Membership of Unary One-Clock Timed Automata"
source: "Lorenzo Clemente, Sławomir Lasota, and Radosław Piórkowski, Determinisability of One-Clock Timed Automata, CONCUR 2020, LIPIcs 171, pp. 42:1–42:17 (Remark 5.4 and Section 6)"
identifiers: "doi:10.4230/LIPIcs.CONCUR.2020.42"
doi: "10.4230/LIPIcs.CONCUR.2020.42"
venue: "31st International Conference on Concurrency Theory (CONCUR 2020), LIPIcs 171, pp. 42:1–42:17"
year: 2020
license: "CC BY 3.0"
vor_url: "https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.CONCUR.2020.42"
vor_pdf_sha256: "6cf3c4c517bf9a228c63fcd8f50a96f843a9095bfe708b46fa64b48f8aa5b82d"
problem_type: "proof"
---

# Minimal Constant $m = 1$ for Undecidability of DTA Membership of Unary $\mathrm{NTA}_{1,m}$

## Verbatim Problem Statement

From Lorenzo Clemente, Sławomir Lasota, and Radosław Piórkowski, *"Determinisability of One-Clock Timed Automata"*, *CONCUR 2020*, *LIPIcs* **171**, pp. `42:1–42:17` (`doi:10.4230/LIPIcs.CONCUR.2020.42`, `CC BY 3.0`; VoR PDF SHA-256 `6cf3c4c517bf9a228c63fcd8f50a96f843a9095bfe708b46fa64b48f8aa5b82d`), Section 6 (*Conclusions*, pp. `42:14–42:15`):

> *"Regarding undecidability, we have extended the previously known results [22, 42] by proving that the DTA membership problem is undecidable already for $\mathrm{NTA}_1$ (Theorem 1.2), and, over a unary input alphabet, it is undecidable for $\mathrm{NTA}_{1,m}$ with $m \ge 6$ (Remark 5.4). We leave open the question of what is the minimal $m$ guaranteeing undecidability."*

In the paper's semantics (Section 2, p. `42:4`), timed words are **weakly monotonic**:

> *"which is monotonic, in the sense that the timestamps $t_i$'s satisfy $0 \le t_1 \le t_2 \le \dots \le t_n$."*

The initial configuration has $t_0 = 0$ and $\mu(\mathbf{x}) = 0$, and automata have no $\varepsilon$-transitions.

## Scope & Literature Distinction

- **Claimed result:** The **exact minimal constant is $m = 1$** for the $\mathrm{DTA}$ membership problem of **unary** ($\Sigma = \{a\}$) one-clock nondeterministic timed automata $\mathrm{NTA}_{1,m}$ without $\varepsilon$-transitions under **weakly monotonic** timestamps:
  - **$m = 0$:** Every $\mathrm{NTA}_{1,0}$ (over any finite alphabet $\Sigma$) is determinizable into a $\mathrm{DTA}_{1,0}$, so $\mathrm{DTA}$ membership is trivially decidable ("always yes").
  - **$m = 1$:** The $\mathrm{DTA}$ membership problem is **undecidable** for unary $\mathrm{NTA}_{1,1}$ (sharpening Remark 5.4's $m \ge 6$ to the exact minimum $m = 1$), via a reduction from 4-LCM finiteness using simultaneous letter bursts.
- **Distinction from journal version:** The authors' extended journal article (*Logical Methods in Computer Science* **18**(2:9), 2022, `doi:10.46298/lmcs-18(2:9)2022`, Theorem 1.3 and Section 8.3.1) establishes undecidability of $\mathrm{DTA}$ and $\mathrm{DTA}_{-,m}$ ($m > 0$) membership for $\mathrm{NTA}_1$ with constant $1$ over a **non-unary** alphabet (and recalls $\mathrm{DTA}_{k,0} = \mathrm{DTA}_{1,0}$ via Ouaknine and Worrell 2004, Lemma 19), while omitting the unary Remark 5.4 threshold question.
- **Out of scope:** The strictly monotonic variant ($0 \le t_1 < t_2 < \dots < t_n$) and the separate deterministic-separability problem with unbounded separator clocks (p. `42:3`) remain open.

## Resolution Summary

- **Proof:** [PROOF.md](PROOF.md) gives a complete self-contained proof of both parts:
  1. Theorem 1 ($\mathrm{NTA}_{1,0} = \mathrm{DTA}_{1,0}$ over every finite alphabet $\Sigma$ via a one-bit equality flag and powerset determinization).
  2. Theorem 2 (undecidability of $\mathrm{DTA}$ membership for unary $\mathrm{NTA}_{1,1}$ via 4-LCM finiteness, burst encoding with lengths $1\text{--}16$ for `(s, new, dec)` and $\ge 17$ for integer-timestamp markers, four explicit $\mathrm{NTA}_{1,1}$ complement components $\mathcal{A}_A, \mathcal{A}_B, \mathcal{A}_C, \mathcal{A}_D$, a bounded circular-buffer $\mathrm{DTA}$ for the finite-reachability direction, and an open-ball hyperplane-avoidance fooling argument for the infinite-reachability direction).
- **Standalone verifier:** [verify.py](verify.py) (SHA-256 `1f18dbfc172e02c989017b9c632bcc26bc0f0262b4eb4fc1d1ae13918e46e86c`, `sha8=1f18dbfc`, `827` lines, `29,941` bytes, `6,702` AST nodes, imports strictly `{ast, signal, sys}`, `0` `//` (`FloorDiv`), `0` `/`, `0` `**`, `1` `open(__file__)` call, `signal.alarm(30)`). Verified exact $m = 0$ powerset determinization (`27` tests), full $m = 1$ four-component complement and circular-buffer $\mathrm{DTA}$ agreement on concrete 4-LCMs (`25` tests: `4` valid runs, `19` adversarial mutations, and `2` `q0 --c1-- --> q1` regression tests), and the `(s, new, dec)` length bijection (`16` codes).

## Limitations & Unchecked Literature

- The proof applies strictly to **weakly monotonic** timed words ($0 \le t_1 \le \dots \le t_n$) as defined on VoR p. `42:4`; it does not cover strictly monotonic timestamps ($t_1 < t_2 < \dots < t_n$).
- The proof has not undergone external peer review or machine-checked formalization.
- Several secondary citing works (Clemente and Skrzypczak, *ICALP 2021*; Wang et al., *Applied Sciences* 2022; Sarwar 2026; Kiaghadi 2026; and a Zenodo entry `25886116` on learning one-clock timed automata with binary constants) were checked by title only rather than full text.
