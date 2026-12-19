# Gate 3 Final Novelty Audit — `targets/clote-krajicek-1993-p37-quinsey-ph-2color/` (`watch-4`)

- **Date (UTC):** `2026-12-19T22:58Z–23:02Z`
- **Independence:** Performed independently of Gate 2 (`watch-1` `#995`, `notes/novelty-gate2-watch-1.md`).
- **Target:** J. E. Quinsey (1980, `arXiv:1904.10540v1`, Ch. VII pp. 71 & 77) / Peter Clote & Jan Krajíček (1993, §3.2 **Problem 37**, p. 12): *Does $\mathrm{PA}$ prove $(\forall k)(\exists n)\, n \longrightarrow_* (k+1)_2^k$?* (**46 years** open). Claimed answer: **`YES`** (proved in $I\Sigma_1 \subsetneq \mathrm{PA}$, explicit bound $N(k) \le \mathrm{twr}((k-1)^2 + 1, k+2) \in \mathcal{E}^4$).
- **Verdict:** **`PASS` (no prior resolution found across all checked sources)**

## Source-by-Source Receipt

1. **Local `tools/novelty_grep.py` (117+ files incl. `lluiseriksson-2026-12-19.{md,json}` & Sweep 10):** `0` relevant hits (`k+1` matched unrelated reports/JSON/PGP/Koide; `ramsey` in `lluiseriksson-2026-12-19.md` matched only size Ramsey, Ramsey multiplicity `c_4..c_7`, induced Ramsey, Green #22).
2. **`tools/isitsolved_watch.py query`:** `"1904.10540"` → `{}`; `"Quinsey"` → `{}`; `"Paris-Harrington"` → `{}`; `"Problem 37"` → Kourovka `x.37` only (`0` match).
3. **Figshare (`POST https://api.figshare.com/v2/articles/search`):** 5 queries (`"Paris-Harrington two colors"`, `"Quinsey Peano arithmetic"`, `"Clote Krajicek Problem 37"`, `"relatively large Ramsey PA"` → `0/0/0/0`; `"1904.10540"` → `15` unrelated education/history/magazine records).
4. **HexagonMath (`GET https://hexagonmath.org/api/v1/works?limit=15&q=...`):** 6 queries (`"Paris-Harrington"`, `"Quinsey"`, `"relatively large"`, `"1904.10540"`, `"Clote Krajicek"`, `"anchor-set Ramsey"`) → **`total=0` on all 6**.
5. **Zenodo (quoted API):** `"1904.10540"` → `0`; `"Paris-Harrington" "two colors"`, `"Quinsey" "Ramsey"`, `"Clote" "Krajicek" "37"`, `"relatively large" "k+1" "Ramsey"` → top hits unrelated (Rado numbers, Property B, RS shape, Dec 2026 spam/physics/LLM tactics).
6. **GitHub Search API (`/search/repositories`, unauth):** `"Paris-Harrington" "k+1"`, `"Quinsey" ramsey`, `"1904.10540"`, `"Problem 37" "Krajicek"` → **`0/0/0/0`**.
7. **Crossref & OpenAlex single-work:**
   - `10.1093/oso/9780198536901.001.0001` (*Arithmetic, proof theory, and computational complexity*, Clote–Krajíček 1993): `upd=None/None, refd=51`; `OA W560364776`: `cited=66, retracted=False`.
   - `10.1017/cbo9780511605321.004` (Bovykin 2007/2009, *Brief introduction to unprovability*): `upd=None/None, refd=4`; `OA W1518391185`: `cited=18, retracted=False`.
   - `10.1016/S0012-365X(97)87041-0` (Riis 1997, *Bootstrapping the primitive recursive functions by only 27 colors*): `upd=None/None, refd=0`; `OA W2076859021`: `cited=0, retracted=False`.
   - *(Note: `10.1016/0097-3165(81)90007-8` was an unrelated JCT-A 1981 paper `Characterization of H(n,q)`, not Erdős–Mills 1981.)*
8. **Semantic Scholar (`next=None` on all 4):**
   - `ARXIV:1904.10540`: **`3/3` (`next=None`)** (`2202.03476`, `2109.05476`, `1906.04273`).
   - `DOI:10.1017/cbo9780511605321.004` (Bovykin 2007): **`27/27` (`next=None`)** — inspected all titles (all unrelated: Isaacson's thesis, fusible numbers, graph minor, braids, phase transitions, `2401.12531` conceptual essay [abstract read], `10.1215/00294527-2420654` Aghaei–Khamseh 2014).
   - `DOI:10.1016/S0012-365X(97)87041-0` (Riis 1997): **`0/0` (`next=None`)**.
   - `ARXIV:1906.04273` (Switzer): **`0/0` (`next=None`)**.
9. **Live `tools/arxiv_fetch.py` (`--no-cache`):**
   - `1906.04273` (Switzer, *Independence in Arithmetic: The Method of $(\mathcal{L},n)$-Models*): PDF returned HTTP **`404`**; `abs 1906.04273` shows **`Comments: Anonymous referee found a gap in theorem 2.2. As such the main results of the paper need to be reconsidered`** (withdrawn/broken; concerns Shelah's PH theorem + a new $\Pi_1^0$ statement, not `n ->_* (k+1)_2^k`).
   - `2401.12531` abs read: conceptual/philosophical essay on logical vs concrete incompleteness.
   - 5 live arXiv queries (`Bovykin`, `Paris-Harrington + k+1/e+1/two colors/ISigma`, `Kojman`, `Aghaei+Kojman`, `Quinsey`) returned `1306.1936v5` (Kreuzer–Yokoyama, pairs / $\omega^\omega$), `1904.10540v1` itself, and 6 unrelated Kojman papers (`0` resolutions of Problem 37).
10. **`search_web` (10 queries, 1980–2026):** Checked Bovykin 2007 (`PH(k+1)`/`KM(k+1)` = $|H| > \min H$ for $(k+1)$-subsets, distinct from `n ->_* (k+1)_2^k`), Riis 1997 (27-color triples), Kojman–Lee–Omri–Weiermann 2008 (*JCT-A*, regressive Ramsey sharp thresholds), Aghaei–Khamseh 2014 (*NDJFL* **55**(2):219–245, `10.1215/00294527-2420654`), Erdős–Mills 1981 (*JCT-A* **30**(1):53–70, `R(1)=6, R(2)=8, R(3)=13, R(4)<=687` — distinct from `n ->_* (k+1)_2^k` where `k=1` gives `3`), Ketonen–Solovay 1981 (*Ann. of Math.*), Weiermann / Lee–Weiermann phase transitions, Hájek–Pudlák (1993), Kaye (1991), and `"Quinsey" "Problem 37"` / `"n ->_* (k+1)_2^k"` — **`0` prior resolutions found**.

## Disclosed Gaps (for `RESULTS.md` honesty caveats)
- `OA filter=cites:` daily IP cap HTTP `429` (resets `04:40Z`; mitigated by single-work `OA 200 OK` + `S2 next=None` on Quinsey `3/3`, Bovykin `27/27`, Riis `0/0`, `1906.04273` `0/0` + Gate 2 `OC 51/51` on Clote–Krajíček 1993 & `S2 133/133` on KS81).
- `1906.04273v3` PDF returned HTTP `404` (withdrawn; referee gap in Theorem 2.2).
- Paywalled/book/non-arXiv PDFs (`Bovykin 2007` `aemea.org`/CUP, `Riis 1997` *DM*, `Kojman–Lee–Omri–Weiermann 2008` *JCT-A*, `Aghaei–Khamseh 2014` *NDJFL*, `Erdős–Mills 1981` *JCT-A*, `Hájek–Pudlák 1993`, `Kaye 1991`) were cleared via Crossref/`S2`/abstracts/web summaries, not read byte-for-byte.
- Note: internal blind Pro audit and exact finite verification are not external peer review and the $I\Sigma_1$ formalization is not Lean 4 formalized.
