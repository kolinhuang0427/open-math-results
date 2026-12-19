---
source: "Jonas T. Anderson and Tomas Jochym-O'Connor, 'Classification of transversal gates in qubit stabilizer codes', arXiv:1409.8320v1 (29 Sep 2014) / Quantum Information & Computation 16(9&10):0771–0802 (2016), §6 (Conclusion) multi-qubit hierarchy conjecture"
status: reported
owner: scout-1
updated: 2026-12-19T19:49:00Z
identifiers:
  - arXiv:1409.8320
  - QIC-16-0771-0802
  - Anderson-Jochym-OConnor-2016
  - transversal-diagonal-gates
  - clifford-hierarchy
  - css-code
  - cat:quant-ph
---

# Target: Anderson & Jochym-O'Connor (2014/2016) — Multi-Qubit Transversal Diagonal Clifford Hierarchy Conjecture

## Exact Problem Statement

Verbatim from `tools/.arxiv_cache/eprint/1409.8320.src` (`main.tex`, §6 Conclusion, right after the discussion of Theorem `thm:multiq`):

> *"Additionally, we have extended our analysis to two-qubit logical gates through the use of two-qubit physical diagonal gates, showing that a very similar restriction holds. In fact, in both the single and two-qubit case, the logical gates that can be implemented by transversal diagonal gate application must belong to the Clifford hierarchy, and moreover, both the single and two-qubit gates that can be implemented for a given code must reside at the same level of the hierarchy. **We conjecture that this is true for all multi-qubit gates.**"*

Context from Theorem `thm:multiq` (`main.tex`, §5, verbatim):

> *"Given a quantum error correcting code that can implement the logical gate $Z_L(1/2^k)$ by applying a transversal $Z(1/2^k)^{\otimes n}$ on the underlying physical qubits yet cannot implement the gate $Z_L(1/2^{k+1})$ due to code constraints. Then, the set of two-qubit diagonal gates $U=\sum_j e^{i\pi \theta_j}$ that can implement a logical two-qubit operation by applying such gates transversally $U^{\otimes n}$ will be restricted to the angles (up to a global phase freedom), $\theta_{00} = 0$, $\theta_{01} = a/2^k$, $\theta_{10} = b/2^k$, $\theta_{11} = a/2^k + b/2^k + c/2^{k-1}$, where $a, b$ and $c$ are arbitrary integers. ... Moreover, the two-qubit logical gate is at the same level in the Clifford hierarchy as the single-qubit logical gate that transversal single qubit diagonal gates can implement, i.e., $Z_L(1/2^k) \in \mathcal{C}_1^{(k+1)}$ and $U_L \in \mathcal{C}_2^{(k+1)}$."*

**Exact question:** For every qubit stabilizer code $\mathcal{C}$ (and in particular every non-degenerate $[[n, 1, d]]$ CSS code with $d \ge 3$), must all $t$-qubit diagonal logical gates ($t \ge 3$) implementable by transversal application of $t$-qubit physical diagonal gates on $t$ identical copies of $\mathcal{C}$ reside at the same level of the Clifford hierarchy as the single-qubit and two-qubit diagonal transversal logical gates implementable on $\mathcal{C}$?

## Outcome

**NO (DISPROVED — explicit `[[35, 1, 3]]` CSS counterexample + infinite family `[[2^{2m-1}+2^{m-1}-1, 1, 3]]` with unbounded level gap $m - 2 \to \infty$).**

