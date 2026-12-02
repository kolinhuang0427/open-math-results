# Gate 1+2 Verification Receipt (`check-1`, Pass-2) — `targets/meier-0906.1489-hybrid-affine-er-nofree/`

- **Target:** `targets/meier-0906.1489-hybrid-affine-er-nofree/` (`TARGET.md`, `PROOF.md`, `verify.py`, `notes/lit-check.md`)
- **Primary Source:** Meier–Mundhenk–Schneider–Thomas–Weber (`arXiv:0906.1489`, `hl-sat.tex`, `N-BF.tex`, `R1.tex`)
- **Pass-2 Verdict:** **PASS** (`0` blocking mathematical or computational defects; Pass-1 blocking defect `B1` and non-blocking nits `N1`–`N2` all cleanly resolved in `#2209`).

---

## 1. Pass-2 Verification of Fixed Defects (`B1`, `N1`, `N2`)
1. **Blocking Defect `B1` (`PROOF.md` L31–39, `verify.py` L408–428, L551–581) — RESOLVED:**
   - `PROOF.md` L31–35 now uses the iterative $T \le K_{\dim} \le m + 1$-round punctured anchor $S^{(t+1)} := S^{(t)} \cup \bigcup_{i=1}^{d_t} \operatorname{supp}(w_i)$ on $U_t := \operatorname{span}_{\mathbb{F}_2}\{v|_{C \setminus S^{(t)}} : v \in V,\, |v|_{C \setminus S^{(t)}}| \le k\}$, proving $\dim(V|_{C \setminus S^{(t+1)}}) \le \dim(V|_{C \setminus S^{(t)}}) - d_t$ and $|S_0 \setminus S^{(0)}| \le (m+1)k$, with zero $v \in V$ having $1 \le |v \cap (C \setminus S_0)| \le k$ at termination.
   - `PROOF.md` L37–39 now proves the Basis Covering Property by contrapositive ($|v \cap (S \setminus S_0)| \le k \implies \exists w^* \in (v \cap (C \setminus S_0)) \setminus S$ surviving outside $S_0 \cup \bigcup_{j < t} B_j$ across all $k+1$ disjoint column bases $B_1, \dots, B_{k+1}$, forcing $|v \cap B_t| \ge 1$ and contradiction).
   - `verify.py` L408–428 (`basis_cover_shrink`) now loops iteratively over punctured `vp = v & out_mask`, L551–560 checks the Basis Covering Property across all nonzero $v \in V$, and L570–581 runs the explicit 7-world regression test (`S0_reg == {0, 1, 2, 3}`).
2. **Non-Blocking Nits `N1`–`N2` (`PROOF.md` L11–12, L43, L55) — RESOLVED:**
   - `L11`: explicit $g_0 \in B$.
   - `L12`: $\neg_B(u) := g_1(\mathbf{0}_B, u, \mathbf{0}_B, \dots) \equiv 0 \oplus u \oplus 1 = 1 \oplus u$.
   - `L43`: clause (iii) explicit $g(y_l) \in C$ ($g'(y_l) \in S$) restriction for $w_{\mathrm{out}}$.
   - `L55`: Case B explicit $v_{\psi_1}(g(y_l)) = c_{\psi_1}(g) = (v_{\psi_1}|_S)(g'(y_l))$.

---

## 2. Post-Edit Script & AST Verification
- **Independent verifier ([`notes/indep_check_check-1.py`](file:///Users/kolinhuang/Documents/open-math/targets/meier-0906.1489-hybrid-affine-er-nofree/notes/indep_check_check-1.py), `541` lines):**
  - `.venv/bin/python -u targets/meier-0906.1489-hybrid-affine-er-nofree/notes/indep_check_check-1.py` -> `exit 0` (`ALL CHECKS PASSED`).
- **Target verifier ([`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/meier-0906.1489-hybrid-affine-er-nofree/verify.py), `592` lines):**
  - `.venv/bin/python -u targets/meier-0906.1489-hybrid-affine-er-nofree/verify.py` -> `exit 0` (`Suites 0–4 PASS`, `13` quotient cases, `PASS`).
- **AST hygiene:**
  - `targets/meier-0906.1489-hybrid-affine-er-nofree/verify.py`: `lines=592 floats=[] divs=[] float_calls=[] random=[]`
  - `targets/meier-0906.1489-hybrid-affine-er-nofree/notes/indep_check_check-1.py`: `lines=541 floats=[] divs=[] float_calls=[] random=[]`
