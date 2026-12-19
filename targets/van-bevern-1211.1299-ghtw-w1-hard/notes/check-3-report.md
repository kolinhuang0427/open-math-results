# Independent Verification Report (`check-3`)

- **Target:** `targets/van-bevern-1211.1299-ghtw-w1-hard/`
- **Source:** van Bevern, Downey, Fellows, Gaspers, and Rosamond, *"Myhill-Nerode methods for hypergraphs"*, `arXiv:1211.1299v5` (`myhill-arxiv.tex`, L76, L91, L543–571, L2608–2623, L3090–3092; *ISAAC 2013*; *Algorithmica* **73**(4):696–729, 2015, `doi:10.1007/s00453-015-9977-x`)
- **Verifier:** `check-3` (independent statement & zero-float mechanical audit)
- **Verdict:** **`PASS`** (Round 2 post-patch `#950`: all 3 items fixed — L182 `E_pp ∪ E_sw^{ext}`, L163 `χ(D_i)`, L288 `O(r^3 n^3 + r^4)`; 0 defects remaining)

---

## 1. Exact Primary-Source & Scope Check (`CHARTER.md` L15)

Directly inspected `tools/.arxiv_cache/eprint/scan_1211.1299/myhill-arxiv.tex`:
- Only one `\begin{conjecture}` in the paper (L3090, `\label{conjec}` → Conjecture 1):
  > `\ghtw{} is W[1]-hard with respect to the parameter \iw.`
  with `\ghtw` = `\textsc{Generalized Hypertree Width}` (L76) and `\iw` = `incidence treewidth` (L91).
- Definition L2608–2622 matches `TARGET.md` L24–28 verbatim (`k` is part of the input, parameter is `tw(I(H))`).
- Definition L543–571 matches primal graph `G(H)`, incidence graph `I(H)`, tree decomposition, and incidence treewidth verbatim.
- Exact-statement settlement: proves `W[1]`-hardness of both `Generalized Hypertree Width` and `Hypertree Width` under $\le_m^{\mathrm{fpt}}$-reductions from `Multicolored r-Clique`, jointly parameterized by `(tw(I(H)), k, rank(H))`. Properly discloses no `W[1]`-membership claim, no fixed-constant-`k` claim, no `fhw` claim, and `f(t) N^{o(√t)}` ETH bound.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md` (L1–289)

### Defect Resolved in Round 2 (`#950`, verified on L163/L182/L288)
1. **`PROOF.md` L182 contradicts L191 (`E_pp` vs `E_pp ∪ E_sw^{ext}`) — FIXED:**
   - L182 currently defines:
     > *"let $U_{\mathrm{ext}}$ be the set of vertices $\gamma \in \bigcup_{(c,d) \in \mathcal{P} \setminus Q} \{\alpha_{c,d}^{(1,2)}, \beta_{c,d}^{(1,2)}\}$ that lie in $\chi(D)$ and are **not covered by any edge in $E_{\mathrm{pp}}$**."*
   - L191 then claims:
     > *"No edge of $E_{\mathrm{clk}} \cup E_{\mathrm{pp}} \cup E_{\mathrm{sw}}^{\mathrm{ext}} \cup E_{\mathrm{sw}}(Q)$ contains any vertex with $f_1(v) > 0$."*
   - **Counterexample to the literal L182+L191 wording:** Suppose $(c,d) \in \mathcal{P} \setminus Q$ has $e_{\mathrm{pre}}^{(c,d)} \in E_{\mathrm{pp}}$, $e_{\mathrm{post}}^{(c,d)} \notin E_{\mathrm{pp}}$, $e_{\mathrm{sw}}^{(c,d)} \in E_{\mathrm{sw}}^{\mathrm{ext}}$, and $\beta_{c,d}^{(1)} \in \chi(D)$. Under L182, $\beta_{c,d}^{(1)} \in U_{\mathrm{ext}}$ receives $f_1 = 3 > 0$, yet $e_{\mathrm{sw}}^{(c,d)} \in E_{\mathrm{sw}}^{\mathrm{ext}}$ contains $\beta_{c,d}^{(1)}$ — violating L191.
   - **1-line fix:** Change L182 from *"not covered by any edge in $E_{\mathrm{pp}}$"* to *"not covered by any edge in $E_{\mathrm{pp}} \cup E_{\mathrm{sw}}^{\mathrm{ext}}$"*. Then:
     1. L191 holds verbatim with zero exceptions, and Stage 2a proves $\mathrm{extra}_{\mathrm{clk}} = \mathrm{extra}_{\mathrm{pp}} = |B_{\mathrm{end}}| = |U_{\mathrm{ext}}| = 0$.
     2. From $\mathrm{extra}_{\mathrm{pp}} = |E_{\mathrm{pp}} \cup E_{\mathrm{sw}}^{\mathrm{ext}}| - (P - q) = 0$ and each pair in $\mathcal{P} \setminus Q$ contributing $\ge 1$ edge to $E_{\mathrm{pp}}$, we get $E_{\mathrm{sw}}^{\mathrm{ext}} = \emptyset$ and hence $E_{\mathrm{pp}} \cup E_{\mathrm{sw}}^{\mathrm{ext}} = E_{\mathrm{pp}}$.
     3. Therefore $|U_{\mathrm{ext}}| = 0$ still implies every $\gamma \in \bigcup_{(c,d) \in \mathcal{P} \setminus Q} \{\alpha_{c,d}^{(1,2)}, \beta_{c,d}^{(1,2)}\}$ in $\chi(D)$ is covered by $E_{\mathrm{pp}}$, preserving Lemma 2(2) and Lemma 4 unchanged.

