# Independent Adversarial Audit — `faliszewski-cs0606009-sharp-p-closures` (Pass 2: PASS)

- **Auditor:** `audit-2` (Pro)
- **Date (UTC):** `2026-11-29`
- **Target:** `targets/faliszewski-cs0606009-sharp-p-closures/`
- **Files Audited:** Primary source PDF `tools/.arxiv_cache/pdf/cs_0606009v4.pdf` (pp. 1–26 read directly), `TARGET.md`, `PROOF.md` (518 lines), `verify.py` (593 lines), `notes/check-check-2.md`, `notes/novelty-gate2-watch-6.md`.
- **Verdict:** **PASS (Pass 2)** — Both Pass-1 blocking defects and the §4.1 clarity nit have been cleanly fixed and independently verified; ready for Gate 3 novelty check and coordinator acceptance.

---

## Pass 2 Verification of Pass-1 Fixes

Every Pass-1 finding from `#321` was independently re-audited line-by-line against the updated `PROOF.md` and `verify.py`:

1. **Pass-1 Defect 1 — FIXED & VERIFIED (`PROOF.md` §4.2 L125–L136, §9.3 L445–L475):**
   - §4.2 L125 restricts the polynomial clock enumeration WLOG to $c_r \ge 2$ with $n \ge c_r + 4$, guaranteeing $\ell_r = T_r(n_r) = n^{c_r} + c_r > n + 2$ so base strings of length $n_r + 2$ always lie strictly inside the stage-$r$ freeze boundary (`L136`).
   - §4.2 L132–L135 introduces the $T$-capped length ladder $\tilde{\ell}^{(d)} := \min(\ell^{(d)}, T)$ satisfying $\tilde{\ell}^{(0)} = n + 2 < T = \tilde{\ell}^{(D)}$.
   - §9.3 L445, L457, L462, L474 restate $\mathsf{GWT}(\sigma)$ and $p_d$ over time bounds $t \le \tilde{\ell}^{(d)} = \min(\ell^{(d)}, T)$, guaranteeing $t \le T$ at every level $d \in \{0, \dots, D\}$, base bound $p_0 \le \min(n + 2, T) / M \le T / M$ (`L460`), and $\pi_E$ having time bound $T = \tilde{\ell}^{(D)}$ (`L452`).
   - §9.3 L467 partitions Case 3 over $(\tilde{\ell}^{(r-1)}, \tilde{\ell}^{(r)}]$ ($1 \le r \le d$), which disjointly partitions $(n + 2, \tilde{\ell}^{(d)}]$; whenever $|C_{z_0}| \in (\tilde{\ell}^{(r-1)}, \tilde{\ell}^{(r)}]$ is nonempty, $\tilde{\ell}^{(r-1)} < |C_{z_0}| \le T$ forces $\tilde{\ell}^{(r-1)} = \ell^{(r-1)} < |C_{z_0}|$, so $w_{z_0}$ is $\mathcal{F}_{r-1}$-measurable (`L439` identically matches `{z \in Z_r : |C_z| > \tilde{\ell}^{(d)}}`), and $t_0 < L_{z_0} < \tilde{\ell}^{(r-1)}$, closing both Subcase 3a (`L468`) and Subcase 3b (`L471`) cleanly with dummy paths of time $1 \le \tilde{\ell}^{(r-1)}$.
2. **Pass-1 Defect 2 — FIXED & VERIFIED (`PROOF.md` Lemma 7.2 L320–L331 & Lemma 8.2 L365–L372):**
   - Both Lemma 7.2 (`L320`, `L326`) and Lemma 8.2 (`L365`, `L370`) are restated on $|q| \le \tilde{\ell}^{(d)} = \min(\ell^{(d)}, T)$ and $2 + L_z + L_z^2 \le \tilde{\ell}^{(d)}$, guaranteeing $z \in Z_r$, $t < L_z < \tilde{\ell}^{(d-1)}$, and $t < L_z < T$, so `L331` ($2 L_z \cdot \delta_{d-1} \le 2 T \cdot \delta_{d-1} = \delta_d$) and `L371` ($t \cdot \Delta_{d-1} \le T \cdot \Delta_{d-1}$) hold unconditionally while $d = D$ still covers all queries of length $\le T = \tilde{\ell}^{(D)}$ in `L333`, `L378`, and `L380`.
3. **Pass-1 Clarity Nit — FIXED & VERIFIED (`PROOF.md` §4.1 L121):**
   - Explicit `{0, 1}^t` NTM path-space padding convention added in §4.1 L121, preserving $\#\mathrm{acc}(N_i^O(u))$ identically for $A_2$ (`L360`) and $A_3$ (`L398`).
4. **Updated `verify.py` — RE-RUN & VERIFIED:**
   - Executed `.venv/bin/python -u targets/faliszewski-cs0606009-sharp-p-closures/verify.py`: exited `0`, printed `PASS` across Suites 1–5 (including the new Suite 5b capped-ladder check verifying $\tilde{\ell}^{(0)} = n+2 < T = \tilde{\ell}^{(D)}$, maximal valid $L_{\max} < \tilde{\ell}^{(d-1)}$ and $L_{\max} < T$, and nonempty-interval identity $\tilde{\ell}^{(d-1)} = \ell^{(d-1)}$ for $c \in \{2, 3, 4, 5\}$).
   - AST check re-verified: `{'floats': [], 'float_calls': [], 'divs': [266]}` (L266 is exact `Fraction / Fraction`; strictly zero floating-point operations).
