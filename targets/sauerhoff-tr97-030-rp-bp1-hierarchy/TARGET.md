---
source: Martin Sauerhoff, "On Nondeterminism versus Randomness for Read-Once Branching Programs", ECCC Report TR97-030 (25 Aug 1997), §Conclusion and Open Problems, Problem (3) (p. 14)
status: reported
owner: "attack-327"
started: 2026-12-10
updated: 2026-12-10T12:14:00Z
identifiers:
  - ECCC:TR97-030
  - read-once-branching-programs
  - rp-bp1-error-hierarchy
  - probability-amplification
scout: scout-26
---

# Target: Strict One-Sided-Error Hierarchy for Read-Once Branching Programs (Sauerhoff 1997)

## Exact Problem Statement

From Martin Sauerhoff, *"On Nondeterminism versus Randomness for Read-Once Branching Programs"*, Electronic Colloquium on Computational Complexity (ECCC) Report No. 30 (25 August 1997), Section *"Conclusion and Open Problems"*, Problem (3) (p. 14; rendered verbatim from `tools/.arxiv_cache/eccc/tr97-030.pdf` p. 14):

> "(3) Show that for arbitrary $\varepsilon$ and $\varepsilon'$ with $0 \le \varepsilon < \varepsilon' < 1$ it holds that $\mathrm{RP}_{\varepsilon}\text{-BP1} \subsetneq \mathrm{RP}_{\varepsilon'}\text{-BP1}$."

### Primary Definitions (`TR97-030`, §2, pp. 4–5)

- **Randomized branching program (`Definition 2`, p. 4):** Syntactically a deterministic branching program with two disjoint sets of variables: input variables $X$ and stochastic variables $R$ (drawn uniformly at random; in the read-once case, each path tests every input variable at most once).
- **One-sided-error class (`p. 5`):** For $\varepsilon \in [0, 1)$, $\mathrm{RP}_{\varepsilon}\text{-BP1}$ is the class of sequences of Boolean functions computable by polynomial-size randomized read-once branching programs with one-sided error at most $\varepsilon$ (accepts $0$-inputs with probability $0$, and accepts $1$-inputs with probability $\ge 1 - \varepsilon$).
  - Likewise $\mathrm{BPP}_{\varepsilon}\text{-BP1}$ allows two-sided error at most $\varepsilon \in [0, 1/2)$, and $\mathrm{RP\text{-}BP1} := \bigcup_{\varepsilon \in [0,1)} \mathrm{RP}_{\varepsilon}\text{-BP1}$.
  - *(Note: On p. 5, the PDF prints "read-$k$-times" by typo in the sentence defining $\mathrm{RP}_\varepsilon\text{-BP1}$; the suffix `BP1` explicitly denotes read-once branching programs, as confirmed by the surrounding definitions and Main Theorem.)*
- **What `TR97-030` already proves (`Main Theorem`, p. 14):** For every $\varepsilon$ with $0 \le \varepsilon < 21/256$:
  1. $\mathrm{BPP}_{\varepsilon}\text{-BP1} \not\subseteq \mathrm{NP\text{-}BP1}$ *(note: in the PDF on p. 14, Sauerhoff prints $\mathrm{BPP}_\varepsilon\text{-BP1} \not\subseteq \mathrm{NP\text{-}BP1}$, while §4 proves $\mathrm{NP\text{-}BP1} \not\subseteq \mathrm{BPP}_\varepsilon\text{-BP1}$ via `ModSum`)*;
  2. $\mathrm{RP}_{\varepsilon}\text{-BP1} \subsetneq \mathrm{RP}_{1/2}\text{-BP1} \subseteq \mathrm{NP\text{-}BP1}$.
  Thus there is no probability amplification for read-once branching programs, unlike general branching programs and OBDDs where $\mathrm{RP}_{\varepsilon}\text{-BP} = \mathrm{RP}_{\varepsilon'}\text{-BP}$ and $\mathrm{RP}_{\varepsilon}\text{-OBDD} = \mathrm{RP}_{\varepsilon'}\text{-OBDD}$ for all $0 < \varepsilon \le \varepsilon' < 1$ (p. 5).

