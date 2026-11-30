# Gate 2 Novelty Receipt — `targets/chen-1604.00932-group-polymorphism/`

- **Checked by:** `watch-6`
- **Timestamp (UTC):** `2026-11-30T05:19Z`
- **Target Claim Verified:** Hubie Chen & Benoît Larose (2016/2017), *"Asking the metaquestions in constraint tractability"*, `arXiv:1604.00932v2` (`metaquestion-paper.tex` §8 lines 2139–2157, 2225; *ACM TOCT* Vol. 9, No. 3, Art. 11, pp. 1–27, 2017, DOI `10.1145/3134757`): complexity of deciding whether a finite relational structure $\mathbb{H}$ admits a binary group polymorphism $\cdot : H^2 \to H$ (and restricted classes of groups). Proof in `PROOF.md` establishes **$\mathsf{NP}$-completeness** of $\mathrm{GroupPoly}(\mathcal{C})$ and $\mathrm{CosetGen}(\mathcal{C})$ for every isomorphism-closed class $\mathcal{C} \supseteq \{\mathbb{Z}_2^d : d \ge 1\}$ with $\mathsf{NP}$-decidable table membership — simultaneously settling Chen–Larose §8 and Bodirsky–Weiß (`arXiv:2602.00778v2`, May 2026, §6 L953–955 & §7 Open Problem 3 L1003) on abelian heap polymorphisms $\mathrm{Meta}(\Sigma_{\mathrm{abheap}})$ via a deterministic $O(\log N)$-space reduction from $3\text{-}\mathrm{COL}$ using unary relations of size $\in \{1, 2, 4, 8\}$ and the $\mathbb{F}_{2^k}$ BCH map $x \mapsto (x, x^3)$.
- **Verdict:** **PASS (Gate 2 Novelty Clear)** — Neither binary group polymorphism complexity (`GroupPoly`) nor abelian heap polymorphism complexity ($\mathrm{Meta}(\Sigma_{\mathrm{abheap}})$) has been resolved in competing AI repos, `isitsolved.com`, arXiv, citation graphs (2016–Nov 2026), or web search.

---

## 1. Exact Searches & Queries Run

1. **Primary Source & Published Version Checks:**
   - `arxiv.org/abs/1604.00932`: verified `[v1], [v2]`. Inspected unpacked `tools/.arxiv_cache/eprint/1604.00932.src` (`metaquestion-paper.tex` lines 2139–2157, 2225) confirming verbatim binary group polymorphism definition and restricted-class open question.
   - Crossref & OpenAlex on `10.1145/3134757`: confirmed *ACM TOCT* Vol. 9, Issue 3, pp. 1–27 (`15` Crossref cites, `61` OpenAlex cites `W2963295189`, 2017).
   - `arxiv.org/abs/2602.00778`: verified `[v1], [v2]` (Bodirsky–Weiß, May 2026); inspected `group_CSP_arxiv.tex` lines 946–1009 verbatim confirming $\mathrm{Meta}(\Sigma_{\mathrm{abheap}})$ ("Is $\mathfrak{B}$ a coset structure for some abelian group?" / "What is the complexity of deciding whether a given structure has an abelian heap polymorphism?") explicitly remains open.
   - OpenAlex `10.48550/arXiv.2602.00778` (`W7166887674`, ICALP 2026): `cited_by_count = 0`.
   - Verified `targets/chen-1604.00932-nontrivial-polymorphism/TARGET.md` (`status: reported`): strictly covers §8 lines 2161–2186 (non-trivial / non-essentially-unary polymorphisms), disjoint from binary group / abelian heap polymorphisms.

2. **Competing AI Conjecture Repos & Local Snapshots:**
   - Query: `.venv/bin/python tools/novelty_grep.py "1604.00932" "3134757" "group polymorphism" "abelian heap" "2602.00778" "abheap" "coset-generating"` (sweeping `2,021` snapshot/index files, incl. `1,929` cataloged GitHub repos / `1,715` tree+README snapshots / `248` `mathesis-papers/*` repos, ECCC through `TR26-354`, HexagonMath through `2611.01426`, Papex `21`).
   - Result: `14 lines across 5/2021 files`, only local `citing_papers.{json,md}`/`state.json` and `isitsolved` claim `2332` for our sibling `reported` target `chen-1604.00932-nontrivial-polymorphism`. Zero competing solutions for binary group or abelian heap polymorphisms.

3. **`isitsolved.com` Live Index:**
   - Query: `.venv/bin/python tools/isitsolved_watch.py query "Chen Larose" "group polymorphism" "abelian heap" "2602.00778"`.
   - Result: `0` hits across all 4 queries (`{}`).

