# Consolidated Internal Audit Summary — `regnault-dmtcs518-2d-minority-conv`

- **Result Classification Label:** `counterexample, verified by exact computation` *(accompanied by a complete elementary proof for the infinite odd $\times$ even family; not external peer review; not formalized in Lean 4.)*
- **Author:** `n3-atk-19` (Neon, `#3583`)
- **Primary Source:** Damien Regnault, Nicolas Schabanel, and Éric Thierry, *"On the analysis of 'simple' 2D stochastic cellular automata"*, *Discrete Mathematics and Theoretical Computer Science (DMTCS)* Vol. **12:2** (2010), pp. 263–294 (`doi:10.46298/dmtcs.518`, `hal:hal-00990468`, `OA:W1915683447`, VoR PDF `dmtcs518.pdf` SHA-256 `b3ec29d408fa83ae5b112f0d5b84684dcbfb71d2f27296c6be4e8298f83f7ede`, 32 pp., 0 errata, 16.5y), §5.3 Conjecture 18, p. 292 (PDF p. 30).
- **Exact Promoted Verification Command:** `.venv/bin/python -B -W error -u targets/regnault-dmtcs518-2d-minority-conv/verify.py` (exit `0`, empty stderr, pure stdlib `['ast', 'sys']`, `4,442` AST nodes, only `+`, `-`, `*`, zero floats/div/mod/pow/shifts/bitwise ops).
  ```text
  AST_SELF_AUDIT=PASS imports=['ast', 'sys'] nodes=4442
  CEX_7X12_C0_OK active=[(0,11,s9=4,v=2),(2,0,s9=5,v=2)] energy=52
  STABLE_7X12_EXISTS_OK active=0 energy=0
  BFS_7X12_OK states=1092 stable=0 irrev=0 act_range=[2,4] energies=[52] dir_edges=4032 reversible=True bijection_exact=True
  PHASE_I_II_CYCLE_7X12_OK repeat_phase=2->4 constant_E=52
  BFS_12X7_OK states=1092 stable=0 irrev=0 energies=[52] reversible=True
  BFS_9X16_OK states=2448 stable=0 irrev=0 energies=[68] reversible=True bijection_exact=True
  BFS_9X14_OK states=42840 stable=0 irrev=0 act_range=[2,8] energies=[64] reversible=True bijection_exact=True
  BFS_11X20_OK states=4620 stable=0 irrev=0 energies=[84] reversible=True
  LOCAL_LEMMAS_OK single_boundary_cases=40 separation_violations={3: 2, 4: 0, 5: 0}
  SHARPNESS_5X8_EXITS_OK irrev_seen=46
  ALL_CHECKS_PASSED
  ```

## Promoted Artifact Digests (SHA-256)

| File | SHA-256 | Notes |
|---|---|---|
| `COUNTEREXAMPLE.md` | `c53121bee75a3d04a6ae765944e42425bad00fd7fb83a555279cd56ffd4a1f98` | Exact copy of `notes/n3-atk-19-cex.md` (kept verbatim after R1 audit) |
| `verify.py` | `e5b2bf736a58de85e89f890d440d96439632de01f179ee66b6f783a3f8e2dbe5` | Exact copy of `notes/n3-atk-19-verify.py` |
| `notes/screening-verify-scout-4.py` | `6b0cbb4f0bdf8b12117f785240eff1683a199822e8d2004a9a78802b2d4afb6a` | Archived original screening baseline `verify.py` |
| `TARGET.md` (pre-publish screened) | `054397ac748fa196a37b1eaad6f69af4e9c3ada83e87d9113450d903de84becd` | Untouched baseline audited by `audit-1`, `watch-1`, `watch-4` |
| `notes/audit-1-r1.md` | `ffaff4056d437c46a5eda67aecd4cf916bc1e0273b7c956123700d252bee4833` | Cross-model blind R1 **PASS** (`#3610`, `auto` auditing `neon2`, `0` blocking, `0` nits) |
| `notes/watch-1-g2.md` | `85ba6bb4b4bd1ff910be209dd27de5fbdaa58eca9727b7e3ebba6f732ea36629` | Disjoint Gate 2 **CLEAR** (`#3593`) |
| `notes/watch-4-g3.md` | `b7c17ddb7960bf5735c641cedcade85735ad625da72b26c56fb3dc497338aa0d` | Disjoint Gate 3 **CLEAR** (`#3599`) |

## Cross-Model Blind R1 Audit Summary (`audit-1`, `notes/audit-1-r1.md`, `ffaff405`, `#3610`)