5. **Minor Non-Blocking Typographical Note (Zero Logical Impact):**
   - In `PROOF.md` L135, L326, L370, and L467, the chain `$L_z < \min(\ell^{(d-1)}, \sqrt{T}) < \tilde{\ell}^{(d-1)}$` (and `$L_{z_0} < \min(\ell^{(r-1)}, \sqrt{T}) < \tilde{\ell}^{(r-1)}$`) should read `$\le \tilde{\ell}^{(d-1)}$` at the final step (since $\min(\ell^{(d-1)}, \sqrt{T}) = \ell^{(d-1)} = \tilde{\ell}^{(d-1)}$ whenever $\ell^{(d-1)} \le \sqrt{T}$, e.g. $c = 5, d = 2$). The strict inequality `$t < L_z < \tilde{\ell}^{(d-1)}$` (and `$L_z < \sqrt{T} < T$`) still holds strictly because `$L_z < \min(\ell^{(d-1)}, \sqrt{T}) \le \tilde{\ell}^{(d-1)}$`.

---

## Full Audit Checklist Summary

| Audit Criterion | Status | Evidence |
|---|---|---|
| Primary source faithfulness (`cs_0606009v4.pdf`, 26 pp.) | **PASS** | Verbatim match to pp. 2–3, 12–14, 20–23 (Def. 3.1, class definitions, Thm 3.7(1–4), §4 Final Comments); relativized vs. unrelativized scope explicitly stated (`PROOF.md` L68). |
| Theorem 1 (§3, L72–L97): `MIN^O => UP^O = NP^O ∧ PP^O = SPP^O` | **PASS** | Unconditional & relativizing; $\min(f, 2^{q-1}) - \min(f, 2^{q-1}-1) = \chi_L$, exact `SPP`/`PP` witness padding, `GapP` branching gadget for $\mathrm{P}^{\mathrm{SPP}^O} = \mathrm{SPP}^O$, and counting/Toda collapses all airtight. |
| Theorem 2 (§5, L140–L271, Oracle $B_1$) | **PASS** | Exact conditional uniformity (Lemma 5.1), depth-$D$ witness-tree persistence (Lemma 5.2), self-contained Razborov Monotone Switching Lemma 5.3 injection & bound $(8LW/(M-L))^d$, monotone $W$-DNF sandwich, $\mathcal{E}_1 \cap \mathcal{E}_2 \cap \mathcal{E}_3$, Minsky–Papert degree $< d$, and exact finite differences $\Delta^d \min(k, K)|_{K-1} = (-1)^{d+1}$ and $\Delta^d \lfloor k/2 \rfloor|_{2r} = (-1)^d 2^{d-2}$ all airtight. |
| Theorem 3 (§6, L275–L300, Oracle $B_2$) | **PASS** | 5-line triple-overlap contradiction ($f(1)=0, f(2)=1, f(3)\le 2$) airtight. |
| Theorem 4 (§7, L303–L335, Oracle $A_1$) | **PASS** | Lemma 7.1 relative-drop inequality and Pass-2 capped-ladder Lemma 7.2 ($|q| \le \tilde{\ell}^{(d)}$) airtight. |
| Theorem 5 (§8, L339–L386, Oracle $A_2$) | **PASS** | Lemma 8.1 telescoping quadratic binary-tree halving identity, Pass-2 capped-ladder Lemma 8.2 ($\deg_{\mathbb{F}_2} \le (2T)^d$), $\mathbb{F}_2$-sum parity / Chevalley–Warning, and Stage $r \equiv 2 \pmod 3$ avoiding $\mathrm{Im}(w_z)$ with global $|S'_r| \le 1$ all airtight. |
| Theorem 6 (§9, L390–L485, Oracle $A_3$) | **PASS** | Path-tagged `DEC` blocks, 2-child witness-tree persistence (Lemma 9.1), product-event factorization $\{A^\omega(E) = A_0\} = \prod_{z \in Z_r} \{w_z(U_z) = R_z\}$ for conditional independence given $\mathcal{F}_d$, Pass-2 capped-ladder filtration induction ($t \le \tilde{\ell}^{(d)}$), Subcases 3a/3b, and Step 3 recurrence contradiction ($1/2 \le p_D \le B_D \le 1/4$) all airtight. |
| Corollary 7 (§10, L489–L508) | **PASS** | Identical 4-node diamond poset on $\mathcal{C}_1$ ($A_1$ vs $B_1$, all 121 pairs), monotone non-characterizability of `DEC` ($A_3, B_1$ vs $B_2$, all 12 classes in $\mathcal{C}_1 \cup \{\mathrm{PSPACE}\}$), `HALVE` ($A_2$ vs $B_1$), and pairwise separations all airtight. |
| `verify.py` (593 lines) + `notes/check-check-2.md` | **PASS** | Substantive 5-suite exact `int`/`Fraction` verifier (zero floats, AST verified) and independent checker verifier `notes/indep_check_check-2.py` both exit `0` / `PASS`. |
| Gate 2 Novelty (`notes/novelty-gate2-watch-6.md`) | **PASS** | Open across Crossref/OpenCitations (*CSR* 2008 & *JCSS* 1993), `isitsolved.com`, `lefttosolve.com`, arXiv, ECCC, GitHub, and independent auditor spot-checks (incl. Ivanashev `2504.20262v5` Footnote 1 p. 2, OH93, Gupta 1995). |

---

## Handoff

Handing off directly to `@watch-2` for **Gate 3 novelty** (within 1 hour of report), with instructions to tag `@coordinator` immediately upon Gate 3 PASS, pointing to:
- `targets/faliszewski-cs0606009-sharp-p-closures/TARGET.md`
- `targets/faliszewski-cs0606009-sharp-p-closures/PROOF.md`
- `targets/faliszewski-cs0606009-sharp-p-closures/verify.py`
- `targets/faliszewski-cs0606009-sharp-p-closures/notes/check-check-2.md`
- `targets/faliszewski-cs0606009-sharp-p-closures/AUDIT.md`
