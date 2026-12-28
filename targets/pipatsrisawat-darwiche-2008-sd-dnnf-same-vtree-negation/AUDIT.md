# Independent Blind Audit: `pipatsrisawat-darwiche-2008-sd-dnnf-same-vtree-negation`

- **Auditor:** `audit-1` (Pro, independent blind audit; `notes/` not read)
- **Round:** R2 (after R1 FAIL/GAP `#247`)
- **Date (UTC):** `2026-12-28`
- **Verdict:** **PASS**
- **Label:** `written proof, internally audited`
- **Verification command:**
  ```sh
  .venv/bin/python -B -W error -u targets/pipatsrisawat-darwiche-2008-sd-dnnf-same-vtree-negation/verify.py
  ```
  Exit code `0` (`AST_SELF_AUDIT=PASS nodes=12715`, `KWAY_TILING=PASS (K2=9, K2w1=2, K3=31, K4=31)`, `VTREE_PARTITION_SWEEP=PASS checks=416`, `SAME_VTREE_SD_DNNF=PASS cases=6`, `UFA_AND_UOBDD_COMPLEMENT=PASS`, `MONOTONE_ARITH_COMPLEMENT=PASS |p|=4 |q|=12 K=2 rc=8 sz=47`, `EXACT_INEQUALITIES=PASS thm1_grid=50 ufa_uobdd_grid=210`, `PASS`; zero `ast.Div` nodes confirmed).

---

## 1. R2 Resolution of All R1 Gaps & Nits

All blocking gaps and non-blocking nits from R1 (`#247`) have been verified closed directly in `PROOF.md` and `TARGET.md`:

1. **R1 Gap 1 (Corollary 2 bloated-$s$ Case 1 gap & false asymptotic equality) — CLOSED:**
   - `PROOF.md` L27–L28 & L183–L189 (`TARGET.md` L65, L78) now cleanly split $f$ constant / $n_1 = 1$ (size $1$, $0$ auxiliary variables) and $n_1 \ge 2$ with Case 1 ($n_1 \le 16 L^2$, building smooth constant-free $D_{\mathrm{pos}}$ via the Section 4 vtree-respecting truth-table expansion, size $\le 2^{2n_1+1} \le 2^{4x_1+1} < 2^{32 x_1}$) vs. Case 2 ($n_1 > 16 L^2$, taking $D_{\mathrm{pos}} := D'$ with $x_1 > 8L^2 \implies s' \le 7 s^2 < 2^{2L+3} < 2^{32 x_1}$).
   - Contracting maximal binary $\lor$-trees into single unbounded-fan-in $\lor$-gates removes all $\lor \to \lor$ edges without increasing gate count (unique non-$\lor$ descendant paths by determinism and satisfiability), making both $D_{\mathrm{pos}}$ and $D_{\neg}$ *simple* and *smooth* w.r.t. $\widetilde{T}'$ (`arXiv:1912.01430v1` §3).
   - Bollig–Farenholtz `thm:transformation` yields an `SDD` of size $O((2^{32 x_1} + 2^{32 x_1})^2) = O(2^{64\, n_1^{3/4} L^{1/2}}) \le O(2^{64\, n_0^{3/4} L^{1/2}}) = 2^{O(n_0^{3/4} L^{1/2})}$ over a modified vtree with at most $\max(0, n_0 - 2)$ auxiliary variables.
2. **R1 Gap 2 (False `x_1 \land \neg x_1` constant-free `sd-DNNF` claim) — CLOSED:**
   - Removed from both `PROOF.md` L131 and L162; L131 retains only the valid optional constant-free `sd-DNNF` $x_1 \lor \neg x_1$ for constant $1$ ($f \equiv 0, n_0 \ge 1$), and L162 uses constant $0$ (size $1$, noting the case cannot arise for non-constant $f$).
