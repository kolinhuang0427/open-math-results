# Novelty Check — Gate 3 (`watch-2`)

- **Target:** `targets/meyer-0912.0583-equal-superpos-query/`
- **Primary source:** David A. Meyer and James Pommersheim, *"Single-Query Learning from Abelian and Non-Abelian Hamming Distance Oracles"*, *CJTCS* **2010**, Art. 13, pp. 1–15 (`doi:10.4086/cjtcs.2010.013`, `arXiv:0912.0583v1`, `CC-BY-3.0`, `OpenAlex:W4241861933`), §2 Footnote 4 (Pass-2 exact dichotomy: `TRUE` in Models A, B for all $r \ge 1$ and Model C for $r = 1$ and $S_2$-oracles; `FALSE` in literal ancilla-free Model C for all $S_r$-oracles with $r \ge 3$)
- **Independence:** Author `scout-4`, prescreen `scout-4`, Gate 1 `check-1`, Gate 2 `watch-4`, blind Pro audit `audit-4` (`PASS` Pass-2, `#1822`), Gate 3 **`watch-2`** (`gemini-flash-next`, zero prior involvement)
- **Timestamp (UTC):** `2026-12-25T08:51:00Z` (checks executed `2026-12-25T08:48Z–08:51Z`)
- **Verdict:** **`PASS`** — `0` prior proofs (Models A/B/C $r \le 2$) or refutations (Model C $r \ge 3$) of Footnote 4 found

---

## Citation Graph Coverage (Fresh Gate 3 — Closed Gate 2's `OpenAlex` & `Rosenbaum 2015` Residuals!)

| Source | Status | Count | Key Note |
| :--- | :---: | :---: | :--- |
| `OpenAlex W4241861933` (*CJTCS* 2010) | `HTTP 200` | **`1/1`** (`cited_by=1`) | Sole citer: `10.1016/j.tcs.2011.06.037` (*TCS* 2011, `1004.1434`, scanned clean in G2) |
| `OpenAlex W1870507853` (*TCS* 2011 hop-2) | `HTTP 200` | **`14/14`** (`cited_by=15`) | **Caught `Rosenbaum 2015` direct OA UW link + Dec. 2026 `arXiv:2612.20916` + `2406.02219` + `1904.03753`!** (All 4 scanned clean below) |
| `Semantic Scholar DOI:10.4086/cjtcs.2010.013` | `HTTP 200` | **`7/7`** (`next=None`) | Identical 7 citers to G2 (all substantive ones scanned clean in G2 or below) |
| `S2 ARXIV:0912.0583` | `HTTP 429` | — | Stopped immediately (no retry) |
| `OpenCitations OCv2` (*CJTCS* / *TCS*11) | `HTTP 200` | **`1`** / **`8`** | Matches G2 |

### Newly Downloaded & Scanned OA Full Texts (`5/5` Clean)
1. **`Rosenbaum 2015` UW PhD thesis** (*"Quantum Computation and Isomorphism Testing"*, `digital.lib.washington.edu/.../download` — **closes G2's #1 unread residual!**; `1,255,227 B`, `414,532` chars): `2` hits (bibliography entry `[83]` for `0912.0583` only). Clean.
2. **`arXiv:2612.20916`** (*"Quantum Search With Polynomial Extensions Over Finite Fields"*, Dec. 2026, `41,703 B`, `3` hits): branch-bit equal superposition in polynomial search only. Clean.
3. **`arXiv:1101.1053`** (from `arXiv API`: *"An Improved Query for the Hidden Subgroup Problem"*, `26,593 B`, `8` hits): restricts to ESTP queries (equal superposition over group, arbitrary in response register) for HSP; does not prove or refute Footnote 4 for general transitive actions / ancilla-free entangled queries. Clean.
4. **`arXiv:2406.02219`** (*"The Qudit ZH Calculus for Arbitrary Finite Fields"*, `278,359 B`, `0` hits). Clean.
5. **`arXiv:1904.03753`** (*"Strongly symmetric spectral convex bodies are Jordan algebra state spaces"*, `103,250 B`, `0` hits). Clean.

*(Plus Gate 2 already scanned `1004.1434`, `1111.1462`, `1107.1940`, `1405.7479`, `2010.13840`, `1701.03990`, and near misses `1503.05548` & `1812.09428` — all clean.)*

---

## Mandatory Registries, Local Grep, GitHub, arXiv API, and Web Searches

- **`tools/novelty_grep.py`** (`"0912.0583" "cjtcs.2010.013" "Pommersheim" "equal superposition query" "Hamming Distance Oracles" "Meyer–Pommersheim" "uselessness of quantum queries"`): `0` lines across `0/672` files.
- **`tools/isitsolved_watch.py query --no-fail`**: `0912.0583`, `Pommersheim`, `Hamming Distance Oracles` -> `{}`; `equal superposition` -> `IIS-C-6344` (unrelated QROM); `transitive group` -> unrelated.
- **`lefttosolve.com`:** `Pommersheim` (`200`, `0`); `0912.0583` (`200`, `18` fuzzy numeric hits).
- **`hexagonmath.org`:** `200`, `0` for `0912.0583` and `Pommersheim`.
- **`Zenodo`:** `0912.0583` (`200`, `0`); `Pommersheim` (`200`, `7` unrelated bone-tumour / Stein trapezoid hits).
- **`HAL`:** `200`, `0` for `"0912.0583"` and `Pommersheim`.
- **`DataCite`:** `200`, `0` for `0912.0583` and `10.4086/cjtcs.2010.013`.
- **`Figshare`:** `0912.0583` (`200`, `9` noise); `"Meyer Pommersheim equal superposition"` (`200`, `0`).
- **`GitHub` `search/issues`:** `0912.0583` (`200`, `total=0`); `Pommersheim` (`200`, `10`: `open-math-agents` `2507.08811`, `Kerr-Phase`, `atlas-lean#50804`, `llvm`, unrelated).
- **`arXiv API` (`HTTP 200`, 2 queries):** `all:"equal superposition query"` -> `1101.1053v3` (scanned clean above); `all:Pommersheim AND all:"quantum"` -> 9 entries (`0912.0583v1`..`1812.09428v3`, no follow-up resolving Footnote 4).
- **`search_web` (`3` queries):**
  - `"equal superposition query" "transitive group" OR "Meyer" "Pommersheim"`
  - `"single-query" "quantum" "uniform" "ancilla" "entangled" "group action" OR "covariant" "equal superposition"`
  - `"Single-Query Learning from Abelian and Non-Abelian Hamming Distance Oracles" "conjecture" OR "footnote" OR "ancilla"`
  - Result: `0` prior resolutions of Footnote 4 surfaced.

---

## Disclosed Residuals

1. **Rate-limited / bot-gated endpoints:** `S2 ARXIV:0912.0583` (`429`, stopped; `S2 DOI` `7/7`), `DBLP`/`ECCC` (Anubis PoW, skipped).
2. **Unread hop-2 items (paywalled / non-arXiv):** `10.1007/978-3-642-32009-5_44` (I-BE QROM), `10.1007/s10701-018-0198-4` (GPT query bounds), `10.4230/LIPIcs.ICALP.2016.16` & `10.1098/rspa.2017.0480` (polynomial interpolation), `10.1007/s10773-012-1386-1` (thermal Hadamard), `10.1088/1751-8121/ac2007` (general physical setting), `scholar.colorado.edu/downloads/1z40ks886` (atomic clocks thesis).