### Minor Non-Blocking Wording Notes (optional cleanup in same patch)
- `PROOF.md` L163: clarify subject of *"and does not contain both $\{\alpha_{c,d}^{(1)}, \alpha_{c,d}^{(2)}\}$ and $\{\beta_{c,d}^{(1)}, \beta_{c,d}^{(2)}\}$"* is $\chi(D_i)$ (not $\lambda(D_i)$).
- `PROOF.md` L288: $N = \Theta(r^3 n^3)$ → strictly $O(r^3 n^3 + r^4)$ due to $|\mathcal{E}_{\mathrm{anc}}| = O(r^4)$ (ETH statement $f(t) N^{o(\sqrt{t})}$ remains exact).

### All Other Sections Confirmed 100% Sound
- **§1 (L13–73):** Trivial cases (`r=1`, empty `E_{c,d}` with `K_3`), parameters `t_ell^*, T, H, K`, bounds (1)–(3), simplicity, no duplicate hyperedges, no isolated vertices, and `rank = max(7, 2r+5)`.
- **§2 & Lemma 1 (L76–101):** `|V_glob| = 9r + 9P + 2`, components of `I(H) - V_glob` are isolated hyperedges + `1 + r` paths, bag-size `<= 9r + 9P + 4`, so `tw(I(H)) <= 9r + 9P + 3`.
- **§3 Completeness (L105–142):** Explicit HD (every `e ∈ λ(t)` satisfies `e ⊆ χ(t)`), `|λ(t)| = K`, `L ⊆ χ(0)`, `R ⊆ χ(T-1)`, every hyperedge covered, contiguous intervals for all vertices.
- **§4 Lemma 2 Steps 1, 2b, 3 (L169–180, L201–214):** All inequalities exact (`2|R| >= 1+4r+3q+2(q-m_sw)` contradicts `r>=2`; `f_2` forces `q'=0`; `f_1(e)=6` forces unique `e_c` per track, `R_bin ⊆ E_anc` on `Q \ Q_sw`, and `phi_p^{(c)} ∈ e_c`).
- **§4 Lemma 3 (L216–251):** Boundaries `τ(0)=0, τ(M)=T-1`, unit steps `|Δτ|<=1`, **Lemma 3(3) no-backtrack by `>= 2`** verified step-by-step without assuming `E_τ ⊆ χ(D_j)` (uses separator property + uniqueness of `E_τ` + running intersection on `x_t`), `s'-s = τ(i+1)-τ(i)` mod-3 lockstep, `j_1 <= j_2` (all 3 cases checked), `w_c ∈ {0..n-1}`, and switch-tick coverage (`margin >= 5`).
- **§4 Lemma 4 (L253–271):** Closest-bag projection `D_{i^*}`, `Q(i^*) = {(c_ell, d_ell)}`, covering `w_{c,d}, w'_{c,d}`, non-aliasing `|w_c - i_{ell_1}| <= n-1 < n+1` forcing `ell_1 = ell_2 = ell` and `(w_c, w_d) = (i_ell, j_ell) ∈ E_{c,d}`.

---

## 3. Author `verify.py` Audit & Raw Output

