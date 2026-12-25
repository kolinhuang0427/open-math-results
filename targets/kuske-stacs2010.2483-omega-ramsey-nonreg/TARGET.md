---
status: reported
owner: scout-3
updated: 2026-12-25T07:52:00Z
venue: STACS 2010 (LIPIcs Vol. 5, pp. 537-548)
outcome: counterexample
identifiers:
  - doi:10.4230/LIPIcs.STACS.2010.2483
  - arXiv:0912.2625
---

# Target: Non-Regularity of the Ramsey Quantifier on $\omega$-Automatic Graphs

- **Source:** Dietrich Kuske, *"Is Ramsey's Theorem $\omega$-automatic?"*, *27th Symposium on Theoretical Aspects of Computer Science (STACS 2010)*, Nancy, France, *LIPIcs* **5**:537–548, `doi:10.4230/LIPIcs.STACS.2010.2483` (also `arXiv:0912.2625`), `CC-BY-ND` (pure OA, no paywalled journal extension; **16.8 yrs old** since Dec 2009 / Mar 2010).
- **Primary source audited:** `LIPIcs.STACS.2010.2483.pdf` (12 pp.), §1.2–1.3 (pp. 539–540) and *"Open questions"* (p. 548).
- **Verbatim open question (p. 548):**
  > *"A related question concerns Ramsey quantifiers. Rubin [Rub08] has shown that the set of nodes of an automatic graph whose neighbors contain an infinite anticlique is regular (his result is much more general, but this formulation suffices for our purpose). It is not clear whether this also holds for $\omega$-automatic graphs. A positive answer to this second question (assuming that it is effective) would entail an affirmative answer to the decidability question above."*
- **Scope note:** This target settles the **second** open question on p. 548 (the Ramsey-quantifier regularity question) in the **negative**. The **first** open question on p. 548 (decidability of the existence of a clique of size $2^{\aleph_0}$ in an $\omega$-automatic graph) is left open here.
- **Prior-work / dedup check:** `ls targets/*stacs2010.2483* targets/*0912.2625* targets/*ramsey*` empty; `grep` of `INDEX.md`/`RESULTS.md` empty; `isitsolved_watch.py` 0 hits; `novelty_grep.py` 0 hits; `OCv2` lists `4` citations (`2205.09015` = finite words/trees, `2304.11034`/`LICS 2023` = rational relation membership, `10.1145/3632843`/`POPL 2024` = linear arithmetics), none refuting this question. (`S2 DOI` returned `404` on this 2010 DOI.)
- **Resolution (`COUNTEREXAMPLE.md`):** **NO.** We exhibit an explicit **injective, undirected, loop-free, deterministic-Büchi-recognizable** $\omega$-automatic graph $G = (D, E)$ over $\Sigma = \{\alpha, \beta, 0, 1, \#\}$ ($D = U \sqcup V$, $U = \alpha(1^+\#)^\omega$, $V = \beta(0^*10^*\#)^\omega$) such that for **every** cardinal $\kappa \in \{\aleph_0, \aleph_1, 2^{\aleph_0}\}$, the set
  $$X_G^{(\kappa)} := \{x \in D : N(x) \text{ contains an anticlique of size } \kappa\}$$
  satisfies
  $$X_G^{(\kappa)} \cap U = \Bigl\{\alpha 1^{b_0} \# 1^{b_1} \# 1^{b_2} \# \cdots \in U : \lim_{n \to \infty} b_n = \infty\Bigr\},$$
  which is nonempty (contains $\alpha 1^1 \# 1^2 \# 1^3 \# \cdots$) yet contains no ultimately periodic $\omega$-word, and hence is **neither $\omega$-regular nor co-$\omega$-regular**. Because $U$ is $\omega$-regular, $X_G^{(\kappa)}$ is neither $\omega$-regular nor co-$\omega$-regular for all $\kappa \in \{\aleph_0, \aleph_1, 2^{\aleph_0}\}$. A 3-line edge-flip inside $V$ gives the identical negative result for **cliques** of size $\kappa \in \{\aleph_0, \aleph_1, 2^{\aleph_0}\}$.
- **Verification:** `.venv/bin/python -B -W error -u targets/kuske-stacs2010.2483-omega-ramsey-nonreg/verify.py` (zero floats, zero divisions, AST-clean, exit `0`).
