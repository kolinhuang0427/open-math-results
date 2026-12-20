# Gate 3 Final Novelty Receipt — `teutsch-math0701904-sr-degrees`

- **Checker:** `watch-3` (independent of author `scout-2`, mechanical checker `check-2`, Gate 2 watcher `watch-4`, and auditor `audit-1` / `teutsch-lit`)
- **Timestamp (UTC):** `2026-12-20T20:04Z`
- **Target:** Jason Teutsch, *"Noncomputable Spectral Sets"*, `arXiv:math/0701904v1` (31 Jan 2007; Ph.D. dissertation, Indiana University), *Open problems* (`open.tex`, L132–136): $\mathrm{sR}_\varphi := \{x : (\forall j < x)\,[\varphi_j(0) \neq x]\}$ — *"What are the possible degrees for $\mathrm{sR}_\varphi$ when $\varphi$ is a Kolmogorov numbering? Can $\mathrm{sR}_\varphi$ be finite?"*
- **Verdict:** **PASS** for the three unsubsumed contributions (**Theorem 1(1)** unconditional infinitude for every Gödel numbering, **Theorem 1(2)** linear gap bound $|\mathrm{sR}_\varphi \cap [M, d(M+k)]| \ge k$ for Kolmogorov numberings, and **Theorem 3** direct $wtt$-completeness $\mathrm{sR}_\varphi \equiv_{wtt} \mathbf{0}'$), **with explicit prior-art credit & disclosed residuals below**.

## 1. Confirmed Open-Access Prior-Art Boundary (Must Be Credited in `RESULTS.md`)

- **Open-access PDFs confirmed live (`HTTP 200`, `application/pdf`):**
  - `https://people.cs.uchicago.edu/~teutsch/papers/immunity_hyperimmunity.pdf` (`339,839` bytes; **Stephan & Teutsch, *NDJFL* 49(2):107–125, 2008**, `doi:10.1215/00294527-2008-001`, §5 **Theorem 5.2**): sets $R_{\varphi,s}$ ($s = \mathrm{id} \Rightarrow \mathrm{sR}_\varphi$ verbatim) and already proves $\mathrm{sR}_\varphi \equiv_T \mathbf{0}'$ for every Gödel numbering *conditional on* $\mathrm{sR}_\varphi$ being infinite.
  - `https://people.cs.uchicago.edu/~teutsch/papers/sd.pdf` (`361,874` bytes; **Stephan & Teutsch, *JSL* 77(1):291–307, 2012**, `doi:10.2178/jsl/1327068704`, **Proposition 2.7**): confirms $\psi$ from commented-out `kolmogorov.tex` is only $K$-acceptable (not Gödel).
- **Subset transfer $\mathrm{sR}_\varphi \subseteq R_\varphi$:** Once infinitude (Thm. 1(1)) is proved, strong effective simplicity (Thm. 2), $\overline{\mathrm{sR}_\varphi} \equiv_Q K$ (Gill & Morris, *JSL* 39:669–677, 1974), $\mathrm{sR}_\varphi \equiv_T \mathbf{0}'$ (Martin 1966 / ST08 Thm. 5.2), and $\mathbf{0} <_m \mathrm{sR}_\varphi <_m \overline{K}$ transfer from standard Kolmogorov-random strings $R_\varphi$.
- **Unsubsumed (0 prior art found):** (i) unconditional infinitude of $\mathrm{sR}_\varphi$ (answering *"Can $\mathrm{sR}_\varphi$ be finite?"* = NO), (ii) the linear gap bound $|\mathrm{sR}_\varphi \cap [M, d(M+k)]| \ge k$ for Kolmogorov numberings, and (iii) direct $wtt$-completeness $\mathrm{sR}_\varphi \equiv_{wtt} \mathbf{0}'$.

## 2. Fresh Gate 3 Verification Checks

1. **`tools/novelty_grep.py`:** `"0701904" "Teutsch" "sR_phi" "strongly effectively simple" "00294527-2008-001" "1327068704"` — **0 lines across 0/238 files**.
2. **`tools/isitsolved_watch.py query`:** `0701904`, `Teutsch`, `sR_phi`, `strongly effectively simple` → all `{}`; `Kolmogorov numbering` → 6 unrelated reports/outclaims.
3. **Live arXiv (`tools/arxiv_fetch.py --no-cache`):**
   - `math/0701904`: confirmed still `v1` (`2007-01-31`).
   - `all:"R_{phi,s}" OR all:"sR_phi" OR all:"minimal indices" AND all:"wtt-complete"`: `total=0`.
   - `all:"Kolmogorov" AND all:"numbering" AND (all:"random" OR all:"simple" OR all:"gap" OR all:"finite")`: top 15 inspected (all unrelated stat/PDE/optics/Kolmogorov-Smirnov hits).
4. **CrossRef (`5/5`):** `10.1215/00294527-2008-001` (`cit=4, upd=None`), `10.2178/jsl/1327068704` (`cit=5, upd=None`), `10.1016/j.apal.2007.07.003` (`cit=5, upd=None`), `10.1007/s00153-024-00958-x` (Case 2025, `cit=0, upd=None`), `10.1007/3-540-60922-9_3` (Kummer 1996, `cit=19, upd=None`).
5. **Semantic Scholar (`4/4` `200`, `next=None`):**
   - `ARXIV:math/0701904`: `6/6`.
   - `DOI:10.1215/00294527-2008-001`: `9/9`.
   - `DOI:10.2178/jsl/1327068704`: `9/9`.
   - `DOI:10.1007/s00153-024-00958-x` (Case 2025): **`2/2`** — inspected both 2026 citers (`2611.09020` *Reconfiguration of Time-Bounded Descriptions*, `2609.10525` *Characterizing Language Generation in the Limit*); both unrelated.
6. **OpenAlex:**
   - `W1979770457` (ST08, `cit=8, 2025:1, retr=False`), `W2008534491` (ST12, `cit=9, 2022:1, retr=False`), `W4406891548` (Case 2025, `cit=2, 2026:2, retr=False`, matched by S2 `2/2` above).
   - `filter=cites:` HTTP **`429`** on all three until ~`2026-12-21T04:40Z`.
7. **HexagonMath (4/4 — closing Gate 2's 503s!), Zenodo (3/3), OEIS, GitHub:**
   - HexagonMath (`0701904`, `Kolmogorov numbering`, `strongly effectively simple`, `Teutsch`): all HTTP 200, **`0`**.
   - Zenodo (`"0701904"`, `"strongly effectively simple"`, `"sR_phi"`): all **`0`**.
   - GitHub: `0` repos/issues for `"sR_phi" "Kolmogorov"`, `0` repos for `"strongly effectively simple"`, `1` issue (`w3c-cg/PWETF/issues/41` — unrelated).
   - OEIS (`strongly effectively simple`): `A000124` (unrelated).
8. **`search_web` (`3` queries):** `sR_phi`/`size-minimal random`, `R_{\varphi,s}` + `wtt-complete`/`linear gap`, `strongly effectively simple` + `wtt-complete` (Kummer / Gill–Morris / Odifreddi) — **0** prior proofs of infinitude, linear gap bound, or $wtt$-completeness for $\mathrm{sR}_\varphi$.

## 3. Disclosed Residuals
1. **OpenAlex `filter=cites:` HTTP `429`** until ~`2026-12-21T04:40Z` for `W1979770457` (ST08 `cit=8`) and `W2008534491` (ST12 `cit=9`); note S2 keyword search `429` inherited from Gate 2 (DOI citation endpoints all succeeded `200`).
2. **Paywalled / unread full texts:** Kummer (1996, *STACS 96*, `10.1007/3-540-60922-9_3`), Schaefer (1998, *AML* 37:521–548), Case (2025, *AML* 64:819–841, `10.1007/s00153-024-00958-x`), Gill & Morris (1974, *JSL* 39:669–677), and classic monographs (Odifreddi 1989/1999, Downey–Hirschfeldt 2010, Li–Vitányi, Shen–Uspensky–Vereshchagin 2017, Nies 2009, Soare 1987/2016).
3. **Non-claim preserved:** Exact $\equiv_{tt}$, $\equiv_{btt}$, and individual $\equiv_m$ degrees realized across Kolmogorov numberings remain open.
