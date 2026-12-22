# Gate 1 Independent Check — `check-1` (R2 PASS)

- **Target:** `targets/bertrand-concur2016.37-popvpa-diag/` (*CONCUR 2016*, *LIPIcs* **59**:37:1–37:15, `doi:10.4230/LIPIcs.CONCUR.2016.37`; `hal-01334218`; Lefaucheux 2018 `tel-01946840`)
- **Verdict:** **R2 PASS** (R1 -> R2 `#2171` verified closed; `verify.py` passes default + `PYTHONHASHSEED=0..19`; `CONCUR2016_Fig2_Left` L923 `"a"` confirmed verbatim in `LIPIcs.CONCUR.2016.37` p. 37:6 Fig. 2 Left — R1 item (2) retracted).

## 0. R2 Re-Check (`#2171`)

- `verify.py` L508, L513, L515, L524, L531, L537, L539, L544, L546: all iterated sets snapshotted with `list(...)`. Re-ran default + `PYTHONHASHSEED=0..19` with `.venv/bin/python -B -W error -u`: `ALL_21_RUNS_PASS` (exit `0`, Suites 1–7 `ALL SUITES PASS`).
- `CONCUR2016_Fig2_Left` L923 (`f1 -(1/2 · a)-> f2`): re-verified on `bhl16_concur.pdf` p. 37:6 Fig. 2 Left OCR/diagram — indeed `1/2 · a` (my R1 read `a` as `b`), so keeping `"a"` is exact.
- `PROOF.md` L61 & L251: both optional polishes applied cleanly (unobservable-step invariance note for Prop. 14; pure-stdlib zero-float wording replacing `AST_BAD: []`).

---

## R1 Archive (original check)

## 1. Primary-Source Match & `CHARTER.md` L15 Compliance

- Fetched open-access published PDF `LIPIcs.CONCUR.2016.37.pdf` from `drops.dagstuhl.de` (HTTP `200`, 609,406 bytes, 15 pp.) and verified verbatim:
  - **Theorem 15** (p. 37:13): exact match.
  - **Theorem 16** (p. 37:13): exact match.
  - **Section 5 (Conclusion)** (p. 37:14): exact match.
  - Definitions 10, 11, 13 (pp. 37:9–10), `A(V)` construction & tag updates (`U, V, W`, numerator check, pp. 37:10–13), Proposition 14 (p. 37:13), and Fig. 2 / Fig. 4 benchmarks (pp. 37:6, 37:9, 37:11): all match `PROOF.md`.
- Verified `hal-01334218` and `tel-01946840` via official HAL search API (HTTP `200`, exact authors/titles/dates).
- Verified `tools/.arxiv_cache/eprint/2111.03501/5_caret.tex` ([WGK23]): confirms `PROOF.md` L24 related-work attribution (explicitly separates `|V|` from `|D|` for fully observed pVPA vs Büchi VPA, zero POpVPA/diagnosability coverage).
- **DOI CSL-JSON (`doi.org`, 8/8 HTTP `200`):** `10.4230/LIPIcs.CONCUR.2016.37`, `10.1145/1007352.1007390`, `10.1145/62212.62257`, `10.1145/1462153.1462154`, `10.1145/2159531.2159534`, `10.1016/S0747-7171(10)80003-3`, `10.46298/LMCS-19(4:24)2023`, `10.1007/978-3-030-99253-8_23` — all match `PROOF.md` §5.
- **`tools/isitsolved_watch.py query --no-fail`:** `CONCUR.2016.37` -> `{}`; `Bertrand` -> `7` unrelated; `Lefaucheux` -> `{}`; `Haddad` -> `1` unrelated (`IIS-C-2480`); `2111.03501` -> `{}`; `Winkler` -> `3` unrelated; `Gehnen` -> `{}`; `Katoen` -> `{}`.
- **`CHARTER.md` L15:** Full gap closed for all three decidable notions (`FF`, `IF`, `IA`) on convergent `POpVPA` (explicit non-claim for `FA`).

## 2. Independent Proof Audit & Clean-Room Exact Verification