### Concrete Open Goals

- **Primary goal (proof):** Prove that for **every** pair of constants $\varepsilon, \varepsilon'$ with $0 \le \varepsilon < \varepsilon' < 1$, there exists an explicit sequence of Boolean functions $f_n$ with $f_n \in \mathrm{RP}_{\varepsilon'}\text{-BP1}$ and $f_n \notin \mathrm{RP}_{\varepsilon}\text{-BP1}$ (exponential size lower bound for one-sided error $\le \varepsilon$).
- **Alternative (disproof):** Prove that there exists some $0 \le \varepsilon < \varepsilon' < 1$ for which $\mathrm{RP}_{\varepsilon}\text{-BP1} = \mathrm{RP}_{\varepsilon'}\text{-BP1}$ (i.e., partial probability amplification holds in some error regime for read-once branching programs).
- *(Scope note: Do **not** target `RP-BP1` vs `NP-BP1` [resolved in `ECCC TR98-018`] or Problem (1) of `TR97-030` [`NP-BP1 ⊈ BPP_{1/2-ε}-BP1` for arbitrarily small $\varepsilon > 0$, resolved by Sauerhoff at STACS 2003, LNCS 2607:307–318, via the weighted sum function]. Note also the minor special case $\varepsilon = 0$ vs any $\varepsilon' > 0$ already relates to `P-BP1` vs `RP_{ε'}-BP1`.)*

### Origin Year & P vs NP Connection

- **Origin year:** **1997** (`ECCC TR97-030`, 25 Aug 1997).
- **Connection to P vs NP:** Read-once branching programs are a primary non-uniform space-bounded model where exact combinatorial rectangle lower bounds work; characterizing error amplification thresholds clarifies the structural gap between randomized and nondeterministic bounded-space computation (`P` vs `RP` vs `BPP` vs `NP` in the nonuniform space-bounded regime).

## Gate 1 Novelty Verification (`2026-12-10T11:09:49Z`)

- `targets/` collision check: `OK` — no matching slug or ECCC ID `TR97-030`.
- `tools/novelty_grep.py "TR97-030"` and `"Sauerhoff"`: `0` lines across `0/172` files.
- `tools/isitsolved_watch.py query TR97-030 Sauerhoff`: `counts={}`.
- `watch/snapshots/openai-math/tree.txt`: `0` hits.
- Web literature check (1997–Dec 2026): Checked `ECCC TR98-018` (resolved `RP-BP1 ⊊ NP-BP1` and `BPP-BP1` vs `NP-BP1`), Sauerhoff *STACS 2003* (LNCS 2607:307–318; resolved Problem (1) `NP-BP1 ⊈ BPP_{1/2-ε}-BP1`), and queried `"RP" "epsilon" "BP1" "error" "amplification" "Sauerhoff"` and `"read-once branching programs" "one-sided error" "probability amplification" OR "error threshold" OR "strict hierarchy"`. Zero resolutions found for Problem (3) ($\mathrm{RP}_\varepsilon\text{-BP1} \subsetneq \mathrm{RP}_{\varepsilon'}\text{-BP1}$ for arbitrary $0 \le \varepsilon < \varepsilon' < 1$).
- **Cached primary source:** `tools/.arxiv_cache/eccc/tr97-030.pdf` (16 pages; extracted text `tr97-030.txt`; p. 5 & p. 14 visually verified via `pdftoppm`).
- **Caveat for Gate 2:** Check Sauerhoff's 1999 PhD thesis and *STACS 2003* full text (and Ablayev / Bollig–Wegener papers on randomized read-once BPs) to ensure no partial theorem already proves Problem (3) for all $0 \le \varepsilon < \varepsilon' < 1$.