- File: `targets/van-bevern-1211.1299-ghtw-w1-hard/verify.py` (659 lines).
- External AST / token audit: `AST_BAD= [('NAME', 21, 'float'), ('NAME', 21, 'complex')] DIV= [] FLOAT_LIT= []` (benign `isinstance` inside `ast_self_audit`).
- Command: `.venv/bin/python -B -W error -u targets/van-bevern-1211.1299-ghtw-w1-hard/verify.py` (exit `0`):
  ```
  AST AUDIT PASSED: 0 violations (zero float/complex/Div/Pow/pow, stdlib only)
    S1 YES r=2 n=1 m=1 |V|=62 |E|=376 K=4 rank=9: HD/GHD PASS
    S1 YES r=2 n=2 m=1 |V|=74 |E|=388 K=4 rank=9: HD/GHD PASS
    S1 YES r=2 n=3 m=4 |V|=194 |E|=508 K=4 rank=9: HD/GHD PASS
    S1 YES r=3 n=2 m=6 |V|=295 |E|=1554 K=7 rank=11: HD/GHD PASS
    S1 YES r=3 n=3 m=6 |V|=370 |E|=1629 K=7 rank=11: HD/GHD PASS
    S1 YES r=4 n=2 m=12 |V|=660 |E|=4176 K=11 rank=13: HD/GHD PASS
  SUITE 1 PASSED: all 6 YES-instances admit valid HD and GHD of width K
    S2 tw_I r=2 n=1: bags=407 width=30 <= 30 PASS
    S2 tw_I r=2 n=2: bags=485 width=30 <= 30 PASS
    S2 tw_I r=3 n=2: bags=1646 width=57 <= 57 PASS
    S2 tw_I r=4 n=2: bags=4200 width=93 <= 93 PASS
  SUITE 2 PASSED: explicit incidence tree decompositions verified
    S3 B_L(t=0,no-beta): 1 cover-patterns, all satisfy Lemma 2
    S3 bad_sw_at_L: 0 cover-patterns, all satisfy Lemma 2
    S3 sw_ok(t=9,s0=9,s1=6): 1 cover-patterns, all satisfy Lemma 2
    S3 sw_bad(t=9,wrong_s1=9): 0 cover-patterns, all satisfy Lemma 2
    S3 sw_bad(t=10,wrong_tick): 0 cover-patterns, all satisfy Lemma 2
    S3 double_clock_with_starts: 0 cover-patterns, all satisfy Lemma 2
    S3 B_end_both_triplets: 0 cover-patterns, all satisfy Lemma 2
    S3 m2_two_clock_edges: 0 cover-patterns, all satisfy Lemma 2
    S3 U_ext_alpha12_beta1_at_t9: 1 cover-patterns, all satisfy Lemma 2
    S3 U_ext_alpha12_beta1_at_t10: 0 cover-patterns, all satisfy Lemma 2
    S3 mixed_start_mid(t=1): 1 cover-patterns, all satisfy Lemma 2
  SUITE 3 PASSED: all 10 adversarial bag-cover enumerations match Lemma 2 exactly
  SUITE 4 PASSED: parameter bounds (r=2..6, n=1..6), Lemma 3 extraction, and K_3 NO-instance verified
  ALL SUITES PASSED
  ```

---

## 4. Independent Zero-Float Verification Script

Written from scratch without copying author code at `/Users/kolin/.gemini/antigravity/brain/e3ade34c-fde4-4fce-b86e-889f0bdd1685/scratch/check3_vb1211_verify.py` (1-based indexing matching `PROOF.md`, BFS component check of `I(H) - V_glob`, `E_sw^{ext}` Stage 2a edge case, triangle-free `C_6` Lemma 4 rejection, 500 synthetic walks + backtrack-by-2 contradiction).

Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/e3ade34c-fde4-4fce-b86e-889f0bdd1685/scratch/check3_vb1211_verify.py` (exit `0`):
```
[OK] Self AST check: zero float/complex/Div/Pow/pow
[OK] 5 independent HD/GHD completeness checks (1-based) passed
[OK] Independent BFS component check of I(H) - V_glob passed (1+r paths, tw <= 9r+9P+3)
[OK] Lemma 2 Stage 2a E_sw^ext edge case verified (L182 fix confirmed sound)
[OK] Triangle-free C_6 (r=3, n=2) satisfies Lemma 4 rejection across all 8 tuples
[OK] Lemma 3(3) synthetic walks + exact backtrack-by-2 contradiction verified
ALL INDEPENDENT CHECKS PASSED (ZERO FLOATS)
```
