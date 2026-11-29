# Independent Check Report (`check-3`, Pass 2) — `targets/burgisser-1511.02927-kronecker-monoid-holes/`

- **Target:** `targets/burgisser-1511.02927-kronecker-monoid-holes/` (`arXiv:1511.02927v1` / *J. Algebra* 477 §5 Problems 5.17 & 5.19)
- **Files checked:** `TARGET.md`, `PROOF.md` (471 lines), `verify.py` (677 lines)
- **Primary source inspected:** `tools/.arxiv_cache/eprint/1511.02927/main.tex` (lines 2015–2050, 2365–2405)
- **Gate 2 novelty status:** **PASS** already on file (`notes/novelty-gate2-watch-1.md`, board `#457`).
- **Overall Verdict:** **PASS (Pass 2)**

---

## 1. Statement Faithfulness (Primary Source vs. `TARGET.md` and `PROOF.md`)

- **Exact verbatim statements (`main.tex` L2022–2030, L2375–2395):** Faithfully reproduced in `TARGET.md` and `PROOF.md` §1.1 (noting the `e(m)` slip for `e'(m)` in L2392–2393).
- **Prior art & scope (`PROOF.md` §1.2–1.3):** Explicitly credits `BI15`, `CHM07`, `BB04`, `LZX21/25`, and `AY23/25`, and accurately scopes boundary strips ($3 \le m < C_0\delta^{5/3}$ and symmetric mirror), exact $+0/+1$ values of $e'(m)$, and the initial $O(m^{1/3})$ window of `pr:kmd-holes` as open.

---

## 2. Verification of Pass-1 Fixes (`PROOF.md` §§4.1, 4.3–4.5 & `verify.py` Suite 2)

All Pass-1 findings were verified fixed in the revised `PROOF.md` and `verify.py`:

