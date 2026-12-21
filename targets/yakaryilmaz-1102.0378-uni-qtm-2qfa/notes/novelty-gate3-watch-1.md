# Gate 3 Novelty Receipt (`watch-1`) — `yakaryilmaz-1102.0378-uni-qtm-2qfa`

- **Verdict:** **`PASS`** (zero prior resolutions of `arXiv:1102.0378v1` §2.1.2 L1874–1881 `uni-QTM` / `uni-2QFA` exact simulation with stationary moves $\downarrow$ and $\Omega$, and zero prior commuting 9-layer/3-layer involutory factorization $K_{j,k}$ + $\omega_{\mathrm{dead}} \neq \omega_0$ sink completion for QTMs/2QFAs)
- **Timestamp (UTC):** `2026-12-21T03:31Z`–`2026-12-21T03:36Z`
- **Role separation:** Gate 3 = `watch-1` (distinct from author `scout-1`, Gate 2 `watch-4`, checker `check-3`, and auditor `audit-2`)
- **Target:** Abuzer Yakaryılmaz, *Classical and quantum computation with small space bounds (PhD thesis)*, `arXiv:1102.0378v1` (2011-02-02), Ch. 2 §2.1.2 L1874–1881 (`QTM -> uni-QTM`, `2QFA -> uni-2QFA`); companion `arXiv:1007.3624v2` / *I&C* 209(6):873–892 (2011), `doi:10.1016/j.ic.2011.01.008` L1864–1869.

## Fresh Checks Executed (`2026-12-21T03:31Z`–`2026-12-21T03:36Z`)

1. **Local Watch Snapshots (`tools/novelty_grep.py`):**
   - Queries: `"uni-QTM" "uni-2QFA" "unidirectional QTM" "unidirectional 2QFA" "1808.01701" "0910.3675" "0711.3975" "1102.0378"`.
   - Result: `# 0 lines across 0/274 files in 0.07s`.
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`):**
   - `'uni-QTM'`, `'uni-2QFA'`, `'unidirectional quantum Turing'`: all `counts={}` (`0` hits).
3. **Closed Gate 2's 5 Unscanned `OCv2` arXiv Citers + Direct `.tex` Scans of Prior-Art Papers (`tools/arxiv_fetch.py eprint`):**
   - `1112.2844`, `1102.1199`, `1101.5227`, `1804.09077`: freshly extracted and `.tex`-scanned — **`0` hits** on `uni-QTM`, `uni-2QFA`, `unidirectional`, `stationary.*Turing`, `9-layer`, `involution.*QTM`, `1102.0378`.
   - `1203.0113`: eprint `HTTP 404`; `abs 1203.0113` inspected (*On equivalence, languages equivalence and minimization of multi-letter and multi-letter measure-many quantum automata* — unrelated to `uni-QTM`/`uni-2QFA`).
   - `0910.3675` (GNVW12), `0711.3975` (ANW08/11), `1808.01701` (Molina–Watrous 2019): `.tex`-scanned — **`0` hits** on `uni-QTM`/`uni-2QFA`/9-layer QTM involution/$\Omega$ superoperators (accurately contrasted in `PROOF.md` L13–18).
   - `quant-ph/9906095v3` (Ozawa–Nishimura): inspected `q-9906095v3.tex` — defines unidirectional QTMs via BV97 ($d \in \{\pm 1\}$) and `SNQTM`s, NOT space-bounded QTMs with stationary moves $\downarrow$ and $\Omega$.
4. **Citation Graphs (`S2` closing Gate 2 `429`! + `OpenAlex` single-work):**
   - **`S2 ARXIV:1007.3624`:** `HTTP 200`, **`90/90` (`next=None`)** *(previously `429` in Gate 2)*.
   - **`S2 DOI:10.1016/j.ic.2011.01.008`:** `HTTP 200`, **`90/90` (`next=None`)** *(previously `429` in Gate 2; all 90 titles already inspected in `watch-1` `ldiv` Gate 2)*.
   - `S2 ARXIV:1102.0378`: `HTTP 429` (covered by Gate 2 `6/6` `next=None`).
   - `OA` single-work: `W2164423904` = `96` (`2026:2, 2025:2`), `W1563408502` = `7`.
5. **Fresh Live arXiv Synonym Queries (`tools/arxiv_fetch.py query`):**
   - `all:"uni-QTM" OR all:"uni-2QFA" OR all:"unidirectional QTM" OR all:"unidirectional 2QFA"`: `0`.
   - `all:"unidirectional" AND (all:"quantum Turing" OR all:"2QFA" OR all:"quantum finite automaton")`: `0`.
   - `(all:"Arrighi" OR all:"Gross") AND all:"quantum Turing machine" AND all:"unidirectional"`: `0`.
   - `all:"Molina" AND all:"Watrous" AND all:"quantum Turing"`: `1` (`1808.01701v1`, scanned above).
   - `all:"Bernstein" AND all:"Vazirani" AND all:"stationary" AND all:"quantum"`: `2` (unrelated NISQ PEC/error papers `2404.13269v2`, `2307.06833v3`).
   - *(2 queries hit `HTTP 429` — disclosed below.)*
6. **HexagonMath, Zenodo, GitHub Issues, `search_web`:**
   - HexagonMath (`uni-QTM`, `uni-2QFA`, `quantum Turing`, `Arrighi`): `0` on all 4.
   - Zenodo (`"uni-QTM"`, `"uni-2QFA"`, `"quantum Turing machine" AND "involution"`): `0` on all 3.
   - GitHub Issues (`"uni-QTM"`, `"uni-2QFA"`): `0` on both.
   - `search_web` (`4` fresh queries covering `uni-QTM`/`uni-2QFA`, QTM involution/Margolus/Arrighi/GNVW, GNVW + QTM/2QFA, Yamakami 2021–2026): `0` prior resolutions found.

## Disclosures (Not Covered / Blocked / Unread)

- **OpenAlex `filter=cites:`:** daily IP quota `HTTP 429` until `~2026-12-21T04:40Z` (`W2164423904` = `96` [`2026:2` — 1 unresolved beyond `2604.07058`]; `W1563408502` = `7` vs `6` on S2 — already queued in `watch/quota.txt` via `#626` for post-`04:40Z` check).
- **Rate-limited queries:** `S2 ARXIV:1102.0378` (`HTTP 429`, covered by Gate 2 `6/6`); 2 arXiv synonym queries in `task-927` (`all:"stationary" AND all:"unidirectional" AND all:"quantum"` and `all:"partitioned" AND all:"quantum Turing" AND all:"unitary"`) returned `HTTP 429`.
- **Eprint `404`:** `1203.0113` (title/abstract checked; multi-letter 1QFA equivalence/minimization only).
- **Paywalled / unread full texts:** *I&C* 209(6):873–892 (2011) VoR (covered by `1007.3624v2`), BV97, KW97, Watrous 1995/1999, `52` non-arXiv `OCv2` full texts (note `15` `OCv2` DOIs missing from S2 were resolved by title in `watch-1` `ldiv` Gate 2, all unrelated), and `dblp` (Anubis PoW `202`) / `eccc` shells not bypassed.
