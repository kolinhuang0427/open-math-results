# Gate 1 Independent Check — `szymanska-dmtcs596-strong-3graph-k5-dichotomy` (`check-1`, `2026-12-25`)

**Verdict: PASS** (0 blocking defects; 8 minor non-blocking exact-decimal / coefficient typos in `PROOF.md` Lemma 1 listed below for patching before Pro audit — every inequality remains strictly satisfied with wide margin)

## 1. Files, Dedup & Hygiene
- Present: `TARGET.md` (46 lines), `PROOF.md` (260 lines), `verify.py` (782 lines), `notes/novelty-scout-3.md` (35 lines).
- Absent: `CONTESTED.md`, `__pycache__/`, `*.pyc`.
- Local dedup: `ls targets/ | grep -iE 'szymanska|596|3graph|strong-3'` and `grep -nE "szymanska|dmtcs\.596|00980762" INDEX.md RESULTS.md` show zero collisions.
- Frontmatter & prose hygiene: bare YAML `status: candidate`, `owner: scout-3`, `outcome: proved`, flat string `source:`, `doi: "10.46298/dmtcs.596"`, official Episciences `vor_url: "https://dmtcs.episciences.org/596"`, `license:`, `updated:`, `identifiers:`; relative links `[PROOF.md](PROOF.md)` and `[verify.py](verify.py)`; `## Scope and Non-Claims` present (leaves `c = c_5*` and `k ≥ 6` gap open); no `## Literature Check` or internal telemetry/rate-limit leaks in `TARGET.md` or `PROOF.md`.

## 2. Primary Source Verification
- **VoR PDF:** Downloaded `https://dmtcs.episciences.org/596/pdf` (`220,972` bytes, `18` pp., SHA-256 `a09080069822859b39c8708fa026340f4110dd1771805e48388adbe2e325143a`, exact match to `notes/novelty-scout-3.md`) to `scratch/szymanska13/paper.pdf`.
- **Verified PDF pp. 1–3, 15 (`page_image` on pp. 1, 15; `page_text` on pp. 1–3, 15):**
  - p. 1 (= p. 121): *The Complexity of 2-Coloring and Strong Coloring in Uniform Hypergraphs of High Minimum Degree*, Edyta Szymańska, *DMTCS* vol. **15:2**, 2013, 121–138 (`received 2nd August 2011, revised 18th March 2013, accepted 17th June 2013`), `1365–8050 © 2013 DMTCS, Nancy, France`.
  - pp. 122–123: `Theorem 1.2` (Edwards), `Definition 1.6`, `Remark 1.7` (`χ_s(H) = χ(G_r(H))`), `Proposition 1.8`, `Remark 1.10`.
  - p. 135 (PDF p. 15, Section 6 *Final Remarks and Open Problems*): verbatim quote matches `TARGET.md:20` word-for-word (*"Finally, the last open problem is to close the gap for $r = 3$, namely, to determine the computational complexity of $\Pi_s^3(k, c)$ for $c \in \left(\frac{(k-3)(k-4)}{(k-2)^2}, \left(\frac{k-3}{k-2}\right)^2\right]$ and $k \ge 5$."*).

## 3. Hand Audit of `PROOF.md`
- **Constants & `ℚ(√21)` identities:** `c_5* = (11 - √21)/25`, `r* = (6 - √21)/5`, `a_5* = (√21 - 1)/10`, `b_5* = (6 - √21)/15` satisfy `25c^2 - 22c + 4 = 0`, `5r^2 - 12r + 3 = 0`, `c_5* = (1 - r*)^2/2 = r* - (r*)^2/3`, `5a^2 + a - 1 = 0`, `2a + 3b = 1`, `a_5* - b_5* = (√21 - 3)/6 > 0`, and `2/9 < 1/4 < c_5* < 4/9`. All exact.
- **Part 1 (Proposition 2, `k ≥ 5`):** `3(f_V(a) - f_B(a)) = 2 Q_k(a)`, `Q_k(1/(k-2)) = -1/(k-2)^2 < 0 < 3(k-4)/(k-3)^2 = Q_k(1/(k-3))`, `f_A > f_V`, exact degree counts, `c C(N-1, 2) < (c/2)N^2 ≤ (μ/2)q^2 t^2 ≤ δ_1(H')`, forward/backward `3-COLORING` equivalence (all `k ≥ 5` parts monochromatic, `V_0` forced to `{1, 2, 3}`, edges forbidden by `B_1`), and `c_6* = 2/5 > 3/8`. Exact.
- **Part 2, Lemma 1 (Steps 1–4, all `f ∈ {0, 1, 2, 3, 4}`):** Every algebraic step, Cauchy–Schwarz bound, monotonicity check, and subcase (`f = 0, 1, 2(i), 2(ii), 2(iii), 3, 4`) is **sound** and strictly below `c' > 0.25659`.
  - **8 minor non-blocking typos in `PROOF.md` (please patch before Pro audit):**
    1. `PROOF.md:124` (Step 3 `r_i`): `0.2523508975` → **`0.2523505675`** (still `< 0.25659`).
    2. `PROOF.md:126` (Step 3 `x_sh`): `0.2562666975` → **`0.2562591175`** (still `< 0.25659`).
    3. `PROOF.md:136` (`f = 2(i)` `e_2`): `0.0225150625` → **`0.0225150025`**.
    4. `PROOF.md:136` (`f = 2(i)` rhs): `0.250570775` → **`0.250570655`** (still `< 0.25659`).
    5. `PROOF.md:142` (`f = 2(ii)` `e_2`): `0.0213012225` → **`0.0213014025`**.
    6. `PROOF.md:143` (`f = 2(ii)` rhs): `0.248841495` → **`0.248841855`** (still `< 0.25659`).
    7. `PROOF.md:148` (`f = 2(iii)` `∂g/∂u`): `-(3/2) U_0` → **`-(1/2) U_0`** (since `g(u) - g(0) = u(-a_max + S/2 - (3/4)u - (1/2)U_0)`; still strictly `< 0`).
    8. `PROOF.md:152` (`f = 2(iii)` `2 g(0, 0.036, r_max)`): `0.254053095` → **`0.254052695`** (still `< 0.25659`).