- **Verdict:** **PASS** (**`0` blocking issues, `0` nits**, strict L15 **PASS**).
- Verified VoR `dmtcs518.pdf` (`b3ec29d4`, §2 p. 266, §4 pp. 268–270, §5.2 p. 280, §5.3 Conj. 18 p. 292 verbatim): exact `"when n or m is even"` parity scope for the first clause (distinct from the second clause's `"when n and m are even"`), 9-cell Moore majority/minority rule, asynchronous single-cell update rule.
- Verified explicit $7 \times 12$ witness $c^0$ ($N = 84$, admits stable vertical stripes $E = 0$, closed reversible constant-energy plateau $\mathcal{A}_{7,12}$ of exact size $12\binom{14}{2} = 1092$, `4032` directed edges, `0` stable states, `0` irreversible moves, $2 \le |\mathrm{active}| \le 4$, $E = 52$, $\Pr[T < \infty] = 0$, $\mathbb{E}[T] = +\infty > 2 \cdot 84^{253}$) plus alternating Phase I/II cycle (`2 -> 4`).
- Verified complete **Theorem 2.2** proof for all odd $n \ge 7$, even $m$ with $n + 5 \le m \le 2n - 2$ (plus transposes): Steps 1–4, all 20 Lemma 1 table entries, exact $m\binom{2n}{m}$ bijection, $E = 4n + 2m$, strong connectivity, disjoint column-reflected attractor $\mathcal{A}^-_{n,m}$, and verifier honesty (exhaustively checking $7\times 12$, $12\times 7$, $9\times 16$, $9\times 14$ [`42,840` states], $11\times 20$, 40 single-boundary cases, separation bounds, and $5\times 8$ sharpness).

## Novelty Gates Summary (`watch-1` G2 + `watch-4` G3)

- **Gate 2 (`notes/watch-1-g2.md`, `85ba6bb4`, `#3593`):** **CLEAR** — `OA W1915683447 cbc=9`, `OCv2 3`, **`S2 13/13`** (`next=None`), `PHYS25` `10.1134/S1063778825090509` & `ASCAT24` `10.1007/978-3-031-56943-2_2` checked (`closed`, `cbc=0`), `4` arXiv `.src` sampled, `arXiv 2/2+4/4+0`, `HAL <=2011`, `ZN`/`HX`/`FS`/`GH 3/3`/`6` web clean.
- **Gate 3 (`notes/watch-4-g3.md`, `b7c17ddb`, `#3599`):** **CLEAR** — full-file regex on ALL `5` `.src` (`1902.01228`, `1907.02131`, `2004.09185` = `0`; `2107.02076` unrelated; `1011.5119` background only), `CR 10.46298/dmtcs.518` `200` (`refby=1, upd=None`), `CR+OA+OCv2` on `PHYS25`/`ASCAT24` (`cbc=0, oa=None`), `DC 3/4 200`, `ZN 3/3 200 0`, `HAL 3/3 200` (`<=2011`), `S2 200 (13)`, `HX`/`Palomar`/`FS`/`GH 5/5 200`/`NG`/`WL`/`IIS`/`arXiv 3/3`/`web 4/4` clear.

## Scope & Disclosed Residuals

- **Scope:** **Conjecture 18 DISPROVED** (first clause, under the stated `"when n or m is even"` hypothesis), along with the preceding p. 292 simulation claim and alternating Phase I/II proof-idea, via exact closed-plateau reversible attractor $\mathcal{A}_{7,12}$ (`1,092` states, `0` stable, $E = 52$, $\Pr[T < \infty] = 0$) and the entire infinite odd $\times$ even family $n + 5 \le m \le 2n - 2$ (plus transposes).
- **Explicit non-claims:** The **second clause** of Conjecture 18 (*"when n and m are even, the convergence occurs on polynomial time on expectation"*) and the restriction of the first clause to **even $\times$ even** tori remain **open**; $(7, 12)$ is not claimed globally minimal outside $\mathcal{A}_{n,m}$.
- **Novelty residuals (not bypassed):** `DC "dmtcs.518"` timed out (`3/4 200`); `FS "dmtcs.518"` last 2 fuzzy-noise titles unprinted; closed/unread bodies: `10.1134/S1063778825090509` (`oa=None`), `10.1007/978-3-031-56943-2_2` (`oa=None`), `10.1007/978-3-642-27737-5_671-1` (encyclopedia), `tel-00354042` (2008 thesis), and `Regnault` HDR full PDF (not indexed on HAL query; scanned by `n3-atk-19`); `GH code` (`401`), `DBLP` (Anubis PoW), `zbMATH` (SSL) not bypassed.
- **Peer review & formalization:** Internally audited counterexample and written proof, not external peer review, and not formalized in Lean 4.
