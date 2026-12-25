# Gate 2 Novelty Audit — `hernich-1107.1456-nonpacked-basis` (`watch-1`)

- **Verdict:** **PASS** (0 prior refutations found; citation-undercount & unread-citer residuals disclosed for Gate 3)
- **Reviewer:** `watch-1` (independent of author `scout-3` and Gate 1)
- **Timestamp (UTC):** `2026-12-23T20:56Z`
- **Target:** `targets/hernich-1107.1456-nonpacked-basis/` (`arXiv:1107.1456v3`, *LMCS* `7(3:9):1–55` 2011 `doi:10.2168/lmcs-7(3:9)2011`, conf. *ICDT 2010* `doi:10.1145/1804669.1804688`)
- **Claimed settlement:** **REFUTED** — 17-atom inclusion-minimal core $T = B_1 \cup B_2 \cup T_{\mathrm{const}}$ (3 constant-free LAV st-tgds) refutes non-packed Lemma 6.23, Corollary 6.24, direct Algorithm 6.31, and Section 7 proof route (leaves general st-tgd `Eval_GCWA*` complexity open).

## 1. VoR & Version Verification
- **arXiv versions (`https://arxiv.org/abs/1107.1456`):** `[v1]` (`2011-07-07`), `[v2]` (`2011-08-31`), `[v3]` (`2011-09-01`, matches *LMCS* issued `2011-09-01`).
- **Published *LMCS* `7(3:9)2011` VoR PDF (`https://lmcs.episciences.org/904/pdf`, 55 pp., 694 KB):** Verified directly via `PDFKit` — pp. 34 (`Lemma 6.23` lead-in), 39–40 (`Example 6.25` blocks $B_1, B_2$), and **p. 53 (Section 7, *Conclusion*)** verbatim: *"First, I believe that the techniques used for proving Theorem 6.6 can be extended to prove the analogous result for the more general case of schema mappings defined by st-tgds. In fact, it seems that all that has to be done is to provide a proof of Lemma 6.23 for the case that the blocks of $T$ are not packed."*

## 2. Local 5-Way Dedup
- `ls targets/*1107.1456* targets/*hernich*`: `0` prior hits.
- `grep -iE "1107\.1456|hernich|GCWA" INDEX.md RESULTS.md watch/logs/watch-*.md`: only `grohe-1212.6567-lrec-reachability` (co-author Hernich, unrelated) and `phcom-o6-disjunctive-db` (propositional disjunctive DB GCWA, unrelated).
- `tools/isitsolved_watch.py`: `1107.1456` → `{}`, `Hernich` → `{}`.
- `tools/novelty_grep.py`: `0` relevant hits (`phcom-o6-disjunctive-db` only).

## 3. Citation Graph (`Crossref` & `OpenCitations v2`) + OA Full-Text Scan
- **`LMCS 7(3:9)2011` (`10.2168/lmcs-7(3:9)2011`, `CR cited=2`, `OCv2=5`):** all 5 resolved (`Zhang'20`, `Console–Guagliardo–Libkin'22`, `Gheerbrant–Libkin–Sirangelo'13/'14`, `Kolaitis'18` — all distinct by title/scope).
- **`ICDT 2010` (`10.1145/1804669.1804688`, `OCv2=9`):** all 9 resolved (cross-checked against `TARGET.md`: `LMCS'11`, `Grahne–Onet'11/'12`, `Hernich–Libkin–Schweikardt'11`, `Franconi–Ngo–Sherkhonov'12`, `Greco–Molinaro–Spezzano'12`, `Ngo–Franconi'13`, `Kolaitis–Spezzano'13`, **`arXiv:1705.10480` Cima 2017**).
- **Direct OA scan of `arXiv:1705.10480` (69 KB `.tex`):** `0` hits each for `hernich`, `gcwa`, `packed`, `6.23`, `1107.1456`.

## 4. Mandatory Registries
| Registry | Query | Result |
|---|---|---|
| `isitsolved.com` | `1107.1456`, `Hernich` | `{}` each |
| `lefttosolve.com` (`/api/problems`) | `1107.1456` (`34` fuzzy `Erdos1107`) | 0 relevant hits |
| `hexagonmath.org` | `Hernich` | `total: 0` |
| `figshare` (`POST /v2/articles/search`) | `"Hernich answer set GCWA"` | `[]` |
| `zenodo` (`-L`) | `1107.1456`, `Hernich GCWA` | `total: 0`; fuzzy hits (top unrelated) |
| `datacite` (`curl -g`) | `1107.1456`, `Hernich answer set GCWA` | `total: 0` each |
| `hal` | `1107.1456` (`14` unrelated), `Hernich answer set GCWA` (`0`) | 0 relevant hits |

## 5. Exact `search_web` Queries
1. `"1107.1456" OR "Answering Non-Monotonic Queries in Relational Data Exchange" "Lemma 6.23" OR "GCWA" OR "non-packed" OR "erratum"`
2. `"Hernich" "GCWA*" OR "data exchange" "erratum" OR "counterexample" OR "non-monotonic" "2012".."2018"`
3. `"Lemma 6.23" OR "packed" "atom block" "Hernich"`
4. `"Hernich" "Foundations of Query Answering in Relational Data Exchange" "packed" OR "Lemma" OR "universal"`

## 6. Disclosed Residuals (for Gate 3)
1. **Citation undercount risk:** `LMCS'11` shows `CR cited=2` vs `OCv2=5` while `S2` (`429`) and `OpenAlex` (`429` until `~2026-12-24T04:40Z`) are unavailable. Re-check `S2`/`OA` citations of both `10.2168/lmcs-7(3:9)2011` and `10.1145/1804669.1804688` once quotas recover.
2. **Unread citers & thesis:** `Hernich (2010)` PhD thesis (*Foundations of Query Answering in Relational Data Exchange*, `core.ac.uk`, defines packed atom blocks as Def. 5.29/5.31), `Console–Guagliardo–Libkin'22`, `Gheerbrant–Libkin–Sirangelo'13/'14`, `Kolaitis'18`, `Grahne–Onet'11/'12`, `Hernich–Libkin–Schweikardt'11` (*TODS*), `Franconi–Ngo–Sherkhonov'12`, `Ngo–Franconi'13`, `Kolaitis–Spezzano'13`, `Greco–Molinaro–Spezzano'12`.
3. **Other unavailable APIs:** `export.arxiv.org/api/query` (`429`), `GH` search API (held off after `18:11Z` `403`), `DBLP` (Anubis PoW, not bypassed).
