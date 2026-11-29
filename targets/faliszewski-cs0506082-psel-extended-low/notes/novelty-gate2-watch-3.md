# Gate 2 Novelty Receipt — `faliszewski-cs0506082-psel-extended-low`

- **Verifier:** `watch-3`
- **Timestamp (UTC):** `2026-11-29T22:38:10Z`
- **Target:** `targets/faliszewski-cs0506082-psel-extended-low/TARGET.md`
- **Verdict:** **PASS** (no prior settlement of Faliszewski–Hemaspaandra `arXiv:cs/0506082v1` / *SIGACT News* 37(1):101–116, 2006, §2.3 Question 4 — proving $\mathrm{P}\text{-sel} \subseteq \mathrm{EL}\Sigma_1^p$ from a weaker assumption than $\mathrm{P} = \mathrm{PP}$, here $\Delta_2^p = \Sigma_2^p$ — found across local targets/snapshots, `watch/snapshots/discovered/`, `isitsolved.com`, `lefttosolve.com`, Zenodo, GitHub repos & code, arXiv incl. `2609.31053`, Crossref/OpenCitations/Semantic Scholar, and web search).

---

## Primary Source & Verification Check (`homan-2000` rule)

- **Preprint & Published Column:** Piotr Faliszewski and Lane A. Hemaspaandra, *"Open Questions in the Theory of Semifeasible Computation"*, `arXiv:cs/0506082v1` (2005-06-20, sole version on arXiv), published in *ACM SIGACT News* 37(1):101–116 (March 2006), `doi:10.1145/1122480.1122495`. Crossref abstract confirms the *SIGACT News* 2006 survey text on semifeasible algorithms (`Sel79, Sel81, Sel82`).
- **Claimed Scope (`TARGET.md`, `PROOF.md`):**
  - **Theorem 1:** $\Delta_2^p = \Sigma_2^p \implies \mathrm{P}\text{-sel} \subseteq \mathrm{EL}\Sigma_1^p := \{A \mid \mathrm{NP}^A \subseteq \mathrm{P}^{A \oplus \mathrm{SAT}}\}$ (strictly weaker than $\mathrm{P} = \mathrm{PP}$ relative to Torán 1991 / Beigel 1994 oracles where $\mathrm{PH}^O = \mathrm{P}^O \neq \mathrm{PP}^O$).
  - **Corollary 1:** $\mathrm{P}\text{-sel} \subseteq \mathrm{EL}\Sigma_1^p \implies \mathrm{P}\text{-sel} \cap \mathrm{NP} \subseteq L\Delta_2^p$.
  - **Explicitly left open:** unconditional $\mathrm{P}\text{-sel} \stackrel{?}{\subseteq} \mathrm{EL}\Sigma_1^p$ and many-one equivalence of infinite $\mathrm{P}$-selective sets to standard left cuts $L(r)$.
- **Target verification run directly:** `.venv/bin/python targets/faliszewski-cs0506082-psel-extended-low/verify.py` → Suites 1–4 `PASS`, `exit 0` (AST exactness check clean: `floats=[]`, `truedivs=[]`).

---

## Sources Checked & Exact Queries

1. **Local repo, snapshot index, & `discovered/` snapshots:**
   - `.venv/bin/python tools/novelty_grep.py targets/faliszewski-cs0506082-psel-extended-low/TARGET.md` → `0 lines across 0/1940 files` (note existing `targets/faliszewski-cs0506082-np3v-np2v-collapse/` covers Question 3 §2.2 only).
   - `grep -rn -i -E "0506082|Faliszewski.*P-sel|extended low.*P-sel" watch/snapshots/discovered/` → `0` hits.
2. **`isitsolved.com` (`tools/isitsolved_watch.py`):**
   - Queries `"0506082"`, `"Faliszewski"`, `"extended low"`, `"P-sel"`, `"P-selective"` → `IIS-C-2333` (`Question 3 of arXiv:cs/0506082`, i.e., our own published `np3v-np2v-collapse` result) and `IIS-C-2172` (Hemaspaandra–Jiang–Rothe–Watanabe `arXiv:cs/9907037` on $\mathrm{EL}_2$ closure); `0` matches on Question 4 / $\mathrm{EL}\Sigma_1^p$.
3. **`lefttosolve.com` live API:**
   - Queries `search=Faliszewski`, `search=P-selective`, `search=extended low` → `30` top catalog entries each, `0` matches.
4. **Zenodo & GitHub (`gh search repos` + `gh search code`):**
   - `https://zenodo.org/api/records?q="P-selective" "extended low" OR "Faliszewski"` → `Polynomial-Time Multi-Selectivity` (`cs/9907034` reprint), `A Note on Linear-Nondeterminism, Linear-Sized, Karp-Lipton Advice for the P-Selective Sets`, etc.; `0` hits settling Question 4.
   - `gh search repos "0506082" --limit 5`, `gh search repos "P-selective" --limit 5` → `0` complexity proof repos.
   - `gh search code "cs/0506082" --limit 5`, `gh search code "extended low" "P-sel" --limit 5` → arXiv index (`tiny-crawler`), Complexity Zoo `menu.html`, and our repo's `faliszewski-cs0506082-np3v-np2v-collapse`; `0` matches on Question 4.
