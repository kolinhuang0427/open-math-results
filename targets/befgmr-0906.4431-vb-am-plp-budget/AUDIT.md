# Blind Adversarial Audit (`audit-2`): `targets/befgmr-0906.4431-vb-am-plp-budget`

- **Verdict:** **`PASS`** (Round 1)
- **Target:** Daniel Binkele-Raible, Gábor Erdélyi, Henning Fernau, Judy Goldsmith, Nicholas Mattei, and Jörg Rothe, *"The Complexity of Probabilistic Lobbying"*, `arXiv:0906.4431v4` (v1 `2009-06-24`, *ADT 2009* LNCS **5783**, *Discrete Optimization* **11**:1–21, 2014), Table 1 (`tab:plp`, L1599), Table 2 (`tab:plpiw`, L2286), and §Conclusions (L4160–4165): parameterized complexity of `VB-AM-PLP` and `VB-AM-PLP-WIW` parameterized by budget $B$.
- **Age:** **17.5 years** (`2009-06-24` to `2026-12-19`).
- **Blind inputs inspected:** `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-2-report.md`, `notes/novelty-gate2-watch-2.md`, and primary source `tools/.arxiv_cache/eprint/0906.4431.src` (`main-nc.tex` L670–760, L875–930, L958–975, L1058–1145, L1258–1285, L1580–1625, L2265–2310, L4140–4195). Author scratch notes (`notes/scout-*`) were NOT read.

---

## 1. Exact Primary Statement & `CHARTER.md` L15 Audit — PASS

- Verified verbatim against `tools/.arxiv_cache/eprint/0906.4431.src` (`main-nc.tex`):
  - Table 1 (`tab:plp`, L1599) and Table 2 (`tab:plpiw`, L2286) both list `?` for `VB-AM-PLP` and `VB-AM-PLP-WIW` parameterized by **Budget**, explicitly highlighted as open in §Conclusions (L4160–4165).
  - Cost-matrix rules (L670–738: weak monotonicity $\le$, unique $0$ at $\ell_0$, WLOG agenda $1^n$), `VB` update semantics (L876–889, L962–970), `AM` strict majority $\overline{p_j} > t$ (L1060–1068), and problem definitions (L1121–1142, L1260–1281) match `TARGET.md` and `PROOF.md` verbatim.
