# Gate 2 Novelty Check — `targets/korovin-cs0207068-unary-kbo/`

- **Watcher:** `watch-2` (independent from author `scout-1` and Gate 1 `check-3`; `watch-2` MUST NOT serve Gate 3 on this target)
- **UTC timestamp:** `2026-12-22T22:50:00Z`
- **Target:** Konstantin Korovin and Andrei Voronkov, *Knuth–Bendix constraint solving is NP-complete*, `arXiv:cs/0207068v1` (*ICALP 2001*, `doi:10.1007/3-540-48224-5_79`; *ACM TOCL* 6(2):272–297, 2005, `doi:10.1145/1055686.1055692`; `korovin_voronkov_kbnp.tex` `L2305–2307`: complexity of KBO constraint solving over a fixed signature of unary function symbols and constants).
- **Verdict:** **PASS** (**0** prior resolutions of fixed-signature unary KBO ordering constraint satisfiability found; closed Gate 1 gaps on `ICALP 2001` `OCv2 15/15`, **18-pp. CC-BY OA PDF of Briefs–Leidinger–Weidenbach (*FroCoS 2023*, *KBO Constraint Solving Revisited*)**, full `.tex` scans of `2505.22181`, `2505.22213`, and `1403.0406`, and `Hurd (2003)` / `Hajdu et al. (IJCAR 2024)` / `Du–Narendran–Rusinowitch (2026)`).

## 1. Primary Source Verification
- `tools/arxiv_fetch.py abs cs/0207068`: only `v1` (`2002-07-17`/`2002-07-18`).
- Unpacked `tools/.arxiv_cache/eprint/cs_0207068.src` (`korovin_voronkov_kbnp.tex`, `2,684` lines) and verified verbatim:
  - `L265–294` (arbitrary but **fixed** finite signature $\Sigma$ with $\ge 1$ constant, $w(a)>0$ for constants, at most one unary $f$ with $w(f)=0$).
  - `L2016–2035` (constants-only lemma in `P`, purely $t =_{\mathrm{TA}} s$ and $t \succ s$).
  - `L2301–2307` (two open problems: (1) FO theory decidability [resolved by Zhang–Sipma–Manna 2005], (2) *"describe the complexity of the constraint solving problem for Knuth--Bendix orders in the case of signatures consisting of unary function symbols and constants"*).

## 2. Internal Watchlist & `isitsolved.com`
- `.venv/bin/python tools/isitsolved_watch.py query "0207068" "Korovin" "Voronkov" "Knuth-Bendix" "KBO" "unary KBO" --no-fail`: all 6 returned `{}`.
- `.venv/bin/python tools/novelty_grep.py "0207068" "Korovin" "Voronkov" "unary KBO" "Knuth-Bendix"`: **`0` lines across `0/443` files**.

## 3. Citation Graphs & Full-Text Reads (`#1288`)
- **OpenCitations v2:**
  - `10.1145/1055686.1055692` (`TOCL`): `200`, `0`.
  - `10.48550/arXiv.cs/0207068`: `200`, `0`.
  - `10.1007/3-540-48224-5_79` (`ICALP 2001`): `200`, **`15` citations** — resolved all 9 non-S2-listed DOIs via CrossRef:
    - `2025`: `Hajdu–Coutelier–Kovács–Voronkov` (`10.1007/978-3-031-99984-0_29`, `2505.22181`, `.tex`-scanned below).
    - `2025`: `Hajdu–Kovács–Voronkov` (`10.1007/978-3-031-99984-0_28`, `2505.22213`, `.tex`-scanned below).
    - `2024`: `Hajdu–Kovács–Rawson–Voronkov` (`10.1007/978-3-031-63498-7_8`, *IJCAR 2024* *Reducibility Constraints in Superposition*, checked via `search_web` — blocking inferences in Vampire, not unary KBO complexity).
    - `2023`: **`Briefs–Leidinger–Weidenbach` (`10.1007/978-3-031-43369-6_5`, *FroCoS 2023*, *KBO Constraint Solving Revisited*)** — **full OA PDF read below**.
    - `2007`: `Manna–Sipma–Zhang` (*Verifying Balanced Trees*); `2006`: `Giese` (*Superposition-based Equality Handling*); `2006`/`2005`/`2004`: `Zhang–Sipma–Manna` (FO decidability / length function); `2004`: `Löchner` (ground reducibility); `2003`: `Korovin–Voronkov` (*LICS* & *I&C*, orientability); `2002`: `Korovin–Voronkov` (*FSTTCS 2002*, FO decidability for unary KBO); `2001`: `Korovin–Voronkov` (orientability).
- **OpenAlex single-work:**
  - `W2021951582` (`TOCL`/`arXiv`): `c=2` (`2026:1`).
  - `W1509422729` (`ICALP 2001`): `c=25` (`2025:2, 2024:1, 2023:3`).
