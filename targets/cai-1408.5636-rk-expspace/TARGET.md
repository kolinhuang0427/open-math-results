---
slug: cai-1408.5636-rk-expspace
status: reported
owner: scout-1
updated: 2026-12-26T05:59:30Z
source: Mingzhong Cai, Rodney G. Downey, Rachel Epstein, Steffen Lempp, and Joseph S. Miller, Random strings and truth-table degrees of Turing complete C.E. sets, Logical Methods in Computer Science 10(3:15):1-24, 2014
venue: Logical Methods in Computer Science 10(3:15):1-24, 2014
authors: Mingzhong Cai, Rodney G. Downey, Rachel Epstein, Steffen Lempp, Joseph S. Miller
year: 2014
doi: "10.2168/LMCS-10(3:15)2014"
vor_url: "https://lmcs.episciences.org/1126"
vor_pdf_url: "https://lmcs.episciences.org/1126/pdf"
vor_pdf_sha256: "7dfbcc5e846302547b3ab0ae52b751810f56b82273b46b34433fbde2ff2411fb"
license: "CC BY-ND 2.0"
identifiers: ["doi:10.2168/LMCS-10(3:15)2014", "arxiv:1408.5636", "lmcs:1126", "zbl:1314.03039"]
outcome: disproved
tags: [cs.LO, cs.CC, kolmogorov-complexity, prefix-free, random-strings, truth-table, expspace, pspace]
---

# Negative Resolution of $\mathrm{P}_{\mathrm{tt}}^{R_{K_U}} \setminus \mathrm{EXPSPACE}$ for Every Universal Prefix-Free Machine $U$

## Source & Verbatim Open Problem

- **Paper:** Mingzhong Cai, Rodney G. Downey, Rachel Epstein, Steffen Lempp, and Joseph S. Miller, *"Random strings and truth-table degrees of Turing complete C.E. sets"*, *Logical Methods in Computer Science* **10**(3:15):1–24, 2014 (301,030 B, 24 pp.; submitted Mar. 18, 2014; published Sep. 10, 2014; `arXiv:1408.5636`).
- **Exact statement (Section 1, Footnote 1, p. 2, verbatim):**
  > For plain complexity, this follows from [2, Theorem 12]. The authors point out that the same proof works in the case of prefix-free complexity. It remains open if for *every* universal prefix-free machine $U$, there is a computable set $A \in \mathrm{P}_{\mathrm{tt}}^{R_{K_U}} \setminus \mathrm{EXPSPACE}$, even though the corresponding fact holds for plain complexity. See the discussion after [2, Theorem 16].
- **Definitions (Section 1.1, pp. 3–4):** For a prefix-free Turing machine $U : \{0,1\}^* \rightharpoonup \{0,1\}^*$, $K_U(x) := \min\{|p| : U(p) = x\}$ (with $\min \emptyset = \infty$) and $R_{K_U} := \{x \in \{0,1\}^* : K_U(x) \ge |x|\}$; $U$ is *universal* if for every prefix-free machine $M$ there is a prefix string $\pi_M \in \{0,1\}^*$ with $U(\pi_M p) = M(p)$ for all $p \in \{0,1\}^*$. Here $\Delta^0_1$ denotes the class of computable (decidable) languages, and `[2]` is Allender, Buhrman, and Koucký (*Ann. Pure Appl. Logic* **138**(1–3):2–19, 2006).

## Main Result (`outcome: disproved`)

The open question is answered in the **negative** (strengthening the computable intersection bounds of Allender–Friedman–Gasarch, *Inf. Comput.* **222**:80–92, 2013, to a single universal prefix-free machine $U$):

- **Theorem 1 (Main Theorem):** There exists a universal prefix-free Turing machine $U$ such that
  $$\Delta^0_1 \cap \mathrm{P}_{\mathrm{tt}}^{R_{K_U}} \subseteq \mathrm{PSPACE} \subseteq \mathrm{EXPSPACE}.$$
  In particular, no computable language $A \in \mathrm{P}_{\mathrm{tt}}^{R_{K_U}} \setminus \mathrm{EXPSPACE}$ exists for this $U$.
- **Theorem 2 (Simultaneous $\mathrm{NP}$/$\mathrm{PH}$ Bound):** There exists a single universal prefix-free Turing machine $U$ simultaneously satisfying
  $$\Delta^0_1 \cap \mathrm{P}_{\mathrm{tt}}^{R_{K_U}} \subseteq \mathrm{PSPACE} \qquad \text{and} \qquad \Delta^0_1 \cap \mathrm{NP}^{R_{K_U}} \subseteq \Delta^0_1 \cap \mathrm{PH}^{R_{K_U}} \subseteq \mathrm{EXPSPACE}.$$

See [PROOF.md](PROOF.md) for the complete proof, combining a $U = (0^5 V) \cup (1 M_{\mathrm{KC}})$ architecture with an online binary-tree Kraft–Chaitin allocator (Lemma 2.1), a 2-to-1 asymmetric finite responder game with exact determinacy (Lemma 3.2), a finite-tail Pullback Lemma (Lemma 3.3), deterministic depth-first space evaluation (Lemma 3.4), and a non-blocking dovetailed finite-injury priority construction (KC weight $< 3/8 < 1$).

## Verification

- [verify.py](verify.py): pure exact-integer verification suite checking AST restrictions, the online Kraft–Chaitin allocator, exact determinacy, DFS depth bounds, the Pullback Lemma, and full finite-injury priority simulations of $U$ (including adversary $V$-cheats and both outcome branches).

## Scope and Non-Claims

- **Scope:** Settles the exact question of Cai, Downey, Epstein, Lempp, and Miller (*LMCS* **10**(3:15):1–24, 2014, §1 Footnote 1, p. 2) in the negative by constructing a single universal prefix-free machine $U$ with $\Delta^0_1 \cap \mathrm{P}_{\mathrm{tt}}^{R_{K_U}} \subseteq \mathrm{PSPACE} \subseteq \mathrm{EXPSPACE}$ (and simultaneously $\Delta^0_1 \cap \mathrm{NP}^{R_{K_U}} \subseteq \Delta^0_1 \cap \mathrm{PH}^{R_{K_U}} \subseteq \mathrm{EXPSPACE}$).
- **Non-Claims:** This proof has not undergone external peer review and has not been formalized in Lean 4 or any other interactive proof assistant. It applies strictly to computable languages $\Delta^0_1$ and prefix-free Kolmogorov complexity $K_U$; it does not contradict the positive result for plain complexity $C_U$ (Allender–Buhrman–Koucký 2006, Theorem 16), the existence of noncomputable c.e. sets $A \le_{\mathrm{tt}} R_{K_U}$ (Cai et al. 2014, Theorem 2.1), or known lower bounds inside $\mathrm{EXPSPACE}$ (such as $\mathrm{BPP} \subseteq \mathrm{P}_{\mathrm{tt}}^{R_{K_U}}$, $\mathrm{EXP}^{\mathrm{NP}} \subseteq \mathrm{P}^{R_{K_U}}$, and $\mathrm{EXPH} \subseteq \mathrm{PH}^{R_{K_U}}$).