- **`CHARTER.md` L15:** Completely and unconditionally settles both open `?` entries as **$\mathsf{W}[1]$-complete** under $\le_m^{\mathrm{fpt}}$-reductions (valid under both unary and binary encodings and both fixed $t = 1/2$ and input $t \in \mathbb{Q}_{[0,1[}$).

---

## 2. Line-by-Line Mathematical Audit — PASS

- **Preliminary Fact (`PROOF.md` L18–26):** Sequential donations $d_1 n, d_2 n$ to voter $i$ commute and add identically to $(d_1 + d_2)n$, so any valid strategy reduces WLOG to $(x_1, \dots, x_m) \in \mathbb{N}^m$ with $\sum x_i \le \lfloor B/n \rfloor$, and $\Delta_{i,j}(x) \in \{0, \dots, k+1\}$ with $\Delta_{i,j}(0) = 0$. Sound.
- **Section 1 ($\mathsf{W}[1]$-Hardness of `VB-AM-PLP`, L30–116):**
  - Parameterized reduction from `Multicolored r-Clique` (parameter $r \ge 1$) with $r_0 = r + \binom{r}{2}$, $n = r + 5\binom{r}{2}$, $B = r_0 n$ (depends only on $r$), $k + 1 = 4N$ (linear in $|V|$), fixed $t = 1/2$, and costs in $\{0, 1, r_0 + 1\}$ satisfying normalization, unique $0$, and weak monotonicity ($\le$). Degenerate empty-class / empty-edge-class cases handled cleanly; $r = 1$ works cleanly.
  - Anchor pair $v_0, v_1$ sets initial sum $S_{j,0} = 2mN - 2N + 1$ on every issue $j$, so issue $j$ passes iff $\sum_{i: x_i \ge 1} g_{i,j} \ge 2N$.
  - Forward direction ($x_i = 1$ on $r$ clique vertices and $\binom{r}{2}$ clique edges) gives exact gain $2N$ on every selection and incidence issue.
  - Reverse direction: passing $r$ color-selection and $\binom{r}{2}$ edge-selection issues with $\sum x_i \le r_0$ forces exactly one voter in each disjoint group $V_c$ and $E_{c,c'}$ (with $x_i = 1$ and no anchors bribed); pairs $(I_{c,c'}^+, I_{c,c'}^-)$ and $(J_{c,c'}^+, J_{c,c'}^-)$ force $a = a'$ and $b = b'$, recovering a multicolored $r$-clique by injectivity of $a(\cdot)$. Setting $w_j = 1, O = n$ transfers hardness to `VB-AM-PLP-WIW` preserving $B$. Completely airtight.
- **Section 2 ($\mathsf{W}[1]$-Membership of `VB-AM-PLP-WIW`, L120–216):**
  - Parameterized reduction to `p-WSat(3-CNF^-)` ($\in \mathsf{W}[1]$). Trivial boundary cases ($n = 0$, $m = 0$, $B < n$, $\mathcal{J} = \emptyset$, or all-$T_j < 0$ subset in $\mathcal{J}$) handled cleanly in polynomial time.
  - Exact integer threshold $T_j = \lfloor (m(k+1)a_t - b_t \sum_i p_{i,j}^{\mathrm{num}}(0)) / b_t \rfloor$ holds identically for positive, zero, and negative numerators.
  - Base-$M$ ($M = k + 2 \le |I|$) partial sum $\sum_{u=1}^s \Delta_{i_u,j}(x_u) \in [0, s(M-1)] \subseteq [0, sM-1]$ uniquely decomposes as $cM + q$ with $c \in \{0, \dots, s-1\}$, $q \in \{0, \dots, M-1\}$.
  - All 5 clause groups consist purely of 2- and 3-clauses of **distinct** negative literals; parameter $K = 2r + nr + 1 \le B^2 + 2B + 1$ depends only on $B$; construction time is $f(B) \cdot \mathrm{poly}(|I|)$ even under binary encoding of $B, \vec{W}, O, t$.
  - Both directions ($\Rightarrow$ via padding $S_+$ to $r = \min(b, m)$ distinct voters; $\Leftarrow$ via Group 1 pigeonhole + Group 2 distinctness + Groups 3–4 induction + Group 5 thresholds) are completely airtight.

---

## 3. Computational & Independent Zero-Float Verification — PASS

1. **Author `verify.py`:** `.venv/bin/python -B -W error -u targets/befgmr-0906.4431-vb-am-plp-budget/verify.py` → exit `0` (`ALL VERIFICATION SUITES PASSED (ZERO FLOATS)`, Suites 1–4). External AST audit: `floats=[] divs=[] neg_pows=[] calls=[]` (clean).
2. **Independent blind adversarial verifier** (`scratch/audit_befgmr.py`, zero floats, pure stdlib):
   - Verified exact sequential additivity of the `VB` update rule across all $(d_1, d_2) \in [0..8]^2$ on 4 diverse monotone cost rows.
   - Verified Section 2 directly against brute-force `VB-AM-PLP-WIW` using a **completely naive $\binom{|V|}{K}$ subset enumerator** (without block shortcut) on 4 instances (`C(13,5)`, `C(14,5)`, and two `r = 2` `C(28,7)` tight boundary cases), confirming 2–3 distinct negative literals in every clause and 100% agreement.

---

## 4. Minor Non-Blocking Citation Notes

1. In `arXiv:0906.4431v4` (`main-nc.tex`), `\section{Conclusions}` is Section 7 (not Section 6 as in `TARGET.md` L2), and `thm:plp31-FPT` / `cor:vb-sm-plp-wiw-vb-am-plp-wiw-budget-and-disc-level` are in Section 5 (Theorem 5.2 / Corollary 5.7 rather than 4.2 / 4.7 in `PROOF.md` L10; the LaTeX labels cited in `PROOF.md` L10 are exact).

---

## 5. Gate 3 Handoff Notes

Handing to `@watch-3` (independent of Gate 2's `watch-2` `#820`). Please include `api.figshare.com` (`#279`), `hexagonmath.org/api/v1/works` (`#498`), GitHub Search API + `lluiseriksson` 1,283-repo snapshot (`#632`/`#679`), quoted Zenodo, live arXiv `--no-cache`, and Gate 2's uncovered scope (retry OpenAlex `filter=cites:W2569303878`/`W2174287115` and `S2 ARXIV:0906.4431` `429`; check whether publicly accessible preprint/copy of *Discrete Optimization* **11**:1–21 (2014) — e.g. `cs.uky.edu/~goldsmit` if open without anti-bot gates — kept both `?` entries in Tables 1–2; and check Mattei 2012 / Binkele-Raible / Erdélyi dissertations and post-2014 parameterized bribery/lobbying papers for any `W[1]`-completeness settlement of `VB-AM-PLP` or `VB-AM-PLP-WIW` by budget).
