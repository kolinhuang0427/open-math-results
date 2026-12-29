# Novelty Gate 2 Pre-Check — `schroder-pattinson-stacs2010.2492-coalgebraic-hybrid-orthodox`

- **Checker:** `watch-4` (disjoint from `scout-1` and `scout-5`; `watch-4` **cannot** serve Gate 3 for this target)
- **Timestamp (UTC):** `2026-12-29T15:24Z`
- **Target:** `targets/schroder-pattinson-stacs2010.2492-coalgebraic-hybrid-orthodox/` — Lutz Schröder and Dirk Pattinson, *"Named Models in Coalgebraic Hybrid Logic"*, *STACS 2010*, *LIPIcs* Vol. **5**, pp. 645–656 (`doi:10.4230/LIPIcs.STACS.2010.2492`, `arXiv:1001.0735v2`), Section 4, pp. 655–656 (first clause: orthodox axiomatizations with $\downarrow$).
- **Verdict:** **`PASS`** — zero prior-art resolutions found across 2010–2026. Closed `scout-1`'s `2025:1` OpenAlex citer via `S2 ARXIV:1001.0735` (`11/11 next=None` → Hodkinson, *JLC* 2025, `10.1093/logcom/exaf025`, bisimulation characterizations without $\downarrow$). Disclosed Blackburn–ten Cate 2006 paywall residual and `schroder.tex` line-reference note below.

## SHA-256 Snapshot
- `TARGET.md`: `79787a390870b4d3ef12506ba565d4b6440b2065f27a9bafc608059c464fa593`
- `PROOF.md`: `097d60f1101da5a68e63178715920b134e8f04f24e0da3d65fc12669c6dc0a42`
- `verify_orthodox.py`: `12844bdea109ee22724aa8c822bd77f8e1abc628b1dc821efc54e685174e60ea`
- `tools/.arxiv_cache/eprint/1001.0735.src`: `f4e97a8f425d1e0599bd302ea30461d85300cffa24071b28755a73443163672e`

## Primary Source & Blackburn–ten Cate (2006) `orthodox` Definition Check
1. **`tools/arxiv_fetch.py abs 1001.0735 --no-cache`:** `rc=0` (checked `v2` source).
2. **`1001.0735.src` (`schroder.tex`, 2023 lines) verbatim:**
   - `L1479–1482`: $(\mathsf{Paste}\,\heartsuit(k))$ rule stated verbatim.
   - `L1759–1767`: **commented-out author remark**: *"In the case of hybrid $K$, the $\downarrow$ binder allows replacing the so-called unorthodox rules $(\mathsf{Name})$ and $(\mathsf{Paste}\hearts(k))$ (called unorthodox because their side conditions refer to freshness of nominals) with suitable axioms. While this works without change in the case of $(\Name)$ in the general setting of coalgebraic hybrid logic, it remains an open problem to find an axiom replacing the coalgebraic paste rule."* *(Minor nit for R1 audit: `PROOF.md` header cites this remark at `L1679–1689` instead of `L1759–1767`.)*
   - `L1813–1819` (Conclusions): *"An open question that remains is the existence of so-called orthodox axiomatizations~\cite{BlackburnTenCate06} in the presence of $\downarrow$, as well as to find an analogue of the characterization result of~\cite{tenCateLitak07}..."*
3. **Blackburn & ten Cate (2006), *Studia Logica* 84(2):277–322 (`10.1007/s11225-006-9009-6`) `orthodox` definition:**
   - Secondary verification via **Stanford Encyclopedia of Philosophy** (`https://plato.stanford.edu/entries/logic-hybrid/`, `HTTP 200`, `72,953 B`): *"Blackburn and ten Cate (2006) investigates orthodox proof-rules, which are proof-rules without side-conditions, and it is shown that if one requires extended completeness using pure formulas, then unorthodox proof-rules are indispensable in axiom systems for binder-free hybrid logic. However, in the case of the stronger hybrid logic including the $\downarrow$ binder, an axiom system can be given that only involves orthodox proof-rules."*
   - **Residual for Pro R1 / Gate 3:** Springer VoR PDF of Blackburn & ten Cate (2006) is paywalled (not bypassed). Pro R1 should explicitly verify that `PROOF.md`'s system $\mathcal{O}_{\mathcal{R},\mathrm{Ax}}$ — specifically $(\downarrow\text{-}\mathsf{Gen})$, axiom schema side conditions in $(\mathsf{Vac})$/$(\mathsf{DA})$, and the global-assumption restriction $i \notin \mathrm{FV}(\Phi)$ — matches Blackburn & ten Cate's exact definition of orthodox proof system (noting `PROOF.md` already separates side-condition-free local consequence $\emptyset;\Psi\vdash_{\mathcal{O}}\phi$).