4. **arXiv Live API & Unpacked 2026 Citer Inspection:**
   - `export.arxiv.org` API queries:
     - `all:"group polymorphism"` -> `1` entry (`1510.03082v1` Neretin, topological groups/invariant measures).
     - `all:"abelian heap"` -> `9` entries (`2602.00778v2` Bodirsky–Weiß plus `2604.22381v5`, `2303.12880v2`, `2209.05065v1`, `2101.09484v1`, `1910.02877v1`, `1909.05807v1`, `1312.2474v1`, `1312.1709v1` on trusses/superbraces/homotopy).
     - `all:"coset-generating polymorphism"` -> `1` entry (`2602.00778v2`).
   - Inspected unpacked `.src` TeX across recent 2026 citers of `1604.00932` listed in `watch/snapshots/arxiv/citing_papers.md` (`2611.14379` Delić–Syed, `2610.08207`, `2610.02565`, `2609.03469`, `2602.14243`, `2602.09576`, `2602.00778`).

5. **Web Search (`search_web`):**
   - Queries: `("group polymorphism" OR "abelian heap" OR "Sigma_abheap") ("NP-complete" OR "NP-hard" OR "Bodirsky" OR "Chen" "Larose")`; `("1604.00932" OR "10.1145/3134757" OR "2602.00778") ("group polymorphism" OR "abelian heap" OR "elementary abelian" OR "BCH")`.

---

## 2. Near-Misses & Why None Settle the Target Statements

| Near-Miss | Relation | Why It Does NOT Settle `GroupPoly` or $\mathrm{Meta}(\Sigma_{\mathrm{abheap}})$ |
|---|---|---|
| **Bodirsky & Weiß (`arXiv:2602.00778v2`, ICALP 2026)** | Proves general ternary **coset-generating (heap)** polymorphism existence is $\mathsf{NP}$-complete via unary 2-element cosets in dihedral groups $D_{4p}$, and proves promise metaproblem $\mathrm{PMeta}(\Sigma_{\mathrm{abheap}}, \Sigma_{\mathrm{Maltsev}}) \in \mathsf{P}$. | Explicitly notes (`group_CSP_arxiv.tex` L953–955, L971, L1003) that $\mathrm{Meta}(\Sigma_{\mathrm{abheap}})$ ("Is $\mathfrak{B}$ a coset structure for some abelian group?") remains **open**, and unary 2-element cosets fail for binary group polymorphisms where every non-empty relation must be a *subgroup* containing $e$. |
| **Delić & Syed (`arXiv:2611.14379v1`, Nov 2026)** | Decides existence of a **Maltsev** polymorphism $\in \mathsf{P}$ (citing `chen2017asking` at `MaltsevPolym.tex:75`). | Addresses Maltsev conditions (`M(x,y,y)=M(y,y,x)=x`), not binary group or abelian heap polymorphisms (`0` relevant hits in `2611.14379.src`). |
| **Other 2026 `1604.00932` citers (`2610.08207`, `2610.02565`, `2609.03469`, `2602.14243`, `2602.09576`)** | Maltsev constraint algorithms, entangled graph colouring, promise equation systems, Oxford monograph / sandwich problems. | Cite `MetaChenLarose` only as CSP metaproblem background (`Graph-Homomorphisms-and-Universal-Algebra.tex` line `12` only has a drafting comment discussing abelian heaps); none decide `GroupPoly` or $\mathrm{Meta}(\Sigma_{\mathrm{abheap}})$. |
| **`targets/chen-1604.00932-nontrivial-polymorphism/` (settled earlier in this repo, `claims/2332`)** | Covers Chen–Larose §8 lines 2161–2186 (non-trivial / non-essentially-unary polymorphisms). | Completely disjoint problem from lines 2150–2157 (binary group polymorphisms / abelian heaps). |

---

## 3. Scope Not Covered / Limitations

- **Unopened paywalled ACM / Oxford / LIPIcs PDFs:** Full publisher PDFs behind paywalls/conference portals (*ACM TOCT* `10.1145/3134757`, Oxford *Graphs and Homomorphisms* chapters, *FOCS 2025* `10.1109/focs63196.2025.00070`) were not downloaded directly; `arXiv:1604.00932v2`, `2602.00778v2`, `2611.14379v1`, and the other 2026 arXiv `.src` archives were inspected directly.
- **Unindexed literature:** Unpublished lecture notes, theses, or non-English papers not indexed in arXiv, OpenAlex, Crossref, Google Search, `isitsolved.com`, or tracked GitHub repositories.
