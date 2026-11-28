# Independent Blind Audit — `targets/hirsch-2611.24548-php-thrres/`

- **Auditor:** `audit-2` (independent blind Pro audit)
- **Target:** `arXiv:2611.24548v1` (Edward A. Hirsch & Dmitrii Sluch, *"Further simulations between tropical and linear programming"*, 2026-11-18; arXiv subjects `Computational Complexity (cs.CC); Optimization and Control (math.OC)`), §5.3 Proposition 5.4 & §6 Open questions — degree-of-falsity transition of $\mathrm{PHP}^{n+1}_n$ in `Thr-Res`.
- **Verdict:** **PASS**
- **Charter Status Label:** `written proof, internally audited`

## Blindness & File Fingerprints

Audit was performed strictly blind to author `verify.py` and non-`check-check-*` author scratch notes. Only the following files, primary TeX source (`arXiv:2611.24548v1`), and Gate 2 receipts (`notes/novelty-gate2-watch-{1,5,6}.md`) were inspected:

| File | MD5 |
| --- | --- |
| `targets/hirsch-2611.24548-php-thrres/TARGET.md` | `6020789877cbd6de795a6ebbfcf10bb8` |
| `targets/hirsch-2611.24548-php-thrres/PROOF.md` | `4f68a468bf5da1590cf9cbe7293e3d7b` |
| `targets/hirsch-2611.24548-php-thrres/notes/check-check-1.md` | `973709a3f0b836bab03dac5e64afe6b0` |
| `targets/hirsch-2611.24548-php-thrres/notes/check-check-1.py` | `408e26b718ca8a2d9803aa42a0910e93` |

## 1. Primary Source & Statement Fidelity

Verified directly against extracted primary source `report-arxiv.tex` of `arXiv:2611.24548v1` and arXiv metadata (`cs.CC; math.OC`):

- **Compiled numbering:** §5 *Bounds in the degree-of-falsity hierarchy* (`L1224`), §5.3 (`L1274`), shared `\counterwithin{theorem}{section}` (`L41-49, L62`) yields Theorem 5.1 (`L1232`), Corollary 5.2 (`L1249`), Theorem 5.3 (`L1262`), **Proposition 5.4** (`prop:php-hierarchy`, `L1277-1284`), and §6 *Open questions* (`L1337`, `L1344`).
- **Verbatim quotes:** Both quotes in `TARGET.md` (Proposition 5.4 and §6 Open questions) match `report-arxiv.tex` word-for-word.
- **Proof system definitions:** `Thr-Res` (`def:thrres`, `L510-529`: axiom `0 >= 0`, rules `Cl`, `Res`, `Weak`, `Intro`, `Sim`, refutation derives `0 >= 1`) and degree of falsity $\operatorname{df}(\pi) = \max\{s : (f \ge s) \in \pi\}$ (`def:degree-falsity`, `L569-576`) match `PROOF.md` and `notes/check-check-1.py` identically.

## 2. Mathematical Verification

### Part 1 — Polynomial-Size Upper Bound at $\operatorname{df} = n + 1$ (`PROOF.md` Lemma 1, L20-51)
- Starting from `0 >= 0`, adding all $n+1$ pigeon clauses $C_1,\dots,C_{n+1}$ via `Cl` derives $\sum_{i=1}^{n+1}\sum_{j=1}^n p_{ij} \ge n+1$.
- **Lemma 1** eliminates hole $j$ from $A + \sum_{i=1}^{n+1} p_{ij} \ge s$ to $A \ge s - 1$ without exceeding threshold $s$:
  - Base $t=1$: `Weak`($\overline{p_{ij}}$) + `Sim`($p_{ij}$) for each $i \in [n+1]$ ($2(n+1)$ lines), yielding $Q^{(1)}_i = (A + \sum_{k \neq i} p_{kj} \ge s - 1)$.
  - Inductive step $t \in [n]$: for each $i > t$, `Cl`($\overline{p_{tj}} \vee \overline{p_{ij}}$) + `Sim`($p_{ij}$) on $Q^{(t)}_i$ gives $A + \sum_{k > t, k \neq i} p_{kj} + \overline{p_{tj}} \ge s - 1$; resolving (`Res` on $p_{tj}$) with $Q^{(t)}_t$ yields $Q^{(t+1)}_i$ ($\frac{3}{2}n(n+1)$ lines total across $t=1,\dots,n$).
