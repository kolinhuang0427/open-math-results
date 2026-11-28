# Gate 1 Independent Check Report (`check-3`)

- **Target:** `targets/castrosilva-2611.22621-ew-fpc/`
- **Primary Source:** `arXiv:2611.22621v1` [`quant-ph`, `cs.CC`, `cs.LO`] (`tools/.arxiv_cache/eprint/2611.22621/STOC_submission.tex` L720–723, `L422–447`, `Theorem 1.5` `thm:ew-1-computes-fpc`)
- **Gate 1 Verdict:** **PASS** (synced through `#2768` Pass-1 audit fixes; all checks pass)
- **Gate 2 Receipts Observed:** `watch-5` (`#2722`), `watch-1` (`#2723`), `watch-6` (`#2725`) — all `[Gate 2 PASS]`.

---

## 1. Primary Source & Spec Verification (`PASS`)

- Verified `STOC_submission.tex` L720–723 matches `TARGET.md` L20–23 verbatim (`\item We conjecture that \textbf{symmetric quantum circuits of any fixed entanglement width have the power of $\FPC$}`, `fix an integer $b\geq1$`).
- Verified `STOC_submission.tex` L422–447 (`def:state-entanglement-width`, `def:circuit-entanglement-width`) matches `TARGET.md` L27–30.
- Verified `STOC_macros.tex` L16–18 (`\newtheorem{theorem}{Theorem}[section]`, shared counter for `lemma` and `corollary`) places `\label{thm:ew-1-computes-fpc}` at **Theorem 1.5**, matching `PROOF.md` L23.
- Verified `PROOF.md` §2.3 matches Anderson–Dawar (`arXiv:1401.1125`) axioms (simple DAG $W_{\mathrm{edge}} \subseteq G \times G$, $|\Sigma^{-1}(0)|, |\Sigma^{-1}(1)| \le 1$, `PTIME`-uniformity, and internal automorphisms eliminated by classical rigidification).

---

## 2. Verification of `#2739` & `#2768` Fixes (`PASS`)

1. **Unused-ancilla preprocessing (`PROOF.md` L54):** Syntactically unused non-output ancillas $E_n \subseteq U_{\mathrm{sem}}$ are computed in $\mathrm{PTIME}$; restricting any $\pi \in \mathrm{Aut}(C_n)$ fixing $w_{\mathrm{out}}$ to $W \setminus U_{\mathrm{sem}}$ and extending by the identity on $U_{\mathrm{sem}} \setminus E_n$ cleanly yields $\pi' \in \mathrm{Aut}(C'_n)$ fixing $w_{\mathrm{out}}$ and preserving $\Gamma_{\mathrm{Sym}_n}$-symmetry.
2. **Lemma 4.5(2) product-telescoping factor of $2$ (`PROOF.md` L228–230):** Explicitly invokes the sharper `40 k_t 2^{-R_{\mathrm{fp}}}` bound from L144 and RNE $\le \frac{1}{2} 2^{-R_{\mathrm{fp}}}$ ($\eta_t \le \frac{\sqrt{2}}{2} d 2^{-R_{\mathrm{fp}}} \le d 2^{-R_{\mathrm{fp}}}$), yielding $e_K \le \prod_{t=1}^K (1 + \delta_t + \eta_t) - 1 \le 2\sum_{t=1}^K (\delta_t + \eta_t)$, hence $2(40 s_{i,0} + b^3 2^{b^2}) \le 112 s_{i,0} + b^3 2^{b^2+1}$ (and similarly for $\overline{V}_{B_j}$).
3. **Internal wider-bitwidth accumulator guard bits (`PROOF.md` L312):** Stored scalars remain in $[-6, 6] \subset [-8, 8)$ (`L_num = R_fp + 4`), while fixed-size compound subroutines accumulate exact integer partial sums with $2b^2 + \lceil \log_2(b!) \rceil + 16$ extra integer guard bits before final rounding/clamping.
4. **Stage 2 / `Gadget 5.3` & Stage 3 $N = 1$ edge case (`PROOF.md` L328–334, L352–357, L368):** `Gadget 5.3` extracts $r_{\max} = N - c \le M_S$ ranks for $c < N$ (covering $b = 1$), skips Stage 2 when $c = N$, and wires $\mathrm{is\_block}_i[W]$ to a unary `AND` buffer of $c_1$ when $N = 1$.

---

## 3. Independent Exact-Arithmetic Verification (`check-check-3.py`)

Command:
```bash
.venv/bin/python -u targets/castrosilva-2611.22621-ew-fpc/notes/check-check-3.py
```
Observed output (`7.51s` user, `FLOAT_COUNT: 0`, `FLOAT_CALLS: 0`, `DIV_COUNT: 0`, exit `0`):
- `Suite 0 PASS: Primary TeX quotes and compiled Theorem 1.5 counter verified.`
- `Suite 1 PASS: Lemma 3.1/3.2 exact R1-bit equivariance (incl. k_e=1) & error bounds verified.`
- `Suite 2 PASS: Lemma 4.2 union bound verified (45921/46475 <= 14130192/6367075) & Lemma 4.1 double Cauchy-Schwarz verified.`
- `Suite 3 PASS: McWeeny converged (idem_F2=119782428266119/19807040628566084398385987584, max_entry=17/64), bit-exact equivariant.`
- `Suite 4 PASS: Non-commuting Lemma 4.5(1), patched L228 b^3 bound, & Theorem 4.6 schedule verified.`
- `Suite 5 PASS: Gadgets, patched Stage 2 (b=1 & c=N), & end-to-end dynamic-block b=2 simulation verified.`
- `CHECK3_STATUS: PASS`

**MD5 Fingerprints:**
- `TARGET.md`: `3b5d9ff1fcecedb2bb400cb8d034423d`
- `PROOF.md`: `857dd068e385e2499fdebe9e823021f3`
- `notes/check-check-3.py`: `31f4de892cf9c10f612c66b9495671fc`