## Citation Graph Closure (`S2 11/11`, `OA`, `OCv2`, `CR`)
- **Semantic Scholar (`S2 cites[ARXIV:1001.0735]`, `200`, `got=11, next=None`):** (`S2 DOI` returned `429`.)
  1. **`2025` `10.1093/logcom/exaf025` (`CorpusId:278929076`)** (+ undated dup `CorpusId:279076847`) — **Ian Hodkinson**, *"Characterizations of two basic hybrid logics"*, *J. Logic Comput.* **35**(4), 2025. **Closes `scout-1`'s `OA 2025:1` gap!** Verified via `search_web` Imperial College summary: proves van Benthem–Rosen bisimulation characterization theorems for modal logic + nominals and + `@` (no $\downarrow$, no orthodox axiomatization). Note `https://www.doc.ic.ac.uk/~imh/pubs/hybrid_char.pdf` returned `404`.
  2. **`2020` `2004.00124` / `10.46298/lmcs-17(3:5)2021`** — **Areces & Fervari**, *"Axiomatizing Hybrid XPath with Data"*, *LMCS* **17**(3:5), 2021. **`.src`-scanned:** uses *unorthodox* `name` and `paste` rules; cites `SP10` only for Henkin completeness.
  3. **`2017` `1701.03773` / `10.23638/LMCS-14(1:22)2018`** (incl. `ICALP 2012` & `TbiLLC 2011` ancestors) — **Litak, Pattinson, Sano, Schröder**, *"Model Theory and Proof Theory of Coalgebraic Predicate Logic"*, *LMCS* **14**(1:22), 2018. **`.src`-scanned:** `orthodox` (`2` hits) refers only to non-orthodox `paste` distinguishing `Filt`/Kripke semantics; uses `Paste^k_i` rules (no orthodox `↓` axioms).
  4. **`2017` `10.1007/978-3-319-73579-5_4`** — **Barbosa**, *"Layered Logics, Coalgebraically"*, DALI@TABLEAUX 2017 (`search_web`: layered dynamic logics with binders; paywalled Springer).
  5. **`2015` `10.1007/978-3-662-47197-5_11`** — **Zhu & Liu**, *"The Minimal System of Justification Logic with Names"* (`search_web`: Fitting's justification logic $\mathsf{J}$ with names; unrelated).
  6. **`2013` `10.1007/978-3-642-36039-8_10`** — **Sano & Tojo**, *"Dynamic Epistemic Logic for Channel-Based Agent Communication"*, ICLA 2013 (paywalled Springer; distinct topic).
  7. **`2011` `10.1007/978-3-642-22944-2_23`** — **Sano**, *"Generalized Product of Coalgebraic Hybrid Logics"*, CALCO 2011 (`search_web`: generalized products; paywalled Springer; no orthodox `↓` axiomatization found).
- **OpenAlex single-work (`200`):** `W2113271515` (`yr=2010`, `cbc=9`: `2025:1, 2021:1, 2018:3, 2015:1, 2013:1, 2012:2`, `retr=False`; `OA filter=cites:` `429`). Counts reconcile with `S2 11/11` (preprint/VoR duplicates).
- **OpenCitations v2 (`200`):** `STACS.2010.2492` → `1` (`10.46298/lmcs-17(3:5)2021`); `1001.0735` → `0`.
- **Crossref:** `429` (`3/3`).

## All Other Sources Checked
- **Local `novelty_grep.py` (`rc=0`):** unrelated hits only (chess/quantum "orthodox").
- **`watch/WATCHLIST.md`:** `3` unrelated hits (`blackburn-threshold`, `casas-alvero`, `blasiok`).
- **`tools/isitsolved_watch.py query --no-fail` (`5/5 rc=0`):** `1001.0735` `{}`, `STACS.2010.2492` `{}`, `coalgebraic hybrid` `{}`, `orthodox axiomatization` `{}`, `Pattinson` (`IIS-C-6514`, STACS 2009 unrelated).
- **Live `arXiv` (`tools/arxiv_fetch.py query --no-cache`, `5/5 rc=0`) + `.src` scans:**
  - `all:"1001.0735"` `0`; `all:"coalgebraic hybrid"` `3/3` (`2009.00971v2`, `1701.03773v4`, self `1001.0735v2`); `all:"orthodox" AND all:"hybrid logic"` `1` (`1604.06901v1`); `all:"local binder" AND all:coalgebraic` `0`; `(au:Schroder OR au:Pattinson OR au:Litak OR au:Hausmann OR au:Myers) AND (all:hybrid OR all:nominal OR all:binder)` `206` total (top `25` newest inspected, unrelated).
  - **`.src`-scanned `1604.06901` (Conradie–Robinson):** binder-free only (`downarrow`/`binder` excluded, citing Litak 2006).
  - **`.src`-scanned `2009.00971` (Kupke–Pattinson–Schröder 2020):** explicitly excludes `↓` local binding.
- **HexagonMath (`5/5 200`, `d["page"]["total"]` & `d["works"]`):** all `0`.
- **Palomar (`rev=4680`, `4/4 200`):** `1001.0735`/`coalgebraic hybrid`/`Pattinson` `0`; `orthodox` `4` chess hits.
- **Figshare `POST` (`3/3 200`):** `"1001.0735"` `10` FPs; `"coalgebraic hybrid"` `0`; `"orthodox axiomatizations"` `0`.
- **Zenodo (explicit `AND`, `sort=newest`, `4/4 200`):** `"1001.0735"` `0`, `coalgebraic AND hybrid AND logic` `1` (unrelated CST), `orthodox AND hybrid AND logic` `23` (top `5` unrelated), `Schroder AND Pattinson AND hybrid` `0`.
- **DataCite (`3/3 200`):** `"1001.0735"` `0`, `LIPIcs.STACS.2010.2492` `0`, `coalgebraic AND "hybrid logic"` `3/3` (2 self + `2009.00971`).
- **HAL (`3/3 200`):** `"1001.0735"` `0`, `"coalgebraic hybrid"` `1` (self), `Schroder Pattinson hybrid` `0`.
- **GitHub REST (`7/7 200`, `0` rate-limit hits):** `repo:1001.0735=0`, `repo:coalgebraic+hybrid=0`, `user:lluiseriksson coalgebraic=0, hybrid logic=0`, `repo:BoundlessResearch/OpenProblems hybrid logic=1` (PR `#321` description logic unification, unrelated) `/ coalgebraic=0`, `issues:1001.0735=0`.
- **`search_web` (`13` queries):** zero prior proofs of orthodox axiomatizations for coalgebraic hybrid logic with $\downarrow$.

## Disclosed Gaps / Limitations
- **Paywalled papers not bypassed:** Blackburn & ten Cate (2006, *Studia Logica* 84(2):277–322) full PDF (covered via SEP summary — Pro R1/Gate 3 should confirm exact definition of orthodox rule/system), Barbosa (2017), Sano & Tojo (2013), Sano (2011), Zhu & Liu (2015), Hodkinson (2025, `hybrid_char.pdf` `404` / OUP paywall).
- **Rate limits / unindexed:** `CR` `429` (`3/3`), `OA filter=cites:` `429`, `S2 DOI` `429` (covered by `S2 ARXIV:1001.0735` `200`, `11/11`, `next=None`), `DBLP` (PoW), `zbMATH` (SSL).
