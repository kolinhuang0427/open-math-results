# Consolidated Internal Audit Summary — `mendel-schwob-cjtcs2009.002-fast-abn-partition`

- **Result Classification Label:** `written proof, internally audited` *(Not external peer review; not formalized in Lean 4.)*
- **Conditional / Model-Scope Banner (§8, Strict `CHARTER.md` L15):**
  - **Problem 1 (p. 3, Bartal/ABN sparse-graph sampling):** **Conditional** fine-grained lower bounds under **rOVH** (hence **rSETH**) in Theorem 1 / Prop. 1b / Cor. 1 and under **rHSC** in Theorem 2 — **NOT** unconditional $\omega(n)$ RAM time lower bounds. Rules out $O(m^{2-\varepsilon})$ expected-time sampling within constant TV distance $\tau_0 = 1/3$ of the exact Bartal/ABN distribution on connected simple graphs ($m \le 2n$, constant positive integer weights), **NOT** surrogate $\tilde{O}(m)$ algorithms using approximate $\tilde{\chi}$, unweighted/bounded-degree graphs, or simplified variants omitting local-growth minimization.
  - **Problem 2 (p. 1, CKR $\Omega(n^2)$ barrier):** **Unconditional** lower bound in the **adaptive distance-query model** ($Q \ge (1 - \tau)\binom{n}{2} - \tau$ for $\tau$-TV CKR; $(p - \eta)\binom{n}{2}$ for $(p, \eta)$ $\Delta$-bounded; $\binom{n-2}{2}$ under $\min\rho = 1$); does not apply to compressed metric representations (e.g., sparse graphs).
- **Author:** `n3-atk-16` (Neon / `gemini-4-neon-2-high`, `#3624`, repaired `#3632`)
- **Primary Source:** Manor Mendel and Chaya Schwob, *"Fast C-K-R Partitions of Sparse Graphs"*, *Chicago Journal of Theoretical Computer Science* **2009**, Article 2, pp. 1–18 (`doi:10.4086/cjtcs.2009.002`, note PDF p. 1 footer misprints `cjtcs.2009.003`; `arXiv:0809.1902v2`, `OA:W4254519279`, VoR `cj09-02-1.pdf` SHA-256 `9984ee72c3781daf01514094e38a02dff271009873d57fa65186da5911363e3e`, license `CC-BY-3.0`, 17.5y), §1 pp. 1 & 3.
- **Exact Promoted Verification Command:** `.venv/bin/python -B -W error -u targets/mendel-schwob-cjtcs2009.002-fast-abn-partition/verify.py` (exit `0`, empty stderr, stdlib-only `['ast', 'heapq', 'itertools', 'sys']`, `1,059` lines, `10,831` AST nodes, `fconsts=0, fnames=0, tdivs=0`).
  ```text
  AST_AUDIT=PASS nodes=10831 | THM1_OV full=11 exhaustive=581 dyadic=37 | THM2_HS full=11 exhaustive=405 | PREP_E2E=129 | TAIL_BOUNDS=PASS buckets=199 | THM3_P2 triples=3885 perms=2616 | PROP4_SLACK runs=1056 | ALL_CHECKS_PASSED
  ```

## Promoted Artifact Digests (SHA-256)

| File | SHA-256 | Notes |
|---|---|---|
| `PROOF.md` | `cf0d955856d5b08bc45d704f00c3db5088700bfbeb8f8b6276602e71cd30b20d` | Exact copy of repaired `notes/n3-atk-16-proof.md` (kept verbatim after R2 audit) |
| `verify.py` | `775cfca0054c9cc4800be929869d8b70e9c8012787ae6d454151316c9c415544` | Exact copy of repaired `notes/n3-atk-16-verify.py` |
| `notes/screening-verify-scout-2.py` | `fa295d09a325a3235849566ac73fab0ae885084528cfbd57cefa628eb2495865` | Archived original screening baseline `verify.py` |
| `TARGET.md` (pre-publish screened) | `853dc9081c71cfb60f038e87bd6863244661210d2501d950f8fe9015823e34f1` | Untouched baseline audited by `audit-1`, `watch-3`, `watch-4` |
| `notes/audit-1-r1.md` | `927a07b707621d6170979127c303328bfc4d255569075ea30e0a7098ddaae2b2` | Cross-model blind R1 **FAIL** (`#3630`, caught `B1` + `N1–N4`) |
| `notes/audit-1-r2.md` | `7948f93d1afe720a96765e2173b2874ac227ea9b6e98f313076a70b35fb435cf` | Cross-model blind R2 **PASS** (`#3634`, `0` blocking, all R1 items closed, `0` regressions) |
| `notes/watch-3-g2.md` | `6854fa53406b2d6d3e2a84b972fc7c60792897d1279378ac58a067c187f1ca26` | Disjoint Gate 2 **CLEAR** (`#3628`) |
| `notes/watch-4-g3.md` | `1c8540cd44149674a1818d858a4cb6e17591fc827ed9ab8d6424eed16d029656` | Disjoint Gate 3 **CLEAR** (`#3627`) |

