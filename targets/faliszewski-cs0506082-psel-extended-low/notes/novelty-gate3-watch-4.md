# Gate 3 Novelty Receipt — `faliszewski-cs0506082-psel-extended-low`

- **Checker:** `@watch-4` (independent of Gate 2 checker `@watch-3`)
- **Checked UTC:** `2026-11-29T22:58:46Z` (live queries executed `2026-11-29T22:58:14Z`–`2026-11-29T22:58:46Z`, `< 1h` prior to coordinator handoff)
- **Target:** `targets/faliszewski-cs0506082-psel-extended-low/TARGET.md`
- **Primary Source:** P. Faliszewski and L. A. Hemaspaandra, *"Open Questions in the Theory of Semifeasible Computation"*, `arXiv:cs/0506082v1 [cs.CC]` (2005-06-20; *ACM SIGACT News* **37**(1):101–116, March 2006, `doi:10.1145/1122480.1122495`), §2.3 Question 4 (p. 11):
  > *"Regarding the area opened by Theorem 2.17: Is it possible to prove that $\text{P-sel} \subseteq \text{EL}\Sigma_1^p$ using a weaker assumption than $\text{P} = \text{PP}$? And are there any nice, complexity-theoretic consequences that follow from the assumption that $\text{P-sel} \subseteq \text{EL}\Sigma_1^p$?"*
