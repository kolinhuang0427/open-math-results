# Adversarial Gate 4 Audit Report (Pass-1 & Pass-2): `targets/allender-2002-pspace-rks`

**Auditor:** `audit-84` (strictly blind Pro auditor; inspected only `CHARTER.md`, `TARGET.md`, `PROOF.md`, `verify.py`, and external primary sources ABKMR06 / `KT.pdf` [Oct 2005 / SICOMP 2006] and Ronneburger 2004 PhD thesis — zero access to `notes/`).  
**Date (UTC):** 2026-12-07  
**Pass-1 Verdict:** **FAIL** (3 blockers + 2 moderate-gap groups identified).  
**Pass-2 Verdict:** **PASS** (all 3 blockers and all moderate gaps verified fixed cleanly; zero mathematical blockers remain; explicit `CHARTER.md` existential/cell-space scope noted for Gate 5 / `RESULTS.md`).

---

## 1. Pass-2 Verification of All Pass-1 Blockers and Gaps

Every item from the Pass-1 checklist was independently re-verified line-by-line against the revised `PROOF.md`, `TARGET.md`, `verify.py`, and the primary sources:

1. **Blocker 1 (Mode 0 persistent read-write oracle-tape time bound — Theorems 1 & 4): RESOLVED.**
   - `PROOF.md` §3 (line 73), §3.3 (lines 147–165), §3.4 (Lemma 3.3 & Lemma 3.4, lines 169–203), and §6 (lines 49–71 of second half) now fix $V$ as a Proposition-5 Hennie–Stearns/Fürer 2-worktape universal TM with prefix-free headers in $\{00, 11\}^* 01$ (never starting with `10`).
   - $U$ (and $U'$ in §6) reads $d_1, d_2, d_3$ using only cells $\{1, 2\}$ of the $d$-oracle address tape, erases those two cells, restores the head to cell 1 in $c_{\mathrm{init}} = O(1)$ steps, and dispatches all non-`10`-prefixed $d$ directly to $V^{A, d, y}(x)$ **verbatim with zero address shifting** (Modes 1/2 use `100`/`101`, Modes 1A/1B use `100`/`101`, and invalid `10`-prefixed $d$ reject).
   - Verified Lemma 3.3(1): time $T_V + c_{\mathrm{init}} \le (c_M + c_{\mathrm{init}}) t \log t$ (and $(c_M + c_{\mathrm{init}}) t$ for 2-tape $M$), space $s_U \le s_V + 2 \le (c_M + 2) s$, identical finite oracle $d'$ ($|d'| \le |d| + c_M$), satisfying ABKMR06 Proposition 5 / Definition 6 verbatim on persistent read-write oracle tapes (and Ronneburger 2004 Definition 3.17 for $U'$).
   - Verified Lemma 3.3(2): $KS_U(x \mid y_{\mathrm{aux}}) \ge KS_V(x \mid y_{\mathrm{aux}})$ (no `+1` needed); all strict separations in Lemma 3.4(1)–(3) ($\frac{3}{4}K + 2 > \frac{3}{4}K + \frac{1}{2}, \frac{3}{4}K + 1$ and $\lfloor n/2 \rfloor + 2 > n/2$) and Theorem 4 ($\frac{9}{10} n_k, \frac{9}{10} m_k$) hold verbatim, and `verify.py` Suites 1 & 4 are aligned without `+1`.

2. **Blocker 2 (Theorem 1(1) quantitative bounds for $Q$ vs. arbitrary $L \in \mathrm{DSPACE}(n)$): RESOLVED.**
   - `PROOF.md` §1 Theorem 1(1) (line 19), §3 (line 75, corrected to $1^{C_L |x|^d}$), §3.5 (line 212), and `TARGET.md` (line 23) now accurately attribute $\le \lceil \log_2 n \rceil$ rounds, $< 16n$ total queries, and $< 24n + 2$ max query length to the canonical $\mathrm{DSPACE}(n)$-complete language $Q$, and $\log_2 n + O_L(1)$ rounds, $O_L(n)$ queries, and $O_L(n)$ max query length to arbitrary $L \in \mathrm{DSPACE}(n)$ ($d \log_2 n + O_L(1)$ rounds for $L \in \mathrm{DSPACE}(n^d)$).

3. **Blocker 3 (General rational threshold $\alpha = p/q \in (0, 1)$ in Theorem 1(3)): RESOLVED.**
   - `PROOF.md` §3.5 (lines 215–229) replaces the broken heuristic paragraph with a complete, self-contained exact integer construction with **no divisibility assumption on $K = 2^r$**:
     - Exact integers $m_0(r) = \lfloor \frac{(p+q)K}{2p} \rfloor$, $m_1(r) = 2\lfloor m_0(r)/2 \rfloor + 1$ (odd), $m_2(r) = 4\lfloor m_0(r)/4 \rfloor + 2$ ($\equiv 2 \pmod 4$), $T_\alpha(r) = \lfloor \frac{(p+q)K}{2q} \rfloor + 3$, $Z_\alpha(r) = \lfloor \frac{(q-p)K}{4q} \rfloor$.
     - Independently checked all algebraic inequalities: $m_i(r) \in (\frac{p+q}{2p}K - 3, \frac{p+q}{2p}K + 2]$ strictly increasing for $K \ge 8$; $\frac{p+q}{2q}K - 3 < \alpha m_i(r) < T_\alpha(r) \le \frac{p+q}{2q}K + 3$; trailing-zero fraction $c_\alpha = \frac{(q-p)(2q-p)}{4q(p+q)} \in (0, 1/2)$ with $c_\alpha/2 < \delta/2 < \delta$ and strict factor-of-2 trailing-zero separation $z_2(r) - \lfloor c_\alpha m_2(r) \rfloor \ge \frac{(q-p)(2q-p)}{8pq} K - 5 > 0$ and $z_1(r) - \lfloor c_\alpha m_1(r) \rfloor \ge \frac{(q-p)(2q+p)}{8pq} K - r - 5 > 0$.
     - Independently checked all 5 cardinality terms of $B_r^{(\alpha)}$: summing to $\le (20K + 24) \cdot 2^{(1 - 2 \cdot 2^{-s_\alpha}) K} < 2^{K - 2^{r - s_\alpha}}$ (including the exact factor of $2$ from $\lfloor c_\alpha n \rfloor > c_\alpha n - 1$).
     - Independently checked linear horizon $R_\alpha(t)$, initial potential $< 2^{-15}$, tail $< 2^{-t - 15}$, tape-compression block $B_\alpha$, Mode 1 cost $\le \frac{p}{8q}K + O(r) < \alpha m_1(r)$, Mode 2 cost $\le \frac{2q-p}{8q}K + O(r)$ vs $\alpha m_2(r) > \frac{4p+4q}{8q}K - 3$ (strict linear gap $\frac{5p+2q}{8q}K > \frac{1}{4}K$), and Condition (4) $\lfloor \alpha n \rfloor + 1 > \alpha n$.
   - Verified in `verify.py` Suite 1 (lines 234–300) across $\alpha \in \{1/100, 1/4, 1/3, 1/2, 2/3, 3/4, 9/10, 99/100\}$.

4. **Gap 4 (Theorem 2 — non-circularity, pre-fixed $c_1 \ell$, non-constructible $r(n)$, loop cap): RESOLVED.**
   - Non-circularity of $M^*_{\mathrm{rec}}(\kappa, \lambda)$ with $\kappa := c^* = c_{M^*_{\mathrm{rec}}}$ and $\lambda := 10k + 10$ is completely airtight, and the revised §4 explicitly verifies $|\mathrm{bin}(c^*)| + |\mathrm{bin}(\lambda)| \le \ell$, $\log_2 L_s \le \frac{1}{4}\ell + o(\ell) < \ell$, and $L_s < n^k$ for all large $n$ and $s \le r(n) = o(\log n)$ (and analogously $\log_2 L_s = O(\log \log n) < \ell$ for the logspace corollary).
   - Added $L_{\mathrm{done}} \in \mathrm{P}$ search ($s = 0, 1, 2, \dots$) to locate the exact halting round count $r^* \le r(n)$ without assuming space-constructibility of $r(n)$, capped `Ans*` Step 1 at $\min(L_s, n^k) + 1$, and included the black-box $KS_U \le c^* KS_{M^*_{\mathrm{rec}}}$ remark ($\lambda := (10k + 10) c^*$).

5. **Gap 5 (Proposition 2.1, 6-tape config bound, $S(q)$ split, Hartmanis–Stearns alphabet, Theorem 3 `(3)=>(2)`, `TARGET.md` Def. 12): RESOLVED.**
   - Proposition 2.1 (lines 66–67) now proves $s_1 \le s_2$ monotonicity and covers conditional $KS_V(y \mid y_{\mathrm{aux}})$.
   - §3.2 (lines 134–137) splits $K' \le |q|$ vs $K' > |q|$ for $S(q)$ and uses the exact 6-tape configuration bound $|Q_V|(s+1)^6 |\Gamma_V|^s$.
   - §3.3 (line 143) and §6 (line 59 of second half) use folded 2-track-per-tape Hartmanis–Stearns compression with alphabet $(3^B \cdot 2)^{2 k_0}$ (resp. $(3^B \cdot 2)^{2 k_1}$) and intra-block offsets in finite control.
   - §5 Theorem 3 `(3) => (2)` explicitly instantiates ABKMR06 Theorem 30 with $\epsilon = \delta/2$, $c = \lceil 4 d c_0 \rceil + 1$, and $N = \lfloor m^{1/c_0} \rfloor$ for varying $m \in [n^c, n^k]$.
   - `TARGET.md` line 10 now matches ABKMR06 Definitions 6, 12, and 15 verbatim.

### Non-Blocking Cosmetic Nits (Informational Only)
- `PROOF.md` line 250 parenthetically writes `(for all large n and s <= n^k)` for the input length bound $N \le n^{k+2}$; the exact bound $N \le n^{k+2}$ holds for $s \le n$ (and the proof only ever invokes $M_{\mathrm{bit}}, M_{\mathrm{done}}, M_{\mathrm{eval}}$ at $s \le r(n) = o(\log n) \ll n$, so soundness is unaffected).
- `PROOF.md` §8 lists 6 of the 8 rational thresholds $\alpha$ verified in `verify.py` Suite 1 (`verify.py` additionally checks the two extreme thresholds `1/100` and `99/100`).

---

## 2. Mechanical Verification, AST Purity, and Folder Hygiene (Pass-2)

1. **Execution:** `timeout 60 .venv/bin/python -W error -u targets/allender-2002-pspace-rks/verify.py` exited `0`, printing `PASS` across all 5 suites (including the new 8-threshold general-$\alpha$ integer verifier in Suite 1, non-shifting `KS_U >= KS_V` in Suites 1 & 4, and explicit conditional $KS_V(w \mid x_5)$ in Suite 4).
2. **Independent AST purity check:**
   - Imports: `['ast', 'itertools', 'pathlib', 'sys']` (100% pure stdlib).
   - Operators: `['Add', 'Aug:Add', 'BitAnd', 'BitOr', 'FloorDiv', 'LShift', 'Mod', 'Mult', 'Pow', 'RShift', 'Sub']` — zero `ast.Div`, zero negative `ast.Pow` (only `10 ** k`, `10 ** (k + 1)`, `(A + 1) ** (s - 1)` with non-negative integer exponents).
   - Constants: `['NoneType', 'bool', 'int', 'str']` — zero `float`, zero `complex`.
3. **Folder hygiene:** Top-level listing of `targets/allender-2002-pspace-rks/` contains only `TARGET.md`, `PROOF.md`, `verify.py`, `AUDIT.md`, and `notes/` (zero stray PDFs or TeX files).

---

## 3. Primary-Source Fidelity & `CHARTER.md` Scope Summary (for Gate 5 / `RESULTS.md`)

All verbatim definitions match ABKMR06 (`KT.pdf`, Oct 2005 / SICOMP 2006, §2.2 Defs. 6, 12, 15 and §5 p. 27) and Ronneburger (2004 PhD thesis, §3.4 Def. 3.17, §3.5 Def. 3.29, and §5.5 p. 77). Per `CHARTER.md` lines 15, 91–93, and 101, the exact quantifier and model scope is completely transparent and should be preserved verbatim in `RESULTS.md`:

- **Theorem 1 (Existential, cell-count space):** Resolves $\exists U\text{ universal},\; \mathrm{PSPACE} = \mathrm{P}^{R_{KS_U}}_{O(\log n)\text{-}tt} = \mathrm{P}^{R_{KS_U}}$ (and for every rational threshold $\alpha \in (0, 1)$) unconditionally under ABKMR06's literal cell-count space model (analogous in quantifier structure to Milovanov 2025 `arXiv:2409.04448` for $H \in \mathrm{P}^{R_{C_U}}$). Does **not** settle the universal quantifier $\mathrm{PSPACE} \subseteq \bigcap_U \mathrm{P}^{R_{KS_U}}$ or strictly bit-weighted space $\exists U_{\mathrm{bit}}$ (both explicitly stated as open in `PROOF.md` §1 & §7 and `TARGET.md`).
- **Theorem 2 & Theorem 3 (Universal $\forall U$, both cell-space and bit-space):** Hold unconditionally for *every* universal TM $U$ regardless of tape alphabet (cell-count or bit-weighted space), proving asymptotic optimality of $\Theta(\log n)$ adaptive rounds for unconditional proofs and exact 4-way Query-Hit equivalence.
- **Theorem 4 (Exact refutation of Ronneburger 2004 §5.5 p. 77 universal statements in cell-count space):** Exhibits a single universal TM $U'$ (satisfying ABKMR06 Def. 6 and Ronneburger Def. 3.17) where both Symmetry of Information and Ronneburger's $c \log n$ block-extension property fail catastrophically—an exact logical refutation ($\exists U' \neg$ refuting $\forall U$) under ABKMR06's literal cell-count space model (while bit-weighted space and all-$U$ refutation remain open).
- **Recommended `RESULTS.md` label:** `"written proof, internally audited"` (with finite-scale/exact-arithmetic verification via `verify.py` and the exact existential/cell-space vs. universal scope stated explicitly).
