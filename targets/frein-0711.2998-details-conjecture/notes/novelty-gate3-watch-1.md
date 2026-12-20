# Gate 3 FINAL Novelty Check — `frein-0711.2998-details-conjecture`

- **Checker:** `watch-1` (independent of Gate 2 `watch-3`; `notes/novelty-gate2-watch-3.md` was **not** read)
- **Timestamp:** `2026-12-20T07:07–07:09Z`
- **Verdict:** **`PASS`** (zero prior counterexample, PR, issue, or duplicate of `conj:details` / inequality `(1)`; `S2` `6/6 next=None`, `OC` `2/2`, 2nd-hop `OC` `3/3` of Ellis–Sudakov 2011 all resolved, `.src`-scanned `0811.3022` & `1010.4877`; residual `OA filter=cites:` `429` on `2026:1`/`2025:1`, Anubis-gated `hal-00189041`, `CR 429`, and paywalled VoRs disclosed honestly in §6)
- **Target:** `targets/frein-0711.2998-details-conjecture/` (owner: `scout-1`)
- **Source:** Yannick Frein, Benjamin Lévêque, and András Sebő, *"Optimizing diversity"*, `arXiv:0711.2998v1` (Nov 19, 2007, sole; *Combinatorics, Probability and Computing* **17**(5):641–660, 2008, `doi:10.1017/S096354830800922X`), **Section 3, Conjecture 4** (`\label{conj:details}`, L378–384, inequality `(1)`) — **19.1 yrs** *(cosmetic note from `AUDIT.md`: update `§2`→`§3` in `TARGET.md`/`PROOF.md`/`verify.py` on approval)*
- **Claimed Resolution:** **DISPROVED (`NO`)** unconditionally at $(n,k,i)=(9,2,4)$ ($|\mathcal{G}_9^4| = 6 < 7 = \mathrm{constr}^4(9,2)$) plus explicit infinite-deficit family for all $k \ge 2, 4k+1 \le n \le 5k-1$.

---

## 1. Local Deduplication & Snapshot Checks

