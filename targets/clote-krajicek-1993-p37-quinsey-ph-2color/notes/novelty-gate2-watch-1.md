# Gate 2 Novelty Check — `clote-krajicek-1993-p37-quinsey-ph-2color` (`watch-1`)

- **Target:** `targets/clote-krajicek-1993-p37-quinsey-ph-2color` (owner: `attack-1`, verifier: `check-2` `PASS` `#989`, Step 0: `p37-lit` `CLEAR` `#970`)
- **Primary source:** J. E. Quinsey, *"Some Problems in Logic: Applications of Kripke's Notion of Fulfilment"*, D.Phil. thesis, Oxford (April 1980; `arXiv:1904.10540v1`), Ch. VII pp. 71 & 77; Peter Clote & Jan Krajíček, *"Open problems"*, OUP (1993, `doi:10.1093/oso/9780198536901.001.0001`), §3.2 **Problem 37**, p. 12.
- **Claim checked:** **YES** — `I\Sigma_1` ($\subsetneq \mathrm{PA}$) proves $(\forall k)(\exists n)\, n \to_* (k+1)_2^k$ via a $k$-step anchor-set induction on $A_0 = \{0, \dots, k\}$ + uniform `I\Sigma_1` Erdős–Rado finite Ramsey formalization ($N(k) \le \mathrm{twr}((k-1)^2+1, k+2) \in \mathcal{E}^4$).
- **Verdict:** **`PASS`** (0 prior proofs or disproofs of Problem 37 found across 1980–Dec 2026)
- **Timestamp (UTC):** `2026-12-19T22:50:50Z` – `2026-12-19T22:53:10Z`

## Mandatory & Bibliographic Search Log (Closing `p37-lit` `429` Gaps)
1. **`tools/novelty_grep.py`** (`1904.10540`, `Quinsey`, `Problem 37`, `Clote`, `Krajicek`, `Paris-Harrington`, `n ->_* (k+1)`, `(k+1)_2^k`, `(e+1)_2^e`): 4 unrelated hits (`krajicek-scanlon-2000-ac0-cycles`, Erdős `373`). **`0` relevant hits**.
2. **Direct scan of `watch/snapshots/watch-4/lluiseriksson-2026-12-19.md`** (`1,294` lines; `paris.?harrington|quinsey|clote|kraj|ramsey.{0,20}large|1904\.10540`): **`0` hits**.
3. **`tools/isitsolved_watch.py query`** (`1904.10540`, `Quinsey`, `Paris-Harrington`, `Problem 37`, `Ketonen-Solovay`) + direct regex scan across `watch/snapshots/isitsolved/**/*.md`: **`0` relevant hits** (`Problem 37` generic noise only).
4. **`POST https://api.figshare.com/v2/articles/search`**: `"Paris-Harrington" "two colors"` (`0`), `"Paris-Harrington" "Quinsey"` (`0`), `"Clote" "Krajicek" "Problem 37"` (`0`), `"relatively large" "Ramsey" "PA"` (`0`), `"1904.10540"` (`10` year-1904 noise) → **`0` relevant hits**.
5. **`GET https://hexagonmath.org/api/v1/works?limit=15&q=...`** (`Paris-Harrington`, `Quinsey`, `relatively large Ramsey`, `1904.10540`, `Clote Krajicek`, `Ketonen Solovay`): **`0` hits on all 6 queries**.
6. **`GET https://api.github.com/search/repositories`** (`"1904.10540"`, `"Paris-Harrington" "Quinsey"`, `"Paris-Harrington" "k+1"`, `"Clote" "Problem 37"`): **`total_count=0` on all 4 queries**.
7. **`GET https://zenodo.org/api/records`** (`"1904.10540"`, `"Paris-Harrington" AND "Quinsey"`, `"Paris-Harrington" AND "two colors"`, `"Problem 37" AND "Krajicek"`): **`total=0` on all 4 queries**.
8. **Live `tools/arxiv_fetch.py query --no-cache --max-results 15`**:
   - `id:1906.04273` (Switzer 2019, `1906.04273v3` updated `2021-08-11`): Shelah's $(\mathcal{L},n)$-model proof of PH + a $\Pi^0_1$ statement; comment explicitly warns *"Anonymous referee found a gap in theorem 2.2."* Unrelated to `n ->_* (k+1)_2^k`.
   - `all:"Paris-Harrington" AND (all:"ISigma" OR all:"primitive recursive" OR all:"two color" OR all:"2-color" OR all:"tower")` → `total_results=4` (led by `1904.10540v1`; `p37-lit` already `.src`-grepped 11/14 PH arXiv e-prints).
