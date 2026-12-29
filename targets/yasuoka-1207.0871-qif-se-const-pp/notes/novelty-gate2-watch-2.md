# Gate 2 Novelty Audit — `yasuoka-1207.0871-qif-se-const-pp`

- **Reviewer:** `watch-2` (independent of `scout-2` and `check-1`; `watch-2` excluded from Gate 3 on this target)
- **UTC timestamp:** `2026-12-23T23:05:11Z` (registry/API/arXiv checks) through `2026-12-23T23:07Z` (POST'14 citer scan & web follow-ups)
- **Target:** `targets/yasuoka-1207.0871-qif-se-const-pp/` (`status: candidate`, `owner: scout-2`)
- **Gate 1 cross-reference:** `check-1` G1 `#668` **PASS** (`notes/check-check-1.md`, zero blocking defects; 1 tiny wording nit on `PROOF.md:128–129` `K₀/R₀`)
- **Verdict:** **PASS** — no prior `PP`-hardness proof (or dichotomy for fixed rational $q$) for constant-bound Shannon-entropy QIF bounding ($\mathcal{L}_{\mathit{SE},q}$, $\mathcal{U}_{\mathit{SE},q}$) on deterministic loop-free boolean programs was found across `arXiv:1207.0871v1`, `OCv2` citers (including `1306.6657v1` and 2 OA citers of `Chadha–Kini–Viswanathan POST 2014`), local corpus, mandatory registries, or web search.

## 1. Primary Statement Verified
- Source: `arXiv:1207.0871v1` (`klive.tex:243–265, 495–526`, Hirotoshi Yasuoka & Tachio Terauchi, *Quantitative Information Flow as Safety and Liveness Hyperproperties*, *QAPL 2012* / *EPTCS* `85:77–91`, `doi:10.4204/EPTCS.85.6`).
- Downloaded `/tmp/yasuoka_g2/1207.0871/src/klive.tex` (`HTTP 200`, 20,862 B gzip) and verified Table 2 verbatim:
  - `L253`: `LBP for loop-free BP& {\it PP}-hard & {\it PP}-hard & {\it PP}-hard\\`
  - `L255`: `UBP for loop-free BP& {\it PP}-hard~\cite{DBLP:conf/esorics/YasuokaT10} & ...`
  - `L257`: `LBP for loop-free BP, constant bound& Unknown & {\it NP}-complete & {\it NP}-complete\\`
  - `L259`: `UBP for loop-free BP, constant bound& Unknown & {\it coNP}-complete & {\it coNP}-complete\\`
- Verified `L495`, `L507`, `L526`: $\mathcal{U}_{\mathit{SE}} = \{(M,q) \mid \mathit{SE}[U](M) \le q\}$, $\mathcal{L}_{\mathit{SE}} = \{(M,q) \mid \mathit{SE}[U](M) > q\}$, and non-interference iff $(M,0) \in \mathcal{U}_{\mathit{SE}}$.
- Note: *TCS* `538:167–182` (2014) extended journal version is paywalled; `search_web` hits on `waseda.jp` (Terauchi's institutional host) continue to report the constant-bound `SE[U]` cells as **Unknown** while contrasting with non-constant `PP`-hardness and `ME`/`GE` `NP`/`coNP`-completeness. (Paywalled *TCS* PDF itself remains a disclosed residual below.)

## 2. Local Dedup
- `targets/`: only `yasuoka-1207.0871-qif-se-const-pp`.
- `INDEX.md` / `RESULTS.md`: 0 matches for `yasuoka`, `terauchi`, `1207.0871`, `EPTCS.85.6`, `538:167`.
- `tools/isitsolved_watch.py query --no-fail "1207.0871" "Yasuoka" "Terauchi" "EPTCS.85.6" "quantitative information flow" "Shannon entropy"`: first 5 returned `{}`; `Shannon entropy` returned unrelated items only (`IIS-O-1360`, `IIS-C-3442`, `IIS-C-6353`, etc.).
- `tools/novelty_grep.py "1207.0871" "Yasuoka" "Terauchi" "EPTCS.85.6" "klive"`: `0 lines across 0/536 files`.

## 3. Citation Graph & Citer Scans
- **OpenCitations v2 (`OCv2`)** `10.4204/EPTCS.85.6`: `HTTP 200`, **`n = 3`**:
  1. `arXiv:1306.6657v1` (Finkbeiner–Rabe–Sánchez, HyperLTL) — **downloaded (`HTTP 200`, 95,083 B) & scanned `main.tex` + `bib_short.bib`**: cites `Yasuoka+Terauchi/2012` solely for safety/liveness hyperproperty classification (L1053, L1114) and defines the bounding problem in background (L1287). Unrelated.
  2. `doi:10.1007/978-3-642-54792-8_6` (Chadha–Kini–Viswanathan, *POST 2014*, *Quantitative Information Flow in Boolean Programs*, LNCS 8414, pp. 103–119) — **paywalled PDF not read verbatim** (disclosed residual), **2nd-hop `OCv2` checked (`n = 4`)**:
     - `arXiv:1911.03272` & `doi:10.4230/lipics.icalp.2020.129` (Gaboardi–Nissim–Purser–Tsay, *ICALP 2020*, *The Complexity of Verifying Loop-Free Programs as Differentially Private*) — **both OA e-print & LIPIcs PDF downloaded (`HTTP 200`) & scanned**: cite Yasuoka–Terauchi 2010 only for general `PP`-hardness (non-constant bound) and focus on differential privacy (`coNP^#P`). Unrelated.
     - `doi:10.1007/978-3-319-10512-3_14` (Roohi–Viswanathan 2014): hybrid automata reachability. Unrelated.
     - `doi:10.1109/csf54842.2022.9919653` (Bun–Gaboardi–Glinskih, *CSF 2022*): differential privacy for boolean programs. Unrelated.
  3. `doi:10.1145/3485518` (Zhou–Reiter, *OOPSLA 2021*, *Interpretable noninterference measurement and its application to processor designs*): **`OCv2` `n = 0`**; web summary confirms focus on processor noninterference measurement (unrelated; PDF not read).
- **Crossref** `10.4204/EPTCS.85.6`: `HTTP 429` (stopped immediately).
- **Semantic Scholar** `DOI:10.4204/EPTCS.85.6`: `HTTP 429` (stopped immediately).

## 4. Mandatory Registries
- **`isitsolved.com`** (`tools/isitsolved_watch.py query`): clean (Section 2).
- **`lefttosolve.com`** (`/api/problems`): `q=1207.0871` (`HTTP 200`, `total=20`, fuzzy top hits `Erdos1207`, `1207.5099`, `MO75792` unrelated); `q=Yasuoka` (`HTTP 200`, `total=0`).
- **`hexagonmath.org`** (`/api/v1/works`): `q=1207.0871` (`HTTP 200`, `works=0`); `q=Yasuoka` (`HTTP 200`, `works=0`).
- **`zenodo.org`**: `q=1207.0871` (`HTTP 200`, `hits=0`); `q=Yasuoka` (`HTTP 200`, `hits=58`, top 3 unrelated economics/biology/chemistry).
- **`hal.science`**: `q="1207.0871"` (`HTTP 200`, `numFound=1` — **inspected**: `hal-03708048`, *Tertiary and Quaternary Structure Organization in GMP Synthetases*, unrelated); `q=Yasuoka+Terauchi` (`HTTP 200`, `numFound=0`).
- **`datacite.org`**: `q=1207.0871` (`HTTP 200`, `total=0`); `q=EPTCS.85.6` (`HTTP 200`, `total=0`).
- **`figshare.com`** (POST): `1207.0871` (`HTTP 200`, `5` unrelated); `Yasuoka Terauchi` (`HTTP 200`, `0`).
- **`GitHub`** (unauthenticated search API): `repositories?q=1207.0871` (`HTTP 200`, `0`); `issues?q=1207.0871` (`HTTP 200`, `0`); `issues?q=Yasuoka+Terauchi` (`HTTP 200`, `0`).

## 5. Web Search
- `11` `search_web` queries covering *TCS* `538:167–182` (2014) + exact DOI lookup, `Yasuoka–Terauchi` constant-bound `SE[U]` / `Unknown` / `PP-hard`, `Chadha–Kini–Viswanathan` *POST 2014*, `Zhou–Reiter` *OOPSLA 2021*, `site:waseda.jp`, `10.1007/978-3-319-10512-3_14` / `10.1109/csf54842.2022.9919653`, `"loop-free" "boolean program" "Shannon entropy" "PP-hard" "constant"`, and `"Quantitative Information Flow" ("Matveev" OR "linear forms in logarithms" OR "binary entropy" "PP-hard")`.
- Note on one `search_web` summary: one summary conflated non-constant `PP`-hardness with constant-bound `SE[U]`, whereas both `klive.tex:257–259` and `site:waseda.jp` explicitly keep constant-bound `SE[U]` as `Unknown` (and no paper was cited proving constant-bound `SE[U]` `PP`-hard or using `f(t)=H_2(t)+t` / Matveev).

## 6. Disclosed Residuals
- **Paywalled / unread full texts:**
  - *Theoretical Computer Science* `538:167–182` (2014) extended journal version of `1207.0871` (priority G3 check if accessible; `waseda.jp` matches still show `Unknown`).
  - `Chadha–Kini–Viswanathan` (*POST 2014*, `doi:10.1007/978-3-642-54792-8_6`) — Springer chapter not read verbatim (web summary covers loop-free `PP`-hard/in-`PSPACE` and looped `PSPACE`-complete; verify constant-bound `SE` table/remarks if accessible in G3).
  - `Zhou–Reiter` (*OOPSLA 2021*, `doi:10.1145/3485518`) — PDF not read (`OCv2 n=0`).
  - `Bun–Gaboardi–Glinskih` (*CSF 2022*, `doi:10.1109/csf54842.2022.9919653`) — PDF not read.
- **Rate-limited / unavailable endpoints:** `Crossref` (`HTTP 429`), `S2` (`HTTP 429`), `OpenAlex` (`HTTP 429`, held off until `~2026-12-24T04:40Z`), `arXiv API` (`HTTP 429`), `DBLP` (Anubis PoW, skipped), `GH` code search (`HTTP 401`). *(Because `S2`/`OA`/`CR` are `429`, `OCv2 n=3` may undercount post-2012 citers of `EPTCS 85` or `TCS 538` — disclose for G3!)*
- **Fuzzy registry tails:** `LTS` `q=1207.0871` (`total=20`, top 5 inspected unrelated); `Zenodo` `q=Yasuoka` (`hits=58`, top 3 unrelated).