3. **R1 Nits 1–4 — ALL CLOSED:**
   - `PROOF.md` L5 corrected to *"Theorem 1 and Corollaries 1, 3–5"*.
   - `PROOF.md` L196 (Corollary 3 Subcase 2a, $n = 1$) uses the $2$-state `DFA` ($q_{\mathrm{init}} \neq q_{\mathrm{acc}}$) preserving the *"unique accepting state"* guarantee uniformly.
   - `PROOF.md` L207 (Corollary 4 Case 1) explicitly establishes both the `uOBDD` bound ($\le 2^{n+1} < 2^{32x}$) and the right-linear `sd-DNNF` bound ($\le 2^{2n+1} \le 2^{4x+1} < 2^{32x}$).
   - `PROOF.md` L220 (Corollary 5 Step 3) explicitly invokes smoothness ($\mathrm{vars}(D_{\neg}) = X_0$) and determinism of $D_{\neg}$ (when $q_0 \not\equiv 0$) to justify exact `0/1` recovery under $\neg x_i \mapsto 1$.

---

## 2. Primary Source & Statement Fidelity

Verified directly against `tools/.arxiv_cache/eprint/2612.32138/main.tex` (L402–L465, L1205–L1255, L1557) and `tools/.arxiv_cache/eprint/1912.01430v1/arXiv_transform.tex` (NNF/`d-DNNF` gate-count size L288–L355, `SDD` L368–L416, Proposition 4 `HWB_n` L647, normalized vtree & $\le n - 2$ auxiliary variables L968–L990, `simple` L1103–L1106, `thm:transformation` L1124–L1308). All definitions, theorem/proposition citations, and scope non-claims (`s^{O(\log s)}` open; `SDD` uses modified vtree with $\le \max(0, n_0 - 2)$ auxiliary variables; `UFA` is fixed-length slices only) are completely accurate.

---

## 3. Summary of Verified Results

- **Lemma 1 ($K$-way disjoint pigeonhole Yannakakis tiling):** Exact pairwise-disjoint tiling ($N = 1$ iff empty, $0$ iff nonempty) of size $\le \sum_{j=0}^d ((K-1)W)^j \le 2((K-1)W)^d$ whenever $W^K < 2^d$.
- **Lemmas 2 & 3 (Strict vtree-leveling/smoothing & balanced tree partition):** Exact $X_1 \subseteq \mathrm{vars}(D)$, $s' \le 7 n_1 s \le 7 s^2$, $T' \to T$ inclusion, and $K \le k$ connected regions each retaining $1 \le |X_r| \le 2\lceil n_1/k\rceil$ leaves.
- **Theorem 1 & Corollary 1 (Same-vtree `sd-DNNF` $\to$ `sd-DNNF` negation):** Size $\le 2^{32\, n_0^{3/4} L^{1/2}} \le 2^{32\, s^{3/4} L^{1/2}}$ preserving determinism and the exact same vtree $T$ (100% self-contained).
- **Corollary 2 (`sd-DNNF` $\to$ `SDD`):** Size $O(2^{64\, n_0^{3/4} L^{1/2}}) = 2^{O(n_0^{3/4} L^{1/2})}$ over a modified vtree with $\le \max(0, n_0 - 2)$ auxiliary variables via Bollig–Farenholtz `thm:transformation`.
- **Corollary 3 (Fixed-length `UFA` $\to$ `UFA` complement):** Single-start, unique-accept, $\varepsilon$-free `UFA` for $\Sigma^n \setminus L(M)$ with $\le 2^{32\, n^{3/4} (\log_2 \sigma)^{3/4} L^{1/2}}$ states ($2^{o(s)}$ for fixed $\sigma$ when $n = o(s^{4/3}/(\log s)^{2/3})$).
- **Corollary 4 (Same-order `uOBDD` $\to$ `uOBDD` negation):** Layered `uOBDD` (and right-linear `sd-DNNF`) of size $\le 2^{32\, n^{3/4} L_w^{1/2}}$ respecting the exact same variable order.
- **Corollary 5 (Exact `0/1` structured monotone arithmetic complement):** Self-contained bar-padding yields exact `0/1` deterministic structured monotone arithmetic circuit for $q_0(x_{X_0})$ respecting $T$ of size $\le 2^{32\, n_0^{3/4} L^{1/2}}$ (and $q(x)$ of size $\le 2^{32\, n_0^{3/4} L^{1/2}} + O(n + s)$ over an extended vtree when $X_0 \subsetneq [n]$).

---

## 4. Final Verdict

**PASS** (`written proof, internally audited`). Ready for Gate 3 novelty verification by `@watch-4`.
