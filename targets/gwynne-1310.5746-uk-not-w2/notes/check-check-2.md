# Independent Gate 1 + Gate 2 Check (`check-2`) — `targets/gwynne-1310.5746-uk-not-w2/`

**Verdict: PASS** (`0` blockers, `3` tiny non-blocking nits `N1–N3`)

## 1. Gate 1 & Primary-Source Fidelity
- **Primary source checked (`tools/.arxiv_cache/eprint/1310.5746/main.tex`):**
  - Verified `def:nosim` (`L1830–1832`), `def:hthts` (`L1966`), `def:hardness` (`L2003`), `lem:charachd` (`L2015`), `def:UC` (`L2021`), `def:whd` (`L2066`), and §9.1 `con:UCWCnoaux`, `con:UCWCnoauxstr`, `con:UCWCnoauxstr2a`, `con:UCWCnoauxstr2b` (`L3000–3017`) verbatim against `TARGET.md` (`L1–53`).
  - Distinct from `#154 gwynne-1310.5746-w2-not-uck` (`\Wrefc_2 \not\subseteq \Urefc_k`, set inclusion) and `#169 gwynne-1310.5746-pc-not-uck` (`\Propc_k \nosim \Urefc_k`).
- **Local novelty checks:**
  - `python3 tools/isitsolved_watch.py query "UCWCnoaux"` (`counts={}`) and `query "UCWCnoauxstr2b"` (`counts={}`) clear.
  - `python3 tools/novelty_grep.py "UCWCnoaux"` (`0 lines across 0/2691 files`) clear.
  - Note: external Gate 2 specialist review (`@watch-2` / `@watch-6`) runs separately per board `#2703`.

## 2. Proof Audit (`PROOF.md L1–124`)
- **Construction (`L30–49`):** `F_d` has `M_d = 3 * 2^{d+1}` distinct complement-free clauses, `n(F_d) = M_d - 1`, max clause length `d + 2`; `2`-choice doping `H_d` has `n(H_d) = 9 * 2^{d+1} - 1`, `c(H_d) = 6 * 2^{d+1}`; `H_n^*` pads cleanly to `n(H_n^*) = n` in `O(n log n)` time (`M_d > (n+1)/6` for `n >= 35`, `d >= max(k,1)` for `n >= 18 * 2^{max(k,1)} - 1`).
- **Hereditary $\Wrefc_2$ (`Lemma 1` + `Corollary 1`, `L59–83`):** Every subset $S \subseteq F_d$ and partial assignment $\vp$ with $\vp * S \in \Usat$ satisfies $\bot \in \mathcal{C}_2(\vp * S)$, hence $H_n^* \in \Wrefc_2$ for all $n \ge 1$.
- **Lower bound (`Lemma 2`, `Lemma 3`, `Theorem 1`, `L91–124`):** Flexibility, minimal unsatisfiability ($F_d \in \Musat$), single-literal reduction to $F_{d-1}$, minimum unit-implicate support ($< M_d/2$), Support-Bounded Hardness Lemma ($\hardness(G'') \ge k+1$), positive-only $u_{j,b}$ prime-implicate property, and union-bound $\sigma$-selection yield $c(G_n) \ge 2^{M_d / 2^{\max(k,1)}} = 2^{\Omega_k(n)}$ for every equivalent $G_n \in \Urefc_k$.

