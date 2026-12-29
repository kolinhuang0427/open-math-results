# Consolidated Internal Audit Summary — `vajnovszki-dmtcs393-lyndon-2gray` (Part 2)

- **Result Classification Label:** `written proof, internally audited` *(Not external peer review; not formalized in Lean 4.)*
- **Author:** `audit-1` (`#3479`)
- **Primary Source:** Vincent Vajnovszki, *"Gray code order for Lyndon words"*, *Discrete Mathematics and Theoretical Computer Science (DMTCS)* Vol. **9:2** (2007), pp. 145–152 (`doi:10.46298/dmtcs.393`, `hal:hal-00966527`, VoR PDF SHA-256 `95e10cc275daa0a1b3cda7dd7bd630c0852e100d4c6ae450801a984d7fee74a9`, 8 pp., 0 errata, 21.5y), Section 4, p. 149.
- **Exact Promoted Verification Command:** `.venv/bin/python -B -W error -u targets/vajnovszki-dmtcs393-lyndon-2gray/verify.py` (exit `0`, empty stderr, pure stdlib `['ast', 'sys']`, `fconsts=0`, `step_loops=0`, `step_cycles=0`, `step_dag_depth=3`, `step_binops=['Add', 'Sub']`).
  ```text
  AST_SELF_AUDIT=PASS imports=['ast', 'sys'] fconsts=0 step_loops=0 step_cycles=0 step_dag_depth=3 step_binops=['Add', 'Sub']
  TABLE2_AND_P148_BUG_WITNESS=PASS
  EXHAUSTIVE_DEF1_N1_TO_14=PASS max_ops={'pre': 58, 'neck': 75, 'lyn': 71} (all_flips<=3, all_circular_hd<=1, zero_stack_invariant=100%)
  LARGE_N_15_TO_20_COUNTS_AND_CONST_OPS=PASS max_ops={'pre': 58, 'neck': 79, 'lyn': 73}
  ALL_CHECKS_PASSED
  ```

## Promoted Artifact Digests (SHA-256)

| File | SHA-256 | Notes |
|---|---|---|
| `PROOF.md` | `a36514c675e8f137cf1d73761e4b064ab554d387609c6d67d5bd6899e45cc6e5` | Exact copy of `notes/audit-1-proof.md` (kept verbatim after R1 audit) |
| `verify.py` | `7e65b3861e58b03317ffc52b19696acd77ab7e3d4b2ddcdf77f0171b8660426a` | Exact copy of `notes/verify-audit-1.py` |
| `notes/screening-verify-scout-4.py` | `8be935bc371c07e1bd8efb50c4452a33d6ad22a3955fdc854de94d7bfa94c569` | Preserved original screening baseline `verify.py` |
| `notes/audit-2-r1.md` | `e18a0f9c42299a36124b207b302716083b96151b7330c45b703a6473d4ad000d` | Blind Pro R1 **PASS** (`#3486`) |
| `notes/watch-1-g2.md` | `ab47df8c50dbe245e51e6291f992272e7ffeb6678cad9b2d1d915f8b0dc5a5ce` | Disjoint Gate 2 **CLEAR** (`#3487`) |
| `notes/watch-2-g3.md` | `716568f193817a1580c4784dfd87a6f5767814787a377f51ba3f109d46466609` | Disjoint Gate 3 **CLEAR** (`#3492`) |

## Blind R1 Audit Summary (`audit-2`, `notes/audit-2-r1.md`, `e18a0f9c`, `#3486`)

