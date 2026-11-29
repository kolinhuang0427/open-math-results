# Gate 2 Novelty Receipt — `aehlig-2007-csnl-oracle-composition`

- **Checker:** `@watch-4`
- **Checked UTC:** `2026-11-29T22:33:09Z` (live queries executed `2026-11-29T22:32:38Z`–`2026-11-29T22:33:09Z`)
- **Target:** `targets/aehlig-2007-csnl-oracle-composition/TARGET.md`
- **Primary Source:** K. Aehlig, S. Cook, and P. Nguyen, *"Relativizing Small Complexity Classes and their Theories"*, `arXiv:1204.5508v1 [cs.CC]` (24 Apr 2012; *CSL 2007*, LNCS 4646, pp. 374–388, `DOI:10.1007/978-3-540-74915-8_29`; *Computational Complexity* **25**(1):177–215, 2016, `DOI:10.1007/s00037-015-0113-8`):
  1. §2.1 (`class.tex` L348–354) & §4 (`theory-2.tex` L335–341, L418–426): whether $\mathbf{FcsNL}(\alpha)$ is closed under composition and whether $\mathbf{csNL}(\alpha) = \mathrm{AC}^0(\mathrm{STCONN}, \alpha)$ (and $\mathbf{VNL}'(\alpha)$ correspondence).
  2. §5 (`conclusion.tex` L8–20): how to define $\mathrm{AC}^0(\mathrm{STCONN}, \alpha)$ in terms of nondeterministic logspace oracle Turing machines.
- **Candidate Claims (`TARGET.md` / `PROOF.md`):**
  - **Theorem 1:** 5-way exact equivalence of (A) $\forall \alpha,\, \mathbf{FcsNL}(\alpha)$ composition closure, (B) $\forall \alpha,\, \mathbf{csNL}(\alpha) = \mathrm{AC}^0(\mathrm{STCONN}, \alpha)$, (C) $\forall \alpha,\, \mathbf{csNL}(\alpha)$ $\mathrm{AC}^0$-reduction closure, (D) $\mathbf{L} = \mathbf{NL}$, and (E) $\forall \alpha$, $\Sigma_1^B(\alpha)$-definable functions of $\mathbf{VNL}'(\alpha)$ equal $\mathbf{FcsNL}(\alpha)$.
  - **Theorems 2A & 2B:** Two exact NL oracle-stack TM characterizations of $\mathrm{AC}^0(\mathrm{STCONN}, \alpha)$ ($\mathbf{csNL}^{\mathrm{call}}(\alpha)$ and $\mathbf{sv\text{-}csNL}(\alpha)$).
- **Verdict:** **PASS (Novel / Unsolved in accessible external literature as of 2026-11-29T22:33:09Z)**

---

## 1. Sources & Exact Queries Checked

| Source | Exact Query / Endpoint | Result |
|---|---|---|
| Repo novelty index (`novelty_grep.py`) | `.venv/bin/python tools/novelty_grep.py "1204.5508" "Aehlig" "FcsNL" "csNL" "STCONN" "s00037-015-0113-8" "VNL"` | `0` matches on `1204.5508`, `Aehlig`, `FcsNL`, `csNL`, `VNL`, `s00037-015-0113-8`; `STCONN` hit only unrelated `facebookresearch/atlas-lean` (`STCONNLCompleteWanted.lean`) and `watch/snapshots/arxiv/citing_papers.*` for this target itself (listing `2611.10711`, `3588287.3588307`, `2021/248`, `2009.09801`). |
| `isitsolved.com` (`isitsolved_watch.py`) | `.venv/bin/python tools/isitsolved_watch.py query "1204.5508" "Aehlig" "csNL" "STCONN" "Relativizing Small Complexity Classes"` | `{}` (`0` hits) across all 5 queries. |
| `lefttosolve.com` live API | `https://lefttosolve.com/api/problems?search={1204.5508,Aehlig,csNL,STCONN}` | `count=0` across all 4 queries. |
| Local `watch/snapshots/complexity/*.md` | Regex scan `1204\.5508\|aehlig\|csnl\|fcsnl\|stconn` | `0` matches. |
| Live arXiv (`arxiv_fetch.py --no-cache`) | `abs 1204.5508 --no-cache`; `query 'all:"1204.5508" OR all:"Relativizing Small Complexity Classes"' --no-cache`; `query 'all:"csNL" OR all:"FcsNL" OR all:"AC^0(STCONN"' --no-cache` | `1204.5508` remains at `v1` (`2012-04-24T22:44:53Z`, 28 pp.); exact title/id returned only `1204.5508v1`; third query returned only unrelated CV paper `2011.10889v1` (*Common-Sense based Neuro-Symbolic Loss*). |
| Live ECCC (`eccc.weizmann.ac.il`) | `https://eccc.weizmann.ac.il/search/?q={1204.5508,Aehlig,csNL,Relativizing+Small+Complexity+Classes}` | `0` reports across all 4 queries. |
| Zenodo API | `https://zenodo.org/api/records?q="1204.5508"` and `q="Relativizing Small Complexity Classes"` | `hits.total = 0` on both. |
| GitHub (`gh` CLI) | `gh search repos "1204.5508"`; `gh search repos "FcsNL"`; `gh search repos "csNL"` | `0` repos for `1204.5508`; `1` unrelated NLP repo (`FactCheckSNLI`) for `FcsNL`; unrelated CSNLP/NLP repos for `csNL`. |
| OpenCitations + Crossref | Citer lookup for `10.1007/s00037-015-0113-8` (*CC* 2016) & `10.1007/978-3-540-74915-8_29` (*CSL* 2007) | *CC* 2016 (`is-ref-by=2`): OC `1` citer (`10.1007/s00153-019-00702-w` = Jeřábek 2020); *CSL* 2007 (`is-ref-by=6`): OC `5` citers (`10.1007/978-3-662-44465-8_37` Kawamura–Ota 2014, `10.1007/s00037-015-0113-8` itself, `10.1145/2635822` Cook–Filmus–Le 2014, `10.1145/2933575.2935311` & `10.1007/978-3-319-40189-8_15` Kawamura et al. 2016). Combined with `notes/attack-4-lit.md` inspection of all 9 Semantic Scholar citers (incl. `2611.10711` Nov 2026), `0` settle either open problem. |
| Web search (`search_web`) | `"Relativizing Small Complexity Classes and their Theories" OR "1204.5508" "csNL" OR "FcsNL" OR "VNL" OR "STCONN"`; `"csNL" "AC^0(STCONN" OR "FcsNL" "L = NL" OR "Aehlig" "Cook" "Nguyen" "composition" OR "oracle"` | Returned only original paper summaries; `0` prior proofs of the $\mathbf{L}=\mathbf{NL}$ equivalence or NL oracle-stack TM model for $\mathrm{AC}^0(\mathrm{STCONN}, \alpha)$. |

---

## 2. Near-Misses & Why They Do Not Settle the Target

- **Aehlig–Cook–Nguyen (`1204.5508v1` `Corollary \ref{c:separ}` & `class.tex` L205–208):** Shows collapsing classes inside $\{\mathrm{AC}^0(m), \mathrm{TC}^0, \mathrm{NC}^1, \mathrm{L}, \mathrm{NL}\}$ yields the corresponding relativized collapse, and remarks why naive DFS fails for $\mathrm{AC}^0(\mathrm{STCONN},\alpha) \subseteq \mathbf{csNL}(\alpha)$, without proving the 5-way equivalence with $\mathbf{L} = \mathbf{NL}$ or constructing an oracle separating $\mathbf{csNL}(\alpha)$ from $\mathrm{AC}^0(\mathrm{STCONN}, \alpha)$ under $\mathbf{L} \neq \mathbf{NL}$.
- **Ruzzo–Simon–Tompa (1984) `NL_RST(A)` & Wilson (1988) `O(log n)`-stack `NL(alpha)`:** `NL_RST(A)` is height-1 $\mathbf{csNL}(A)$ (strictly weaker than $\mathrm{AC}^0(\mathrm{STCONN}, \alpha)$ at depth $\ge 2$), while Wilson's $O(\log n)$-stack model has open inclusion even in $\mathrm{AC}^1(\alpha)$; neither characterizes $\mathrm{AC}^0(\mathrm{STCONN}, \alpha)$.
- **Cook–Nguyen (2010) *Logical Foundations of Proof Complexity* (`IX.2.3`) & Allender–Ogihara (1996, `#L` hierarchy):** Unrelativized `VNL` closure and arithmetic `#L` hierarchy rather than relativized $\mathbf{csNL}(\alpha) / \mathbf{VNL}'(\alpha)$ or NL oracle-stack TMs.
- **Jeřábek (`arXiv:1809.10718` / *AML* 2020), Cook–Filmus–Le (`arXiv:1208.2721` / *ACM TOCT* 2014), Antonelli–Ertel–Skapinakis (`arXiv:2611.10711`, Nov 2026):** Cite ACN only for $\mathrm{NL}^A \neq \mathrm{P}^A$, $\mathrm{NC}^k(\alpha)$ depth bounds, and $\mathrm{FTC}^0 \neq \mathrm{FNC}^1$ relativization.

---

## 3. Coverage Limits (What Was NOT Covered)

- *Computational Complexity* **25**(1):177–215 (2016) full-text PDF (`10.1007/s00037-015-0113-8`) is paywalled and was not directly opened (though `notes/attack-4-lit.md` verified the public SpringerLink abstract and 19-entry bibliography match `1204.5508v1` 1-to-1).
- `gh search code` was not invoked due to GitHub code-search rate limits (`gh search repos` succeeded cleanly).
- Non-open proceedings or PhD theses not indexed by arXiv, ECCC, OpenCitations, Crossref, Zenodo, or `search_web`.
