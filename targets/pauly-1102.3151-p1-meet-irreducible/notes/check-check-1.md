# Independent Gate 1 + Gate 2 Verification Receipt (`check-1`)

**Target:** `targets/pauly-1102.3151-p1-meet-irreducible/`
**Primary Source:** `tools/.arxiv_cache/eprint/1102.3151_tex/multivalued-mscs-arxiv.tex` (`L420–454`, `L602–646`, `L658–724`)
**Checker:** `check-1`
**Verdict:** **PASS** (Gate 1 verbatim fidelity + Gate 2 line-by-line refutation audit + independent from-scratch verifier + existing `verify.py` + AST hygiene all pass with `0` blocking defects)

---

## 1. Gate 1 — Statement & Definition Fidelity (`multivalued-mscs-arxiv.tex`)

- **Definitions (`L420–426`, `L602–605`, `L658–675` vs `TARGET.md` L15–19):** Exact match: $\mathfrak{P}_1 = \mathfrak{D}(\mathrm{mult}_{|\{0,1\}^*}, \mathcal{P}_1, \times, \preceq)$ where $\mathcal{P}_1$ consists of polynomial-time computable partial functions $\{0,1\}^* \to \{0,1\}^*$, $f \leq_m^p g$ via poly-time $H, K$, $1$ is the least element of $\mathfrak{P}_1 \setminus \{0\}$ (exact degree of multivalued functions admitting a polynomial-time choice function, `Prop~\ref{proppolytype1bottom}`), and $(f \oplus g)(\langle x, y\rangle) = 0f(x) \cup 1g(y)$ is the binary meet $\inf_{\le_m^p}\{f, g\}$ (`Lemma~\ref{defoplus}`). (Pauly's minor `L604` typo `1g(x)` vs `1g(y)` and `L718` typo `1 \in \mathcal{P}_1` for `1 \in \mathfrak{P}_1` are properly noted.)
- **Open Question (`Question~\ref{question:1p1}`, `L713–719` vs `TARGET.md` L22–24):** Verbatim match (`Is 1 \in \mathcal{P}_1 meet-irreducible?`). Refuted unconditionally (`NO`) via two total single-valued minimal pairs $(\mathbf{f}, \mathbf{g})$ with $\mathbf{f} > 1$, $\mathbf{g} > 1$, and $\mathbf{f} \oplus \mathbf{g} = 1$.

---

## 2. Gate 2 — Line-by-Line Mathematical Audit of `COUNTEREXAMPLE.md`

- **Section 1 — Tower & Pairing Lemmas (`L15–32`):**
  - $t_0 = 2, t_{k+1} = 2^{t_k}$ strictly increasing (`2, 4, 16, 65536, ...`).
  - **Lemma 1:** Bit-guarded recognition checks `cur < n` and stops whenever `cur > b = floor(log2 n)` (since `2^{cur} >= 2^{b+1} > n`); `O((\log n)^2) \subseteq O(n)` total bit ops. Sound on all `n >= 0` (`n < 2` -> `False`).
  - **Lemma 2:** For any pairing $\langle \cdot, \cdot \rangle$ with $\pi_1, \pi_2 \in \mathcal{P}_1$, output lengths $|x| = |\pi_1(\langle x, y \rangle)|$ and $|y| = |\pi_2(\langle x, y \rangle)|$ are bounded by $C_0(|\langle x, y \rangle| + 1)^{d_0}$. Sound.
- **Section 2 — Construction B (`f_pad`, `g_pad`, Theorem 1, `L35–55`):**
  - Total single-valued functions over $\{0, 1\}^*$: `0^{2^{|x|}}` on even towers $t_{2i}$ (`f_pad`) vs odd towers $t_{2j+1}$ (`g_pad`), and `0` elsewhere.
  - Graph decidability in $O(|x| + |u|)$ (Lemma 1 on $|x|$, binary bit-length power-of-2 check on $|u|$ with $\log_2 |u| = |x|$, all-`0` scan).
  - $\mathbf{f}_{\mathrm{pad}} > 1$ and $\mathbf{g}_{\mathrm{pad}} > 1$: any $\mathrm{poly}(|x|)$ choice function violates output length $2^{t_{2i}}$ on $0^{t_{2i}}$ (resp. $2^{t_{2j+1}}$ on $0^{t_{2j+1}}$) for large $i, j$; total $\implies \neq 0 \implies > 1$.
  - $\mathbf{f}_{\mathrm{pad}} \oplus \mathbf{g}_{\mathrm{pad}} = 1$: if both $|x| = t_{2i}$ and $|y| = t_{2j+1}$, distinct parity forces $2i \neq 2j + 1$, so the smaller tower index satisfies $2^s = t_{\min + 1} \le t_{\max} \le C_0(|z| + 1)^{d_0} = \mathrm{poly}(|z|)$, allowing $I_{\mathrm{pad}}$ to print the smaller side's witness in $\mathrm{poly}(|z|)$ time.
- **Section 3 — Construction A (1-bit `{0,1}` outputs, `f_1, g_1`, Theorem 2, `L59–74`):**
  - Effective bijection $i \leftrightarrow \langle r, c, m \rangle$ ($c \ge 1$), clocked simulator $U_{\mathrm{sim}}(r, c, x, 2^{|x|})$ simulating $T_r(x)$ with clock $(|x|+2)^c$ up to $2^{|x|}$ universal steps.
  - Both $f_1, g_1$ are total, `{0,1}`-valued, and decidable in $\mathrm{DTIME}(2^{O(n)})$.
  - For any $\mathrm{poly}$-time $h : \{0, 1\}^* \to \{0, 1\}$, choose $r, c$ so $T_r$ runs within $(|x|+2)^c$ and universal overhead is $\le C_r(|x|+2)^{2c}$; choosing $m$ large enough makes $C_r(t_{2i}+2)^{2c} < 2^{t_{2i}}$, guaranteeing no `TIMEOUT` and $f_1(0^{t_{2i}}) \neq h(0^{t_{2i}})$ (symmetrically for $g_1$ at $t_{2j+1}$).
  - For $f_1 \oplus g_1$: when $|x| = t_{2i}$ and $|y| = t_{2j+1}$, the smaller side $s = \min(|x|, |y|)$ satisfies $2^s \le \max(|x|, |y|) \le C_0(|z|+1)^{d_0}$, so executing $U_{\mathrm{sim}}$ for $2^s$ universal steps runs in $\mathrm{poly}(|z|)$ time and agrees with $f_1(x)$ (or $g_1(y)$) identically — including on `TIMEOUT` inputs, where both output `0`.

---

## 3. Verification Runs & AST Hygiene

1. **Independent from-scratch verifier (written before reading `verify.py`):** [`notes/indep_check_check-1.py`](file:///Users/kolinhuang/Documents/open-math/targets/pauly-1102.3151-p1-meet-irreducible/notes/indep_check_check-1.py)
   - Command: `.venv/bin/python -u targets/pauly-1102.3151-p1-meet-irreducible/notes/indep_check_check-1.py`
   - Result: Exit `0`, `ALL CHECKS PASSED`:
     - `[1/4]` Lemma 1 bit-guarded tower recognition verified across `n = 0..100000` and `2^{65536} \pm \{0,1\}`.
     - `[2/4]` Lemma 2 bijectivity and length bounds verified for both **bit-doubling** and **Cantor binary** pairings.
     - `[3/4]` Construction B linear-time graph decidability and `I_pad` verified across all length pairs in `{0..5, 15..17, 65536}` (`t_2 = 16`, `t_3 = 65536`).
     - `[4/4]` Construction A triple bijection (`i = 0..499`), clocked diagonalization, `TIMEOUT` consistency, and poly-time `I_1` verified.
2. **Existing verifier:** [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/pauly-1102.3151-p1-meet-irreducible/verify.py)
   - Command: `.venv/bin/python -u targets/pauly-1102.3151-p1-meet-irreducible/verify.py`
   - Result: Exit `0`, Suites 1–4 `PASS`, `ALL VERIFICATION SUITES PASS`.
3. **AST hygiene audit (both files):**
   - `verify.py`: `lines=293 floats=[] divs=[] float_calls=[] random=[]`
   - `notes/indep_check_check-1.py`: `lines=377 floats=[] divs=[] float_calls=[] random=[]`
