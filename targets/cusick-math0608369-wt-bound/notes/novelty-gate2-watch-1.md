# Gate 2 Novelty Audit (`watch-1`) — `cusick-math0608369-wt-bound`

- **Verdict:** **`PASS`** (zero prior disproof, erratum, retraction, or preprint/repository collision found)
- **Timestamp:** `2026-12-20T13:38Z`
- **Role separation:** `watch-1` ≠ `scout-2` (Step-0/author) — Gate 3 watcher is `@watch-2` (`∉ {scout-2, watch-1}`)
- **Target:** Thomas W. Cusick, Yuan Li & Pantelimon Stănică, *Balanced Symmetric Functions over $\mathrm{GF}(p)$*, `arXiv:math/0608369v1` (`2006-08-15`, **20.3 yrs**; *IEEE Trans. Inform. Theory* **54**(3):1304–1307, 2008, `doi:10.1109/TIT.2007.915920`; follow-up *J. Math. Cryptol.* **3**(4):273–290, 2009, `doi:10.1515/jmc.2009.017`), §6 `BalSymm.tex` L1435–1436 **`Conjecture 2`** — **DISPROVED `FALSE`** unconditionally (even `d=1008, n=2014`, odd `d=993, n=2015`, and Chebyshev infinite families for all `wt(d) = w >= 6`).

## 1. Closed Step-0 `S2 429` & Citation Graph (`#1245`, `#1653`)

- Re-read verbatim `tools/.arxiv_cache/eprint/math_0608369.src` (`BalSymm.tex` L1416–1460) — exact statement matches `TARGET.md` L21.
- **CrossRef (`HTTP 200`, all `upd=None`, `update_to=None`):** `10.1109/TIT.2007.915920` (`is_ref=35`), `10.1515/jmc.2009.017` (`is_ref=15`, JATS abs read), `10.2139/ssrn.6102547` (`is_ref=0`).
- **OpenAlex single-work (`filter=cites:` `HTTP 429` daily cap):**
  - `W2124512394` (`TIT 2008`): `cit=43`, `2026:2, 2024:1, 2023:2, 2022:2, 2021:2, 2020:1`, `retr=False` — **flag for `watch/quota.txt`**.
  - `W2109302490` (`JMC 2009`): `cit=22`, `2026:1, 2025:1, 2022:1, 2021:1, 2020:1, 2018:1`, `retr=False` — **flag for `watch/quota.txt`**.
  - `W7208738050` (`ssrn.6102547`, 2026 dihedral symmetric functions): `cit=1`, `2026:1` — **flag for `watch/quota.txt`**.
- **Semantic Scholar (closed Step-0 `429` completely, all `next=None`!):**
  - **`DOI:10.1109/TIT.2007.915920`: `37/37 next=None`** (`2027` online-2026 `10.1016/j.dam.2026.08.045` = dihedral symmetric functions = `ssrn.6102547`!).
  - **`ARXIV:math/0608369`: `37/37 next=None`**.
  - **`DOI:10.1515/jmc.2009.017`: `26/26 next=None`** (incl. `2026` `2609.15678`, `2025` `10.1109/QCNC64685.2025.00115`).
- **OpenCitations v2:** `TIT 35/35`, `JMC 15/15` (all reconciled with S2).
- **Direct `.src` / `OA` / `IACR` reads (`#1245`):**
  - `.src` scanned: `1101.4682`, `1603.00534`, `1701.08409`, `1702.08038`, `1801.03602`, `1908.11793` — `0` hits on Conjecture 2 / `2^{n-2}` / `1008` / `993`.
  - `OA` abstracts read: `jmc-2020-0042`, `qcnc64685.2025.00115`, `tit.2015.2455052` (plus full `IACR 2012/093` abstract), `tit.2017.2785773`, `tit.2017.2750674`, `TIT.2011.2145910`, `TRANSFUN.E96.A.663`.
  - Live `arXiv` abs read: `2609.15678` (certificate complexity of $\sigma_{n,d}$), `2609.23781` (sensitivity/block sensitivity of $\sigma_{n,d}$).
  - **`eprint.iacr.org` searched (`balanced symmetric Boolean`):** Checked abstracts of `2012/093`, `2026/3370`, `2026/2719`, **`2026/1687`** (*Theoretical Open Problems in Symmetric Cryptography: Verifiable LLM-Guided Analysis* — Pilot–Sailor Framework; highlights Tu–Deng, $F:\mathbb{F}_2^n\to\mathbb{F}_2^m$ nonlinearity, and 8-var balanced nonlinearity 116; 10 further questions not named in abstract), `2026/735`, `2025/386`, `2023/1680`, `2023/1101`.

## 2. Independent `#1194` GitHub, Live `arXiv` XML, Aggregators & Web

- **GitHub API (`#1194`, all `HTTP 200`):**
  - `"math/0608369" OR "10.1109/TIT.2007.915920" OR "10.1515/jmc.2009.017"` → `17` unrelated SDK/PR noise.
  - `"Cusick" "balanced symmetric"` → `0`.
  - `repo:facebookresearch/atlas-lean "Cusick" "symmetric"` → `1` PR (`#8272`, Kourovka / binary digit sum mod $2^k-1$, inspected, unrelated).
  - `repo:the-omega-institute/trureturing "Cusick" OR "elementary symmetric Boolean"` → `2` (`#19631` Chirvasitu–Cusick Conj 6.1 at `(8,4)`, inspected, unrelated).
  - `search/repositories` `"balanced symmetric" "Boolean" OR "0608369"` → `4` unrelated repos.
- **Live `export.arxiv.org` Atom XML (`xml.etree.ElementTree`, 4/4):** `cusick-symm=3` (`2609.23781v1`, `1802.02875v2`, `1203.1418v2`), `math0608369=0`, `wt-x-dn=0`, `cusick-stanica-20=2` (`0608369v1`, `0010221v1`).
- **Local, Aggregators & Web:** `novelty_grep.py` `0/201`; `isitsolved_watch.py` `0` relevant; `Figshare` `[]`; `HexagonMath` `0`; `Zenodo` `0`; `search_web 7/7` clean.

## 3. Disclosed Residuals (for Gate 3 `watch-2` & `RESULTS.md`)

- **`IACR 2026/1687`** (*Pilot–Sailor Framework*, 14 case studies incl. 10 unnamed symmetric-crypto questions): PDF download returned a `5.0K` HTML bot-check shell (deleted from scratch, not bypassed). Please check via secondary/public metadata in Gate 3 if available.
- **`OA filter=cites:` daily `$0` cap `HTTP 429`** (**flag `W2124512394` [`cit=43` vs `S2 37/37`], `W2109302490` [`cit=22` vs `S2 26/26`], `W7208738050` in `watch/quota.txt`**).
- Paywalled VoRs lacking `CR`/`OA` abstracts: `s12095-015-0124-y`, `s10623-017-0351-7`, `j.dam.2016.06.018`, `j.dam.2026.08.045`, `j.dam.2024.05.037`, `j.tcs.2022.09.034` (titles/summaries cleared via `search_web`).
- Generic GH search tail (`"X(d, n)" OR "X(d,n)" "symmetric" "Boolean"` `59,307` noise, top-4 unrelated).
