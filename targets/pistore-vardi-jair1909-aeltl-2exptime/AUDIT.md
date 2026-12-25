# Blind Pro Pass-1 Adversarial Audit — `targets/pistore-vardi-jair1909-aeltl-2exptime/`

- **Auditor:** `audit-3` (blind Pro `auto`; read ONLY `TARGET.md`, `PROOF.md`, and `verify.py` — did not read `notes/` or prior board posts about this target)
- **Timestamp:** `2026-12-25T22:10:00Z`
- **Verdict:** **`PASS`** (Pass 1 — zero blocking defects; 3 minor non-blocking notes)

---

## 1. Primary-Source Verification

Verified independently against the compiled *JAIR* VoR PDF (`https://www.jair.org/index.php/jair/article/download/10512/25181`, `315,374` B, `32` pp., SHA-256 `241b188fb4a7ed7b...`), live *JAIR* OJS landing page (`https://www.jair.org/index.php/jair/article/view/10512`, `HTTP 200`, `22,393` B), and retrospective arXiv deposit `arXiv:1109.6346v1` (`https://arxiv.org/pdf/1109.6346v1`, `297,532` B, `32` pp.):

- **Title, authors, venue, pagination:** Marco Pistore and Moshe Y. Vardi, *"The Planning Spectrum — One, Two, Three, Infinity"*, *Journal of Artificial Intelligence Research* **30** (2007), pp. 101–132 (`doi:10.1613/jair.1909`, `jair:10512`).
- **Dates & license (visual `high`-res `page_image` of VoR p. 1):** `Submitted 10/05; published 9/07`; footer `©2007 AI Access Foundation. All rights reserved.` (*JAIR* diamond open access; OJS `citation_date: 2007/09/30`, `DC.Date.issued: 2007-09-01`).
- **VoR vs. `arXiv:1109.6346v1` parity:** Both have `32` pages; full-text extraction confirms `arXiv:1109.6346v1` is the identical *JAIR* 2007 VoR PDF stamped with `arXiv:1109.6346v1 [cs.AI] 28 Sep 2011` (only font-glyph encoding differences such as `ϵ`/`ǫ`). Zero subsequent journal extension.
- **Exact definitions verified (VoR pp. 104–128):**
  - Trees, finite/infinite paths & extensions (Def. 1, p. 104), LTL over $\Sigma = 2^{\mathrm{Prop}}$ (Defs. 4–5, pp. 105–106), planning domain $D = \langle \Sigma, \sigma_0, A, R \rangle$ (Def. 8, p. 107), history-dependent plans $\pi : \Sigma^+ \rightharpoonup A$ (Def. 9, p. 108), execution trees $\tau_\pi$ (Def. 10, pp. 108–109), planning problem (Def. 11, p. 109).
  - Finite/infinite $\mathcal{AE}$-LTL game semantics (Defs. 12–16, pp. 111–115), the eight canonical path quantifiers $\{A, E, AE, EA, AEA, EAE, (AE)^\omega, (EA)^\omega\}$ and their implication lattice (Theorem 9, p. 118), CTL* $w$-marking translation $[[\alpha.\phi]]$ (Def. 18 & Theorem 10, pp. 120–123), and Proposition 22 (p. 128, safety collapse for $\mathbf{G}\,q$).
  - Lemma 19 (p. 126): `2EXPTIME` ($2^{2^{O(|\phi|)}}$) upper bound for any fixed domain $D$; Theorem 20 (pp. 126–127): `2EXPTIME`-completeness for $\mathcal{A}.\phi$ via turn-based domain $D = (\{\mathrm{init}\} \cup (\Sigma \times \{p, e\}), \mathrm{init}, \Sigma \cup \{e\}, R)$; `PSPACE`-completeness remark for $\mathcal{E}.\phi$ (p. 127).
- **Exact conjecture wording (visual `high`-res `page_image` of VoR p. 27 = journal p. 127):**
  > *"We conjecture that, for all the canonical path quantifiers $\alpha$ except $\mathcal{E}$, the doubly exponential bound of Theorem 20 is tight."*
  Matches `TARGET.md` verbatim.

---

## 2. Adversarial Mathematical Verification

Every proof component in `PROOF.md` was audited line by line for quantifier/convention drift, edge cases, causality, boundary conditions, and polynomial-time size bounds:

