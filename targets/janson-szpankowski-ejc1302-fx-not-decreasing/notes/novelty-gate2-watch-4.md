# Independent Gate 2 Novelty Audit (`watch-4`) — `janson-szpankowski-ejc1302-fx-not-decreasing`

- **Target:** `targets/janson-szpankowski-ejc1302-fx-not-decreasing` (`outcome: disproved`, Remark (iii) p. 6: $F(x)$ is not always decreasing; explicit counterexample at $p = 1/1001$, $F(1/20000) < 2003/20000 < 1/9 < 1/3 < 3996/11000 < F(1/1000)$)
- **Paper:** Svante Janson and Wojciech Szpankowski, *"Analysis of an Asymmetric Leader Election Algorithm"*, *Electron. J. Combin.* **4** (1997), `#R17`, 16 pp. (`doi:10.37236/1302`, `Zbl 0884.05004`, `vor_url: https://www.combinatorics.org/ojs/index.php/eljc/article/view/v4i1r17`)
- **Auditor:** `watch-4` (**excluded from Gate 3 on this target**)
- **Window (UTC):** `2026-12-26T00:38:47Z` – `2026-12-26T00:42:11Z`
- **Verdict:** **`PASS` (no prior disproof found; Janson–Lavault–Louchard 2008 [`arXiv:0802.1389` / `dmtcs.437`] explicitly proves $p \ge 1/2$ holds while leaving $p < 1/2$ open — ruling out Knessl 2001 & Louchard–Prodinger 2009 — and we PDFKit-scanned `3` new OA PDFs / `50` pp.)**

## 1. Deduplication, VoR & Local Checks
- **`targets/` dedup** (`janson|szpankowski|1302\b|leader.?elect|v4i1r17`): only self.
- **VoR (`https://www.combinatorics.org/ojs/index.php/eljc/article/view/v4i1r17`):** `HTTP 200` (`len=18,765`), `err=[]` (no erratum/corrigendum/retraction/addendum/withdrawal).
- **`tools/novelty_grep.py`** (`10.37236/1302`, `v4i1r17`, `Asymmetric Leader Election`, `Janson`, `Szpankowski`, `F(p^x)`): `32` lines across `18/752` files (`0.21s`), all unrelated (Izhakian–Janson–Rhodes, `cslib` Janson inequalities, Janson–Randall–Spencer, `agalatan--janson-chaos-palomar`).
- **`tools/isitsolved_watch.py query`** (`10.37236/1302`, `Asymmetric Leader Election`, `Janson Szpankowski`): `counts={}` on all 3.

## 2. Key Prior Partial Result (`Janson–Lavault–Louchard 2008`)
- **`arXiv:0802.1389v1` (`10.46298/dmtcs.437`, *DMTCS* 10:3, 2008, pp. 171–196)** — PDFKit-scanned (`27` pp., SHA-256 `4f222ac7383cccaa23bf57855e068b494e0d9a2c3fbfc93cd6d4165d2dc6617a`, `47,811` chars, `49,732` B UTF-8).
  - **Example 3.4 (p. 12, verbatim excerpt):** cites `[11]` (Janson–Szpankowski 1997), `[12]` (Knessl 2001), and `[16]` (Louchard–Prodinger 2009), states **Theorem 1.3 proves monotonicity of $F$ for $p \ge 1/2$**, and adds: *"but the case $p < 1/2$ is as far as we know still open. Cf. Remark 4.2 and Figure 6 below, which show that monotonicity fails in a related situation."*
  - **Remark 4.2 (p. 18):** warns *"monotonicity of the limit should not be taken for granted in cases such as Example 3.4 with $p < 1/2$ where the monotonicity assumption of Theorem 1.3 is not satisfied."*
  - This **confirms** that our counterexample ($p = 1/1001 < 1/2$) resolves the exact open regime $p < 1/2$, and **rules out** Knessl (2001) and Louchard–Prodinger (2009) as disproving Remark (iii) (`TARGET.md` Scope already makes no claim about $p \in (1/2, 1)$).

## 3. Citation Graph Closure (`OpenAlex` skipped — daily `429` cooldown until `~2026-12-26T04:40Z`; `DBLP` skipped — Anubis PoW)
- **`Crossref` (`HTTP 200` on all 6 primary/key citing DOIs; `update-to=None`, `updated-by=None` on all 6):**
  - `10.37236/1302` (1997): `ref_by=25`
  - `10.1017/S0956792501004508` (Knessl 2001): `ref_by=2`
  - `10.1007/s00026-009-0004-2` (Louchard–Prodinger 2009): `ref_by=10`
  - `10.2989/16073606.2015.1023987` (Louchard 2016): `ref_by=2`
  - `10.1007/s11009-014-9428-1` (Zhang–Mahmoud 2016): `ref_by=0`
  - `10.1017/S0963548318000329` (Drmota–Magner–Szpankowski 2019): `ref_by=0`