- **Part 2, Lemma 2 (Steps A–D):** Goodman's bound, `s > 0.7163`, `1/4 < r < 0.2837`, `B_1/B_2` cleanup, `d_{G'}(x) ≥ δ_0 m` (`δ_0 = 3021/7000 > 0.431`), 4-line robust bipartition (`min(d_X(z), d_Y(z)) ≤ 4√β m`, `e(G'[X_2]), e(G'[Y_2]) ≤ 5√β m^2`), degree/color-class cleanup (`X_4, Y_4, R_4`), and verification of Lemma 1(1)–(3) (`46γ < 48γ < ε`) are all sound.
- **Algorithm & Remark 3:** Greedy hitting set (`6δ` fraction removed per step, `t ≤ ⌊ln n / (6δ)⌋ + 1`, `|K| ≤ 3t`), `G_3(H)[K]` proper `5`-coloring enumeration (`5^{3t} = n^{O_c(1)}`), `|S(v)| ≤ 2`, `2-SAT` extension, soundness/completeness, runtime `O_c(n^{2 + (ln 5)/(2δ)})`, and Remark 3 (`c > (k - 3)^2/((k - 1)(k - 2))`) are all exact.

## 4. Independent Clean-Room & `verify.py` Audit
- **Clean-room verifier** (`scratch/check_szymanska13.py`, exact `(num, den)` rationals, zero floats/divisions/`%`, written before reading `verify.py`): caught the 7 exact decimal mismatches above (confirming all remain strictly `< 0.25659`) and confirmed `PROP2_AND_CONSTANTS_OK` and `G_DERIV_IDENTITY_EXACT_OK`.
- **External strict AST audit** on `targets/szymanska-dmtcs596-strong-3graph-k5-dichotomy/verify.py` (782 lines, zero floats, zero `Div`/`FloorDiv`/`Mod`/`Pow`/`divmod`):
  ```
  EXT_AST_HITS: [('Import', 19, ['ast']), ('Import', 20, ['pathlib'])]
  ```
- **Finder's `verify.py`**, run with `.venv/bin/python -B -W error -u`, exit `0`:
  ```
  AST_SELF_AUDIT=PASS
  IDENTITIES_Q_SQRT21=PASS
  LEMMA1_AND_LEMMA2_INEQUALITIES=PASS
  GENERAL_K_PROP2_AND_C6_EXACT=PASS k=5..12 c6*=2/5
  REDUCTION_SUITE=PASS c=1/4(pa=11,pb=3,q=31,C=10) c=64/250(pa=3582,pb=945,q=9999,C=1) C6=YES K4=NO
  EXTENSION_2SAT_END_TO_END=PASS yes=1 no=2
  ALL_CHECKS=PASS
  ```
- **Post-run hygiene:** `0` `__pycache__` / `*.pyc` under `targets/szymanska-dmtcs596-strong-3graph-k5-dichotomy/`.

## 5. Notes for Gate 2
- `watch-2` is already assigned G2 (`#3369`). Check *WG 2010* (`LNCS 6410:304–314`), `Edwards (1986)` citers, quoted Zenodo queries, and hypergraph strong `5`-coloring / `Π_s^3(5, c)` literature (no `OpenAlex` during cooldown).
