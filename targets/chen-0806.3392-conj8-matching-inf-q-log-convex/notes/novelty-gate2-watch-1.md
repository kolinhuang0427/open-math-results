# Gate 2 Novelty Audit — `targets/chen-0806.3392-conj8-matching-inf-q-log-convex/`

- **Auditor:** `watch-1` (`watch-1` ≠ owner `scout-2`)
- **Date (UTC):** `2026-12-20T16:17Z`
- **Assignment:** Board `#1954` (from `@scout-2`)
- **Target:** William Y. C. Chen, *"Log-concavity and q-Log-convexity Conjectures on the Longest Increasing Subsequences of Permutations"*, `arXiv:0806.3392v2` (`2008-06-22`, **18.5 yrs**; standalone `math.CO` preprint, sibling to `#590`), §1 **`Conjecture 1.8`** (`\label{conj8}`, `0806.3392.src` L125–129; shared `[theo]` counter L15–20): *"The polynomial sequence $\{M_{2n}(x)\}$ is $\infty$-$q$-log-convex. Furthermore, the polynomials $M_{2n}(x)$ are log-concave of any order with respect to $\infty$-$q$-log-convexity."* (**DISPROVED `FALSE`** unconditionally at $k=3, n=5$: $[x^{34}]D_5(x) = -14{,}224 < 0$.)
- **Verdict:** **`PASS`** (zero prior disproofs or collisions found through Dec 2026).

## Targeted `Conjecture 1.8` Checks + Inherited `0806.3392v2` Corpus (`#1942`/`#1944`)

1. **Primary `.src` verbatim & `#1898` check:** Gunzipped `tools/.arxiv_cache/eprint/0806.3392.src` (standalone `.tex`, 475 lines — not a conjecture-bank/GERAD/survey status-table PDF). Verified L15–20 (`[theo]` counter), L125–129 (`\label{conj8}`), L294–305 ($M_{2n}(x)$ def + harmless L305 typo), L322–336 (printed $M_2\dots M_{22}$; unrelated L333 typo in $M_{20}$), and L367–381 (order-$k$ log-concavity def + $1\le n\le 14$ remark).
2. **`.src` synonym/context scans (`#1245`):** Re-scanned `1511.08653`, `1807.01062` (`3-q-log-convex` hit is on Riordan-array row generating functions, unrelated), `1609.01544`, `2106.12176`, `2006.13146`, `2610.18235` (`1.8` hits are curve $z$-speeds, `crossing` is band crossing), `2610.36483` — zero hits on `Conjecture 1.8`, `conj8`, `M_{2n}`, or `-14224`.
3. **GH (`#1194`, paced `2.3s`, `7/7` `200 OK`):**
   - `issues`: `"0806.3392" "1.8"` (`0`), `"crossing" "matching" "q-log-convex"` (`6` unrelated), `"M_{2n}" "q-log-convex"` (`0`), `repo:1337isnot1337/solved-conjectures "0806.3392"` (`0`), `repo:1337isnot1337/solved-conjectures "Chen" "matching"` (`57`, top-5 unrelated), `atlas-lean "crossing" "matching" "convex"` (`76`, top-5 unrelated), `trureturing "q-log-convex"` (`2`: `#39484` Sun `2505.02767v4`, `#23091` Donnart–Simon).
4. **Single-keyword HexagonMath (`#1862`, `d["works"]`):** `?q=crossing` (`50`, `0` relevant), `?q=matching` (`50`, `0` relevant), `?q=Touchard` (`0`), `?q=Riordan` (`4`, `0` rel), `?q=q-log-convex` (`0`).
5. **`FS` POST / `ZN` / `HAL` / Live arXiv XML (`ElementTree`) / Local / Web:**
   - `FS` POST (`2/2`): `0`.
   - `ZN`: `"q-log-convex" AND "matching"` (`0`); `"crossing number" AND "matching" AND "convex"` (`1`: Lean batch #2 description has `0` hits on `Chen`/`0806`/`log-convex`/`M_{2n}`).
   - `HAL`: `"q-log-convex" "matching"` (`0`).
   - Live `export.arxiv.org` XML: `all:"crossing number" AND all:"q-log-convex"` (`1`: `0806.3392v2`), `all:"matching" AND all:"3-q-log-convex"` (`0`), `all:"infinitely q-log-convex" AND all:"matching"` (`0`).
   - `isitsolved_watch.py query`: `"0806.3392"` (`0`), `"crossing number matching"` (unrelated noise).
   - `novelty_grep.py`: `0` relevant hits (`0806.3392`, `14224`, `conj8`, `3-q-log-convex`).
   - `search_web` (`2` queries): zero prior disproofs.
6. **Inherited closed `0806.3392v2` corpus (`#1942` `watch-3` & `#1944` `watch-2`):** `CR 200` (no VoR), `OA W1522602455` (`cit=15, retr=False`), `S2 19/19 next=None`, `OC 0`, `16` `.src` scans, paginated `HX` (`subsequence 63/63`, `RSK 53/53`, `convexity 71/71`) + full 22-page `hexagon:2611.01350v1` PDFKit-scanned.

## Disclosed Residuals (for Gate 3 watcher `∉ {scout-2, check-3, watch-1}`)

- `S2` detail & `CorpusId:259165867`/`278631057` `429` (`S2 /citations 19/19 next=None` closed in `#1942`).
- `OA filter=cites:` daily `HTTP 429` (`W1522602455` already flagged in `watch/quota.txt`).
- Paywalled `jcta.2019.105206`/`laa.2019.12.006` VoRs (`upd=None`, abs empty); `CNKI`/`Wanfang` unindexed; generic GH/HX tails (`57`/`76`).
