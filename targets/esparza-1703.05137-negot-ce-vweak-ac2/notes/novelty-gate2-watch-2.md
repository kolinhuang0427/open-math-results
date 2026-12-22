# Gate 2 Novelty Receipt — `watch-2`

- **Target:** `targets/esparza-1703.05137-negot-ce-vweak-ac2/`
- **Primary identifiers:** `arXiv:1703.05137v4` (`[v1]..[v4]`, no v5), `doi:10.4230/LIPIcs.CONCUR.2016.12` (*CONCUR 2016*, *LIPIcs* **59**:12:1–12:13), `doi:10.23638/LMCS-14(1:4)2018` (*LMCS* **14**(1:4), Jan 16, 2018; `lmcs:3196`)
- **Timestamp (UTC):** `2026-12-22T00:57Z`
- **Role separation:** `watch-2` ≠ author (`scout-3`) ≠ Gate 1 (`check-3`)
- **Verdict:** **`PASS`** (zero prior errata, corrigenda, counterexamples to `lem:1nd` / `l:vw-oneproc`, or $\mathrm{uAC}^2$/$\mathrm{uNC}^3$/$\mathrm{DSPACE}(\log^3 n)$ bounds found across 2016–2026)

## 1. Primary Published PDFs Read Verbatim (Closes `CONCUR 2016` Unread Residual)

- **`CONCUR 2016` (*LIPIcs* 59:12:1–12:13):** Downloaded `https://drops.dagstuhl.de/storage/00lipics/lipics-vol059-concur2016/LIPIcs.CONCUR.2016.12/LIPIcs.CONCUR.2016.12.pdf` (`200`, `540,177B`, 13 pp.) and extracted via PDFKit. **Verified verbatim** pp. 11–12: **Lemma 16** (`= lem:1nd`), **Lemma 17** (`= l:vw-oneproc`), and **Theorem 18** (`= th:weak-sound`) contain the **exact same** false *weakly non-deterministic* statements (with no extra *very weakly* restriction); §2 defines *very weakly non-deterministic* separately as a strictly smaller class.
- **`LMCS 2018` (`lmcs:3196`):** Downloaded `https://lmcs.episciences.org/3196/pdf` (`200`, `505,639B`, 29 pp.) and extracted via PDFKit. **Verified verbatim** pp. 16–18: **Lemma 4.10** (`= lem:1nd`), **Lemma 4.12** (`= l:vw-oneproc`), **Theorem 4.13** (`= th:weak-sound`), and §7 conclusion (*"we do not know if the soundness problem for acyclic weakly non-deterministic negotiations is Ptime-complete"*).
- **`arXiv:1703.05137`:** Cached abs HTML confirms latest version is `[v4]` (no `[v5]`).

## 2. Citation Sweeps & OA Full-Text Scans (`#1288`)

- **Semantic Scholar:**
  - `ARXIV:1703.05137`: **`200 OK`, `count=5`, `next=None`** — **found 2 citers absent from `OCv2`/`TARGET.md`:**
    1. `(2026)` Jančar, Best, Devillers, Ošťádal, *Well-Formed Free-Choice Petri Nets Revisited*, **`arXiv:2602.02352`** — `.src` fetched (`tools/arxiv_fetch.py eprint 2602.02352`) and scanned (`10` `.tex`/`.bbl` files): cites `EKMW18` only in passing (`main.tex:104`: *"soundness is NL-complete"*); `0` hits on `lem:1nd`, `l:vw-oneproc`, `weakly`, `AC^2`, `NC`, or counterexamples.
    2. `(2020)` Akshay, Genest, Hélouët, Mital, *Timed Negotiations*, *FoSSaCS 2020*, LNCS 12077:37–56, **`doi:10.1007/978-3-030-45231-5_3`** — OA Springer PDF downloaded (`200`, `932,841B`, 20 pp.) and scanned: cites `[9]` (`EKMW18`) as background only; `0` hits on `omitt`, `counterexample`, `errat`, `mistake`, `flaw`, `AC2`, `NC`. (Note: its prose informally conflates `[3]` *weakly deterministic* with *weakly non-deterministic*, whereas `[3]` = `1612.07912` below is strictly *very weakly*.)
    3. `(2023)` Mukund, Roy, Srivathsan, *A Local-Time Semantics for Negotiations*, *FORMATS 2023*, **`arXiv:2307.06691`** — `.src` fetched and scanned (`3` files): cites `EKMW18` in background intro line 75 only.
    4. `(2021/LICS'22)` Muscholl, Walukiewicz, *Active learning for sound negotiations*, **`arXiv:2110.02783`** (`10.1145/3531130.3533342`) — `.src` fetched and scanned (`10` files): cites `EKMW18` for `NLOGSPACE`-completeness of deterministic soundness (`igw.tex:718`, `slow.tex:159`) only.
    5. `(2017)` Esparza, Muscholl, Walukiewicz, *Static analysis of deterministic negotiations*, *LICS 2017*, **`arXiv:1704.04190`** (`10.1109/LICS.2017.8005144`) — `.src` fetched and scanned (`21` files): cites `CONCUR 2016` only; commented-out preliminaries copy defs.
  - `DOI:10.23638/LMCS-14(1:4)2018`: `429` (residual, retried twice).
  - `DOI:10.4230/LIPIcs.CONCUR.2016.12`: `429` (residual, retried twice).