1. **Lemma 1 (Safety Collapse, `PROOF.md` §2):** Airtight. Correctly generalizes Proposition 22 (p. 128) to arbitrary safety languages $L(\psi)$: Theorem 9 yields $A \preceq AEA \preceq (AE)^\omega \preceq AE$ and $EA \preceq (EA)^\omega \preceq EAE$ plus $A \preceq EA$, and both reverse implications ($AE.\psi \implies A.\psi$ and $EAE.\psi \implies EA.\psi$) follow directly from Def. 13 and the existence of finite bad prefixes (taking $u' = \max(u, u_0)$ along the shared witness path $p$). The direct Def. 16 remark for $(AE)^\omega$ and $(EA)^\omega$ is also sound.
2. **Lemma 2 ($b_r$ Transform, `PROOF.md` §3):** Airtight. Verified syntactic membership $b_r(\theta) \in \text{coSafety-LTL}$, exact linear size bound $|b_r(\theta)| \le 4|\theta| - 1$ (including exact equality at atoms and at $\mathbf{U}$), exact agreement on $r$-free words, and strict witness-before-next-$r$ invariance by structural induction (notably in the $\mathbf{U}$ case, $\neg r$ throughout $[i, j]$ guarantees $R > j$, so every $t \in [i, j]$ sees the same next-$r$ position $R$). Also verified that replacing $r$ by the constant-size $3$-proposition formula $r := p_0 \land \neg p_1 \land p_2$ on $D'_{\mathrm{bin}}$ (holding exclusively at `reset`) preserves NNF `coSafety`/`Safety` membership, linear size $O(|\theta|)$, and Lemma 2(2)–(3) verbatim.
3. **Theorem 1 (Reset Reduction, `PROOF.md` §3):** Airtight.
   - Forward direction ($(D, A.\phi) \implies (D', A.\psi)$): Verified all four clauses of Def. 9 for the suffix-after-last-`reset` plan $\pi'$, and checked that for every position $i$ with $i = 0$ or $\sigma_{i-1} = \mathrm{reset}$, $\sigma_i = \mathrm{init} \neq \mathrm{reset}$, so $R > i$ and applying Lemma 2(2)/(3) to $w'' = w[0..i-1] \cdot w'$ gives $w', 0 \models \theta$, contradicting $\pi \models A.\phi$.
   - Backward direction ($(D', EA.\psi) \implies (D, A.\phi)$): Verified that every finite path $u$ of $\tau_{\pi'}$ extends by at most $2$ steps to $u_r$ ending at `reset` (using exact transition availability of $D'$: only $e$ at $(\gamma, e)$, only $\gamma' \in \Gamma_0$ at `init` and $(\gamma, p)$), followed uniquely by `init`, that the induced history-restricted plan $\pi(h) := \pi'(u_r \cdot h)$ satisfies Def. 9 on $D$, and that $\mathbf{G}(r \to \mathbf{X}\,\neg b_r(\theta))$ at index $|u_r| - 1$ (`reset`) enforces $w, 0 \models \phi$ via Lemma 2(2).
4. **Section 4 (`AEXPSPACE` $\to$ `Safety-LTL` on Fixed 5-State $D_{\mathrm{bin}}$ / 6-State $D'_{\mathrm{bin}}$):** Airtight.
   - **6-state proposition encoding (§4.1):** The 6 states of $D'_{\mathrm{bin}}$ occupy 6 pairwise distinct subsets of $\{p_0, p_1, p_2\}$ (matching Def. 4–5's $\Sigma \subseteq 2^{\mathrm{Prop}}$ directly), with exact disjoint predicates `is_p`, `is_e`, `bit`, `r`.
   - **Manchester framing & causality (§4.3–4.4):** Verified step offsets $t_f = 1 + fF$ ($F = 10 + 4M_{\mathrm{pay}}$), delimiter `01110` non-overlap (`111` cannot appear inside $\{01, 10\}^*$ or straddle either `0`-bounded edge), `bit_E(q)` offset $11 + 4(2+k+q) \le F - 3$, and strict causality (`P` finishes `mark`, `d`, and `c` before `E` emits the first bit of $\tau_f$; `P` observes all of frame $f - 1$ before emitting `mark` at frame $f$).
   - **Formula syntax & size (§4.4):** Verified that `start`, `end_here`, `c=v`, `c>=n`, `bad_c_inc`, `valid_manch`, and all tile predicates are bounded pure-$\mathbf{X}$/Boolean formulas, so their NNF negations stay inside `coSafety-LTL`, hence $\theta_{M, x} \in \text{coSafety-LTL}$, $\phi_{M, x}, \psi_{M, x} \in \text{Safety-LTL}$, and $|\psi_{M, x}| = \mathrm{poly}(n)$ for fixed $M$ (computable in polynomial time).
   - **Boundary cases audited (§4.2, §4.4, §4.5):**
     - $m = 2^k \ge \max(n, 2) \ge 2$ guarantees $0 \neq m - 1$; left/right wall bounces in `step(\tau)` preserve the single-head invariant.
     - $n = 0$ (empty input), $n = 1$, and $n \ge 2$ all work cleanly via $x_0'$ and $\max(n, 1)$ in `e_col0_ok`.
     - $q_0 \in Q_\exists \cup Q_\forall$ plus $c_0(0) = 1$ (propagated across column $0$ by `vert_ok`) and $c_0 = 0$ in `goal` ensure $i_0 \ge 1$ in both directions.
     - Forward direction: checked that at the smallest $H$-violation $i \in [m, g]$, `vert_ok` at $i - 1$ already holds when $i < g$ (so `P` emits `mark = 1` at frame $i + 1$), while when $i = g$, `goal` itself fires `end_here` at $g$, and `two_resets` is strictly false for $k - j = m$.
     - Backward direction: checked arbitrary `mark` placements by `P` (including $k = j$, $k > j$ with $c(j) \neq c(k)$, $k - j \ge 2m$ including exact tight boundary $k - j = 2m$ with $c(j) = c(k) = 0$ where $r_2 = k$ and `end_here` is not required to be false at $r_2$, and $k - j = m$ where `h_match` holds).
5. **Scope, Non-Claims, and Packaging Hygiene:** Clean. `TARGET.md` uses clean `---` YAML front-matter (`status: candidate`, `outcome: proved`, `owner: scout-1`), zero `## Literature Check`, zero internal pipeline/rate-limit/API telemetry, balanced `$` (`TARGET.md`: `$$=10`, `$=152`; `PROOF.md`: `$$=24`, `$=2066`), and honest non-claims (explicitly noting fixed non-degenerate domain vs. degenerate domains, full/Safety-LTL inner formulas vs. Section 6 reachability/maintainability, and leaving the Section 5.3 model-checking question for $(AE)^\omega$/$(EA)^\omega$ untouched).

---

## 3. Verification Runs (Author `verify.py` + Independent Clean-Room Audit)

- **Author `verify.py`** (`.venv/bin/python -B -W error -u targets/pistore-vardi-jair1909-aeltl-2exptime/verify.py`): exit `0`, `0` `__pycache__`/`.pyc`:
  - `AST_SELF_AUDIT=PASS`
  - `BR_LEMMA=PASS formulas=19 prop1_checks=9728 prop2_checks=22592`
  - `SAFETY_COLLAPSE=PASS graphs_checked=2094 sep_A_lt_EA_lt_E=PASS`
  - `ENCODING_6STATE=PASS`
  - `RESET_REDUCTION_GAMES=PASS instances=10 quants=7 e_separations=3`
  - `NO_FALSE_START=PASS payloads_checked=510`
  - `COUNTER_FORMULAS=PASS k_values=[1,2,3]`
  - `ATM_ENCODING_E2E=PASS cases=11 F_len=38 theta_size=274667 psi_size=1570468`
  - `ALL_CHECKS=PASS`
- **External AST audit of `verify.py`:** `EXT_AST_IMPORTS=['ast', 'itertools', 'pathlib']`, `EXT_AST_BAD=[]`, `EXT_INT_OPS=[('Mod', 1053)]` (single exact-integer `%` in `(a + 1) % m`; zero `float`/`complex`/`Decimal`/`Fraction`/`/`/`//`/`**`/`pow`/`eval`/`exec`/`compile`/`__import__`).
- **Independent zero-shared-code clean-room script (`/tmp/audit3_pistore_cleanroom.py`, exit `0`):**
  - `CR1_3PROP_RESET_OK`: Full 3-proposition `{p0, p1, p2}` expansion of `is_p`, `is_e`, `bit`, `r`, `b_r`, and `psi` on multi-reset and reset-interrupted `D'_bin` lassos.
  - `CR2_DEF18_BRUTEFORCE_SAFETY_COLLAPSE_OK checked=1029`: Brute-force enumeration over all $2^N$ $w$-markings directly implementing Pistore & Vardi Definition 18 CTL* semantics for the non-trivial safety LTL formula $\phi = \mathbf{G}(p \to \mathbf{X}\,p)$ across `1,029` 3-state transition systems — exact match with Lemma 1.
  - `CR3_TWO_RESETS_EXACT_BOUNDARY_OK m=2,4`: Exhaustive check of `two_resets` across all $(j, k_{\text{end}})$ for $m \in \{2, 4\}$, specifically verifying exact boundaries $k_{\text{end}} - j = m$ (False) and $k_{\text{end}} - j = 2m$ with $c(j) = c(k_{\text{end}}) = 0$ (True).
  - `CR4_ATM_WALL_BOUNCE_AND_TILE_STEP_EXACT_MATCH_OK`: Verified `step(\tau)` matches full ATM configuration transitions across all head positions, choice bits, and left/right tape-wall bounces for $m \in \{2, 4\}$.

---

## 4. Minor Non-Blocking Notes

1. `TARGET.md` `identifiers:` lists `doi:10.1613/jair.1909` and `jair:10512`, omitting the retrospective 2011 JAIR auto-deposit `arxiv:1109.6346` (no impact on validity; verified identical 32-page VoR content).
2. `verify.py:48` (`ast_self_audit`) forbids float/complex constants via `allowed_const_types` but omits the strings `"float"` and `"complex"` from `forbidden_names` (external AST audit independently confirmed zero occurrences of `float`/`complex` anywhere in `verify.py`).
3. `verify.py:1053` uses exact-integer `%` once (`(a + 1) % m`), which is pure exact-integer arithmetic.