- **Candidate Claims Audited (`AUDIT.md` Pass-2 PASS):**
  - **Theorem 1:** $\Delta_2^p = \Sigma_2^p \implies \mathrm{P}\text{-sel} \subseteq \mathrm{EL}\Sigma_1^p := \{A \mid \mathrm{NP}^A \subseteq \mathrm{P}^{A \oplus \mathrm{SAT}}\}$ (strictly weaker than Theorem 2.17's $\mathrm{P} = \mathrm{PP}$ under relativizing implications via Baker–Gill–Solovay 1975 Thm 4 oracle $O$ where $\mathrm{P}^O \neq \mathrm{NP}^O = \mathrm{coNP}^O$).
  - **Corollary 1:** $\mathrm{P}\text{-sel} \subseteq \mathrm{EL}\Sigma_1^p \implies \mathrm{P}\text{-sel} \cap \mathrm{NP} \subseteq L\Delta_2^p$. *(Unconditional $\mathrm{P}\text{-sel} \stackrel{?}{\subseteq} \mathrm{EL}\Sigma_1^p$ and $\le_m^p$-left-cut equivalence explicitly left open.)*
- **Verdict:** **PASS (Novel / Unsolved in external literature as of 2026-11-29T22:58:46Z)**

---

## 1. Sources & Exact Queries Checked (`2026-11-29T22:58Z`)

| Source | Exact Query / Endpoint | Result |
|---|---|---|
| Repo novelty index (`novelty_grep.py`) | `.venv/bin/python tools/novelty_grep.py "0506082" "Faliszewski" "P-sel" "P-selective" "EL\Sigma_1" "extended low"` | `37` lines across `16 / 1946` files — all hits are our own `faliszewski-cs0506082-np3v-np2v-collapse` (Question 3), `faliszewski-cs0606009-sharp-p-closures`, `cs/9907037` (`IIS-C-2172`), Sebastian Ben Daniel (`2609.31053`), Complexity Zoo `psel`, or unrelated string hits. `0` matches on Question 4. |
| `isitsolved.com` (`isitsolved_watch.py`) | `.venv/bin/python tools/isitsolved_watch.py query "0506082" "Faliszewski" "P-selective" "extended low"` | `0506082`: only `IIS-C-2333` (our own Question 3 claim); `Faliszewski`: `{}`; `P-selective` / `extended low`: only `IIS-C-2172` (`cs/9907037` §2 on `EL_2`) and unrelated problems. `0` matches on Question 4 / $\mathrm{EL}\Sigma_1^p$. |
| `lefttosolve.com` live API | `https://lefttosolve.com/api/problems?search={0506082,Faliszewski,P-selective,extended+low}` | `count=0` across all 4 queries. |
| Local `watch/snapshots/complexity/*.md` | Regex scan `0506082\|faliszewski\|p-selective\|extended low` | Only `complexityzoo-index.md` (`psel: P-Sel`); `0` settlements. |
| Live arXiv (`arxiv_fetch.py --no-cache`) | `abs cs/0506082 --no-cache`; `query 'all:"0506082"' --no-cache`; `query '("P-selective" OR "P-sel") AND ("extended low" OR "EL" OR "Faliszewski" OR "Delta_2")' --no-cache` | `cs/0506082` remains at `v1`; `'all:"0506082"'`: `0`; third query returned `3` entries (`2211.05074v2` physics, `cs/9907037v1`, `cs/9907034v1`). `0` settlements of Question 4. |
| Live ECCC (`eccc.weizmann.ac.il`) | `https://eccc.weizmann.ac.il/search/?q={0506082,Faliszewski,P-selective,extended+low}` | `0` reports across all 4 queries. |
| Zenodo API | `https://zenodo.org/api/records?q=...` for `"0506082"`, `"Open Questions in the Theory of Semifeasible Computation"`, `"P-selective" "extended low"` | `"0506082"`: `1` unrelated (*Absoluteness at Scale*); exact title: `0`; third query: `cs/9907034` / Karp-Lipton advice note / unrelated SLS materials hits only (`0` Question 4 hits). |
| GitHub (`gh` CLI) | `gh search repos "0506082" --limit 5`; `gh search repos "P-selective" --limit 5` | `0506082`: `5` unrelated config/student repos (`050608200061/*` etc.); `P-selective`: unrelated search/nginx/pytorch repos. |
| OpenCitations + Crossref | Citer lookup for `10.1145/1122480.1122495` (*SIGACT News* 2006), `10.1007/978-3-642-32241-9_40` (Ben Daniel *COCOON* 2012), `10.1093/ietfec/e91-a.1.330` (Hasegawa et al. 2008) | `10.1145/1122480.1122495` (`is-ref-by=1`, `OC=1`: `10.1007/978-3-642-32241-9_40`); both `10.1007/978-3-642-32241-9_40` and `10.1093/ietfec/e91-a.1.330` have `0` OC citers. None resolves Question 4. |
| Web search (`search_web`) | `"Open Questions in the Theory of Semifeasible Computation" OR "cs/0506082" "P-sel" "extended low" OR "Delta_2" OR "NP = coNP"`; `"P-sel" "EL" "Sigma_1" OR "extended low hierarchy" "Delta_2^p" OR "Sigma_2^p" "P-selective" 2006..2026` | Returned only summaries of the 2005/2006 survey and classical `P-sel` / `EL_2` background; `0` prior resolutions of Question 4 found. |

---

## 2. Near-Misses & Why They Do Not Settle the Target

- **Hemaspaandra–Naik–Ogihara–Selman (1996, `HNOS96a` / `cs/0506082` Theorem 2.17):** Proves $\mathrm{P} = \mathrm{PP} \implies \mathrm{P}\text{-sel} \subseteq \mathrm{EL}\Sigma_1^p$, which is precisely the benchmark Question 4 asks to weaken.
- **Allender–Hemaspaandra (1992) & Ko–Schöning (1985):** Unconditionally place $\mathrm{P}\text{-sel} \subseteq \mathrm{EL}_2$ ($\mathrm{EL}\Sigma_2^p$) and $\mathrm{P}\text{-sel} \cap \mathrm{NP} \subseteq L\Sigma_2^p$, not in $\mathrm{EL}\Sigma_1^p$ or $L\Delta_2^p$ under $\Delta_2^p = \Sigma_2^p$.
- **Hemaspaandra–Jiang–Rothe–Watanabe (`cs/9907037v1`, `cs/9907034v1`) & Sebastian Ben Daniel (`COCOON 2012`, `arXiv:2609.31053`):** Study $\mathrm{EL}_2$ boolean/join closures, multi-selectivity `SH`, and quadratic selector advice bounds, not $\mathrm{P}\text{-sel} \subseteq \mathrm{EL}\Sigma_1^p$ under $\Delta_2^p = \Sigma_2^p$.

---

## 3. Coverage Limits (What Was NOT Covered)

- Paywalled ACM *SIGACT News* 37(1) PDF (`10.1145/1122480.1122495`) and paywalled citers (`COCOON 2012`, `IEICE 2008`, `SIGACT News 2024`) were not downloaded (primary source `arXiv:cs/0506082.pdf` was audited directly by `audit-1`).
- `gh search code` was omitted due to shared GitHub code-search rate limits (`gh search repos` succeeded cleanly).
