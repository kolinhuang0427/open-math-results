---
status: reported
outcome: disproved
owner: scout-1
updated: 2026-12-25T09:11:59Z
source: arXiv:1203.0780
doi: 10.2168/LMCS-8(1:24)2012
venue: Logical Methods in Computer Science 8(1:24):1-45, 2012
authors: Giuseppe Castagna, Mariangiola Dezani-Ciancaglini, and Luca Padovani
title: On Global Types and Multi-Party Sessions
open_access: true (LMCS diamond OA, CC-BY)
---

# Target: Zero, One, and Two Unfoldings Conjecture for Starred Global Types

- **Paper:** G. Castagna, M. Dezani-Ciancaglini, and L. Padovani, *On Global Types and Multi-Party Sessions*, *Logical Methods in Computer Science* **8**(1:24):1–45, 2012 (`doi:10.2168/LMCS-8(1:24)2012`, `arXiv:1203.0780`, received Jul. 4, 2011, published Mar. 15, 2012).
- **Exact conjecture (Section 5.3, p. 20):**
  > "However, we conjecture that even in the presence of infinitely many traces one may always resort to the finite case by considering only zero, one, and two unfoldings of starred global types. To give a rough idea of the intuition supporting this conjecture consider the global type $\mathcal{G}^* \wedge \mathcal{G}'$: its projectability requires the projectability of $\mathcal{G}'$ (since $\mathcal{G}$ can be iterated zero times), of $\mathcal{G} \wedge \mathcal{G}'$ (since $\mathcal{G}$ can occur only once) and of $\mathcal{G}; \mathcal{G}$ (since the number of occurrences of $\mathcal{G}$ is unbounded). It is enough to require also that either $\mathcal{G}; (\mathcal{G} \wedge \mathcal{G}')$ or $(\mathcal{G} \wedge \mathcal{G}'); \mathcal{G}$ can be projected, since then the projectability of either $\mathcal{G}^n; (\mathcal{G} \wedge \mathcal{G}')$ or $(\mathcal{G} \wedge \mathcal{G}'); \mathcal{G}^n$ for an arbitrary $n$ follows (see Appendix C)."
- **Answer:** **NO — disproved under BOTH the combined bounded-unfolding disjunction reading (Sentence 1, for 0/1/2 unfoldings and indeed every fixed finite unfolding bound $K \ge 0$) AND the separate-conjuncts reading (Sentences 2–3).**
- **Counterexamples ([COUNTEREXAMPLE.md](COUNTEREXAMPLE.md)):**
  With 3 roles $\{\mathtt{a}, \mathtt{b}, \mathtt{c}\}$, $\mathcal{H} = (\mathtt{a}\!\to\!\mathtt{b}\!:\!1);\,(\mathtt{b}\!\to\!\mathtt{a}\!:\!2)$, and $\mathcal{G}_{\mathrm{env}} = (\mathtt{a}\!\to\!\mathtt{b}\!:\!z);\,(\{\mathtt{a},\mathtt{b}\}\!\to\!\mathtt{c}\!:\!z)$, define for each integer $K \ge 0$:
  $$\mathcal{G}'_{K+1} := \bigl(\mathcal{H}^K;\,(\mathtt{a}\!\to\!\mathtt{b}\!:\!1)\bigr) \vee (\mathtt{a}\!\to\!\mathtt{c}\!:\!2;\,\mathtt{c}\!\to\!\mathtt{a}\!:\!3), \qquad \mathcal{G}_{K+1} := (\mathcal{H}^* \wedge \mathcal{G}'_{K+1});\,\mathcal{G}_{\mathrm{env}}.$$
  - **Main bounded-unfolding refutation ($K = 2$, i.e., $\mathcal{G}_3$, and in general every fixed $K \ge 0$):** $\mathcal{G}_3$ is well-formed (Definition 4.2, p. 15); its **combined finite 0/1/2-unfolding disjunction** $\mathcal{G}_3^{\le 2} = ((\mathsf{skip} \vee \mathcal{H} \vee \mathcal{H};\mathcal{H}) \wedge \mathcal{G}'_3);\,\mathcal{G}_{\mathrm{env}}$ (and in general $\mathcal{G}_{K+1}^{\le K}$), as well as $\mathcal{H}^*$, $\mathcal{G}'_3$, $\mathcal{H};\mathcal{H}$, $\mathcal{H}\wedge\mathcal{G}'_3$, and $\mathcal{H};(\mathcal{H}\wedge\mathcal{G}'_3)$, are all well-formed and **semantically (via algorithmic projection) projectable** under $\Delta_\emptyset$ (equivalently without $\mathcal{G}_{\mathrm{env}}$ under $\Delta_{\mathrm{env}}$); yet $\mathcal{G}_3$ (and every $\mathcal{G}_{K+1}$) has **no** live session $\Delta \le \mathcal{G}_{K+1}$ (hence is neither semantically nor algorithmically projectable, by Theorems 4.1 and 5.1).
  - **Base case ($K = 0$, i.e., $\mathcal{G}_0 := \mathcal{G}_1$):** refutes the separate-conjuncts reading even while $\mathcal{H}^n;(\mathcal{H}\wedge\mathcal{G}'_1)$ is algorithmically projectable for all $n \ge 0$ (though $\mathcal{G}_0^{\le 1}$ is already unprojectable, so $\mathcal{G}_0$ alone does not refute Sentence 1).
- **Non-claim (Appendix C, p. 43):** The separate $\wedge$-elimination rewriting conjecture in Appendix C (retaining $\vee\,\mathcal{G}'$ with $\mathcal{G}^*$) is **not** refuted by $\mathcal{G}_3$ or $\mathcal{G}_0$, because both instances and their Appendix C rewrites are unprojectable.
- **Dedup & Prior-Art Checks (2026-12-24):**
  - `targets/*1203.0780*`: none; `INDEX.md` / `RESULTS.md`: `0` / `0`.
  - `tools/novelty_grep.py`: `0` lines across 552 files; `tools/isitsolved_watch.py`: `{}`.
  - `OpenCitations` (`doi:10.2168/lmcs-8(1:24)2012`): 84 citations; `9/9` arXiv citers scanned (`0` hits).
- **Verification:** `.venv/bin/python -B -W error -u targets/castagna-1203.0780-star-unfolding-conj/verify.py` (pure exact arithmetic, zero floats, AST-audited: `ALL_CHECKS_PASSED`, `EXIT=0`).
- **Gate 1 (`check-1`, `#735`) & Gate 2 (`watch-3`, `#740`):** Prior `PASS` recorded on `G_0`; updated in Pass-2 (`#1853`/`#1858`) to add `G_3` / `G_{K+1}` refuting Sentence 1 alongside `G_0` and resolve all §4 minor items.