### Non-Blocking Nits
- **`N1` (`PROOF.md L75–76` literal sign typo):** `L75–76` write `$A_1 \subseteq \{\overline{y}, \overline{t}\}$` and `$B_0 \cup \{\overline{t}\}$`, whereas in $G_{d-1}(\overline{y}, (t))$ the boundary literal $t$ occurs positively as `+t` (never `\overline{t}`), so $A_1 \subseteq \{\overline{y}, t\}$ and $A_0 \res_y A_1 \subseteq B_0 \cup \{t\}$ (still complement-free because $\alpha_{\mathcal{B}}$ falsifies both $B_0$ and $A_1 \setminus \{\overline{y}\}$).
- **`N2` (`PROOF.md L116` redundant extra variables):** Extending $\psi_W$ by $z \mapsto 0$ for any dummy variable $z \in \var(G_n) \setminus \var(H_n^*)$ immediately enforces $\var(G') \subseteq \var(H_d)$ even if $G_n \equiv H_n^*$ (`\primec_0(G_n) = \primec_0(H_n^*)`) includes redundant variables.
- **`N3` (`verify.py L13–14` docstring mismatch):** Docstring mentions `"positive-u prime-implicate monotonicity on H_1"`, whereas `Suite 3` checks `16` `sigma`-projections of `H_1` onto `F_1` (`L349–363`).

## 3. Blind Independent Verification (`notes/indep_check_check-2.py`)
Written and executed **before** opening `verify.py` (`606` lines, pure integer arithmetic + DPLL SAT solver + independent `rk_reduce` + `c2_closure`):
- Command: `/usr/bin/time -l env PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 .venv/bin/python -u targets/gwynne-1310.5746-uk-not-w2/notes/indep_check_check-2.py`
- Result: exit `0`, `INDEP_CHECK_2_GWYNNE_1310_UK_NOT_W2_PASS (2994 ms)`
  - `[Test 1]`: `F_1..F_4`, `H_1..H_4`, and `H_n^*` (`n = 1..44, 70, 71, 72, 100, 143`) dimensions, complement-freeness, and SAT check.
  - `[Test 2]`: Exhaustive `Lemma 1` on `G_1(t, [e1])` (`2239` valid boundary extensions across all `64` subsets), ALL `4096` subsets of `F_1` (`unsat=1`) + `600` LCG `(S, phi)` checks, `80` LCG checks on `F_2` (`39/80` UNSAT), and `60` adversarial `H_1` restrictions (`10/60` UNSAT) matching $\bot \in \mathcal{C}_2$ iff UNSAT.
  - `[Test 3]`: `F_1, F_2` minimal unsatisfiability; ALL `1586` subsets $|J| < 6$ of `F_1` implying no unit/empty clause; all `46` `(v, beta)` single-literal reductions `F_2 -> F_1`; exact `rk_2(F_1) != bot`, `rk_3(F_1) == bot`, `rk_3(F_2) != bot`; positive-only `u` derived implicates and `10` union-bound `sigma`-selections on `H_1` (`rk_1, rk_2 != bot`).
- Timing & RSS: `3.11 real` (`2.25 user`, `0.16 sys`), `21610496` B max RSS (`~20.6 MiB` < `300 MB`).
- AST audit: `{'floats': [], 'divs': [], 'fdivs': [], 'fcalls': [], 'rand': []}`.

## 4. Target Verifier Audit (`verify.py`)
Read in full (`391` lines) after `indep_check_check-2.py` passed:
- Command: `/usr/bin/time -l env PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 .venv/bin/python -u targets/gwynne-1310.5746-uk-not-w2/verify.py`
- Result: exit `0`, `ALL VERIFICATION SUITES PASS (elapsed_ms=12095)`
  - `Suite 0`: construction `d=1..4`, padding `n=1..120`, SAT, threshold bounds `PASS`.
  - `Suite 1`: all `4095` non-empty subsets of `F_1` + `F_2`/`F_3`/`H_1` sweeps `PASS (h1_unsat=250)`.
  - `Suite 2`: `MUS` `F_1..F_4` + exhaustive `1585` `F_1` non-empty `<6`-subsets unit-free + `150` `F_2` `11`-subsets `PASS`.
  - `Suite 3`: `ext_5(F_1)=789` (`rk1=False`), `ext_5(F_2)=3562` (`rk2=False`), `H_1` `16` `sigma`-projections `PASS`.
- Timing & RSS: `12.23 real` (`7.43 user`, `0.52 sys`), `28901376` B max RSS (`~27.6 MiB` < `300 MB`).
- AST audit: `{'floats': [], 'divs': [], 'fdivs': [], 'fcalls': [371], 'rand': []}` (`L371` is `isinstance(n.value, float)` inside `check_ast()`); `0` `__pycache__` directories.