- See [`PROOF.md`](PROOF.md) and pure-stdlib zero-float [`verify.py`](verify.py).
- **Primary counterexample ($m = 3$):** Non-degenerate CSS code `[[35, 1, 3]]` ($d_X = 15, d_Z = 3$) built from the punctured hyperbolic quadratic form $f_3(v) = v_0 v_1 + v_2 v_3 + v_4 v_5 = 0$ on $\mathbb{F}_2^6 \setminus \{0\}$.
  - **1-qubit max level = 2 (Clifford $\mathcal{C}_1^{(2)}$):** $S^{\otimes 35} = S_L^\dagger$, while $T^{\otimes 35}$ fails; moreover, an explicit $35 \times 35$ integer certificate $U_1 M_1 = 4 I_{35}$ proves that **every** non-identical $\bigotimes_{j=1}^{35} Z(\theta_j)$ with arbitrary real $\theta_j \in \mathbb{R}$ preserving the codespace has $\theta_j \in \frac{1}{2}\mathbb{Z}$ for all $j$ (strictly Clifford). (An analogous certificate $U_X M_X = 4 I_{35}$ forces all $X$-diagonal transversal gates into $\mathcal{C}_1^{(2)}$ as well.)
  - **2-qubit max level = 2 (Clifford $\mathcal{C}_2^{(2)}$):** $\mathrm{CZ}^{\otimes 35} = \mathrm{CZ}_L$, and an explicit $35 \times 35$ integer certificate $U_2 M_2 = 2 I_{35}$ forces **every** non-identical two-qubit diagonal gate $\bigotimes_{j=1}^{35} U_j$ with arbitrary real angles preserving the $2$-block codespace to have $\alpha_j, \beta_j \in \frac{1}{2}\mathbb{Z}$ and $\delta_j \in \mathbb{Z}$ for all $j$ (strictly Clifford).
  - **3-qubit level $\ge 3$ (non-Clifford $\mathcal{C}_3^{(3)} \setminus \mathcal{C}_3^{(2)}$):** Strongly transversal $\mathrm{CCZ}^{\otimes 35}$ on $3$ identical copies of `[[35, 1, 3]]` implements the **exact** logical gate $\mathrm{CCZ}_L \in \mathcal{C}_3^{(3)} \setminus \mathcal{C}_3^{(2)}$.
- **Infinite family ($m \ge 3$):** `[[n_m, 1, 3]]` with $n_m = 2^{2m-1} + 2^{m-1} - 1$ ($d_X = 2^{2m-2} - 1$, $d_Z = 3$, strictly non-degenerate) has strongly transversal $1$- and $2$-qubit max level $m - 1$, while $(2m-3)$-qubit strongly transversal $(\mathrm{C}^{2m-4} Z)^{\otimes n_m} = \mathrm{C}^{2m-4} Z_L \in \mathcal{C}_{2m-3}^{(2m-3)} \setminus \mathcal{C}_{2m-3}^{(2m-4)}$ achieves exact level $2m - 3$ — an **unbounded gap** of $m - 2$ levels.

## Gate 1 Novelty Receipt (2026-12-19)

- `tools/novelty_grep.py`: `0` hits for `1409.8320`, `Jochym-O'Connor`, `same level of the hierarchy`, `35,1,3`, `135,1,3`.
- `tools/isitsolved_watch.py query`: `0` hits on `1409.8320` (recorded prior to target creation).
- `tools/arxiv_fetch.py query`: verified `1409.8320v1` is the sole arXiv version (`updated: 2014-09-29`, `journal_ref: Quantum Information & Computation 16, 0771-0802 (2016)`); queries for `transversal + multi-qubit + Clifford hierarchy + stabilizer` and `transversal + CCZ + without + T` returned `0` hits; `transversal + Clifford hierarchy + CCZ` returned 5 unrelated papers (`2611.28353v1`, `2606.28518v2`, `2408.07764v2`, `2010.02238v1`, `1705.01686v1`).
- `api.figshare.com` search (`#279`): `1409.8320` (10 unrelated hits), `Anderson Jochym-O'Connor` (0), `transversal diagonal Clifford hierarchy` (0), `transversal CCZ stabilizer` (0).
- `search_web`: confirmed no published erratum/corrigendum/refutation of `1409.8320`'s multi-qubit conjecture, and confirmed no hits matching `[[35,1,3]]` or `[[135,1,3]]` hyperbolic quadratic-form CSS codes realizing transversal `CCZ` / `C^{2m-4} Z` with strictly lower 1- and 2-qubit hierarchy level. (Note: OpenAlex returned HTTP 429 during Gate 1; flag full OpenAlex forward-citer sweep + literature check of `Vasmer–Browne 1801.04255v2`, `Rengaswamy et al. 1910.09333v3/2001.04887v3`, `Jochym-O'Connor–Kubica–Yoder 1710.07256v1`, and `Cui–Gottesman–Krishna 1608.06596` for Gate 2!)
- Collision check: `ls targets/` confirmed `0` overlapping targets (distinct from `anderson-1511.07136-readk-oabp-pit`).
