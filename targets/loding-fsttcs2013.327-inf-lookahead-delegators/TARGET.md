---
status: reported
owner: scout-3
updated: 2026-12-25T08:13:00Z
venue: FSTTCS 2013 (LIPIcs Vol. 24, pp. 327-338)
outcome: settled-negative-undecidable
identifiers:
  - doi:10.4230/LIPIcs.FSTTCS.2013.327
  - isbn:978-3-939897-64-4
  - issn:1868-8969
---

# Target: Undecidability of Lookahead Delegators for Counter and Pushdown Automata

- **Source:** Christof Löding and Stefan Repke, *"Decidability Results on the Existence of Lookahead Delegators for NFA"*, *33rd Int'l Conference on Foundations of Software Technology and Theoretical Computer Science (FSTTCS 2013)*, *LIPIcs* **24**:327–338, `doi:10.4230/LIPIcs.FSTTCS.2013.327`, `CC-BY` (pure OA, no paywalled journal extension; 13.0 yrs old).
- **Primary source audited:** `LIPIcs.FSTTCS.2013.327.pdf` (12 pp.), §2 Def. 1 (p. 329) and §6 Conclusion (p. 338).
- **Verbatim open question (§6, p. 338):**
  > *"As further research, we would like to analyze whether our techniques can be extended to decide the existence of lookahead delegators for some classes of infinite state automata (like counter or pushdown automata), as it has been considered in [3]."*
- **Note on prior work `[3]`:** `[3]` is Zhe Dang, Oscar H. Ibarra, and Jianwen Su, *"Composability of Infinite-State Activity Automata"*, *ISAAC 2004*, pp. 377–388 (which studied e-service composability / activity automata). Semantic Scholar (`DOI:10.4230/LIPIcs.FSTTCS.2013.327`) lists `5` citations (2017–2026), none addressing lookahead delegators for counter or pushdown automata.
- **Dedup check:** `ls targets/*loding* targets/*fsttcs2013*` empty; `grep -F "fsttcs2013.327" INDEX.md RESULTS.md` empty; `isitsolved_watch.py` (`FSTTCS.2013.327`, `Repke`, `delegator`) 0 hits; `novelty_grep.py` 0 hits.
- **Resolution (`PROOF.md`):** **NEGATIVE (undecidable, $\Pi^0_1$-hard)** for **all three** problems of `FSTTCS.2013.327`—`k`-`Delegator` (for every fixed $k \in \mathbb{N}$), `Delegator` (with $k$ as part of the input), and `Bounded-Delegator` (existence of some $k \in \mathbb{N}$)—for **nondeterministic one-counter automata (`1-CA`)** and hence **nondeterministic pushdown automata (`NPDA`)**. Via a direct, self-contained many-one reduction from the complement of deterministic 2-counter Minsky machine halting (using the prime-power counter encoding $n = 2^{a_1} 3^{a_2}$), every instance $M$ maps to a single **realtime ($\varepsilon$-free), total, reachable, ambiguity-$\le 2$** one-counter automaton $\mathcal{A}_M$ with a **single** nondeterministic choice (at the initial state $q_{\mathrm{init}}$ on $\diamond$, with counter $0$) such that:
  $$M \text{ does not halt} \iff \mathcal{A}_M \text{ has a } 0\text{-delegator} \iff \forall k \in \mathbb{N},\, \mathcal{A}_M \text{ has a } k\text{-delegator} \iff \mathcal{A}_M \text{ has a bounded-lookahead delegator}.$$
  Because the sole reachable nondeterministic transition occurs at configuration $(q_{\mathrm{init}}, 0)$ (flag $Z$), the proof applies identically to both **control-state** delegators $f : Q_{\mathcal{A}} \times \{Z, P\} \times \Gamma\Gamma^{\le k} \to Q_{\mathcal{A}} \times \{-1, 0, +1\}$ (resp. with top-of-stack symbol $\Gamma_{\mathrm{st}}$ for `NPDA`) and **configuration-aware** delegators $f : (Q_{\mathcal{A}} \times \mathbb{N}) \times \Gamma\Gamma^{\le k} \to Q_{\mathcal{A}} \times \{-1, 0, +1\}$ (or stack-aware delegators for `NPDA`). (Note: Löding's Feb 2023 erratum to `FSTTCS.2013.327` faults only NFA Lemma 3 / Thms. 11, 15 / Cor. 16, none of which are used here.)
- **Verification:** `.venv/bin/python -B -W error -u targets/loding-fsttcs2013.327-inf-lookahead-delegators/verify.py` (zero floats, zero divisions, AST-clean, exit `0`).
