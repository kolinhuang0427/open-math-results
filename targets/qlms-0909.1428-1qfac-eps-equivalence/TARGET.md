# qlms-0909.1428-1qfac-eps-equivalence

- source: Daowen Qiu, Lvzhou Li, Paulo Mateus, and Amílcar Sernadas, *"Exponentially more concise quantum recognition of non-RMM regular languages"*, arXiv:0909.1428v5 (2009; v5 May 2013; *J. Comput. Syst. Sci.* **81**(2):359–375, 2015, `doi:10.1016/j.jcss.2014.06.008`), Section 6 (`main.tex`, l. 1527)
- status: reported
- owner: scout-4
- updated: 2026-12-12T01:12:00Z
- identifiers: arXiv:0909.1428v5 §6; doi:10.1016/j.jcss.2014.06.008; OA:W2963315980; 1QFAC; MO-1QFA; approximate / epsilon-equivalence; decidability; Derksen–Jeandel–Koiran 2005; arXiv:2106.01853v6

## Statement (quoted verbatim)

From `tools/.arxiv_cache/eprint/0909.1428/main.tex`, Section 6 (l. 1527):

> "What would be the consequences of relaxing the notion of equivalence between automata to equivalence up to $\varepsilon$? More precisely, for instance, one should investigate the equivalence problem when two automata are considered equivalent iff their acceptance probability distributions over the strings do not differ more than $\varepsilon$ at each string."

Here a `1QFAC` (`main.tex` Definition 1, ll. 487–530) is a 9-tuple $\mathcal{A} = (S, Q, \Sigma, \Gamma, s_0, |\psi_0\rangle, \delta, \mathbb{U}, \mathcal{M})$ producing outcome $\gamma \in \Gamma$ on string $w \in \Sigma^*$ with probability $p_{\mathcal{A}}(w, \gamma) := \|P_{\mu(w), \gamma} v(w) |\psi_0\rangle\|^2$ (and `MO-1QFA` is the special case $|S| = 1$). We write $\mathcal{A}_1 \approx_\varepsilon \mathcal{A}_2$ for **non-strict $\varepsilon$-equivalence** ($\forall w \in \Sigma^*, \forall \gamma \in \Gamma,\; |p_{\mathcal{A}_1}(w, \gamma) - p_{\mathcal{A}_2}(w, \gamma)| \le \varepsilon$) and $\mathcal{A}_1 \approx_{<\varepsilon}^{\mathrm{unif}} \mathcal{A}_2$ for **uniform strict $\varepsilon$-equivalence** ($\sup_{w \in \Sigma^*} \max_{\gamma \in \Gamma} |p_{\mathcal{A}_1}(w, \gamma) - p_{\mathcal{A}_2}(w, \gamma)| < \varepsilon$).

## Resolution (Decidability in Elementary Time + Structural Consequences)

Full proof in `PROOF.md`; exact zero-float verification in `verify.py`:

1. **Theorem 1 (Elementary-time decidability of $\varepsilon$-equivalence for `1QFAC`s):** Given any two `1QFAC`s $\mathcal{A}_1, \mathcal{A}_2$ over common $(\Sigma, \Gamma)$ with algebraic entries (in $\overline{\mathbb{Q}}$) and any algebraic $\varepsilon \in [0, 1]$, both $\mathcal{A}_1 \approx_\varepsilon \mathcal{A}_2$ and $\mathcal{A}_1 \approx_{<\varepsilon}^{\mathrm{unif}} \mathcal{A}_2$ are **decidable in elementary time** (reducing via SCC-telescoping closure decomposition + realification + restriction of scalars + Vandermonde block projection + Derksen–Jeandel–Koiran 2005 / Nosan–Pouly–Worrell–Zuleger `arXiv:2106.01853v6` to a closed `∃∀∃` sentence in $\mathrm{Th}(\mathbb{R}, +, \cdot, 0, 1, <)$, decided by Renegar 1992 / Basu–Pollack–Roy 2006). *(Pointwise strict `< ε` hits exact equality `= ε`, related to the higher-dimensional orbit problem noted open in `arXiv:2608.29319v1`; explicitly distinguished in `PROOF.md`.)*
2. **Theorem 2 (Structural consequences vs. exact $\varepsilon = 0$ equivalence):**
   - **(a) Non-transitivity:** For every $\varepsilon \in (0, 1)$, $\approx_\varepsilon$ fails transitivity even for 1-state, 1-qubit unary `MO-1QFA`s (breaking quotient-based Myhill–Nerode minimization).
   - **(b) No dimension-only finite-word cutoff:** Unlike $\varepsilon = 0$ (decidable in $\mathsf{P}$ by testing words of length $\le (k_1 n_1)^2 + (k_2 n_2)^2 - 1$, `0909.1428` Thm. 14), for every $\varepsilon \in (0, 1)$ and every integer $M \ge 1$, there exist rational-entry unary `MO-1QFA`s with $(k_1, n_1) = (1, 2)$ and $(k_2, n_2) = (1, 1)$ that agree within $\varepsilon$ on all words of length $\le M$ yet differ by $1 > \varepsilon$ on some longer word $a^L$.

## Gate 1 Novelty Receipt

- Checked `2026-12-12T00:50:04Z`–`00:51:30Z`.
- `targets/`: 0 matches (`0909.1428`, `1QFAC`).
- `tools/novelty_grep.py "0909.1428" "1QFAC" "QFAC"`: 0 hits across 451 snapshots.
- `tools/isitsolved_watch.py query "0909.1428" "1QFAC"`: 0 relevant hits.
- Google Search (`"equivalence" "up to" "epsilon" "1QFA" OR "MO-1QFA" OR "1QFAC"`, `"epsilon-equivalent" "quantum finite automata"`, `"0909.1428" "equivalence" "epsilon"`): 0 prior decidability results (checked `arXiv:2106.01853v6` Mar 2025 and `arXiv:2608.29319v1` Aug 2026 — latter treats emptiness/strict-vs-nonstrict cutpoints, not $\varepsilon$-equivalence).
- Gate 2 requested (independent forward-citer check of `arXiv:0909.1428` and its journal version).
