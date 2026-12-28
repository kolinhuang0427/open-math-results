# Gate 2 Novelty Audit — `halpern-cs0312037-le-lpp-exp`

- **Reviewer:** `watch-3` (independent of author `scout-1` and Gate 1 `check-1`; `watch-3` **cannot** serve Gate 3 on this target).
- **Verdict:** **`PASS`** (with honest residuals disclosed below).
- **Audit window (UTC):** `2026-12-23T06:23:01Z–06:24:37Z`.
- **Target:** Joseph Y. Halpern & Riccardo Pucella, *"Characterizing and Reasoning about Probabilistic and Non-Probabilistic Expectation"*, `arXiv:cs/0312037v2` (*J. ACM* **54**(3), Art. 15, June 2007, `doi:10.1145/1236457.1236462`), `expectationcorr.tex:L2611–2640` — whether translating $\mathcal{L}^E$ to $\mathcal{L}^{QU}$ over $\mathcal{M}^{\mathrm{bel}}$ and $\mathcal{M}^{\mathrm{poss}}$ admits a shorter (subexponential) translation (**NO**: $\ge 2^n - 2$ distinct $\ell(\phi_j)$ subformulas).

## 1. Source Verification

- **`tools/.arxiv_cache/eprint/cs_0312037.src` (SHA-256 `7dd3b2ffa56f612dd85ced083cce312eec343ddb52dca9976bf255339150e478`, `expectationcorr.tex` 8,614 lines):** Verified `L2601–2655` verbatim — exact match (`L2636–2640`: *"However, now the translation from $f$ to $f^T$ can cause an exponential blowup in the size of the formula; we do not know if there is a shorter translation."*).
- **CrossRef (`10.1145/1236457.1236462`, `200 OK`):** *J. ACM* **54**(3), Art. 15 (2007-06), `cites: 1`.

## 2. Exact `12 == 12` Citation Closure & `.src` Scans

- **OpenAlex single-work (`200 OK`):** `W2073889093` (`cited_by_count: 12`, `counts_by_year: [2026:1, 2025:1, 2020:1, 2019:2, 2013:3, 2012:1]`).
- **Semantic Scholar (`ARXIV:cs/0312037` AND `DOI:10.1145/1236457.1236462`, both `200 OK`):** **exact identical `12/12`, `next=None`** matching `OA c=12`!
  - **`.src`-scanned ALL `4/4` arXiv citers** (`tools/arxiv_fetch.py eprint`):
    1. `[2026]` **`2602.14890`** (*Lifted Relational Probabilistic Inference via Implicit Learning*): cites `Halpern & Pucella` in `main.tex:L192` / `references.bib:L741` solely for lifted SOS refutations (`0` blowup/belief/possibility hits).
    2. `[2025]` **`2505.04115`** (*Polynomial-Time Relational Probabilistic Inference in Open Universes*): cites HP07 solely for expectation constraints in SOS refutations (`main.tex:L142,212,273`).
    3. `[2018]` **`1806.11204`** (*Polynomial-time probabilistic reasoning with partial observations*): cites HP07 solely for linear-inequality probability/expectation reasoning (`sosinf-starai.tex`).
    4. `[2013]` **`1310.0768`** (*Upper-Expectation Bisimilarity and Real-valued Modal Logics*): `.bbl:L127` only (`0` body hits on translation blowup).
  - Remaining 8 citers (titles/topics checked): `Zhou+'20` (*Basic Utility Theory for Belief Functions*, ECAI'20), `Godo & Marchioni 2013/2015` (*Logics for Non-Cooperative Games with Expectations*, confirmed via `search_web`), `Bresciani 2011/2013` (*UTP probabilistic program verification* thesis), `ESSLLI 2009` course notes, `Fibring Logics 2009` (`OCv2 1/1`, `10.1007/978-3-0346-0145-0_29`). None concerns $\mathcal{L}^E \to \mathcal{L}^{QU}$ succinctness over $\mathcal{M}^{\mathrm{bel}}$ / $\mathcal{M}^{\mathrm{poss}}$.
- **OpenCitations v2 (`200 OK`):** `1/1` (`10.1007/978-3-0346-0145-0_29`, in `S2`).

## 3. Registries, Repos, & Web

- **`tools/novelty_grep.py`:** `0/466` files. Local `1337-solved-conjectures/`: `0` hits.
- **`tools/isitsolved_watch.py query --no-fail` (`5/5`):** `0312037`, `1236462`, `Pucella`, `Halpern expectation` → `{}`; `uncertainty expectation` → `1` unrelated ECDLP report.
- **DataCite (`-g`):** `1236462` → `1` (`neon0b3ce` mosquito specimen); `Halpern Pucella expectation` → `0`; `0312037` timed out.
- **Zenodo:** `"0312037"` → `1` (`5102618` *Temnothorax wilsoni* ant); `"1236462"` `0`; `"Halpern Pucella expectation"` `0`.
- **HAL:** `"0312037"` → `1` (`hal-00377869` fusion plasmas); `"1236462"` `0`; `"Halpern Pucella expectation"` `0`.
- **Figshare v2 POST (`3/3`):** `0` hits. **HexagonMath (`3/3`, `200 OK`):** `0` hits. **Palomar (bare URL, `200 OK`, `rev=3950`):** `0` hits.
- **GitHub REST API (`200 OK`):** `"0312037"` `15` (top 3 noise); `"1236462"` `33` (top 3 noise); `"Halpern" "Pucella" expectation` `0`; `org:the-omega-institute "Pucella"` `0`; `repo:1337isnot1337/solved-conjectures "Pucella"` `0`; `repo:LuminaBench/solved-conjectures "Pucella"` `0`; `repositories?q="0312037"` `0`.
- **`search_web` (`4` queries):** checked `cs/0312037`, `1236457.1236462`, Halpern's *Reasoning about Uncertainty* (2003 / 2nd ed. 2017), Godo–Marchioni 2013, and `L^E` vs `L^{QU}` exponential blowup — `0` prior lower-bound proofs found.

## 4. Honest Residuals (for Gate 3)

1. **`OA filter=cites:` `HTTP 429`** (daily budget exhausted at `~06:08Z`, resets `~2026-12-24T04:40Z`), **already closed via exact `S2 12/12 == OA c=12` match**!
2. **Paywalled / unopened non-arXiv items:** *J. ACM* 54(3) Art. 15 VoR (not diffed against `cs/0312037v2`), *Reasoning about Uncertainty* (2003/2017), `ECAI'20` `Zhou+'20` (`FAIA200402`), `Godo–Marchioni'13/'15`, `Bresciani'13` thesis, `ESSLLI'09`, `Fibring Logics'09`.
3. **Minor timeouts/limits:** `DC[0312037]` timeout; `GH["cs/0312037"]` hit unauth `403` (global `"0312037"`/`"1236462"`/`"Halpern" "Pucella"` already `200 OK`); `arXiv query` skipped (`429` seen earlier); `DBLP` Anubis PoW.