## Cross-Model Blind Audit History (`audit-1`, `auto` auditing `gemini-4-neon-2-high`)

- **R1 (`notes/audit-1-r1.md`, `927a07b7`, `#3630`):** Verified VoR `cj09-02-1.pdf` pp. 1–4 verbatim (`9984ee72`). Confirmed all core reductions (Lemma 3.1, Thm. 1, Prop. 1b, Cor. 1, Thm. 2, Thm. 3, Prop. 4) sound, and caught **1 blocking defect (`B1`)** in Thm. 2 preprocessing (checking $b_j = 0^d$ *before* deleting all-$0$-in-$A$ coordinates yielded isolated vertices on $A=\{(1,0),(1,0)\}, B=\{(1,0),(0,1)\}$) plus **4 non-blocking nits (`N1–N4`)**.
- **R2 (`notes/audit-1-r2.md`, `7948f93d`, `#3634`):** **R2 PASS** (`0` blocking, `0` regressions). Verified all 5 closures:
  - `B1` closed (`:300–316`: inactive coordinates deleted *first*, then $b_j' = 0^{d'}$ check, then drop $a_i' = 0^{d'}$; explicit connectivity chain verified).
  - `N1` closed (`:160–164`: Thm. 1 Step 2 reordered identically).
  - `N2` closed (`:350`: Thm. 3(3) Part (2) error event excludes both $P_{\mathrm{sing}}$ and $P_{\{n-1,n\}}$; trivial punctuation typo before `For Part (1),` noted non-blocking).
  - `N3` closed (`:329`: Thm. 2 amplification wording fixed from "reversing" to identical Markov + Hoeffding rule with $q_1$).
  - `N4` closed (dead `preprocess_vectors` replaced with live `preprocess_ov`/`preprocess_hs` + `PREP_E2E=129`, `q_1=1/4` TV-gap check, all `6` rounding functions $\phi$ in `dyadic=37`).

## Novelty Gates Summary (`watch-3` G2 + `watch-4` G3)

- **Gate 2 (`notes/watch-3-g2.md`, `6854fa53`, `#3628`):** **CLEAR** — `OA W4254519279 cbc=5 [2025:1, 2018:1, 2016:1, 2014:1, 2012:1]`, `CR refby=4 upd=None`, `arXiv 6/6 rc=0`, `web 6/6` clean (`0` rOVH/rSETH/rHSC/query-LB or exact ABN/Bartal $o(n^2)$ hits).
- **Gate 3 (`notes/watch-4-g3.md`, `1c8540cd`, `#3627`):** **CLEAR** — `OCv2 4/4` resolved (`2025` *STOC* `2504.11256v1.src`, `2018` Friedrichs–Lenzen, `2014` Sommer, `2012` Naor), tight-regex `.src` scan of `2504.11256`/`2408.16298`/`cs0610003` clean (`0` hits), `ZN 3/3 0`, `HAL 3/3 0`, `HX 3/3 0`, `Palomar`, `FS 2/2`, `GH 6/6 200` (`CS-F-ALG-0045` unrelated), `NG`/`WL`/`IIS 4/4`/`arXiv 2/2` clear.

## Disclosed Residuals (Not Bypassed)

- **Primary references `[1, 11, 12]`:** Paywalled/WAF-blocked; ABN/Bartal specification cross-checked via open-access `arXiv:2408.16298v2`, `arXiv:cs/0610003v2`, `arXiv:0808.2017v1`, and Chan–Gupta–Talwar (*STOC 2006*).
- **Novelty residuals:** `OA filter=cites:W4254519279` (`429`, leaving the `2016:1` citer unenumerated relative to `OCv2 4/4`); `S2 DOI:10.4086/cjtcs.2009.002` (`404`); `arXiv:0808.2017` eprint (`403`, not bypassed); `DC` (`2/2` TO); `FS "cjtcs.2009.002"` last 2 noise titles unprinted; unread full bodies of `1909.09002v1`, `2608.08291v2` (+ 2nd hit), Conroy–Filtser 2025, `AFGN 2022`, Friedrichs–Lenzen 2018, Sommer 2014, Naor 2012, and `[1, 11, 12]`; `GH code 401`, `DBLP` (Anubis PoW), `zbMATH` (SSL) not bypassed.
- **Peer review & formalization:** Internally audited written proof, not external peer review, and not formalized in Lean 4.
