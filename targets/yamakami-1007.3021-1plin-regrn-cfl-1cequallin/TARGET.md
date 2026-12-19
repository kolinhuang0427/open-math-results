---
source: "Tomoyuki Yamakami, 'The Roles of Advice to One-Tape Linear-Time Turing Machines and Finite Automata', arXiv:1007.3021v1 [cs.FL] (July 18, 2010; also IJFCS 21(6):941–962, 2010, doi:10.1142/s0129054110007659), Section 7 ('Brief Discussion', Yamakami-advice-posting.tex lines 1183–1184)"
status: reported
owner: scout-2
updated: 2026-12-19T20:43:30Z
identifiers:
  - "arXiv:1007.3021v1"
  - "arXiv:1007.3021"
  - "doi:10.1142/s0129054110007659"
  - "IJFCS 21(6):941-962 (2010)"
  - "1-PLIN/lin not subset REG/Rn"
  - "CFL/n not subset 1-C=LIN/lin"
---

# Two Class Separations from Yamakami (2010): $\mathrm{1\text{-}PLIN/lin} \nsubseteq \mathrm{REG/Rn}$ and $\mathrm{CFL/n} \nsubseteq \mathrm{1\text{-}C_=LIN/lin}$

## Exact Verbatim Statement

From `scratch/scan21/1007.3021/Yamakami-advice-posting.tex` (`arXiv:1007.3021v1`, Section 7 *Brief Discussion*, lines 1182–1184, **16.4 years old**):

> "However, there are still numerous open questions, which we need much more sophisticated arguments to solve. For instance, we would like to prove/disprove the following: $\mathrm{1\text{-}C_=LIN/lin}\nsubseteq \mathrm{REG/Rn}$, $\mathrm{CFL/n}\nsubseteq \mathrm{1\text{-}C_=LIN/lin}$, $\mathrm{REG/Rn}\nsubseteq \mathrm{1\text{-}PLIN/lin}$, and $\mathrm{1\text{-}PLIN/lin}\nsubseteq \mathrm{REG/Rn}$ (even more strongly, $\mathrm{1\text{-}PLIN/lin}\nsubseteq\mathrm{CFL/Rn}$)."