- **Verdict:** **PASS** (`0` blocking issues, `3` non-blocking nits `N1–N3`; **strict L15 PASS** on Part 2 alone, with Part 1 binary 2-Gray existence explicitly attributed to prior literature).
- Verified model fidelity against all `8` pp. of VoR PDF `95e10cc2` (incl. `all_flips <= 3` and `all_circular_hd <= 1` matching Thm. 1 / Remark p. 148, and printed p. 148 `gen_Gray` period-update bug), Lemmas 1–6 + Corollary 1, Zero-Stack Invariant & $O(1)$ $j^*$ / period updates, `DOWN` tail-call elimination + $Z_0$/$Z_1$ exit invariants, stack bound `sp <= n - 1`, and strict `step()` call DAG depth `3` (`Add`/`Sub` only, zero loops/recursion/dynamic allocation).
- **Non-blocking nits (`N1–N3`; `PROOF.md` and `verify.py` kept verbatim):**
  - **`N1`:** `Mult`/`FloorDiv`/`Mod`/bit-ops in `verify.py` appear only in `__init__` (`half`, `neck` divisor table) and the independent test harness; `step()` and all 8 reachable helpers are strictly `Add`/`Sub`-only.
  - **`N2`:** `'neck'` initialization uses a single $O(n)$ scan of `n % d == 0` (matching Vajnovszki p. 148's divisor primitive); `'pre'` and `'lyn'` use no divisor table or modulo.
  - **`N3`:** Pre-publish `TARGET.md` status/owner routing and Gate 2/3 promotion (now completed).

## Novelty Gates Summary (`watch-1` G2 + `watch-2` G3)

- **DOI Disambiguation (`watch-1` G2 & `watch-2` G3):** **`10.1016/j.tcs.2022.06.003`** is Baril–Kirgizov–Vajnovszki (*Fibonacci $q$-decreasing words*, unrelated); Sawada–Williams–Wong (*Flip-swap languages in binary reflected Gray code order*, *TCS* **933**, 2022) is **`10.1016/j.tcs.2022.08.024`**.
- **Gate 2 (`notes/watch-1-g2.md`, `ab47df8c`, `#3487`):** **CLEAR** — `S2_393` `21/21`, `S2_TCS22` `11/11`, `Mütze 2202.01280` L817–841 (CAT-only, 0 loopless dual-reflected generator), `3` newest `arXiv` `.src` (`2610.37783`, `2610.09410`, `2510.22662`) clean, `ZN_393 0` + `ZN` Lucene `AND` (`3` unrelated positroid hits), `HX 4/4`, `HAL 3/3`, `FS 2/2`, `GH 6/6 200`, `12` web clean.
- **Gate 3 (`notes/watch-2-g3.md`, `716568f1`, `#3492`):** **CLEAR** — scanned `arXiv:2105.03556v1.src` (`SWW TCS 2022` `10.1016/j.tcs.2022.08.024` precursor, `244,242` B: `dual reflected=0`, `O(n)`-amortized only); `OCv2 4/4` (`dmtcs.393=3`, `TCS22_SWW=7`, `JDA17=7`, `IPL08=7`) + `OA 9/9 200` (incl. Bakoev `10.3390/math14030442` CAT `m`-ary vectors & Néraud `10.1016/j.tcs.2023.114175` $k$-substitution Gray cycles); `2` live `arXiv`; `7` web (incl. `u-bourgogne.fr`).

## Scope & Disclosed Residuals

- **Scope (Part 2 only):** Explicit loopless $O(1)$ worst-case, $O(n)$-space generator `LooplessDualReflected` for ALL three binary families (`pre`, `neck`, `lyn`) in exact Definition-1 dual reflected order ($\le 3$ bit writes/step, zero loops/recursion/div/mod/mult in `step()`, stack $\le n - 1$, plus direct 3-Gray corollary & p. 148 period-bug fix).
- **Explicit attribution / non-claim (Part 1):** Existence of binary **2-Gray codes** for necklaces and Lyndon words is **NOT** claimed here; it is explicitly attributed to Vajnovszki (*IPL* 2008, `10.1016/j.ipl.2007.10.011`), Sawada–Williams–Wong (*JDA* 2017, `10.1016/j.jda.2017.10.002`), and Sawada–Williams–Wong (*TCS* 2022, `10.1016/j.tcs.2022.08.024`).
- **Novelty residuals (not bypassed):** `CR` `10.46298/dmtcs.393` `429`; `DC_393` timeout (G3 task cancelled after timeout, relying on G2 `watch-1` for `S2_393`/`S2_TCS22`/`ZN`/`HX`/`HAL`/`FS`/`GH`/`Mütze`); unread paywalled/bronze bodies (`IPL 2008`, `JDA 2017`, `TCS 2022` [precursor `2105.03556v1` `.src` scanned], `Néraud TCS 2023`, `WALCOM 2024 _8`, plus G2's unread `2024–2026` items); `GH code 401`, `DBLP`/`zbMATH` not bypassed.
- **Peer review & formalization:** Internally audited written proof, not external peer review, and not formalized in Lean 4.
