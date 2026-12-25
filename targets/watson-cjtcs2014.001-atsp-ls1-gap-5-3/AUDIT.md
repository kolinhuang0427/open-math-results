# Adversarial Blind Audit — `watson-cjtcs2014.001-atsp-ls1-gap-5-3` (Pass 2: `PASS`)

- **Auditor:** `audit-4` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, and the downloaded primary-source PDF)
- **Target:** `targets/watson-cjtcs2014.001-atsp-ls1-gap-5-3/`
- **Primary Source:** Thomas Watson, *"Lift-and-Project Integrality Gaps for the Traveling Salesperson Problem"*, *Chicago Journal of Theoretical Computer Science* **2014, Article 1**, pp. 1–22 (`doi:10.4086/cjtcs.2014.001`, CC-BY).
- **Claimed Result:** Negative settlement of §4 Open Problem (p. 18): on Watson's exact CGK instances $L_{k,r}$ ($k \ge 2, r \ge 3$), the uniform vector $x_e = 3/5$ lies in $N(\mathrm{AT}_{\mathrm{bal}}(L_{k,r}))$ (and zero-padded in $N(\mathrm{AT}_{\mathrm{bal}}(K_n))$), yielding a 1-round Lovász–Schrijver $N$ / Sherali–Adams integrality gap lower bound of $\frac{5}{3} - o(1) > \frac{3}{2}$ (already $5405/3594 > 3/2$ at $k = r = 24$).
- **Pass-1 Verdict:** `NEEDS_FIX` (two incomplete case-split headers in `PROOF.md` §6.2 omitting full-set $(S_T, R_T)$ for $\ell < k$ and $(S_A, R_A)$ for $\ell \le k-2$, plus two localized typos in Cases 2b and 3a).
- **Pass-2 Verdict:** **`PASS`** (all four Pass-1 items cleanly fixed; the entire proof and verifier are completely airtight).

---

## 1. Primary-Source Verification

Checked against the *CJTCS* 2014 Article 1 VoR PDF (`cj14-01.pdf`, 22 pages, including Figures 1–3 on pp. 10–11):

- **Verbatim Open Problem (§4, p. 18):**
  > *"Also, is the integrality gap lower bound of 3/2 (after one round) tight for the instance we use to prove Theorem 1.1?"*
  Exact verbatim match in `TARGET.md` and `PROOF.md`.
- **Definitions & Construction Verified:** Lovász–Schrijver $N(R)$ (§1.1.1, pp. 4–5), 1-round Sherali–Adams equivalence (p. 5), $\mathrm{AT}_{\mathrm{bal}}(G)$ (§1.2, p. 7), recursive CGK graphs $G_{m,r}$ and $L_{k,r}$ (§2.1, pp. 9–11, Figures 1–3), and Lemma 2.1 ($\min_{x \in \mathrm{AT}^{\mathrm{int}}(K_n)} d \cdot x \ge (2k-1)(r-1)r^{k-1}$ for $k \ge 2, r \ge 3$, p. 10) all match `PROOF.md` exactly.

---

## 2. Pass-2 Verification of All Fixes

All four items from Pass 1 were verified directly in the patched `PROOF.md` §6.2:

1. **Case 1 (**1a–1e**):** Now genuinely exhausts all $9$ combinations of empty/proper/full for $(S_T, R_T)$ for both $\ell < k$ ($1 + 4 + 2 + 2 = 9$) and $\ell = k$ ($2 + 1 + 2 + 2 + 2 = 9$), explicitly handling $f_r = (s_{D_{r-1}}, t_C)$, $b_0 = (t_{D_0}, s_C)$, $D_u$/$D_v$ existence (including $q = r = p$, $q' = 0 = p$, and $p = r$ where $D_v$ does not exist).
2. **Case 3a:** Now genuinely exhausts all $9$ combinations of empty/proper/full for $(S_A, R_A)$ for both $\ell \le k-2$ ($1 + 4 + 1 + 1 + 2 = 9$) and $\ell = k-1$ ($2 + 1 + 2 + 2 + 2 = 9$), explicitly covering $(\mathrm{full}, \mathrm{full})$, $(\mathrm{full}, \mathrm{proper})$, $(\mathrm{proper}, \mathrm{full})$ for $\ell \le k-2$ and noting $(\mathrm{full}, \emptyset)$ and $(\emptyset, \mathrm{full})$ are impossible for all $\ell < k$ via $c \in S_A \iff c \in R_A$.
3. **Case 2b:** Fixed $f_0 = (s_A, s_C)$ to the exact forward path $s_A \to s_{D_0} \to \dots \to s_{D_c} = s_C$.
4. **Case 3a:** Fixed `"Case 5 and Case 6"` to `"row 6 (level-$\ell$ other) and row 7 ($C_{\mathrm{nbr}}$)"`.

All remaining sections (§2 parametrization & $\phi$-automorphism, §3–§4 $X = \frac{1}{10} M$ symmetry & bounds, §5 vertex balance, §6.1 Lemma 2 & 9-row table, §6.2 Cases 2a, 3b, 3c, §7 zero-padding to $K_n$, shortest-path distances, exact total weight, and gap ratio $> 3/2$ at $k, r \ge 24$, $\to 5/3$) were verified line-by-line and are completely sound.

---

## 3. Verification Runs

1. **Target `verify.py`:**
   - Command: `.venv/bin/python -B -W error -u targets/watson-cjtcs2014.001-atsp-ls1-gap-5-3/verify.py` (`EXIT=0`, `ALL VERIFIED`; untouched since Pass 1).
   - Independent AST purity audit: clean (zero `float`, `complex`, `/`, `//`).
2. **Independent zero-shared-code verifier (`/tmp/audit4_watson_independent.py`):**
   - Command: `.venv/bin/python -B -W error -u /tmp/audit4_watson_independent.py` (`EXIT=0`, `INDEPENDENT_WATSON_AUDIT_PASSED`).
   - Brute-force all $32{,}766$ proper nonempty cuts $\times 30$ edges on $L_{2,3}$: `min_w = 6`, `min_wbar = 4` (0.22s).
   - Deeper $k = 4$ instance $L_{4,3}$ ($n = 159, m = 318$): full symmetry & balance on all 318 edges, 600 boundary cuts ($V(C)\setminus\{s_C,t_C\}$ and $V(A)\setminus\{s_A,t_A\}$), and full Dinic all-cuts across all 78 `(level, c_idx, d, p)` edge orbits (8.99s).
   - Independent Dijkstra shortest-path check $d(u, v) = \mathrm{wt}(e)$ and exact total weight on $L_{2,3}, L_{3,3}, L_{4,3}$.

---

## 4. Final Verdict

**`PASS`** — Ready for Gate 3 novelty check (`watch-4`).
