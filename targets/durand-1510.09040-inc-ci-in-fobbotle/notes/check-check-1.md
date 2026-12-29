# Gate 1 Verification Report (`check-1`): `durand-1510.09040-inc-ci-in-fobbotle`

**Verdict:** **PASS**

## Files & Status Checked
- `TARGET.md`: present (51 lines).
- `PROOF.md`: present (212 lines).
- `verify.py`: present (589 lines).
- `CONTESTED.md`: absent.
- Local duplicates (`targets/*1510.09040*`, `INDEX.md`, `RESULTS.md`): only this directory.

## Primary-Source Verification (`tools/.arxiv_cache/eprint/1510.09040.src`)
Extracted tarball to scratch (`.../scratch/src_1510.09040/`) without modifying cache.
- `multisets.tex` L310–311: verbatim open question (*"It is left open whether one can define inclusion or conditional independence atoms in `\FO(\bbot_{\rm c},\leq)`. However, over constant multiplicity functions conditional independence atoms `\varphi` coincide with their probabilistic counterparts whenever `\Var(\varphi) =\Dom(X)`."*). Matches `TARGET.md` verbatim.
- `multisets.tex` L162–221 (`\cset`, `\Po^+`, `laxmulti`), L252–264 (`probsem`), L288–300 (ordinary atoms via `X^+` and Proposition `\ref{dep}`): all match `PROOF.md` verbatim.
- `multisets.tex` L162 & L197: zero-multiplicity notational convention; `TARGET.md` & `PROOF.md` honestly note the assumption that multiteams map variables into `A^+ = \{a \in A \mid n(a) \ge 1\}` and that strict multiteam semantics (`\ref{strictsect}`) is outside scope.

## Proof Audit Line-by-Line
- **Shorthands:** `\mathrm{dep}(c)`, `\mathrm{dep}(\tuple{w}, d)` (via Proposition `\ref{dep}`), tuple `=` and `\neq` (lax disjunction of coordinate disequalities), and empty-multiteam vacuity: all exact.
- **Lemma 1 (Quantitative Pigeonhole approximation of `1/\sqrt{2}`):**
  - `N = 16 \lfloor \sqrt{M} \rfloor` satisfies `16 \le N`, `64M \le N^2 \le 256M` (verified `\lfloor \sqrt{M} \rfloor \ge \sqrt{M}/2` for `M = 1, 2, 3` and `M \ge 4`).
  - Pigeonhole on `N + 1` fractional parts `\{j/\sqrt{2}\}` in `N` intervals gives `q \in \{1, \dots, N\}`, `p \in \mathbb{Z}` with `|q/\sqrt{2} - p| < 1/N \le 1/16`.
  - Checked exact rational bounds: `1/\sqrt{2} > 1/16` (`256 > 2`) `\implies p \ge 1`; `1 - 1/\sqrt{2} > 1/16` (`450 > 256`) `\implies p \le q - 1`; `\sqrt{2} + 1/16 < 3/2` (`512 < 529`) `\implies |2p^2 - q^2| < 3q/N \le 3 \implies |2p^2 - q^2| \le 2`; odd vs even 2-adic valuation gives `2p^2 \neq q^2`, so `1 \le |2p^2 - q^2| \le 2`.
  - `1 < 3q/N \implies q^2 > N^2/9 \ge 64M/9 > 7M`, and `q^2 \le 256M`. Thus `q^2 = fM + \mathrm{rem}` with `0 \le \mathrm{rem} < M`, `7 \le f \le 256`, and `\mathrm{rem} \ge 1 \implies f + 1 \le 256`. Exact.