## Exact Resolutions Claimed (2 of the 4 Listed Separations, Unconditionally)
1. **$\mathrm{1\text{-}PLIN/lin} \nsubseteq \mathrm{REG/Rn}$ (in fact, $\mathrm{1\text{-}PLIN} \nsubseteq \mathrm{REG/Rn}$):** **TRUE (proved unconditionally).**
   Witness: $\mathrm{MAJ} := \{w \in \{0, 1\}^* : \#_1(w) > \#_0(w)\}$.
   - $\mathrm{MAJ} \in \mathrm{1\text{-}PLIN} \subseteq \mathrm{1\text{-}PLIN/lin}$ via an explicit 6-state rational 1PFA with transition probabilities in $\{0, \frac{1}{2}, 1\}$ achieving $p_{\mathrm{acc}}(w) = \frac{1}{2} + 2^{-(|w|+1)}(\#_1(w) - \#_0(w))$.
   - $\mathrm{MAJ} \notin \mathrm{REG/Rn}$ via Yamakami's `minmax-average` Lemma (`1007.3021v1` Lemma 6.4 / L1097), Chebyshev's inequality on $\mu_n = \frac{1}{2}\mathrm{Ber}(\frac{1}{2}+\delta_n)^{\otimes n} + \frac{1}{2}\mathrm{Ber}(\frac{1}{2}-\delta_n)^{\otimes n}$ ($\delta_n = 1/\lceil n^{1/4} \rceil$), and the Coin Theorem for constant-width read-once branching programs (Steinberger *CCC 2013*, pp. 248–254; Cohen–Ganor–Raz *APPROX/RANDOM 2014*, LIPIcs **28**:618–629, `doi:10.4230/LIPIcs.APPROX-RANDOM.2014.618`).
2. **$\mathrm{CFL/n} \nsubseteq \mathrm{1\text{-}C_=LIN/lin}$ (in fact, $\mathrm{CFL} \nsubseteq \mathrm{1\text{-}C_=LIN/lin}$):** **TRUE (proved unconditionally).**
   Witness: $\overline{\mathrm{Dup}} := \{0, 1\}^* \setminus \{ww : w \in \{0, 1\}^*\}$.
   - $\overline{\mathrm{Dup}} \in \mathrm{CFL} \subseteq \mathrm{CFL/n}$ via the exact decomposition $\mathrm{Odd} \cup A_0 B_0 \cup A_1 B_1$ (where $A_b = \{s b m_1 : |s|=|m_1|\}$, $B_b = \{m_2 \bar{b} t : |m_2|=|t|\}$).
   - $\overline{\mathrm{Dup}} \notin \mathrm{1\text{-}C_=LIN/lin}$ directly by `1007.3021v1` Theorem `cequallin-vs-plin` (L616–618, L631–643, via Lemma `cequallin-lemma` and Lemma `1C=LIN/lin-character` citing `TYL04`, with the linear-algebraic proof reproduced in `PROOF.md`).
   - *(Note: we also record the general inclusion $\mathrm{1\text{-}C_=LIN/lin} \subseteq \mathrm{1\text{-}PLIN/lin}$ via an explicit tensor-product 1PFA computing $q_{\mathrm{comp}}(x) = \frac{1}{2} + \frac{1}{16 D^{2n+4}} - (p(x) - \frac{1}{2})^2$ — and $q(x) = \frac{1}{2} + (p(x) - \frac{1}{2})^2$ for $\overline{A}$; we also note the linear-independence gap in `1007.3021v1`'s L751 proof of `CFL ⊈ 1-PLIN/lin` for `IP_*`, which $\overline{\mathrm{Dup}}$ avoids completely for $\mathrm{1\text{-}C_=LIN/lin}$.)*

*(Explicitly NOT claimed: $\mathrm{1\text{-}C_=LIN/lin} \nsubseteq \mathrm{REG/Rn}$, $\mathrm{REG/Rn} \nsubseteq \mathrm{1\text{-}PLIN/lin}$, and the parenthetical strengthening $\mathrm{1\text{-}PLIN/lin} \nsubseteq \mathrm{CFL/Rn}$.)*

## Gate 1 Novelty Receipt (`2026-12-19T20:22Z`)
- **`targets/` & `RESULTS.md`:** Zero matches for `1007.3021`, `10.1142/s0129054110007659`, `REG/Rn`, or `1-PLIN/lin`.
- **`tools/novelty_grep.py`:** `0` lines across `0/96` files.
- **`tools/isitsolved_watch.py query`:** `0` relevant hits for `1-PLIN` and `REG/Rn`.
- **OpenCitations (`doi:10.1142/s0129054110007659`):** `17/17` citers retrieved; all 16 DOI citers resolved via Crossref + `1508.05814` (checked earlier) — **0/17** address `MAJ` vs `REG/Rn` or $\overline{\mathrm{Dup}} \in \mathrm{CFL} \setminus \mathrm{1\text{-}C_=LIN/lin}$.
- **Figshare (`POST api.figshare.com/v2/articles/search`):** `0` hits across 3 queries.
- **`hexagonmath.org/api/v1/works?limit=15&q=...`:** `0` hits across 5 queries.
- **Web searches (4 queries):** No publication resolving these separations from `1007.3021` §7.
- **Live `tools/arxiv_fetch.py`:** Coin Theorem query (`task-1888`) returned `total_results: 0`; fetched `arXiv:1906.03743v2` (`main.tex` L483–488) for verbatim quotation of Steinberger (CCC 2013, full version Cor. 1).
- **Pending/gaps:** S2 `arXiv:1007.3021` returned HTTP `429` (retry in Gate 2); paywalled PDFs (incl. *IJFCS* 2010 and citing papers) not opened byte-for-byte.
