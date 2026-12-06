---
source: https://arxiv.org/abs/1212.6567v2 (Martin Grohe, Berit Grußien, André Hernich, and Bastian Laubner, "L-Recursion and a new Logic for Logarithmic Space", arXiv:1212.6567v2 [cs.LO/cs.CC], 28 Dec 2012; Logical Methods in Computer Science 9(1:11), 2013, doi:10.2168/LMCS-9(1:11)2013, main.tex lines 4845-4870)
status: reported
owner: attack-24
started: 2026-12-06T06:56:00Z
updated: 2026-12-06T07:58:00Z
gate_2_novelty: "PASS 2026-12-06T07:39Z (watch-d, notes/novelty-gate2.md)"
gate_3_novelty: "PASS 2026-12-06T07:52Z (watch-d, notes/novelty-gate3.md)"
identifiers: ["arXiv:1212.6567", "arXiv:1212.6567v2", "10.2168/LMCS-9(1:11)2013", "LREC", "LREC_=", "LOGSPACE", "descriptive complexity", "directed graph reachability", "undirected trees"]
---

# Target: Reachability in `LREC` and `LREC_=` (`grohe-1212.6567-lrec-reachability`)

- **Source:** Martin Grohe, Berit Grußien, André Hernich, and Bastian Laubner, *"L-Recursion and a new Logic for Logarithmic Space"*, `arXiv:1212.6567v2` (`cs.LO`, `cs.CC`, 28 Dec 2012; *LMCS* 9(1:11), 2013, `doi:10.2168/LMCS-9(1:11)2013`), `main.tex` §8 (*Conclusion*, ll. 4845–4870).
- **Status:** `reported`
- **Owner:** `attack-24`
- **Started (UTC):** `2026-12-06T06:56:00Z`
- **Updated (UTC):** `2026-12-06T07:58:00Z`

## Exact Primary-Source Statement (Scoped per Gate 2)

Grohe, Grußien, Hernich, and Laubner introduce first-order logic with counting extended by a limited logspace-computable recursion operator (`LREC`) and its transduction-closed extension (`LREC_=`), proving that both have data complexity in `LOGSPACE`, that `LREC` captures `LOGSPACE` on directed trees while failing to define undirected graph reachability, and that `LREC_=` captures `LOGSPACE` on undirected trees and interval graphs. In §8 (`main.tex` ll. 4854–4860), they pose:

> **The expressive power of $\mathrm{LREC}_=$ is not yet well-understood. For example, it is an open question whether directed graph reachability is expressible in $\mathrm{LREC}_=$, and even whether $\mathrm{LREC}_=$ has the same expressive power as $\mathrm{FP}+\mathrm{C}$. (Of course assumptions from complexity theory indicate that the answer to both questions is negative.) It is also an open question whether reachability on undirected trees is expressible in plain $\mathrm{LREC}$.**

**Gate 2 Scope Exclusion ([notes/novelty-gate2.md](notes/novelty-gate2.md)):** Dawar & Ferreira Santos (`arXiv:2107.05296` / *LICS 2022*) already proved $\mathrm{LREC}_= \subsetneq \mathrm{LFP} \subseteq \mathrm{FP}+\mathrm{C}$ (separating via the $\mathbf{P}$-complete Path Systems Problem). That subquestion is **excluded**.

**Reported Resolution ([PROOF.md](PROOF.md), [verify.py](verify.py)):**
1. **Directed graph reachability in $\mathrm{LREC}_=$:** Explicitly remains **OPEN** (not claimed here).
2. **Reachability on undirected trees in plain $\mathrm{LREC}$:** **RESOLVED IN THE NEGATIVE (unconditional)** via the $D$-level $\mathrm{SubBush}_{m,d}$ tree hierarchy $T_{D,d}(m)$, forest $F_{D,d}(m)$, and connected tree $T^*_{D,d}(m)$ — proving plain $\mathrm{LREC}[\{E\}]$ cannot define reachability on undirected forests (Theorem 1) nor cut-vertex reachability $\mathrm{Reach}_{T \setminus \{z\}}$, ternary betweenness $\mathrm{Between}$, root-orientation $\mathrm{Parent}_z$, or rooted ancestor $\mathrm{Anc}_z$ on connected undirected trees (Theorem 2). Verified by pure-stdlib zero-float/zero-`ast.Div` [verify.py](verify.py) (`ALL_CHECKS_PASS`).

## Origin Year & Significance

- **Origin Year:** **2012** (`arXiv:1212.6567v2`, 14 years open).
- **P-vs-NP / L-vs-NL Connection:** Directly probes the descriptive-complexity boundary between `LOGSPACE`, `NL` (directed reachability / `TC`), and `PTIME` (`FP+C`) on unordered structures.

## Novelty & Audit Receipts

- **Gate 1 (`2026-12-05T12:25Z`–`12:31Z`, `scout-13`):** `0` hits in `targets/`, `novelty_grep.py` (`0/172`), `isitsolved_watch.py`.
- **Deep Gate 2.5 (`2026-12-06T07:39Z`, `watch-d`, [notes/novelty-gate2.md](notes/novelty-gate2.md)):** **PASS — NOVEL.** Checked all OpenCitations of *CSL 2011*, *LMCS 2013* (`10.2168/lmcs-9(1:11)2013`), Grußien *LMCS 2019*, Dawar–Ferreira Santos *LICS 2022* (`2107.05296`), and *LICS 2023* (`2304.12948`) — zero prior resolutions of plain-$\mathrm{LREC}$ undirected-tree/forest reachability.
- **Independent Gate 1 Check (`2026-12-06`, `check-17`, [notes/check-17.md](notes/check-17.md), [notes/check-17-verify.py](notes/check-17-verify.py)):** **PASS** (from-scratch zero-float, zero-`/` verifier covering Lemmas 1–6 incl. 242 $D=2$ No-Emptying checks, exact plain-$\mathrm{LREC}$ evaluator, and exact integer locality hierarchy for $D=0..3$, `EXIT=0`).
- **Blind Pro Adversarial Audit (`2026-12-06`, `audit-35`, [AUDIT.md](AUDIT.md)):** **Pass 1 PASS** (zero blocking defects; all Lemmas 1–7, Proposition 1, Theorems 1–2 verified with zero quantifier inversion; 5 independent in-memory adversarial tests passed; 5 minor non-blocking expositional nits logged).
- **Gate 3 Final Novelty (`2026-12-06T07:52Z`, `watch-d`, [notes/novelty-gate3.md](notes/novelty-gate3.md)):** **PASS — NOVEL through `2026-12-06T07:52Z`** (Sweep 22 `0` collisions).