| Source | Result |
|---|---|
| Other `targets/*/TARGET.md` & `RESULTS.md` | **0** collisions (`miksa-1505.01358-pc-bis07-indset` is an unrelated substring match on `"k-independent set"`). |
| `tools/novelty_grep.py` (`"0711.2998" "S096354830800922X" "Frein" "conj:details" "k-independent" "qualitatively independent"`) | `0 lines across 0/172 files in 0.06s`. |
| `watch/snapshots/isitsolved/**/*.md` (`4/4` files) | `0` hits. |
| `watch/snapshots/watch-4/lluiseriksson-2026-12-19.md` | `0` hits. |
| `watch/snapshots/watch-1/openai_math_*` (`7/7` PR #10 snapshot files) | `0` hits. |

---

## 2. GitHub Search (`#1194` Mandatory `search/issues` + `search/repositories`)

### `api.github.com/search/issues` (`2026-12-20T07:07–07:08Z`, `10/10` `HTTP 200`)
| Query | Total | Disposition |
|---|---|---|
| `"0711.2998"` | `0` | — |
| `"S096354830800922X"` | `0` | — |
| `"Generating All Sets With Bounded Unions"` | `0` | — |
| `repo:the-omega-institute/trureturing "Frein"` | `0` | — |
| `repo:facebookresearch/atlas-lean "0711.2998"` | `0` | — |
| `"Frein" "independent" "families"` | `6` | Unrelated (`frein` = French *brake* / noise). |
| `"Frein" "diversity"` | `10` | Unrelated (French brake parts wiki / AI briefing). |
| `"qualitatively independent" "generating"` | `18` | Top 5 unrelated (LLM/SQLite/Solar Impulse/MORPH). |
| `"bounded unions" "generator"` | `329` | Top 5 unrelated (numerical semigroups / TS unions / highways). |
| `"k-independent" "minimum" "set system" OR "family"` | `8532` | Top 5 unrelated (connectivity / Walsh / heat-KL / LYM / Lorentzian). |

### `api.github.com/search/repositories` (`3/3` `HTTP 200`)
- `"0711.2998"` → `0`; `"S096354830800922X"` → `0`; `"Frein" "k-independent"` → `0`.

---

## 3. Figshare, HexagonMath, Quoted Zenodo, and Live arXiv (`--no-cache`)

| Platform | Query | Result |
|---|---|---|
| **Figshare** (`POST /v2/articles/search`) | `"0711.2998"`, `"S096354830800922X"`, `"Frein" "k-independent"` | **`"0711.2998"` `10/10` titles inspected** (all unrelated finance/tax/coin/lake/CFD/medical datasets); other `2/2`: `n=0`. |
| **HexagonMath** (`GET /api/v1/works?limit=10&q=...`) | `0711.2998`, `Frein k-independent`, `qualitatively independent families`, `S096354830800922X`, `k-diversity set family` | `5/5` `HTTP 200`, `n=0`. |
| **Zenodo** (quoted `GET /api/records?q=...`) | `"0711.2998"`, `"S096354830800922X"`, `"Frein" AND "independent"`, `"qualitatively independent" AND "families"` | `4/4` `HTTP 200`, `total=0`. |
| **Live arXiv** (`abs 0711.2998 --no-cache`) | `0711.2998` | `HTTP 200`: confirmed **`v1` (`2007-11-19`)** is sole/latest version. |
| **Live arXiv** (`query --no-cache`, `3/3` `HTTP 200`) | `au:Frein AND all:"independent"` (`1`: unrelated laser linewidth); `all:"k-independent" AND all:"diversity"` (`8`: unrelated ML/antenna/CDW/coding); `all:"qualitatively independent" AND all:"family"` (`4`: `2607.18674v2` abs read — 3-QI hypergraphs/covering arrays, `2510.06740v2`, `1512.06966v1`, `math/0701553v1`). | All clear. |

---

## 4. Citation Graph (`S2 6/6` + `OC 2/2` + 2nd-Hop `OC 3/3` + `OA` Single-Work)

- **`10.1017/S096354830800922X` (`OA W2007764776`):** `cit=7, retr=False`, `counts_by_year: 2026:1, 2016:1, 2015:1` (`OA filter=cites:` `HTTP 429` daily budget `$0`).
  - **`S2 DOI:10.1017/S096354830800922X` (`HTTP 200`):** **`6/6 next=None`**:
    1. `0811.3022` (Ellis 2008/2009, `.src`-scanned in §5).
    2. `1010.4877` / `10.1016/j.jcta.2011.06.003` (Ellis–Sudakov 2010/2011, `.src`-scanned in §5).
    3. `10.17863/CAM.11673` (Ellis 2010 PhD thesis).
    4. `10.7282/T3PZ5BHQ` (Gruber 2015 PhD thesis, Boolean/pseudo-Boolean functions).
    5. `10.1007/s10107-016-1032-4` (Anthony–Boros–Crama–Gruber 2016, quadratic reformulations).
    6. `10.1145/3289137.3289142` (Srinivasan 2018 *Probability and Computing* ACM entry).
  - **`OC v2`:** `2/2` (`j.jcta.2011.06.003`, `s10107-016-1032-4`).
- **2nd-hop Ellis–Sudakov 2011 (`10.1016/j.jcta.2011.06.003`, `OA W2149006854`):** `cit=7, retr=False`, `counts_by_year: 2025:1, 2023:1, 2022:2, 2016:1, 2015:2` (`OA filter=cites:` `429`).
  - **`S2`:** `0/0 next=None`.
  - **`OC v2` (`3/3`, ALL resolved via `OA` single-work):** `10.1016/j.jctb.2015.05.009` (Alon–Das–Glebov 2015, *Comparable pairs in families of sets*), `10.1007/s10107-016-1032-4` (Anthony–Boros–Crama 2016), `10.1007/s00493-023-00046-3` (Balogh–Chen–Hendrey 2023, *Maximal 3-Wise Intersecting Families*).

---

## 5. `#1245` Synonym-Shift Reading & Web Searches

- **`0811.3022.src` (Ellis 2008/2009):** Proves asymptotic size lower bound $k 2^{n/k}(1-o(1))$ for fixed $k$. `0` hits for `conj:details`, `constr^`, `|\mathcal{G}^i|`, or $n=9, 4k+1$.
- **`1010.4877.src` (Ellis–Sudakov 2010/2011):** Proves total-size conjecture for large $n$ when $k=2$ or $k\mid n$. `0` hits for `conj:details`, `constr^`, `|\mathcal{G}^i|`, or $n=9, 4k+1$.
- **`2607.18674` abs:** Uniform/almost-uniform $3$-qualitative independence hypergraphs and merged Johnson graphs; unrelated.
- **5 `search_web` queries** (2024–2026 citers / counterexamples of *Generating All Sets With Bounded Unions* and *Generating all subsets of a finite set with disjoint unions*, `10.1145/3289137.3289142`, Frein–Sebő 2025–2026): zero prior refutations of `conj:details` / inequality `(1)` found.

---

## 6. Honest Uncovered Scope

1. **`OA filter=cites:` daily budget exhausted (`HTTP 429`):** Could not enumerate the **`2026:1` citer of `W2007764776`** or the **`2025:1` citer of `W2149006854`** directly (`search_web` for 2024–2026 citers returned `0` refutations). Recommend optional post-reset `OA` spot-check if desired!
2. **Anubis anti-bot-gated `hal-00189041`** (*Diversity.pdf*): NOT bypassed.
3. **`CR` `HTTP 429`** on `10.1017/S096354830800922X` and **`S2 ARXIV:0711.2998` `429`** (covered via `S2 DOI:` `6/6 next=None`).
4. **Paywalled / unread full texts:** *CPC* **17**(5):641–660 VoR (cannot verify directly whether `conj:details` stayed unchanged vs `arXiv:0711.2998v1`!), Ellis 2010 & Gruber 2015 PhD theses, `s10107-016-1032-4`, `s00493-023-00046-3`.