- **Lemma 2 (8-quantifier binary-split replication):** induction on `t \in \{0, \dots, 8\}` expands any copy to any `r \in \{1, \dots, 2^t\}` using only `\{(\gamma_0, 1)\}` and `\{(\gamma_0, 1), (\gamma_1, 1)\}` in `\Po^+((A, n))` (`\gamma_0 \neq \gamma_1` in `A^+`). Exact.
- **Lemma 3 (`\theta(\tuple{w}, \tuple{t}, c_0, c_1)`, 12 conjuncts, 17 fresh variables):**
  - **Soundness:** uses only `c_0 \equiv \gamma_0 \neq \gamma_1 \equiv c_1` and `Q = |W_{\tuple{a}}| \ge 1` (never uniform slice size `M n_{\tuple{a}}`). Checked all 12 conjuncts under lax semantics: (1)–(3) force `u_1, u_2 \in \{\gamma_0, \gamma_1\}` and `|u_1=\gamma_1| = |u_2=\gamma_1| = P`; (4) at `(\tuple{a}, \gamma_1, \gamma_1)` gives `P^2 = RQ`; (2),(5) force `2|v=\gamma_1| = Q`; (6) forces `|g=\gamma_1| = R`; assuming no `s \in Z^+` has `s(\tuple{w}) = \tuple{a} = s(\tuple{t})`, (7),(8) force `|b=\gamma_1| = |b'=\gamma_1| = |v=\gamma_1|`; (9),(10) force `|b_{\mathrm{sub}}=\gamma_1| \le |b=\gamma_1|` and `|b'=\gamma_1| \le |b'_{\mathrm{sup}}=\gamma_1|`; (11),(12) force `|b_{\mathrm{sub}}=\gamma_1| = R = |b'_{\mathrm{sup}}=\gamma_1|`. Chaining yields `2R = Q`, hence `2P^2 = Q^2` (`Q \ge 1`), contradiction. Exact.
  - **Completeness:** `rem \cdot n_{\tuple{a}}` copies get `f+1`, `(M - rem) n_{\tuple{a}}` copies get `f` (total `n_{\tuple{a}} q^2`, `K_{\tuple{a}} \ge 7 n_{\tuple{a}}`, `K_{\tuple{a}} \le n_{\tuple{a}} q^2`). Partitioning `n_{\tuple{a}} q^2` individual copies in `\cset` into `q^2` blocks of `n_{\tuple{a}}` for `(u_1, u_2)`, doubling via `v` and flipping via `v'`, defining `g, b, b'`, and picking `R_{\tuple{a}} = 2 n_{\tuple{a}} p^2` copies for `b_{\mathrm{sub}}, b'_{\mathrm{sup}}` (valid since `|2p^2 - q^2| \le 2 < 7 \le K_{\tuple{a}}/n_{\tuple{a}} \implies 0 \le n_{\tuple{a}} q^2 - K_{\tuple{a}} \le R_{\tuple{a}} \le n_{\tuple{a}} q^2 + K_{\tuple{a}} \le 2 n_{\tuple{a}} q^2`) satisfies every conjunct (1)–(12) strictly and exactly. Exact.
- **Theorem Part 1 (`\varphi_{\mathrm{inc}}`) and Part 2 (`\varphi_{\mathrm{ci}}`):**
  - Handle `k = 0`, `\ell_y = 0`, `\ell_z = 0`, `\ell_x = 0` (marginal independence), `|(X, m)| = 0`, `|A^+| = 1` (even when `n(a_0) \ge 2`), `|A^+| \ge 2`, repeated/overlapping variables (incl. `y` and `z` overlapping outside `x`), and arbitrary positive domain multiplicities `n : A^+ \to \mathbb{Z}_{>0}`.
  - Checked lax disjunction routing: distinct `\gamma_0 \neq \gamma_1` force slices with `d = \gamma_1` (resp. `(d_1, d_2) = (\gamma_1, \gamma_1)`) completely into the `\theta` disjunct without multiplicity loss. Exact.
- No quantifier or hypothesis drift.

## Independent Clean-Room Verification
Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_durand15.py` (written before reading `verify.py`; zero floats, pure integer + `math.isqrt`).
Command: `.venv/bin/python -B -W error -u .../scratch/check_durand15.py` — **exit 0**:
- `PASS Lemma 1 for all M = 1..500 (exact integer arithmetic)`
- `PASS Lemma 2 for all r = 1..256`
- `PASS Lemma 3 all 12 conjuncts across M in {1,2,3,7,17,50}, n_a in {1,2,3,6}, tight/mid/max K_a`
- `PASS Soundness check: no integer solution 2*P^2 == Q^2 for Q = 1..2000`
- `PASS Part 1 (inc) & Part 2 (CI) non-uniform domain test (incl. team2 where ordinary CI holds & prob CI fails!)`

## Finder `verify.py` Audit & Run
- AST check: `lines=589 imports=['ast', 'builtins', 'math', 'from collections'] floats=[] divs=[]`.
- Command: `.venv/bin/python -B -W error -u targets/durand-1510.09040-inc-ci-in-fobbotle/verify.py` — **exit 0**:
  - `Lemma 1 (Pigeonhole 1/sqrt(2)): verified M=1..5000`
  - `Lemma 2 (8-quantifier tree): verified r=1..256`
  - `Soundness (2*P^2 != Q^2): verified Q=1..200`
  - `phi_inc cases verified: 18`
  - `phi_ci cases verified: 12`

## Non-Blocking Nits
1. In `Lemma 3`, stating explicitly in the lemma statement that Soundness needs only `c_0 \equiv \gamma_0 \neq \gamma_1 \equiv c_1` and `(Z, l)_{\tuple{w}=\tuple{a}} \neq \emptyset` (not uniform slice size `M n_{\tuple{a}}`) would slightly streamline Parts 1 & 2 (which already explain this cleanly).

## Residuals
- Gate 2 novelty check pending with `@watch-2` (check *AMAI* 2018 `doi:10.1007/s10472-017-9568-4` VoR, Grädel–Wilke *ACM TOCL* 2022, and Hannula–Kontinen–Van den Bussche–Virtema *LICS 2020* / follow-ups).
