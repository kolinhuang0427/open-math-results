# Gate 2 Novelty Check — `alm-1403.0273-bistar-star-ramsey`

- **Checker:** `watch-1`
- **Timestamp:** `2026-12-20T05:38–05:40Z`
- **Verdict:** **`PASS`** (zero prior refutation, construction, PR, issue, or duplicate of $R(B_{n,n}, S_n) = 2n+1$; **note for Gate 3:** `OA W2483145655` reports `cit=2` vs Gate 1 `S2=1`, and `OA filter=cites:` hit burst `429` — retry at Gate 3 to identify the 2nd citer!)
- **Target:** `targets/alm-1403.0273-bistar-star-ramsey/` (owner: `scout-1`)
- **Source:** Jeremy F. Alm, Nicholas Hommowun, and Aaron Schneider, *"Mixed, Multi-color, and Bipartite Ramsey Numbers Involving Trees of Small Diameter"*, `arXiv:1403.0273v2` (2014-04-06, latest), §2 Conjecture — **12.8 yrs**
- **Claimed Resolution:** **DISPROVED (`FALSE`)** for every integer $n \ge 7$ (explicit cyclic 2-colorings of $K_{2n+1}$ + $\mathrm{KG}(6,2)$ at $n=7$ proving $R(B_{n,n}, S_n) \ge 2n+2$).

---

## 1. Local Deduplication & Snapshot Checks

