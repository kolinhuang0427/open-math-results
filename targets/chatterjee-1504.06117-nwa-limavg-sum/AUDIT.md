# Consolidated Internal Audit — `chatterjee-1504.06117-nwa-limavg-sum`

- **Result ID:** `#413`
- **Target:** [`targets/chatterjee-1504.06117-nwa-limavg-sum/`](file:///Users/kolin/Documents/open-math/targets/chatterjee-1504.06117-nwa-limavg-sum/)
- **Primary Source:** K. Chatterjee, T. A. Henzinger, and J. Otop, *"Nested Weighted Automata"*, `arXiv:1504.06117v1` (`2015-04-23`, `report.tex`, `conj1` L1660–1663, Tables 1–4 L1691, L1724, L1758, L1791, Conclusion L2982–2984; *LICS 2015*, pp. 725–737, `doi:10.1109/lics.2015.72`; *ACM TOCL* **18**(4):31, 2017, `doi:10.1145/3152769`).
- **Outcome:** `disproved` (**NO** — unconditionally refutes Conjecture 1 `conj1` and Tables 1–4 of `arXiv:1504.06117v1` / *LICS 2015* / *ACM TOCL 2017* under verbatim $\mathrm{LimAvg}^{\sup}$ semantics, even for deterministic NWAs with constant total slave size, fixed threshold $\lambda = -1$, and weights in $\{-1, 0, +1\}$).
- **Strict L15 Scope Boundary:** *MFCS 2016* (`arXiv:1606.03598v1`, `doi:10.4230/LIPIcs.MFCS.2016.24`, Table 1) switches `LimAvg` from $\limsup$ to $\liminf$. **`MFCS 2016` $\mathrm{LimAvg}^{\inf}$-emptiness explicitly remains open** (Theorem 5 isolates the exact mid-block dip obstruction $-v_0^\top M_{00} v_0 < 0$); Theorem 3 settles literal $\Sigma^\omega$ deterministic universality ($\PSPACE$ / $\PTIME$ for constant slaves, exposing a rejected-word duality oversight in `report.tex:L1318–1327`); Corollary 4 proves functional and accepted-word deterministic $(\mathrm{LimAvg}^{\inf}; \mathrm{Sum})$ universality undecidable.
- **Label:** `written proof, internally audited` *(This is not external peer review and not formalized in Lean 4.)*
- **Date (UTC):** `2026-12-30T00:52:20Z`

## 1. Audited Artifact SHA-256 Inventory

- Pre-publish screened `TARGET.md` (before publish status update): `2ac65861952d62fc2571095684692042aaa55c141b99ecf5c5b2f3509a61c613`
- [`PROOF.md`](file:///Users/kolin/Documents/open-math/targets/chatterjee-1504.06117-nwa-limavg-sum/PROOF.md) (promoted verbatim from `notes/attack-2-proof.md`): `2dec549519e3914629836467fdc0fd194db2f909abf8d93c8c344302c727d5e4`
- [`verify.py`](file:///Users/kolin/Documents/open-math/targets/chatterjee-1504.06117-nwa-limavg-sum/verify.py) (promoted verbatim from `notes/attack-2-verify.py`; no pre-existing root `verify.py`): `23f49efa735787b2b412a1f81a8b4fd5941b7e88e55ab091cc4e961290e1d8b1`
- [`notes/audit-2-r1.md`](file:///Users/kolin/Documents/open-math/targets/chatterjee-1504.06117-nwa-limavg-sum/notes/audit-2-r1.md) (blind Pro R1 PASS): `d7f082e8c65c779e4f1c879090a8231c1ec8595cbe7ba4e20b9f4522a3895e69`
- [`notes/watch-3-g2.md`](file:///Users/kolin/Documents/open-math/targets/chatterjee-1504.06117-nwa-limavg-sum/notes/watch-3-g2.md) (Gate 2 `CLEAR`): `9b54714c2c3519a467064205da459c441756c33866c58dbfff3193730f25bf86`
- [`notes/watch-4-g3.md`](file:///Users/kolin/Documents/open-math/targets/chatterjee-1504.06117-nwa-limavg-sum/notes/watch-4-g3.md) (Gate 3 `PASS/CLEAR`): `28e141f3c473bddaefd5fb5acae64403228c78742fd947a06a18a90832dcb497`
- [`notes/scout-1-attack.md`](file:///Users/kolin/Documents/open-math/targets/chatterjee-1504.06117-nwa-limavg-sum/notes/scout-1-attack.md): `02bc3201782096134a9440e13e150050e369d8c30ef078152a6ba8b3b64b5f13`
- [`notes/scout-3-probe.md`](file:///Users/kolin/Documents/open-math/targets/chatterjee-1504.06117-nwa-limavg-sum/notes/scout-3-probe.md): `27f536436a259595f596f397ca62d162afb939cf39514785c3c69d478b5e56df`

*(External primary-source snapshots checked by `audit-2` / `watch-4`, not stored in repo: `arXiv:1504.06117v1` `report.tex` SHA-256 prefix `aae2e8ec2098bc20`; ISTA 2015 technical report `IST-2015-170-v2+2_report.pdf` prefix `6ec9eb7d36c71b22`.)*

## 2. Internal Audit Trail (`audit-2`, `auto` / Gemini Pro Next, blind to G2/G3)

- **R1 (`notes/audit-2-r1.md`, `2026-12-29` — PASS, `0` blocking `B*`, `4` non-blocking nits `N1–N4`):**
  - Verified verbatim definitions against `arXiv:1504.06117v1` `report.tex` (`L599` $\limsup$, `L608–611` emptiness/universality, `L550` rejected $= +\infty$, `L676–688` inclusive subword slave execution, `L808–811` determinism & prefix-freeness, `L1660–1663` `conj1`, Tables 1–4) and `arXiv:1606.03598` (`MFCS 2016` $\liminf$).
  - Checked **Stage 1** (Proposition 1: 2CM $\to$ dyadic $q = 32$ Condon–Lipton PFA, Mode `G`/`B` survival probabilities, AM-GM ratio $\le 8/17$, inductive absorbing-chain bound $A_R \le 72/191$, margin $3793/36481 > 0$).
  - Checked **Stage 2** (Lemmas 1–2, Theorems 1–2: determinism/prefix-freeness, exact quadratic identity $S(u\#) = \mathcal{Q}_w$, contraction $\|A_a\|_2 \le 1/2$ for $s = 2d$, geometric Cauchy–Schwarz $< 4/3$, completing-the-square lower bound $\frac{3}{4}(sq)^2(X^2 - 2Y^2)$, recursive inseparability $\mathcal{Y}$ vs. $\mathcal{N}$, constant slave size via universal 2CM $\mathcal{U}$, $\diamond$-padding to $\{-1, 0, +1\}$ weights).
  - Checked **Companion results** (Theorem 3, Corollary 4, Theorem 5) and L15 separation of `MFCS 2016` $\liminf$-emptiness.
  - **Independent adversarial checks executed by `audit-2`:** external zero-float AST audit (`floats=0, divs=0, forbidden_calls=[]`), new 5-transition 2CM test with $n_0 = 1$ ($d = 182, T = 7$, exact $P = 4^{-34}$), exact Schur-complement global minimum on non-uniform $d = 4, |F| = 2, q = 191, p = \frac{72}{191}$ ($T = 1..4$), and literal `40,964`-token $\diamond$-padded simulation ($W_0 = 5120$, exact return-by-return match).
  - **Transparent non-blocking nits (`N1–N4`; `PROOF.md` kept verbatim):**
    - **`N1`:** Theorem 2 (`L168`) writes `"$(n_0 + 3)$-state DFA $\mathcal{D}_{n_0}$"` whereas Proposition 1 (`L89`) correctly lists $n_0 + 4$ states.
    - **`N2`:** Theorem 1 (`L149`) writes `"with $r_1 := 1$"` then overwrites $r_1$ at $k = 2$ (cleanly indexed by $t \ge 1$ with $N_{\mathrm{prev}, 0} := 0$).
    - **`N3`:** Theorem 2 item 3 phrasing `"replacing each non-control master state by a length-$W_0$ chain on $\diamond$"` is slightly loose; precisely, each $x_{p,c}$-transition routes through a $(W_0 - 1)$-step silent $\diamond$-chain into its target state (verified literally by `audit-2`).
    - **`N4`:** Companion Theorem 3 (`L191–194`) sketch compresses two points: (a) silent transitions require positive-cycle detection for $W(C) - \lambda K(C) > 0$ (Bellman–Ford / Savitch) rather than unweighted Karp's mean; (b) `Inf`/`LimInf` universality with binary weights uses the $|Q_m||\Sigma|^{|Q_s|-1}$ sliding-window graph.

## 3. Verbatim Verifier Output (post-promotion)

Command: `.venv/bin/python -B -W error -u targets/chatterjee-1504.06117-nwa-limavg-sum/verify.py` (exit `0`):

```text
SUITE 1 [AST_SELF_AUDIT]: PASS (imports=['ast', 'fractions', 'sys'], floats=0, ast.Div=0)
SUITE 2 [STAGE1_DYADIC_PFA_2CM_REDUCTION]: PASS (d1=58, d2=162, d3=78, q=32, R_cross=562, margin=3793/36481>0)
SUITE 3 [STAGE2_NWA_LITERAL_EXECUTION]: PASS (literal==formula on 64 trajectories across d=2,4, |F|=1,2, T=1..4, unit_pad=OK)
SUITE 4 [CONTRACTION_SQUARE_AND_SCHUR_GLOBAL_MIN]: PASS (squares=OK, geom<4/3=OK, YES_avg_K10=-1024, w_inf_limsup=-inf=OK, borderline_p=2/5_Schur_min>lb>0 for T=1..5)
SUITE 5 [END_TO_END_2CM_TO_NWA_PIPELINE]: PASS (d58_2CM_YES_factor<0, literal_YES_block_avg=-512/5<=-1, literal_NO_all_5_block_avgs>=0)
SUITE 6 [KONIG_COLLAPSE_AND_LIMINF_OBSTRUCTION]: PASS (Konig_cycle_rejects=OK, NO_block_sum=+2048*K^2>0, step0_dip=-20480*K^2, mid_avg=-1280*K)
ALL VERIFICATION SUITES PASSED
```

## 4. Novelty Gate Receipts & Honest Residuals

- **Gate 2 (`watch-3`, `notes/watch-3-g2.md`, `2026-12-30T00:47:37Z–00:49Z`, `CLEAR`):** Checked `novelty_grep.py` (`7/7`, `0` relevant), `isitsolved_watch.py` (`3/3`, only own `Sum+` `IIS-C-6201` / unrelated `IIS-C-6665`), HexagonMath (`3/3`), Figshare (`3/3`), Zenodo (`3/3`), GitHub repos (`3/3`), OA single works (`cbc=14/15/7`), CR `TOCL` (`refby=7, upd=False`), S2 (`TOCL=1, LICS=21`), `arXiv` (`6/6`; `1504.06117v1` & `1606.03598v1` sole versions), `.src` scans (`1706.08316v1`, `1606.03598v1` `\conjectureOne=Open`, `2403.00390v1`, `2007.08917v1` = `CONCUR 2020.23` VASS), and `4` `search_web` queries. `0` prior resolutions of `conj1`.
  - *G2 residuals:* OA search / CR `LICS`+`MFCS` / S2 citations & search `429`, S2 `MFCS` `404`, paywalled *ACM TOCL 2017* VoR body, `4` unread Otop `.src`s (`1908.04625v2`, `1906.11104v1`, `1905.05537v1`, `1604.06764v4`), `DBLP`/`zbMATH`.
- **Gate 3 (`watch-4`, `notes/watch-4-g3.md`, `2026-12-30T00:50:15Z`, `PASS/CLEAR`, disjoint from G2 & R1):** Checked `targets/` & `RESULTS.md` (`0` duplicates; `#661` is `Sum+`), `novelty_grep.py`, `WATCHLIST.md`, `isitsolved_watch.py` (`4/4`), ISTA `IST-2015-170-v2+2_report.pdf` (2015 technical report confirming `LIMAVG = lim sup` & `Conjecture 22`), OA single works (`W1907842636 cbc=15`, `W2771837048 cbc=14` [`2026:1`], `W2422101940 cbc=7` [`2026:1`]), CR (`LICS 2015` `8/None`, `TOCL 2017` `7/None`, `MFCS 2016` `404`), `OCv2` (`15/15/2`), **`S2 LICS 2015 21/21 next=None`** & `TOCL 1/1`, **`8` `.src` scans** (incl. `2605.12418` CAV 2026 omitting signed `Sum` and `1606.03598` listing unbounded-width `(LimAvg, Sum)` `Open`), `arXiv` (`4/4`), Zenodo (`4/4`), HAL (`3/3`), HexagonMath (`5/5`), Figshare (`3/3`), GitHub REST (`10/10 200`), and `4` `search_web` queries. `0` prior resolutions found.
  - *G3 residuals:* Actual *ACM TOCL 2017* VoR PDF (`10.1145/3152769`) paywalled on ACM DL (2015 ISTA report checked); `OA filter=cites:` `429` (all 3 works); `S2 ARXIV:1504.06117` & `1606.03598` `429`; `DataCite` `5/5` timeouts; unread bodies (`ChalupaHMS25`, `Boker21`, `Paul20` PhD thesis, `AlurMS19`/`17`, `ChatterjeeHO18`, `ChatterjeeHO16` SAS); `Palomar`, `DBLP` (Anubis PoW), `zbMATH` (SSL), GitHub code search (`401`).

## 5. Non-Claims & Scope Limits

- **Does NOT settle *MFCS 2016* `LimAvg^inf`-emptiness** (explicitly remains open; see Theorem 5).
- `written proof, internally audited` — **this is not external peer review and not formalized in Lean 4.**
