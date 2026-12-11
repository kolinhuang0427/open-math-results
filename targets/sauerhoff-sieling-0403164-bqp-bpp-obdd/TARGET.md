---
source: Martin Sauerhoff and Detlef Sieling, "Quantum Branching Programs and Space-Bounded Nonuniform Quantum Complexity", arXiv:quant-ph/0403164v2 (23 Mar 2004; v2 29 Apr 2005; Theor. Comput. Sci. 334(1–3):177–225, 2005), paper.tex §8 Open Problems (L3504–3507)
status: reported
owner: "attack-386"
started: 2026-12-10
updated: 2026-12-11T03:07:00Z
identifiers:
  - arXiv:quant-ph/0403164
  - DOI:10.1016/j.tcs.2004.12.031
  - bqp-obdd
  - bpp-obdd
  - total-functions
  - quantum-obdd
scout: scout-27
---

# Target: Relationship Between `BQP-OBDD` and `BPP-OBDD` for Total Boolean Functions (Sauerhoff–Sieling 2004)

## Exact Problem Statement

From Martin Sauerhoff and Detlef Sieling, *"Quantum Branching Programs and Space-Bounded Nonuniform Quantum Complexity"*, `arXiv:quant-ph/0403164v2` (`paper.tex`, §8 *Open Problems*, L3504–3507):

> "With respect to the comparison of OBDDs and QOBDDs, the relationship between the classes $\mbox{BQP-OBDD}$ and $\mbox{BPP-OBDD}$ for total functions is left open."

*(Companion open problem in the same section, L3497–3498: whether non-unidirectional QBPs can be simulated efficiently by unidirectional QBPs or are unreasonably powerful.)*

### Primary Definitions (`paper.tex`, L2307–2328)

- **Quantum Ordered Binary Decision Diagram (`QOBDD`):** A unidirectional, well-formed quantum branching program (with projective halting measurement onto $\{0, 1, ?\}$ before each transition step) that reads each input variable $x_1, \dots, x_n$ at most once along every computation path, consistent with a single global variable ordering $\pi$ (allowed to depend on $n$, not on the input). Size is the number of nodes $|G|$.
- **`BQP-OBDD`:** The class of families of (total) Boolean functions $f = (f_n : \{0,1\}^n \to \{0,1\})_{n \in \mathbb{N}}$ computable by polynomial-size `QOBDD`s with bounded two-sided error ($\le \varepsilon$ for a fixed constant $\varepsilon < 1/2$).
- **`BPP-OBDD`:** The class of families of (total) Boolean functions computable by polynomial-size randomized `OBDD`s with bounded two-sided error.
- **Known results in `quant-ph/0403164v2`:**
  - `P-OBDD` and `BQP-OBDD` are incomparable for total Boolean functions (`P-OBDD` $\not\subseteq$ `BQP-OBDD` and `BQP-OBDD` $\not\subseteq$ `P-OBDD`, L2321–2323).
  - `BQP-OBDD` and `BPP-OBDD` are incomparable for **partial** Boolean functions (L2323–2325).
  - `ZQP-OBDD` $\subseteq$ `Rev-OBDD` (zero-error `QOBDD`s are no stronger than reversible `OBDD`s, L2326–2328).
  - Note: for `QOBDD` vs **deterministic** `OBDD` on total functions, `arXiv:1703.00242` (Khadiev et al. 2017) gave an exponential separation via `REQ_n`, and `arXiv:quant-ph/0504198` separated **non-oblivious** `QBP1` from `BPP-BP1` via `MWS_n` — neither separates `BQP-OBDD` from `BPP-OBDD` for total Boolean functions!

### Concrete Open Goal

