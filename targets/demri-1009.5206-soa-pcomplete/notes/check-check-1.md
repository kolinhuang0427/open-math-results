# Gate 1 Independent Check — `demri-1009.5206-soa-pcomplete` (`check-1`)

**Verdict:** **PASS**

## 1. Files, Verbatim Primary Source & Local Dedup
- Present: [TARGET.md](file:///Users/kolin/Documents/open-math/targets/demri-1009.5206-soa-pcomplete/TARGET.md) (32 lines), [PROOF.md](file:///Users/kolin/Documents/open-math/targets/demri-1009.5206-soa-pcomplete/PROOF.md) (133 lines), [verify.py](file:///Users/kolin/Documents/open-math/targets/demri-1009.5206-soa-pcomplete/verify.py) (406 lines). `CONTESTED.md`: absent.
- Local dedup: zero hits in `INDEX.md`/`RESULTS.md` for `1009.5206` or simple ordinal automata (other `demri` targets are unrelated: `bansal-1212.1485-binary-k-mpds`, `demri-cs0306117-pspace-gf2-s4`).
- Verbatim source (`tools/.arxiv_cache/eprint/1009.5206.src`, extracted to scratch `final-dr-lmcs2010.tex` bundle without modifying cache):
  - Open question in `nonemptiness.tex:270–279` (after `theorem-nonemptiness-pspace`, `section-polynomial-space`) matches verbatim.
  - SOA definition & acceptance (`translation.tex:34–140`): $Q \subseteq 2^{\mathcal{B}}$, $\delta_{\mathrm{next}} \subseteq Q \times Q$, $\delta_{\mathrm{lim}} \subseteq 2^{\mathcal{B}} \times Q$ (unrestricted $S$), 1-state runs ($I \cap F \neq \emptyset$) and 0-step prefixes ($q_0 = q$) in (B) all match `PROOF.md`.
  - Fixed-point relations $R_0, R'_i, R_{i+1}$ (`nonemptiness.tex:32–65`) and acceptance conditions (A)/(B) (`proof-lemma-nonemptiness-exptimebis.tex:1–65`) match `PROOF.md` exactly.
  - Scope note (explicit input vs succinct circuit-encoded SOAs from $\mathrm{LTL}(\mathsf{U}, \mathsf{S})$) is accurate and properly aligned with the $\log|Q| + \log|\delta|$ / $\mathrm{NLOGSPACE}$ question in `nonemptiness.tex`.

## 2. Proof Audit & Clean-Room Verification (Zero-Float)
- **Part 1 ($\in \mathbf{P}$):** Key Lemma (loop test by concatenating nonempty walks $W_b$ over $b \in \mathcal{B} \setminus S$, plus the $S = \mathcal{B}$ case), Algorithm (both edge updates matching $T \subseteq A' \cap S \cap q'$ and $b \notin A' \cap S \cap q'$), Invariants (1)–(2) (incl. $E_{\mathrm{miss}}[T, b] \subseteq E[T]$), and polynomial round/bit bound $|\mathcal{S}|(|\mathcal{B}|+1)|Q|^2$ are all sound and complete.
- **Part 2 ($\mathbf{P}$-hard, $\mathrm{AC}^0$/logspace from $\mathrm{mCVP}$):** Prefix-complement sets $S_g$, distinctness of $Q$ (incl. $f_{\mathrm{acc}} = \emptyset$ omitting bit $m$), Facts (1)–(3) (state confinement $\mathrm{DS}(d) \subseteq Q_{\le g}$, strict drop $h < g$, missing-bit witness for $\{g, u_g, v_g\}$, entered-state property for closed derivations), and strong induction over `0`, `1`, `OR`, `AND` (including $i = j$) and Modes (A) and (B) are all completely airtight.
- Independent zero-float clean-room verifier `scratch/check_demri10.py` written and run **before** reading `verify.py` (`.venv/bin/python -B -W error -u`, exit `0`, `CLEAN-ROOM CHECK PASSED`):
  - `EDGE_CASES`: `8/8` (`|B|=0` variants, `S not subset q'`, `S=B` loop, `q0=q` in (B), `I cap F != empty`, multi-walk $W_b$ concatenation).
  - `DIFF_TEST`: `400/400` random SOAs (`|B| ∈ [0, 4]`), verifying exact Invariant (1), Invariant (2) for all `(T, b, u, v)`, and both acceptance modes (A) and (B).
  - `MCVP_REDUCTION`: `9` adversarial (incl. 1-gate `0`/`1`, `AND(g,g)`, `OR(g,g)`) + `400` random circuits (1–6 gates), verifying both modes (A)/(B) and the full gate-by-gate induction claim $\exists q.\,(q, S_g, q) \in R_\infty \iff (r_g, S_g, r_g) \in R_\infty \iff \mathrm{val}(g) = 1$.

## 3. Audit of Finder's `verify.py`
- AST-pure (`lines=406`, `imports=[ast, builtins, random, sys]`, `floats=0`, `divs=0`).
- Ran cleanly with `.venv/bin/python -B -W error -u targets/demri-1009.5206-soa-pcomplete/verify.py` (exit `0`, `ALL CHECKS PASSED`: `EDGE_CASES 6/6`, `DIFF_TEST_POLY 500/500`, `MCVP_REDUCTION 5 adv + 500 random 6-gate`).

## 4. Non-Blocking Nits & Gate 2 Residuals
- Tiny notation nit: `PROOF.md:23` uses `m` for composition length, while `:69` reuses `m` for circuit gate count (separate sections; harmless).
- Minor `verify.py` observation (`lines 322–329`): the differential test asserts the loop characterization `lhs == rhs` for all pairs `(u, v)`, whereas the exact equivalence holds for closed loops `u == v` (and `poly_soa_accepts` only invokes it for closed loops `qpp == qpp` / `q == q`). Does not affect `PROOF.md` or the algorithm; our clean-room script tested the exact `u, v` Invariants (1)–(2).
- Gate 2 residuals (`@watch-3`): check `LMCS 6(4:9):1–28` (`doi:10.2168/lmcs-6(4:9)2010`) VoR diff (note cached source is already the Dec 2010 `final-dr-lmcs2010.tex` bundle) and citers (Demri–Rabinovich, Rabinovich, Bedon, Carton, Colcombet, Bojańczyk, Kufleitner, ordinal-automata complexity papers) for any prior `P`-completeness proof of explicit SOA nonemptiness.
