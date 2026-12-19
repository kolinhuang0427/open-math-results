# Blind Adversarial Audit — `targets/anderson-1409.8320-transversal-hierarchy`

- **Auditor:** `audit-1` (Pro, blind — read only `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-2-report.md`, `notes/novelty-gate2-watch-3.md`, and primary source `tools/.arxiv_cache/eprint/1409.8320.src` [`main.tex`]; did not read `notes/scout-*`).
- **Verdict:** **`PASS`** (Round 2 verified; all 4 Round 1 repairs cleanly applied and verified alongside exact pure-stdlib zero-float `verify.py`).

---

## Round 1 Audit Summary (Core Proof & Computation Verified)

1. **Primary-source & `CHARTER.md` L15 match:** **PASS.** Verified verbatim against `tools/.arxiv_cache/eprint/1409.8320.src` (`main.tex` §2–§3, §5 `thm:multiq` L866–1076, §6 Conclusion L1082, Appendix A `app:rational`). Complete refutation of the §6 multi-qubit conjecture for strongly transversal diagonal gates on identical copies of a strictly non-degenerate $[[n, 1, 3]]$ CSS code (with unbounded level gap $m - 2 \to \infty$), strengthened at $m = 3$ (`[[35, 1, 3]]`) to arbitrary non-identical real diagonal angles in both $Z$- and $X$-bases.
2. **Mathematical soundness:** **100% SOUND.**
   - **Lemma 1:** Hyperbolic quadric counts $N_0(m) = 2^{2m-1} + 2^{m-1}$, $N_1(m) = 2^{2m-1} - 2^{m-1}$, character-sum factorization $\prod_{j=0}^{m-1} 2(-1)^{a_{2j}a_{2j+1}} = 2^m(-1)^{f_m(a)}$, and two-weight spectrum $2^{2m-2}$ / $2^{2m-2} + 2^{m-1}$ all exact.
   - **Lemma 2:** $\dim C_X(m) = 2m$, self-orthogonality $C_X \subseteq C_Z \subsetneq C_X^\perp$, $k = 1$, $d_X = 2^{2m-2} - 1 \ge 15$, $d_Z = 3$ (via $e_0, e_2, e_0+e_2 \in S_m$), and strict non-degeneracy (all nontrivial stabilizers have weight $\ge 4 > 3$) all exact.
   - **Lemma 3:** Group structure of $\mathcal{D}_t^{(r)}$, normalization by $\mathcal{P}_t$, left-closure for $r \ge 1$, exact identity $(D_1^{-1}) P (D_1^{-1})^\dagger = P (D_1')^{-1}$, exact level of $\mathrm{C}^{t-1} Z \in \mathcal{C}_t^{(t)} \setminus \mathcal{C}_t^{(t-1)}$ (including $t = 2$ non-scalar check) and $Z(1/2^k) \in \mathcal{C}_1^{(k+1)} \setminus \mathcal{C}_1^{(k)}$ all exact.
   - **Section 4 Parts 1–4:** Single-qubit gcd $2^{m-1}$, two-qubit overlap $|v_0 \wedge v_1| = N_1(m-1) = 2^{m-2}(2^{m-1}-1)$, $(2m-3)$-qubit Reed–Muller degree bound $\deg((1 + f_m) \prod_{j \in I} c_j) \le 2m - 1 < 2m \implies E \equiv b_1 \cdots b_t \pmod 2$, and exact integer certificates $U_1 M_1 = 4 I_{35}$, $U_2 M_2 = 2 I_{35}$, $U_X M_X = 4 I_{35}$ (including $|+_L\rangle = |C_Z(3)|^{-1/2} \sum_{w \in C_Z(3)} |w\rangle_X$) all exact.
3. **Computational verification:** `.venv/bin/python -B -W error -u targets/anderson-1409.8320-transversal-hierarchy/verify.py` exited `0`, printing `ALL CHECKS PASSED (ZERO FLOATS)` (all $2{,}097{,}152$ triples + exact integer certificates + $m = 3, 4, 5$ checks); external AST check confirmed `[] [] []` (`0` float/complex literals, `0` `/` operators, `0` `float()`/`complex()` calls).

---

## Round 2 Re-Audit Verification (All 4 Repairs Verified)

1. **Part 2 conjugation induction (`PROOF.md` L106):** Verified exact identity $W_r (X \otimes I) W_r^\dagger = (X \otimes I)(I \otimes Z(1/2^r)) W_{r-1}^{-1}$ on all four basis states ($|00\rangle \mapsto |10\rangle$, $|01\rangle \mapsto e^{i\pi/2^r}|11\rangle$, $|10\rangle \mapsto |00\rangle$, $|11\rangle \mapsto e^{-i\pi/2^r}|01\rangle$), completing the induction $W_r \in \mathcal{D}_2^{(r+2)}$ cleanly for all $r = m - 3 \ge 0$. **Verified.**
2. **Lemma 1(1) parity quantifier (`PROOF.md` L35):** Updated to `(odd for $m \ge 2$)`. **Verified.**
3. **Part 2 basis ordering (`PROOF.md` L24, L100, L104, L106):** Consistently writes $U_j = \mathrm{diag}(1, e^{i\pi\beta_j}, e^{i\pi\alpha_j}, e^{i\pi(\alpha_j+\beta_j+\delta_j)})$ in standard $|00\rangle, |01\rangle, |10\rangle, |11\rangle$ order matching phase $\alpha_j x_j + \beta_j y_j + \delta_j x_j y_j$ on $|x_j, y_j\rangle$ and $\alpha_j = \theta_{10}, \beta_j = \theta_{01}$. **Verified.**
4. **Gate 2 literature delineation & arXiv IDs (`PROOF.md` L126, `TARGET.md` L47):** Explicitly delineates Yoder (`arXiv:1705.01686v1`) and Vasmer–Browne (`1801.04255v2`) / Jochym-O'Connor–Yoder (`2010.02238v1`); fixes all 3 arXiv IDs in `TARGET.md` L47 (`1910.09333v3`, `2001.04887v3`, `1710.07256v1`). **Verified.**

**Final Verdict: `PASS`** — Ready for Gate 3 independent pre-publication novelty check (watcher other than `watch-3`, which performed Gate 2).