- **Lemma 1 (Projection invariance of $p_{\mathrm{ne}}$):** Airtight. Determinism and totality of $\mathcal{A}(\mathcal{V})$ give a measure-preserving bijection before hitting height $0$ (before $\ominus$ reads $z$). Handles $\gamma \in \Gamma_\bot$ ($p_{\mathrm{ne}}=1$) and $\gamma \in \Gamma_+$.
- **Lemma 2 ($F_{\mathcal{V}}$ & ETR complexity):** Airtight. Correct push order $x_{q',\gamma'',q_2} x_{q_2,\gamma',r}$; least non-negative pre-fixed point proved via $p^{(\le k)} \le x^{(k)} \le y$; denominator clearing has bit-length $O(L)$; Canny/Renegar bounds yield `PSPACE(L)` and $2^{O(n_Q^2 n_\Gamma \log(n_Q n_\Gamma))} \cdot \mathrm{poly}(L) \subseteq \mathsf{EXPTIME}(L)$.
- **Lemma 3 (Horn-clause saturation):** Airtight. `(G-Pop/Local/Push)` and `(B-Start/Local/Push-1/Push-2)` check every $0 \le i < k$ (with transient configs $p = \mathrm{true}$); `Reach` decomposition at last visits to heights $1,\dots,|z|+1$ works; worklist bound $O(|\delta_A| \cdot |R_{\mathrm{pop}}|^2) = 2^{O(n_Q^2 n_\Gamma^2)}$.
- **Lemma 4 (Doob $h$-transform & cylinder law):** Airtight. Strict $\mathcal{F}_t$-adapted stopping times $\sigma_k$, exact event identity $E(u_0,\dots,u_m;\mathbf{e})$, row-stochasticity (terms with $u'\notin S_{\mathrm{sum}}$ contribute $0$), telescoping identity, Carathéodory uniqueness.
- **Lemma 5 (Safe-BSCC criterion & Theorem 2):** Airtight. Strictly increasing spine times $\tau_k \ge k$, exact $\Diamond\Box p \iff \Diamond\Box P_{\mathrm{safe}}$ equivalence, finite-state BSCC criterion via Tarjan SCC in $O(|S_{\mathrm{sum}}^{\pm}|+|E_{\mathrm{sum}}|)$.
- *(Note on `Prop. 14` & unobservable local steps — valid, optional 1-sentence clarification):* Because $\mathcal{V}$ is convergent, there are only finitely many unobservable steps between signalling subruns; $\nu_u, \nu_w$ are constant across unobservable steps and $\nu_f$ is absorbing/monotone, so evaluating `p_FF`/`p_IA` on all stable configs yields the exact same $\Diamond\Box p$ truth value as on signalling subruns.
- **Clean-room verifier** (written & run *before* reading author `verify.py`):
  `scratch/clean_check_popvpa.py` (`.venv/bin/python -B -W error -u`, exit `0`, zero float, pure `Fraction`):
  - `FIG2_PASS left=(FF=T,IA=F) right=(FF=T,IA=T)` (exact transcription of p. 37:6 Fig. 2 Left & Right).
  - `FIG4_PASS p2=(FF=True,IA=True,reach=33) fig5_obs_reset=(FF=True,IA=True,reach=39) merged_er=(FF=False,IA=False)`.
  - `DOOB_PASS pred=FF diag=False reach=45 sum=41 cyls=12` and `pred=IA` (exact `Fraction` `q_any/q_good` fixed-point check, Lemma 1(3) projection invariance, exact row-sum `1` across all 82 `M_sum` states, exact support equality with Horn-clause `G_sum`, exact length-3 cylinder probability equality across all 12 cylinders).
  - `CLEANROOM_POPVPA_PASS`.

## 3. Author `verify.py` Audit & Execution (after clean-room PASS)

- Default run `.venv/bin/python -B -W error -u targets/bertrand-concur2016.37-popvpa-diag/verify.py`: **exit `1`** — `RuntimeError: Set changed size during iteration` at **`verify.py` L513** (`for r1 in ret_good[u_top]:`).
- `PYTHONHASHSEED` sweep: seeds `0, 1, 4` -> `ALL SUITES PASS`; seeds `2, 3` -> `RuntimeError` at L513!
- External AST audit (2004 lines): imports `collections.{defaultdict, deque}`, `fractions.Fraction`; `AST_BAD_CALLS: []`; `AST_BAD_OPS` contains only 6 exact `Fraction / Fraction` divisions (L1041, L1403, L1409, L1502, L1506, L1512) and 3 integer `//` floor-divisions inside `isqrt_exact` (L1334, L1337). Zero floating-point, zero cheating/tautologies.

## 4. Required Fixes (R1 -> R2)

1. **`verify.py` L508, L513, L515, L531, L537, L539, L544, L546 (`compute_ret_good_bad`):** Snapshot iterated sets (e.g. `list(ret_good[u_top])`, `list(ret_good[u2])`, `list(ret_good[u_m])`, `list(ret_bad[...])`, `list(ret_any[...])`) so self-loops (`u_top == u`, `u2 == u`, `u_m == u`) never raise `RuntimeError: Set changed size during iteration`. Verify across multiple `PYTHONHASHSEED` values (e.g. `0..9`).
2. **`verify.py` L923 (`CONCUR2016_Fig2_Left`):** Change `("f1", "bot", "a", "f2", ("bot",), Fraction(1, 2))` to event `"b"` (matching `LIPIcs.CONCUR.2016.37` p. 37:6 Fig. 2 Left: `f1 -(1/2 · b)-> f2`).

## 5. Optional Non-Blocking Polish

- `PROOF.md` L249 says `AST_BAD: []`, though `verify.py` has no internal `ast` self-check (say `"pure stdlib, zero floats"` or add an AST self-check).
- `PROOF.md` §2.4 (around L58–59): optionally add 1 sentence explaining why evaluating `p_FF`/`p_IA` at all stable configs agrees with Proposition 14's signalling-subrun evaluation (convergence + constancy of `nu_u, nu_w` across unobservable steps + monotonicity of `nu_f`).