Determine the exact inclusion relationship between `BQP-OBDD` and `BPP-OBDD` restricted to **total** Boolean functions:
- Is `BPP-OBDD` $\subseteq$ `BQP-OBDD`? (Disproved by exhibiting a total Boolean function with poly-size `BPP-OBDD`s that requires superpolynomial `QOBDD`s — e.g. `DISJ_n` is already in `P-OBDD` and requires $2^{\Omega(n)}$-size `QOBDD`s! Wait — **STOP & CHECK!** Does `quant-ph/0403164` already prove `P-OBDD \not\subseteq BQP-OBDD`?! YES, L2322! Since `P-OBDD \subseteq BPP-OBDD`, that immediately implies **`BPP-OBDD \not\subseteq BQP-OBDD`!!** So the real open direction is **`BQP-OBDD \subseteq BPP-OBDD` vs. `BQP-OBDD \not\subseteq BPP-OBDD`** — i.e., **is there a total Boolean function in `BQP-OBDD \setminus BPP-OBDD`**, making the two classes incomparable on total functions?!)
- Gate 2 must verify that exact deduction from `P-OBDD \subseteq BPP-OBDD` and `P-OBDD \not\subseteq BQP-OBDD` (which confirms the question reduces cleanly to: **does `BQP-OBDD \subseteq BPP-OBDD` hold for all total Boolean functions?**)!

### Origin Year & P vs NP Connection

- **Origin year:** **2004** (`arXiv:quant-ph/0403164`, *TCS* 2005).
- **Connection to P vs NP:** `OBDD`s are the nonuniform analogue of one-way automata / one-pass streaming algorithms; `BQP-OBDD` vs `BPP-OBDD` is directly equivalent to whether one-way quantum streaming / communication can exponentially beat classical randomized one-way protocols for a **total** Boolean function (a famous companion to the Raz–Kerenidis / Gavinsky–Kempe–de Wolf partial-function separations and the total-function `Q^1(f)` vs `R^1(f)` question!).

## Gate 1 Novelty Verification (`2026-12-10T14:20:00Z`)

- `targets/` collision check: `OK` — no matching slug or arXiv ID `quant-ph/0403164`.
- `tools/novelty_grep.py 0403164`: `0` lines across `0/172` files.
- `tools/isitsolved_watch.py query 0403164`: `counts={}`.
- `watch/snapshots/openai-math/tree.txt`: `0` hits.
- **Anti-stale check (2004–Dec 2026):** Checked `arXiv:1703.00242` (cached `tools/.arxiv_cache/eprint/1703.00242/ak.tex` — separates `QOBDD` from *deterministic* `OBDD`, NOT `BPP-OBDD`), `arXiv:2204.10671` (Khadiev et al. 2022 — width hierarchies and `QOBDD` vs `OBDD`), `quant-ph/0504198` (Sauerhoff 2005 — separates non-oblivious `QBP1` from `BPP-BP1` using `MWS_n`, which is hard for `QOBDD` too!), and `quant-ph/0607174` (Gavinsky–Kempe–de Wolf 2006 — partial function). Web searches for `"BQP-OBDD" "BPP-OBDD" "total functions"` found no separation of `BQP-OBDD` from `BPP-OBDD` for total Boolean functions!
- **Cached primary source:** `tools/.arxiv_cache/eprint/quant-ph_0403164/paper.tex`.
- **Caveat for Gate 2:** Check **Aaronson (2004)** (`BQP/qpoly` / one-way `Q^1` vs `R^1`), **Ablayev–Gainutdinova–Karpinski–Moore–Pollett (2005)**, **Ablayev–Khasianov–Vasiliev (2008/2010)** (`PERMn` has $O(n \log n)$ `QOBDD` — wait: what is its `BPP-OBDD` size?! Check!), and **Klauck (2000–2010)** / **Gavinsky–Regev–de Wolf (2007)** / **Aaronson–Ambainis–Iraji–Kothari** (2015–2025) for any exponential separation between one-way quantum and randomized communication / `QOBDD` vs `POBDD` on a total Boolean function (remember `BQP-OBDD \subseteq BPP-OBDD` allows polynomial blowup in width, and `REQ_n` / `EQ_n` / `PERMn` have small `BPP-OBDD`s via randomized fingerprinting!).