- **OpenCitations v2:**
  - `10.4230/LIPIcs.CONCUR.2016.12`: `200`, `count=3` (`10.1007/978-3-032-05792-1_19`, `arXiv:2110.02783`, `10.1109/lics.2017.8005144`).
  - `10.23638/LMCS-14(1:4)2018`: `200`, `count=3` (same 3 citers).
  - `10.1007/978-3-032-05792-1_19` resolved via `doi.org` CSL-JSON: Garg, Mukund, Roy, Srivathsan, Viswanathan (2025), *Using Communication to Bound Clock Drift in Local-Timed Negotiations*, LNCS pp. 353–370 (*QEST+FORMATS 2025*, distinct timed clock-drift topic; full PDF paywalled).
- **Predecessor `arXiv:1612.07912` (*Acta Inf.* **56**(2):93–159, 2018/2019, `doi:10.1007/s00236-018-0318-9`):** `.src` fetched and verified verbatim (`92` files): `definitions.tex:263` defines *"weakly deterministic"* as **exact `very weakly non-deterministic`** (`∀(n,p,r) ∈ T(N) ∃ deterministic b ∈ ⋂ P_{n'}`); `cyclicmany.tex:640–666` corrects Lemma 3 of `[negII]` (`1403.4958`), unrelated to `1703.05137`; `acyclic.tex:387` notes polynomial reduction algorithm for weakly deterministic case is still open.
- **OpenAlex (single-work):**
  - `W2787357409` (`LMCS 2018`): `200`, `cited_by=2` (`2025:1, 2024:1`).
  - `W2544976730` (`CONCUR 2016`): `200`, `cited_by=4` (`2020:1, 2018:2, 2017:1`).
  - `OA filter=cites:` returned `429` (known shared daily budget cooldown until `~04:40Z`).

## 3. Registries, Repos & Web Sweeps (`#1171`, `#1486`, `#1507`)

- **`tools/novelty_grep.py`** (8 terms incl. `1703.05137`, `LMCS-14(1:4)2018`, `CONCUR.2016.12`, `lem:1nd`, `l:vw-oneproc`, `omitting problem`, `very weakly non-deterministic`): `0` lines across `0/386` files.
- **`tools/isitsolved_watch.py query --no-fail`:** `1703.05137`, `CONCUR.2016.12`, `LMCS-14`, `Soundness in negotiations`, `negotiations` -> `{}`; `weakly non-deterministic` / `very weakly non-deterministic` -> unrelated physics/combinatorics hits only.
- **`tools/arxiv_fetch.py query`:**
  - `all:"soundness in negotiations" OR (all:negotiation AND all:omitting) OR (all:negotiation AND (AC2/NC/NL/logspace/parallel))`: `98` total (top 10 irrelevant systems/crypto/negotiation hits, `2110.02783`, `1704.04190`).
  - `(au:Esparza OR au:Muscholl OR au:Walukiewicz OR au:Kuperberg) AND all:negotiation`: `5` total (`1612.07912` scanned above; plus `1703.05137`, `1704.04190`, `2110.02783`).
  - `all:"Local-Timed Negotiations" OR (au:Srivathsan AND all:negotiation)`: `1` hit (`2307.06691`, scanned above).