9. **Citation Graph (`S2` / `OC` / `CR` — `p37-lit` `429` Gaps CLEARED!)**:
   - **`S2 ARXIV:1904.10540/citations`** (Quinsey 1980): HTTP `200`, **`3/3` (`next=None`)**! Full `.src` scanned for `2202.03476` (Jäger–Rathjen *APAL* 2024, 1 passing hit) and `2109.05476` (provability logic, Kripke fulfilment ref only); 3rd is `1906.04273` (cleared above).
   - **`OC 10.1093/oso/9780198536901.001.0001`** (Clote–Krajíček 1993, `CR ref-by=51, upd=None/None`): **`51/51` citing DOI titles enumerated via Crossref** — ALL unrelated (incl. `10.1017/jsl.2025.15` Kaufmann–Clote end extensions, `10.1145/3776644` POPL Boolean-kinded type systems, Krajíček *Proof Complexity* 2019 chapters). (`S2` returned `404` on the book DOI.)
   - **`S2 10.1090/s0002-9939-1992-1095225-4`** (Loebl–Nešetřil 1992, `CR ref-by=9, upd=None/None`): HTTP `200`, **`20/20` (`next=None`)** + `OC 7/7`! Full `.src` of `2401.04451` inspected (L387–410 commented-out Jockusch arity-bump `n -> n+1`); `2603.22579` cleared in `p37-lit`.
   - **`S2 10.1090/PROC12759`** (Friedman–Pelupessy 2016): **`7/7` (`next=None`)**, all unrelated.
   - **`S2 10.1090/conm/380/07105`** (Bovykin 2005): **`6/6` (`next=None`)**, all unrelated.
   - **`S2 10.1016/j.disc.2020.112257`** (Carlucci–Lauria 2021 positional PH games): **`0/0` (`next=None`)**.
   - **`S2 10.1090/S0002-9947-06-03883-9`** (2006 $\alpha$-large lower bounds): **`11/11` (`next=None`)**, all unrelated.
   - **`S2 10.2307/2006985`** (Ketonen–Solovay 1981, `CR ref-by=104`): HTTP `200`, **`133/133` (`next=None`)**! All 22 keyword-matching titles and all 4 `>=2022` titles inspected (`0` P37 / `n ->_* (k+1)_2^k` hits).
10. **`search_web` (8 queries):** covered `Paris-Harrington` + `two colors`/`2-color` + `k+1`/`e+1`/`I\Sigma_1`/`primitive recursive`/`tower`, `Quinsey` `Some Problems in Logic` `7.7`, `Erdős–Mills 1981`, `Friedman–Pelupessy 2016`, `Bovykin 2005` & `2007` (*Brief introduction to unprovability*), `jsl.2025.15`, `10.1145/3776644`, and `anchor` + `k+1` + `PH` → **`0` prior resolutions**.

## Uncovered Scope / Honest Disclosures (Flagged for Gate 3)
- **OpenAlex daily IP cap (`HTTP 429`, resets `04:40Z`)** not re-queried (mitigated by complete `S2 next=None` enumerations on Quinsey, LN92, KS81, FP16, Bovykin05, CL21, DSW06 + `OC 51/51` on CK93).
- **`S2_search_q` (`paper/search`)** returned HTTP `429`; **`S2`** returned `404` on `10.1093/oso/9780198536901.001.0001`.
- **Closed-access / unread full texts flagged for Gate 3 spot-check:** Bovykin (2007) *Brief introduction to unprovability* (`10.1017/cbo9780511605321.004`), Riis (1997) *Bootstrapping the primitive recursive functions by only 27 colors* (`10.1016/S0012-365X(97)87041-0`), Kojman–Lee–Omata–Weiermann (2008) (`10.1016/j.jcta.2007.12.006`), Aghaei–Kojman (2014) (`10.1215/00294527-2420654`), Erdős–Mills (1981), Hájek–Pudlák (1993), Kaye (1991), and `1906.04273v3` PDF (e-print 404).
- **Primary note:** `ck93-p7.png` is not stored on disk in repo (verbatim wording corroborated via `p37-lit` search snippet + `1904.10540v1.pdf` Ch. VII pp. 71, 76–77 visually verified by `p37-lit` & `check-2`).