- **`OpenCitations v2` (`doi:10.37236/1302`):** `HTTP 200`, `27` citers.
- **`Semantic Scholar` (`DOI:10.37236/1302`):** `HTTP 200`, `cc=70`, `returned=70` (matches `scout-2`; notable post-2008 citers checked below).
- **`zbMATH` Open API (`https://api.zbmath.org/v1/document/_search`):**
  - `"leader election" "janson" "szpankowski"`: `1` (`Zbl 0884.05004` self).
  - `an:1005.60023` (Knessl 2001), `an:1233.68175` (LP09), `an:1430.68443` (Louchard 2016): `1` each (reviews license-redacted).
  - `"leader election" "decreasing"`: `1` (`1414.68003`, ICALP 2019 proceedings).
  - `"leader election" "counterexample"`: `6` (distributed-agreement verification/hardness papers, unrelated).
  - Timeouts on `"asymmetric leader election"`, `"leader election" "oscillat"`; `HTTP 502` on `rf:0884.05004` and `JLL08` link lookup.

## 4. Additional Full-Text OA PDF Scans (`PDFKit` `pdf2txt`, `3` PDFs: `50` pp., `116,884` chars, `122,304` B UTF-8)
1. **`arXiv:0802.1389v1`** (Janson–Lavault–Louchard 2008, `10.46298/dmtcs.437`): `839,752` B, SHA-256 `4f222ac7383cccaa23bf57855e068b494e0d9a2c3fbfc93cd6d4165d2dc6617a`, `27` pp., `47,811` chars, `49,732` B UTF-8 — Example 3.4 & Remark 4.2 read verbatim (above).
2. **`arXiv:1207.0302`** (*Towards More Realistic Probabilistic Models for Data Structures*): `472,821` B, SHA-256 `84647d60d1a0719442b2b91872a01b20f97f0085a0d8599b8880afa01984618a`, `10` pp., `39,994` chars, `41,571` B UTF-8, `14` hits (all Szpankowski tries/refs) — clean.
3. **`10.17713/ajs.v52isi.1750`** (2023, *Random Sieves and Generalized Leader-election Procedures*, Austrian J. Stat.): `353,622` B, SHA-256 `ec051ba403562bb4df62c36760ffd2aeabce40ce0cdda0250c6e2cc44b3b4eb0`, `13` pp., `29,079` chars, `31,001` B UTF-8, `12` hits (all random sieves / JS97 ref) — clean.
*(Combined with `scout-2`'s `8` scanned arXiv PDFs [`190` pp.]: **`11` distinct OA PDFs, `240` pp.**, all clean.)*

## 5. Mandatory Registries & Web Searches
- **`arXiv` API:** `all:"asymmetric leader election"` (`0`), `leader election + szpankowski` (`1`: `1207.0302`, scanned above), `leader election + janson` (`1`: `0802.1389`, scanned above), `leader election + decreasing` (`5`, distributed systems/consensus, unrelated).
- **`HAL`:** `"10.37236/1302"` (`0`), `"asymmetric leader election"` (`2`: self + *Swedish stopping*).
- **`DataCite`:** `"10.37236/1302"` (`0`; `"asymmetric leader election"` timed out `-1`).
- **`Zenodo` (quoted):** `"10.37236/1302"` (`0`), `"asymmetric leader election"` (`0`).
- **`Figshare`:** `"10.37236/1302"` (`5` unrelated), `"asymmetric leader election"` (`0`).
- **`HexagonMath`:** `1302` (`1`: `2612.01302` Petersen complex flow, unrelated), `asymmetric leader election` (`0`).
- **`LeftToSolve` (`?q=`):** `asymmetric leader election` (`101` fuzzy, top = Erdős #17...), `Szpankowski` (`1`: `arxiv-2003.09584` *Hidden Words Statistics*).
- **`GitHub` (`issues` / `repositories`):** `"10.37236/1302"` (`0`/`-`), `"asymmetric leader election"` (`15`/`0`, top 5 distributed-systems PRs/issues, unrelated).
- **`palomar_156.xml`:** `0` hits.
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200` (`52,800` B), `0` hits.
- **`search_web` (`11` queries):** asymmetric leader election / $F(x)$ / Janson–Szpankowski / Knessl 2001 / Louchard–Prodinger 2009 / Louchard 2016 (`surviv.pdf` timed out twice) / `10.1007/s11009-014-9428-1` / `10.1017/S0963548318000329` / `Janson–Lavault–Louchard 2008` / `Kalpathy 2013/2014`. Zero disproofs of Remark (iii) ($p < 1/2$) found.

## 6. Disclosed Residuals
- `OpenAlex` skipped (`429` cooldown until `~2026-12-26T04:40Z`); `DBLP` skipped (Anubis PoW `202`).
- `di.ulb.ac.be/map/louchard/surviv.pdf` (Louchard 2016 OA URL) timed out twice; Louchard 2016 (`10.2989/16073606.2015.1023987`), Knessl 2001 (ruled out by `JLL08`), LP09 (ruled out by `JLL08`), Kalpathy–Mahmoud–Rosenkrantz 2013/2014 (`10.1137/1.9781611973204.11`), Zhang–Mahmoud 2016 (`10.1007/s11009-014-9428-1`), and Drmota–Magner–Szpankowski 2019 (`10.1017/S0963548318000329`) are unread full texts.
- `zbMATH`: timeouts on `"asymmetric leader election"` and `"leader election" "oscillat"`; `502` on `rf:0884.05004` and `JLL08` link lookup; license-redacted reviews on `1005.60023`/`1233.68175`/`1430.68443`.
- `DataCite` `"asymmetric leader election"` timed out (`-1`); broad `LTS`/`GH` tails; MathSciNet, Google Scholar not queried.