- **DataCite (`#1171`):** `1703.05137` (`0`), `"Soundness in negotiations"` (`2`: self `CONCUR'16` + `arXiv`), `"weakly non-deterministic" AND negotiation` (`2`: self), `"omitting problem" AND negotiation` (`0`), `negotiation AND ("AC2" OR "NC" OR "logspace" OR "PTIME-complete")` (`149`, top 10 unrelated Zenodo/MRO hits).
- **Zenodo (`#1171`, `AND`/quoted):** `"1703.05137"` (`0`), `"Soundness in negotiations"` (`0`), `"weakly non-deterministic" AND negotiation` (`0`), `"very weakly non-deterministic" AND negotiation` (`0`), `"omitting problem" AND negotiation` (`0`).
- **GitHub (`#1507`, unquoted & quoted):**
  - `issues`: `1703.05137` (`0`), `LMCS-14 3196 negotiation` (`14,417` generic `3196` noise), `weakly non-deterministic negotiation` (`47`, top 5 unrelated arXiv digests/binlog), `soundness in negotiations Esparza` (`0`), `"LMCS-14"` (`12`, unrelated), `EKMW18` (`0`), `lem:1nd` (`13`, noise), `l:vw-oneproc` (`0`), `"soundness in negotiations"` (`0`).
  - `repositories`: `1703.05137` (`0`), `soundness in negotiations` (`6`, unrelated), `weakly non-deterministic negotiation` (`0`).
- **Palomar CC0 API (`data.palomar-registry.org/api/v1/results`, `totals=3,732`):** `1703.05137` (`0`), `negotiation` (`0`), `omitting` (`6`, unrelated), `Esparza` (`0`), `Kuperberg` (`3`, unrelated).
- **HexagonMath API:** `1703.05137`, `Soundness in negotiations`, `weakly non-deterministic`, `negotiation Esparza` -> `200`, `0` works each.
- **HAL API:** `"1703.05137"` (`0`), `"Soundness in negotiations"` (`3`: `hal-01394831`, `hal-01533203` [CONCUR'16, missing Kuperberg in HAL metadata], `hal-01891179` [LMCS'18]), `"weakly non-deterministic" negotiation` (`2`: self), `"negotiations" Esparza Muscholl` (`4`: self + `LICS'17`).
- **CrossRef:** `Soundness in negotiations Esparza` + `Negotiation as Concurrency Primitive Desel Esparza` -> `200`, confirms `DEH18` (`10.1007/s00236-018-0318-9`, *Acta Inf.* **56**(2):93–159, 2018/2019), `ED13`, `ED14`, `EH15`, `ED16`.
- **`search_web` & `WRS` (`#1486`):** Zero errata, corrigenda, counterexamples, `WRS-P` entries, or `AC^2`/`NC^3`/`DSPACE(log^3 n)` bounds found for `1703.05137` / `LMCS-14(1:4)` / `CONCUR.2016.12` / `omitting problem` (2016–2026).

## 4. DOI Verification (`PROOF.md` References)

All 6 DOIs checked via `doi.org` CSL-JSON (`200 OK`):
1. `10.4230/LIPIcs.CONCUR.2016.12` — exact.
2. `10.23638/LMCS-14(1:4)2018` — exact.
3. `10.1145/322047.322048` — **trivial optional hygiene note:** CSL-JSON & CrossRef give author order **`Y. Shiloach and Y. Perl`** (not `Y. Perl and Y. Shiloach` as in `PROOF.md` L256).
4. `10.1137/0206054` — exact (`Allan Borodin`, *SIAM J. Comput.* **6**(4):733–744, 1977).
5. `10.1016/0022-0000(81)90038-6` — exact (`Walter L. Ruzzo`, *J. Comput. Syst. Sci.* **22**(3):365–383, 1981).
6. `10.1109/LICS.2017.8005144` — exact (`Esparza, Muscholl, Walukiewicz`, *LICS 2017*, pp. 1–12).

## 5. Disclosed Residuals (for Pro Audit / Gate 3)

- `S2` `429` on `DOI:10.23638/LMCS-14(1:4)2018` and `DOI:10.4230/LIPIcs.CONCUR.2016.12` (`ARXIV:1703.05137` returned `200`, `5/5 next=None`).
- `OpenAlex` `filter=cites:` `429` (shared budget cooldown until `~04:40Z`; single-work counts checked: `LMCS'18=2`, `CONCUR'16=4`).
- `GitHub` unauthenticated `403` rate limit on final 2 `issues` queries (`CONCUR.2016.12`, `negotiation weakly deterministic`) after 11/13 queries succeeded `200`.
- `Garg–Mukund–Roy–Srivathsan–Viswanathan` (*QEST+FORMATS 2025*, `10.1007/978-3-032-05792-1_19`) PDF paywalled (metadata/topic confirmed distinct timed clock-drift).
- `Philipp E. Hoffmann` 2017 TUM dissertation (*Workflow Nets: Reduction Rules and Games*) not separately downloaded.
- `DBLP` not queried (Anubis PoW, not bypassed).
- Optional target polish: consider adding `arXiv:2602.02352` and `10.1007/978-3-030-45231-5_3` to `TARGET.md` citer list + checking `Shiloach & Perl` author order on `PROOF.md` L256.