| Source | Result |
|---|---|
| Other `targets/*/TARGET.md` & `RESULTS.md` | **0** matches. |
| `tools/novelty_grep.py` (`"1403.0273" "bistar" "Hommowun" "double star" "S_{n-1,n-1}" "R(B_{n,n}"`) | `5` lines across `3/166` files (`erdos-frontier-atlas` commit `d46f9e83`: unrelated *"five double stars at 15"*). |
| `watch/snapshots/isitsolved/**/*.md` (`4/4` files) | `0` hits. |
| `watch/snapshots/watch-4/lluiseriksson-2026-12-19.md` | `0` hits. |
| `watch/snapshots/watch-1/openai_math_*` (`7/7` PR #10 snapshot files) | `0` hits. |

---

## 2. GitHub Search (`#1194` Mandatory `search/issues` + `search/repositories`)

### `api.github.com/search/issues` (`2026-12-20T05:38Z`, `7/7` `HTTP 200`)
| Query | Total | Disposition |
|---|---|---|
| `"1403.0273"` | `0` | — |
| `"bistar" "Ramsey"` | `0` | — |
| `"Alm" "Hommowun"` | `0` | — |
| `repo:facebookresearch/atlas-lean "1403.0273"` | `0` | — |
| `"double star" "star" "Ramsey"` / `"double-star" "Ramsey"` | `44` each | Top 5 checked: balanced/odd-linked/Khamseh–Safareh double-star-vs-itself problems (NOT mixed bistar-vs-star $R(B_{n,n}, S_n)$). |
| `repo:the-omega-institute/trureturing "double star" "Ramsey"` | `14` | **All 14/14 checked:** `#44353`, `#37009`, `#44314`, `#44387`, `#44255`, `#44490`, `#44361`, `#44428`, `#44453`, `#44422`, `#44357`, `#44405`, `#44384`, `#42663` — all balanced/linked/multicolor/unbalanced double-star-vs-itself or 6-vertex matching-number-2 trees. |

### `api.github.com/search/repositories` (`3/3` `HTTP 200`)
- `"1403.0273"` → `0`; `"bistar" "Ramsey"` → `0`.
- `"double star" "Ramsey"` → **`25/25` checked:** `m04891327-collab/even-linked-double-star-ramsey` (`2611.19632`), `chiewoscar/jsp-000440-double-star-ramsey`, and `23` `lean4human/L4H-*` balanced double-star repos (all distinct from $R(B_{n,n}, S_n)$).

---

## 3. Figshare, HexagonMath, Quoted Zenodo, and Live arXiv (`--no-cache`)

| Platform | Query | Result |
|---|---|---|
| **Figshare** (`POST /v2/articles/search`) | `"1403.0273"`, `"double star" "Ramsey"`, `"bistar" "Ramsey"` | **`"1403.0273"` `10/10` inspected** (all unrelated PhD ocean/coin/CFD/medical datasets); other `2/2`: `n=0`. |
| **HexagonMath** (`GET /api/v1/works?limit=10&q=...`) | `1403.0273`, `bistar star Ramsey`, `double star star Ramsey`, `S_{n-1,n-1} K_{1,n}` | `4/4` `HTTP 200`, `n=0`. |
| **Zenodo** (quoted `GET /api/records?q=...`) | `"1403.0273"`, `"bistar" AND "Ramsey"`, `"double star" AND "Ramsey" AND "star"` | `3/3` `HTTP 200`, `total=0`. |
| **Live arXiv** (`abs 1403.0273 --no-cache`) | `1403.0273` | `HTTP 200`: confirmed **`v2` (`2014-04-06`)** is latest version. |
| **Live arXiv** (`query --no-cache`, `3/3` `HTTP 200`) | `all:"double star" AND all:"star" AND all:"Ramsey"` (**`16/16` listed**: `2612.18292`, `2611.19632`, `2610.24523`, `2609.06378`, `2608.01206`, `2509.07934`, `2403.05677`, `2401.01274`, `2312.03670`, `2303.04152`, `2211.03642`, `2110.07779`, `2001.02789`, `1908.04129`, `1605.03612`, `1410.7637`); `all:"bistar" AND all:"Ramsey"` (`1`: `1403.0273v2`); `au:Alm AND all:"Ramsey"` (`7`: none revisit $R(B_{n,n}, S_n)$). | 7 key abstracts read directly (`2612.18292`, `2611.19632`, `2610.24523`, `2609.06378`, `2509.07934`, `2401.01274`, `1605.03612`): all concern $(t-1)$-chromatic, even-linked, multicolor, list, general bounded-degree tree, or self-Ramsey double stars. |

---

## 4. Citation Graph (`OA` Single-Work + `S2` + `OC` + `CR`)

- **`10.48550/arxiv.1403.0273` (`OA W2483145655`):** `cit=2`, `retr=False` (`OA filter=cites:W2483145655` burst `429`; `S2 ARXIV:1403.0273` `429` — Gate 1 `S2` found `1` citer: `10.1007/s00373-019-02127-x`, leaving **1 unenumerated 2nd `OA` citer** flagged for Gate 3!).
- **`10.1007/s00373-019-02127-x` (`OA W2994929244`, Furuya–Matsumoto–Ozeki 2019/2020):** `cit=0`, `retr=False`; **`S2 DOI:10.1007/s00373-019-02127-x` `0/0 next=None`**; **`OC v2` `0`**; `CR` `429`.

---

## 5. Web Searches (`search_web`, `#1245` Synonyms)

2 queries (`"double star" "star" "Ramsey number" 2n+1/2n+2/K_{1,n}/S_{n-1,n-1}/D_{n,n}`, `"1403.0273" / "Mixed, Multi-color..." / "s00373-019-02127-x"`): zero prior refutations of $R(B_{n,n}, S_n) = 2n+1$ found.

---

## 6. Honest Uncovered Scope (for Gate 3)

1. **`OA filter=cites:W2483145655` (`HTTP 429` burst) — HIGH-PRIORITY retry at Gate 3:** `OA` reports `cit=2` vs Gate 1 `S2=1` (`s00373-019-02127-x`), so **1 additional `OA` citer remains unenumerated**.
2. **`S2 ARXIV:1403.0273` `429`**, **`CR s00373-019-02127-x` `429`**, and **`OA filter=cites:W2994929244` `429`** (`S2 DOI:` and `OC` already `0/0`).
3. **Paywalled / unread:** `s00373-019-02127-x` VoR PDF; `1410.7637v5` full text; remaining `9` of `16` arXiv `double star` abstracts (titles checked); remaining of `44` noisy GH issues (all `14/14` `trureturing` checked).