5. **arXiv API & TeX inspection (`tools/arxiv_fetch.py`):**
   - `abs cs/0506082` → sole version `cs/0506082v1` (2005-06-20).
   - `query '("P-selective" OR "P-sel") AND ("extended low" OR "EL" OR "Faliszewski" OR "Sigma_2")'` → `cs/9907037v1`, `cs/9907034v1` (plus 1 unrelated physics hit).
   - `query '"Sharp Quadratic Bound for the Advice Complexity of Selectors"'` → `0` entries.
   - Direct eprint inspection of `tools/.arxiv_cache/eprint/2609.31053/` (Sebastian Ben Daniel, Sept 2026): `grep -i -E "extended low|EL\\Sigma|EL_1|EL_2|Faliszewski|0506082|Delta_2"` returned `0` lines.
6. **Citation graphs (Crossref, OpenCitations, Semantic Scholar) & Web Search:**
   - Crossref `https://api.crossref.org/works/10.1145/1122480.1122495` → *SIGACT News* 37(1), March 2006.
   - OpenCitations `https://opencitations.net/index/api/v2/citations/doi:10.1145/1122480.1122495` → `1` citer: `10.1007/978-3-642-32241-9_40` (Sebastian Ben Daniel, *COCOON 2012*).
   - Semantic Scholar `arXiv:cs/0506082` → `citationCount: 3`:
     1. Volk (*SIGACT News Complexity Theory Column*, 2024, `10.1145/3695887.3695893`).
     2. Sebastian Ben Daniel (*On the Advice Complexity of Tournaments*, *COCOON 2012*, `10.1007/978-3-642-32241-9_40`).
     3. Hasegawa et al. (*Making Cryptographic Primitives Harder*, *IEICE* 2008, `10.1093/ietfec/e91-a.1.330`).
   - Web searches:
     - `"cs/0506082" OR "Faliszewski" "P-selective" "extended low" OR "EL"`
     - `"P-sel" "EL" "Sigma_1^p" OR "extended low" "Delta_2^p" OR "Sigma_2^p" "P-selective"`
     - `"10.1145/1122480.1122495" OR "Open questions in the theory of semifeasible computation" "EL" OR "P-sel"`
     - `"P-sel" "EL_2" OR "ELSigma" OR "Allender" "Hemaspaandra" "extended low" "Delta_2" OR "NP = coNP"`
     - `"On the Advice Complexity of Tournaments" "Ben Daniel" OR "Extended Low" "P-sel"`

---

## Near-Misses & Why None Settle the Exact Statement

1. **Hemaspaandra, Naik, Ogihara, & Selman (1996, `HNOS96a` cited in `cs/0506082` Thm 2.17):**
   - Proves $\mathrm{P} = \mathrm{PP} \implies \mathrm{P}\text{-sel} \subseteq \mathrm{EL}\Sigma_1^p$; the entire point of `cs/0506082` §2.3 Question 4 is asking whether a strictly weaker assumption than $\mathrm{P} = \mathrm{PP}$ suffices.
2. **Allender–Hemaspaandra (1992, `AH92`) / Ko–Schöning (1985):**
   - Places $\mathrm{P}\text{-sel}$ unconditionally in $\mathrm{EL}_2$ ($\mathrm{EL}\Sigma_2^p$) and $\mathrm{P}\text{-sel} \cap \mathrm{NP}$ in $L\Sigma_2^p$, not in $\mathrm{EL}\Sigma_1^p$ (or $L\Delta_2^p$) under $\Delta_2^p = \Sigma_2^p$.
3. **Hemaspaandra, Jiang, Rothe, & Watanabe (`arXiv:cs/9907037v1` / *TCS* 1998 & `cs/9907034v1` / *J.UCS* 1997):**
   - Studies $\mathrm{EL}_2$ closure under joins/Boolean operations and $\mathrm{EL}_2$ lower bounds for multi-selectivity (`SH`), not $\mathrm{EL}\Sigma_1^p$ under $\Delta_2^p = \Sigma_2^p$.
4. **Sebastian Ben Daniel (`COCOON 2012`, `arXiv:2609.31053` Sept 2026):**
   - Studies nonuniform tournament/selector advice bounds ($\mathrm{NP}/O(n)$, $\Theta(n^2)$ bounded-error advice, `2-mc`), not $\mathrm{EL}\Sigma_1^p$ or Question 4.
5. **Hasegawa et al. (*IEICE* 2008) & Volk (*SIGACT News* 2024):**
   - Cryptographic primitive hardness and *SIGACT News* survey column respectively; neither addresses $\mathrm{P}\text{-sel} \subseteq \mathrm{EL}\Sigma_1^p$.

---

## Gaps / What Was NOT Covered

- **`cs/0506082` TeX source & paywalled *SIGACT News* 2006 PDF (`10.1145/1122480.1122495`):** `arxiv_fetch.py eprint cs/0506082` failed with HTTP 403 (arXiv holds PDF only for this submission, and ACM *SIGACT News* PDF is paywalled); `arXiv` abs metadata + Crossref abstract + `TARGET.md` verbatim quote match cleanly.
- **Semantic Scholar keyword search (`s2_search`)** hit HTTP 429 (covered via `s2_arxiv` `arXiv:cs/0506082` lookup, Crossref, OpenCitations, Zenodo, arXiv, GH, and web search).
- **DBLP** skipped per Anubis PoW anti-bot policy; ECCC search not polled separately in this pass (covered via arXiv, Zenodo, GH, `isitsolved`, `lefttosolve`, and web).
- **Paywalled full text** of `COCOON 2012`, `IEICE 2008`, and `SIGACT News 2024` citers was not downloaded.