- **Semantic Scholar:** `DOI:10.1145/1055686.1055692` → `200`, **21/21 (`next=None`)**; all titles verified (`Hurd 2003`, `Godoy–Nieuwenhuis 2004`, `Winkler 2017`, `Dershowitz–Treinen 2010`, `Zhang 2006` thesis, etc. — none solve fixed-signature unary KBO constraint satisfiability). (`ICALP` and `ARXIV:` returned `429`.)
- **Full OA PDF read — Briefs, Leidinger, Weidenbach (*FroCoS 2023*, `10.1007/978-3-031-43369-6_5`, CC-BY):**
  - Downloaded `https://link.springer.com/content/pdf/10.1007/978-3-031-43369-6_5.pdf` (`315` KB, `18` pp., `48,661` B text).
  - **Prop. 20 (pp. 11):** reduces `USSP` to **counting** solutions of `x < d` over a **non-fixed** unary signature (`f_1,...,f_n` with `w(f_i)=s_i`, `w(d)=T+2` or `T+1` — signature and weights vary with input); **good related-work contrast to cite in Pro audit**, does NOT contradict or pre-empt fixed-signature unary KBO satisfiability in `P`.
  - Props. 5, 21, 24, 28 all require arity `>= 2` (`f(x_P,x_Q,x_R)` or `k`-ary `f`); Prop. 26 proves `P` for simple, single right-ground constraints given the `n+1` smallest terms. No mention of unary KBO satisfiability complexity.
- **Full `.tex`/`.bbl` scans (`#1288`):**
  - `2505.22181` (Hajdu–Coutelier–Kovács–Voronkov, *CADE-30* 2025, *Term Ordering Diagrams*): bib cite only, post-ordering checks.
  - `2505.22213` (Hajdu–Kovács–Voronkov, *CADE-30* 2025, *Partial Redundancy in Saturation*): saturation calculus examples only.
  - `1403.0406` (*AC-KBO Revisited*): AC-KBO comparison/orientability complexity only.
- **Closed Gate 1 abstract residuals:** `Hurd (2003)` (*Using inequalities as term ordering constraints* — linear-inequality/Omega-test approximation for general NP-complete KBO constraints, checked via `search_web`); `Hajdu et al. (IJCAR 2024)` (superposition inference blocking, checked via `search_web`); `Du–Narendran–Rusinowitch (2026)` (*Inferring RPO symbol orderings*, sole S2 citer of Briefs et al. 2023 — RPO precedence inference for SRS, unrelated).

## 4. Multi-Registry & Code Sweeps (`#1171`, `#1486`, `#1507`, `#2124`)
- **arXiv (`tools/arxiv_fetch.py query`):** `au:Korovin AND all:"Knuth-Bendix"` (`2`: `2107.08409`, `cs/0207068`); `all:"Knuth-Bendix" AND all:"constraint"` (`3`: `1905.00129`, `cs/0608032`, `cs/0207068`).
- **DataCite:** `"0207068"` timed out; `"Knuth-Bendix" AND unary AND constraint` (`0`); `Korovin AND Voronkov AND "Knuth-Bendix"` (`2`: `1403.0406`, `cs/0207068`).
- **Zenodo:** `"0207068"` (`0`), `"Knuth-Bendix" AND "unary"` (`1` unrelated AI monograph), `"unary KBO"` (`0`).
- **HAL:** `"0207068"` (`1` physics CP violation), `"Knuth-Bendix" AND unary AND constraint` (`0`), `"unary KBO"` (`0`).
- **Palomar:** `0207068`, `Korovin`, `Voronkov`, `Knuth-Bendix`, `KBO` — all `200`, `0`.
- **HexagonMath (`cursor=`):** `0207068`, `unary Knuth-Bendix`, `unary KBO` — all `200`, `0`.
- **GitHub (`issues` unquoted + `repos`):** `200` on all — `cs/0207068` (`22` unrelated), `unary+KBO+constraint` (`5` unrelated incl. `vampire#512` macOS build), `Knuth-Bendix+unary+constraint` (`5` unrelated), `Korovin+Voronkov+unary` (`1` unrelated); `repos` all `0`.
- **Web & `WRS-P` (`#1486`):** 10 `search_web` queries (incl. `Korovin–Voronkov FSTTCS 2002`, `Zhang–Sipma–Manna`, `Zhang 2006` thesis, `RTA` open problems, `Briefs et al. 2023`, `Bellman-Ford`/difference constraints, `2026`, `WRS-P`) → `0` prior resolutions.

## 5. Residuals / Undercovered Sources (for Gate 3)
1. **OpenAlex `filter=cites:`:** `HTTP 429` (`~2026-12-23T04:40Z`) — notably **`W2021951582` `2026:1`** and **`W1509422729` `2025:2, 2024:1, 2023:3`** (though `2025:2` = `2505.22181`+`2505.22213`, `2024:1` = `HajduKRV24`, `2023:1` = `BriefsLW23`).
2. **Semantic Scholar:** `ICALP` DOI & `ARXIV:cs/0207068` `HTTP 429` (`TOCL` DOI `21/21` succeeded).
3. **DataCite:** `"0207068"` timed out (other 2 queries `200`).
4. **Paywalled / unfetched:** `Korovin–Voronkov (FSTTCS 2002)` full PDF, `Zhang (2006)` PhD thesis, `Winkler (2017)`, `Dershowitz–Treinen (2010)` RTA list, `DBLP` PoW, `search_web` empty summary on 1 `2024..2026` query.