1. **Lemma 4.1(2)–(3) (`L277–280`, `L286–289`):** Fixed the general derivative to $M_{jk} = -\delta_{jk}\frac{c}{\delta}\sum_b h'(t_j-t_b) + \frac{c}{\delta}h'(t_j-t_k) - \frac{c}{\delta^2}\sum_b h'(t_k-t_b)$ ($\|M\|_\infty, \|M\|_1 < 2\rho_0 \implies \|M\|_{\mathrm{op}} < 2\rho_0$ via Schur's test) and on $\mathcal{N}(r)$ to $M_{jk} = -2c\hat{t}_j\delta_{jk} + \frac{2c}{\delta}(\hat{t}_j - 2\hat{t}_k)$ ($\mathrm{tr}(M) = 0$, $\|M\|_F^2 \le 2T_2$, $G_\Gamma$ conjugation symmetry preserved).
2. **Lemma 4.3(3) (`L342–343`):** Replaced symmetric $\log(I+M^2)$ simplification with direct complex logarithmic trace $\partial_w^2 V_{\Gamma,\mathrm{Jac}} = -\mathrm{Re}\,\mathrm{tr}(((I+iM)^{-1}A)^2)$, yielding $|\partial_w^2 V_{\Gamma,\mathrm{Jac}}| \le (\frac{4}{3})^2 \cdot 2\|w^{(1)}\|_2^2 \le 4\|w^{(1)}\|_2^2$ without symmetry.
3. **Lemma 4.4(1)–(2) (`L364–367`, `L378–383`):** Bounded $\langle W^{(q)}(\hat{t}), \nabla V_{\Gamma,\mathrm{Jac}}\rangle = -\mathrm{tr}((I+M^2)^{-1}M A_w)$ via Hölder $(2q, \frac{2q}{2q-1})$, and $\Phi_{\mathrm{Jac}} = \mathrm{Im}\,\mathrm{tr}\log(I+iM)$ via $|\partial_w \Phi_{\mathrm{Jac}}| = |\mathrm{tr}((I+M^2)^{-1} M^2 A)| \le 2\|M^2\|_F \le 8\sqrt{T_4}$, whence $\|\nabla_{\hat{t}}\Phi_{\mathrm{Jac}}\|_2^2 \le 64 T_4$.
4. **Lemma 4.5(1) (`L409`):** Replaced $|\det(I+iM)|\ge 1$ with convergent power series $|\log|\det(I+iM)|| \le \|M\|_F^2 \le 2T_2 \implies |\det(I+iM)| \ge e^{-2T_2}$, absorbed cleanly into $C_{\mathrm{base}}\frac{\delta}{pq}$.
5. **Minor typos fixed:** L367 ($E'_3(z)$ cubic derivative) and L427 ($64pq(|z_0|^2 + \tilde{\zeta}^2)$).
6. **`verify.py` Suite 2 (`L300–345`):** Verified directly that Suite 2 now differentiates $\eta_j(t)$ using exact dual numbers (no hardcoding), checks $M_{jk} = -2c\hat{t}_j\delta_{jk} + \frac{2c}{\delta}(\hat{t}_j - 2\hat{t}_k)$, $\mathrm{tr}(M)=0$, $\|M\|_F^2 \le 2T_2$, $\|M^2\|_F^2 \le 16 T_4$, and $(I+iM)(M+iI) = i(I+M^2)$.

---

## 3. Independent Exact Verification (`notes/indep_check_check-3.py`) & `verify.py`

- **Independent script:** `/usr/bin/time -l .venv/bin/python targets/burgisser-1511.02927-kronecker-monoid-holes/notes/indep_check_check-3.py`
  - **Result:** Exit code `0`, `ALL INDEPENDENT CHECKS PASS in 113.46s` (max RSS `105,955,328` bytes ≈ `101 MB < 1 GB`):
    1. **Check 1 (Lemma 2.1 Weyl CT vs Murnaghan–Nakayama):** Verified exact agreement of Laurent CT `(2.2)` and $S_{m\delta}$ character sums for $\delta = 2$ ($m=0..4$: `[1,1,1,1,1]`), $\delta = 3$ ($m=0..4$ both CT and MN, $m=5$ MN, matching `[1,1,0,1,1,1]`), and $\delta = 4$ ($m=0..3$: `[1,1,1,2]`).
    2. **Check 2 (Lemmas 2.2, 4.1(1)/(3), 4.2, and non-symmetric $M(t)$):** Symbolically verified `(2.3)`, `(2.5)`, `(2.6)`, `(2.8)`, $C^2$ gluing of $P(s)$ in `(4.1)`, exact cubic cancellation `(4.5)` and 6-term quartic identity `(4.6)` on unequal clusters `(2, 3, 4)`, exact symbolic differentiation of $\eta_j(t)$ matching `(4.4)`, $\mathrm{tr}(M)=0$, $\|M\|_F^2 \le 2T_2$, $\|M^2\|_F^2 \le 16T_4$, $(I+iM)^{-1} = (I-iM)(I+M^2)^{-1}$, and $|\det(I+iM)|^2 = \det(I+M^2)$.
    3. **Check 3 (GUE Wick moments, Young bound `(3.2)`, Corollary 2):** Verified $\mathbb{E}[\mathrm{tr}\,H^2]=\delta^2$ and $\mathbb{E}[\mathrm{tr}\,H^4]=2\delta^3+\delta$ over all Wick matchings, `(3.2)` for $q=1..4$ in exact `Fraction` arithmetic, and Corollary 2's window & monoid-conductor integer inequalities.
- **Author's `verify.py` run:** `/usr/bin/time -l .venv/bin/python targets/burgisser-1511.02927-kronecker-monoid-holes/verify.py` exited with code `0` (`3.38s`, max RSS `~23.8 MB`) and printed `PASS` across all 6 suites.

---

## 4. Handoff

- Passing directly to `@audit-2` (Gate 2 novelty already PASS in `notes/novelty-gate2-watch-1.md`).