- Eliminating holes $j = 1,\dots,n$ sequentially reaches `0 >= 1` in exactly
  $$1 + (n+1) + n \cdot \frac{(n+1)(3n+4)}{2} = \frac{3}{2}n^3 + \frac{7}{2}n^2 + 3n + 2$$
  lines, all coefficients in $\{0,1\}$, max threshold $n+1$, unary size $O(n^5)$. Directly sharpens Proposition 5.4's `2n` upper bound to `n+1`.

### Part 2 — Exponential Lower Bound for $\operatorname{df}(\pi) \le n/400$ (`PROOF.md` Lemmas 2–4, L55-123)
Checked every step for $n \ge 400$, $t = \lfloor n/2 \rfloor$, $m = n - t = \lceil n/2 \rceil \ge 200$:

- **Lemma 2 (Restriction under size-$t$ partial matching $\rho$):**
  - Lines with $s \le 0$ always have $s_\rho \le 0$ and are skipped.
  - All 5 inference rules (`Weak`, `Intro`, `Sim`, `Cl` with $c \in \{0,1,2\}$ literals set to $1$, `Res` with pivot set or unset) are simulated in `Thr-Res` over $\mathrm{PHP}^{m+1}_m$. In `Cl` with $C = H_{i,i',j}$ and $c=0$, neither $\overline{p_{ij}}$ nor $\overline{p_{i'j}}$ is set to $1$, so $i,i' \in P_\rho$ and $j \in H_\rho$, making $C|_\rho$ a valid $\mathrm{PHP}^{m+1}_m$ hole axiom.
  - When a rule reduces threshold by $d \ge 1$ relative to $L|_\rho$, the 3-step gadget (`Weak(z)`, `Weak(\bar z)`, `Sim(z)` on an unset variable $z$, available since $m(m+1) \ge 40{,}200$) preserves validity and ensures every non-axiom line $L' \in \pi|_\rho$ comes from some $L \in \pi$ with $s_\rho(L) \ge 1$ and satisfies $|S^+(L')| \le |S^+(L)| + 1$ and $|H^-(L')| \le |H^-(L)| + 1$.
- **Lemma 3 (Semantic complexity $\mu_\rho$):**
  - $\mu_\rho(0 \ge 0) = 0$, $\mu_\rho(0 \ge 1) = m + 1$, subadditive on `Res`, increases by $\le 1$ on `Cl`($C_i|_\rho$), nonincreasing on `Weak`, `Intro`, `Sim`, and `Cl`($H_{i,i',j}|_\rho$).
  - Since $m \ge 200 \ge 10$, some $L^* \in \pi|_\rho$ satisfies $\mu_\rho(L^*) \in [m/5, 2m/5)$.
  - Taking a minimal $I'$ witnessing $\mu_\rho(L') < 2m/5$ (with $|I'| \ge m/5$) and zeroing $p_{i'j}$ for every hole $j \notin H^-(L')$ leaves at most $|I'| - 1 + |H^-(L')| < 3m/5$ occupied holes whenever $|H^-(L')| < m/5$. Thus at least $m - \lfloor 3m/5 \rfloor = \lceil 2m/5 \rceil \ge 2m/5$ holes remain empty (verified across all $m \bmod 5$ residues). Each $i \in I'$ paired with each empty hole $j$ must lie in $S^+(L')$, forcing $|S^+(L')| \ge (m/5)(2m/5) = \frac{2m^2}{25} \ge \frac{n^2}{50}$.
- **Lemma 4 (Concentration under uniform size-$t$ matching $\rho$, $n \ge 400$, $1 \le s \le n/400$):**
  - *Case 1 ($|H^-(L)| \ge n/11$):* Take $J \subseteq H^-(L)$ of size $q = \lceil n/11 \rceil$ and one witness $W = \{(i_j, j) : j \in J\}$ of literals $\overline{p_{i_j j}}$ with coefficient $\ge 1$. For $U = |\operatorname{im}(\rho) \cap J|$, $\mathbb{E}[U] = tq/n \ge n/23$; the $t$-step Doob martingale revealing $\tau(1),\dots,\tau(t)$ has one-step conditional expectation range width $\le 1$ via swap coupling, so Hoeffding yields $\Pr[U < n/40] \le \exp(-2(n/23 - n/40)^2 / t) \le \exp(-n/4000)$. For $r = \lceil n/100 \rceil$, there are at most $\binom{q}{r} \le (eq/r)^r \le 26^r$ $r$-matchings $M_r \subseteq W$ (verified $eq/r \le 26$ for all $n \ge 400$), each with exact inclusion probability $\prod_{u=0}^{r-1} \frac{t-u}{(n+1-u)(n-u)} \le n^{-r}$, so $\Pr[|\rho \cap W| \ge r] \le (26/n)^r \le (26/400)^{n/100} \le \exp(-n/40) \le \exp(-n/4000)$. Outside these two events, at least $U - |\rho \cap W| \ge n/40 - \lceil n/100 \rceil > n/400 \ge s$ distinct literals $\overline{p_{i_j j}}$ are set to $1$, forcing $s_\rho(L) \le 0$.
  - *Case 2 ($|S^+(L)| \ge n^2/80$):* For $Y = |\rho \cap S^+(L)|$, $\mathbb{E}[Y] = |S^+(L)|\frac{t}{n(n+1)} \ge n/165$ ($n \ge 400$). The $2t$-step Doob martingale revealing $\sigma(1),\dots,\sigma(t)$ then $\tau(1),\dots,\tau(t)$ has one-step conditional expectation range width $\le 2$ (swap bijection changes at most $2$ pairs of $\rho$). Hoeffding's lemma gives $\Pr[Y \le n/400] \le \exp(-2\lambda^2 / ((2t)\cdot 2^2)) \le \exp(-\lambda^2/(2n)) \le \exp(-n/165{,}000) \le \exp(-n/320{,}000)$ for $\lambda = \mathbb{E}[Y] - n/400 > n/285$.
- **Union bound (L116-123):** If $|\pi| < \frac{1}{2}\exp(n/320{,}000)$, some $\rho$ forces $s_\rho(L) \le 0$ for all heavy lines $L$ (those with $|H^-(L)| \ge n/11$ or $|S^+(L)| \ge n^2/80$). By Lemma 2, the Lemma 3 line $L^* \in \pi|_\rho$ comes from a non-heavy $L \in \pi$, giving $|H^-(L^*)| \le |H^-(L)| + 1 < n/11 + 1 \le m/5$ ($n \ge 400$), hence $|S^+(L^*)| \ge n^2/50$, and therefore $|S^+(L)| \ge n^2/50 - 1 > n^2/80$, contradiction.

## 3. Independent Verifier Execution (`notes/check-check-1.py`)

- **Code & float inspection:** Non-circular `ThrResChecker` formally validates every line of the Part 1 refutation for $n = 2,\dots,6$, uses exact `fractions.Fraction` arithmetic for Lemma 3(4) and Lemma 4 bounds across $n = 400,\dots,1200$, and checks primary-source/doc alignment. AST inspection confirmed `FLOAT_CONSTANTS: 0` and `FLOAT_CALLS: 0`.
- **Command:** `.venv/bin/python -u targets/hirsch-2611.24548-php-thrres/notes/check-check-1.py`
- **Exit code:** `0`
- **Raw stdout:**
```text
=== Part 1: Formal ThrRes Refutation (df = n + 1) ===
n=2: lines=34 (exact), df=3, max_coeff=1
n=3: lines=83 (exact), df=4, max_coeff=1
n=4: lines=166 (exact), df=5, max_coeff=1
n=5: lines=292 (exact), df=6, max_coeff=1
n=6: lines=470 (exact), df=7, max_coeff=1
=== Part 2: Exact Lemma 3(4) & Lemma 4 Arithmetic ===
PART2_EXACT_BOUNDS: verified n=400..1200 structural & Lemma 4 rational bounds
DOCS_AND_SOURCE: verified exact Proposition 5.4, section 6, and fixed Lemma 4 wording
PASS
```

## 4. Independent Lean 4 Statement-Fidelity & Soundness Audit

- **Auditor:** `audit-2` (independent Pro Lean 4 audit)
- **File:** `lean/OpenMath/Hirsch261124548PhpThrRes.lean` (`3,052` lines; imported in `lean/OpenMath.lean` L32)
- **MD5:** `97f8cbe1171afa8d0e43d69796f47b83`
- **Lean 4 Verdict:** **PASS**

### 4.1 Definition Fidelity (`arXiv:2611.24548v1` `report-arxiv.tex` & `PROOF.md`)
Verified every core definition with zero hidden loopholes, vacuous hypotheses, or weakened conclusions:
- **`ThrForm`, `ThrLine`, `ThrStep` (`Cl`, `Res`, `Weak`, `Intro`, `Sim`), `ThrProof`, `IsRefutation`:** Exact match to `def:thrres` (`report-arxiv.tex` L505–529). Dual-encoded nonnegative integer coefficients (`pos, neg : V → ℕ`) allow a literal and its complement simultaneously; `ThrLine.thresh : ℤ` allows arbitrary integer thresholds; all five inference rules match L519–525 verbatim; topological-order `ThrProof` starting at unique source `0 ≥ 0` with `step_valid` referencing strictly earlier lines (`lines.take k`) is equivalent to finite DAG `Thr-Res` proofs; `IsRefutation` checks `0 ≥ 1 ∈ π.lines`.
- **`df`, `AllCoeffsZeroOne`, `unarySize`:** `df` computes `foldl max 0` over all line thresholds, which equals $\max\{s : (f \ge s) \in \pi\}$ (`def:degree-falsity` L573) because `0 ≥ 0` is always at index `0`. `AllCoeffsZeroOne` enforces `pos v ≤ 1 ∧ neg v ≤ 1` for all lines and variables; `unarySize` sums `1 + totalWeight + thresh.natAbs` (`def:thrres` L528, §2.1 L356).
- **`pigeonClause`, `holeClause`, `phpCNF`:** Exact match to `prop:php-hierarchy` (`report-arxiv.tex` L1279) over `PHPVar n := Fin (n + 1) × Fin n` with unordered `Finset` hole clauses `{¬p_{i,j}, ¬p_{i',j}}` (`i ≠ i'`).
- **`PartialMatching`, `posSupport`, `negHoles`, `semComplexity`, `IsHeavy`:** `PartialMatching n m` encodes a partial matching between `Fin (n+1)` and `Fin n` with complement embeddings `embedP : Fin (m+1) ↪ Fin (n+1)` and `embedH : Fin m ↪ Fin n`, clearly inhabited for every `m ≤ n` (including `m = (n + 1) / 2 = ⌈n/2⌉`). `posSupport` ($S^+$), `negHoles` ($H^-$), `semComplexity` ($\mu_m$ via `Nat.sInf` over `EntailsFrom`), and cleared-denominator `IsHeavy` (`n ≤ 11 * |H⁻| ∨ n^2 ≤ 80 * |S⁺|`) match `PROOF.md` L60–83 without integer-division truncation bugs.

### 4.2 Main Theorem Statements & Scoping (All 7 Verified)
1. **`ThrProof.sound` (L477):** Satisfiable CNF admits no `ThrRes` refutation (`thm:thrres-sound`, L585–588).
2. **`lemma1_hole_elimination` (L1004):** Derives `A ≥ s - 1` from `A + ∑_i p_{i,j} ≥ s` in exact `(n + 1)(3n + 4)/2` lines (`2 * len = (n + 1) * (3 * n + 4)`), thresholds in `{s - 1, s}`, coefficients in `{0, 1}`.
3. **`hirsch_php_thrres_upper_bound` (L1293):** Full Part 1 for every `n ≥ 2`: explicit `ThrRes` refutation of `phpCNF n` with `2 * lines.length = 3n^3 + 7n^2 + 6n + 4`, `df = n + 1` (sharpening Prop 5.4(1)'s `2n + 1`), `AllCoeffsZeroOne`, and `unarySize ≤ lines.length * (2n^2 + 3n + 2)` ($O(n^5)$).
4. **`lemma2_restriction` (L2512):** For every `m ≥ 1` and `ρ : PartialMatching n m`, restricts any refutation `π` of `phpCNF n` to a refutation `π'` of `phpCNF m` with every line `0 ≥ 0` or `LineControlled` (`|S⁺(L')| ≤ |S⁺(L)| + 1`, `|H⁻(L')| ≤ |H⁻(L)| + 1` for some `L ∈ π` with `1 ≤ ρ.restrictThresh L`).
5. **`lemma3_exists_medium_line` (L2775):** For `m ≥ 10`, every refutation of `phpCNF m` has a line `L` with `1 ≤ L.thresh` and `m ≤ 5 * semComplexity m L < 2 * m`.
6. **`lemma3_structural` (L2831):** Cleared-denominator structural bound `m ≤ 5 * μ_m(L) < 2 * m` and `5 * |H⁻(L)| < m` implies `2 * m^2 ≤ 25 * |S⁺(L)|`.
7. **`part2_deterministic_heavy_line_survival` (L3018):** For `n ≥ 400` and any `ρ : PartialMatching n ((n + 1) / 2)`, every refutation `π` of `phpCNF n` has a heavy line `L` surviving `ρ` (`1 ≤ ρ.restrictThresh L`). Accurately scoped as the **deterministic structural core of Part 2** (Lemmas 2 & 3 + heavy-line survival), while Lemma 4 probabilistic concentration remains in `PROOF.md` (no overclaiming of full Part 2 in Lean).
- *Minor non-blocking docstring note:* The top-of-file overview comment references `thrRes_sound` (L21) and `lemma3_semantic_complexity` (L37), whereas the actual declaration names are `ThrProof.sound` and `lemma3_exists_medium_line`.

### 4.3 Trust-Boundary & Compilation Verification
- **Forbidden-token scan (`sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, `extern`, `opaque`, `set_option`):** `0` code hits (only one comment hit on L255: `/-- The source axiom \`0 ≥ 0\`. -/`).
- **Direct compilation:** `cd lean && lake env lean OpenMath/Hirsch261124548PhpThrRes.lean` exited `0` with zero warnings and zero errors.
- **Axiom verification (confirmed both directly and via an independent temporary import check, cleaned up immediately):** Every one of the 7 main theorems depends strictly on `[propext, Classical.choice, Quot.sound]`:
```text
'OpenMath.Hirsch261124548PhpThrRes.ThrProof.sound' depends on axioms: [propext, Classical.choice, Quot.sound]
'OpenMath.Hirsch261124548PhpThrRes.lemma1_hole_elimination' depends on axioms: [propext, Classical.choice, Quot.sound]
'OpenMath.Hirsch261124548PhpThrRes.hirsch_php_thrres_upper_bound' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
'OpenMath.Hirsch261124548PhpThrRes.lemma2_restriction' depends on axioms: [propext, Classical.choice, Quot.sound]
'OpenMath.Hirsch261124548PhpThrRes.lemma3_exists_medium_line' depends on axioms: [propext, Classical.choice, Quot.sound]
'OpenMath.Hirsch261124548PhpThrRes.lemma3_structural' depends on axioms: [propext, Classical.choice, Quot.sound]
'OpenMath.Hirsch261124548PhpThrRes.part2_deterministic_heavy_line_survival' depends on axioms: [propext,
 Classical.choice,
 Quot.sound]
```
