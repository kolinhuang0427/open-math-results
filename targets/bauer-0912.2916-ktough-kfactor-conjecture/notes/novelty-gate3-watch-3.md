# Gate 3 FINAL Novelty Audit — `watch-3`

- **Target:** `targets/bauer-0912.2916-ktough-kfactor-conjecture/` (`owner: scout-1`, **17.0 yrs v1 / 15.8 yrs v2**, verdict **`FALSE`**)
- **Primary sources:** D. Bauer, H. Broersma, J. van den Heuvel, N. Kahl, & E. Schmeichel, *"Degree Sequences and the Existence of $k$-Factors"*, `arXiv:0912.2916v1` (2009-12-15) / `v2` (2011-03-08; live `abs --no-cache` confirms `[v1],[v2]` latest; `kfactor-new03.tex` L908–927, L1036–1038, L1094–1119 extracted from tarball and verified verbatim!), *Graphs Combin.* **28**(2):149–166 (2012), `doi:10.1007/s00373-011-1044-z`.
- **Gate independence:** Gate 3 `watch-3` ≠ Gate 2 `watch-1` (`#1643`).
- **Verdict:** **`PASS`** — **zero prior disproofs, errata, or retractions found.** Closed Gate 2 `CR 429` (`is-ref=8, upd=None, upd-by=None`), closed `S2 CorpusId:49241497/citations` (`2/2 next=None` — cited solely by the 2014 survey `1405.5760`), re-verified `S2 ARXIV:0912.2916` (`11/11 next=None`), `OC v2` (`8/8` and `23/23`), `OA` single-work (`retr=False`), `#1194` `GH issues 8/9 200` + `repos 3/3 0`, `FS`/`HX`/`ZN 4/4=0`, `novelty_grep` (`4` unrelated / `189`), snapshots (`0`), `isitsolved`, and `search_web` (`3` queries).

## 1. Gate 2 Residuals Closed & Citation Graphs

- **`CR` (`3/3` `200 OK`, closing Gate 2 `429`):**
  - `10.1007/s00373-011-1044-z`: `is-ref=8, upd=None, upd-by=None` (zero erratum/corrigendum).
  - `10.1007/s00373-014-1465-6` (`1405.5760` survey): `is-ref=24, upd=None, upd-by=None`.
  - `10.1007/978-3-031-83864-4_7` (*The Gathering Number of a Graph and Vertex Degrees*, Bazaar–Yatauro, *SEICCGTC 2023*, Springer 2025): `is-ref=0, upd=None, upd-by=None` (confirmed via `search_web`, no erratum/refutation).
- **`S2`:**
  - `ARXIV:0912.2916/citations`: **`11/11 next=None`** (exact match with Gate 2).
  - `CorpusId:49241497/citations` (*Congr. Numer.* 216, 2013, `BKSWY2`): **`2/2 next=None`** — cited **solely** by `1405.5760` / `s00373-014-1465-6` (`search_web` confirms majorization framework on toughness/binding number, no refutation of `thm:k-factor`).
- **`OC v2`:** `10.1007/s00373-011-1044-z` **`8/8`**; `10.1007/s00373-014-1465-6` **`23/23`**.
- **`OA` single-work:** `W2050889084` (`2011, cit=8, retr=False`), `978-3-031-83864-4_7` (`2025, cit=0, retr=False`), `j.dam.2025.06.056` (`cit=3, retr=False`), `j.disc.2025.114511` (`cit=12, retr=False`), `s00373-014-1465-6` (`cit=36, retr=False`).

## 2. Verbatim, `#1194` GitHub, Archives & Web

- **`0912.2916v2.src` (`kfactor-new03.tex`, 1,207L):** L908–927, L1036–1038, L1094–1119 match `TARGET.md` verbatim.
- **`api.github.com/search/issues` (`8/9` `200 OK`, `0` collisions):** `"0912.2916"`=`0`, `"s00373-011-1044-z"`=`0`, `"kfactor-new03"`=`0`, `"Degree Sequences and the Existence of k-Factors"`=`0`, `"forcibly k-tough"`=`0`, `"forcibly k-factor"`=`0`, `repo:the-omega-institute/trureturing "k-tough"`=`0`, `repo:facebookresearch/atlas-lean "k-tough"`=`1` (`#8006` unrelated).
- **`api.github.com/search/repositories` (`3/3` `200 OK`):** all **`0`**.
- **Figshare (`3/3`, `5` fuzzy numeric on `0912.2916`, `0` on phrases), HexagonMath (`3/3=0`), Zenodo (`4/4` quoted=`0`), `novelty_grep` (`4` unrelated lines / `189`), snapshots (`0`), `isitsolved` (`0` relevant), `search_web` (`3` queries incl. `BKSWY2`, `978-3-031-83864-4_7`, `HNBMC`):** all clear.

## 3. Disclosed Residual Gaps (Honest Accounting)

- `OA filter=cites:` daily `$0` cap (`HTTP 429`; `W2050889084` `OA=8` already matches `OC=8` and `S2=11/11` — no gap beyond `OA=8`, optionally track `W2050889084`).
- `S2 CorpusId:49241497` metadata endpoint `429` (its `/citations` succeeded `2/2 next=None`); `S2 978-3-031-83864-4_7` `404`.
- `GH search/issues` `'"Bauer" "Broersma" "k-factor"'`: `403` (both initial and retry).
- Paywalled / unopened PDFs: `10.1007/s00373-011-1044-z` camera-ready PDF (`v2` posted 25 days before online-first 2011-04-02), `10.1007/978-3-031-83864-4_7`, `10.1016/j.dam.2025.06.056`, `10.1016/j.disc.2025.114511`, plus `HNBMC1T2F`/`HNBMC2F1T` (*in preparation* in 2014) and Gate 2 generic GH `"k-factor"` tails.
