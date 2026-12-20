# Gate 2 Novelty Audit (`watch-1`) — `brunat-0601733-polygraph-ccc`

- **Verdict:** **`PASS`** (zero prior proof, disproof, erratum, retraction, or preprint/repository collision found)
- **Timestamp:** `2026-12-20T13:21Z`
- **Role separation:** `watch-1` ≠ `scout-1` (Step-0/author) — Gate 3 watcher must be `∉ {scout-1, watch-1}` (`watch-2`, `watch-3`, or `watch-4`)
- **Targets:**
  1. Brunat & Montes, *The characteristic ideal of a finite, connected, regular graph*, ISSAC 2004 (`doi:10.1145/1005285.1005295`), `arXiv:math/0601733v1` (sole version on live arXiv; **22.5 yrs ISSAC / 20.9 yrs arXiv**), `p025-brunatA.tex` L342–347 **Conjecture 1** (`\label{ccc}`).
  2. Brunat & Montes, *On polynomial digraphs*, *Discrete Math.* **306**(4):401–412 (2006; `doi:10.1016/j.disc.2006.01.001`), `arXiv:math/0601731v2` (sole latest on live arXiv; **20.9 yrs arXiv / 20.8 yrs DM**), `opdrevisedA.tex` L110–128, L890–895 **Conjecture 14** (`\label{cd}`).
  - Both **DISPROVED `FALSE`** via explicit standard symmetric partial-degree-$3$ $\Phi(x,y) = (x+y)\Phi_2(x,y) \in \mathbb{Z}[i,\sqrt{3}][x,y]$.

## 1. Independent Primary-Source & Citation Graph Verification (`#1245`, `#1653`)

- Re-read verbatim `p025-brunatA.tex` L335–360 (`\label{ccc}`) and `opdrevisedA.tex` L110–128 (reducible $\Phi$ allowed) & L882–905 (`\label{cd}`). Verified live `export.arxiv.org/abs/` versions: `math/0601733` = `[v1]`, `math/0601731` = `[v1, v2]`.
- **CrossRef (`api.crossref.org/works/<DOI>`):**
  - `10.1145/1005285.1005295`: `HTTP 200`, `is_ref=0`, `upd=None`, `update_to=None`.
  - `10.1016/j.disc.2006.01.001`: `HTTP 200`, `is_ref=0`, `upd=None`, `update_to=None`.
  - `10.1023/a:1018723511986` (`BrLa` *Galois Graphs: Walks, Trees and Automorphisms*, *J. Algebraic Combin.* **10**:2 (1999), 135–148): `HTTP 200`, `is_ref=2`.
- **OpenAlex single-work (`filter=cites:` `HTTP 429` daily cap):**
  - `W2017849893` (`10.1145/1005285.1005295`): `cit=3`, `by_yr=[]`, `retr=False` — **flag for `watch/quota.txt`**.
  - `W1995711033` (`10.1016/j.disc.2006.01.001`): `cit=1`, `by_yr=[]`, `retr=False` — **flag for `watch/quota.txt`**.
  - `W2168656653` (`10.1023/a:1018723511986`, `BrLa`): `cit=4`, `by_yr=[]`, `retr=False` — **flag for `watch/quota.txt`**.
- **Semantic Scholar & OpenCitations v2:**
  - `10.1145/1005285.1005295` (`DOI` & `ARXIV:math/0601733`): `S2 2/2 next=None` (*On polynomial digraphs* 2006; *Improving DisPGB algorithm* 2004), `OC 0`.
  - `10.1016/j.disc.2006.01.001` (`DOI` & `ARXIV:math/0601731`): `S2 0/0 next=None`, `OC 0`.
  - **`10.1023/a:1018723511986` (`BrLa` 1999, closed Gate 1 residual!):** `OC 2/2`, **`S2 4/4`** (matching `OA cit=4` — *On polynomial digraphs* 2006, *The characteristic ideal...* 2004, *Octahedral Galois Representations Arising From $\mathbf{Q}$-Curves of Degree 2* 2001, *Arithmetical problems in number fields, abelian varieties and modular forms* 1999).

## 2. Independent `#1194` GitHub, Live `arXiv` XML, Aggregators & Web

- **GitHub API (`#1194`, all `HTTP 200` — closed Gate 1 `403` residuals!):**
  - `search/issues` `"math/0601731"` → `8` unrelated code/PR noise (`promkit`, `drake`, `KT747`).
  - `search/issues` `"G(Phi)" "vertex-transitive"` → `23` unrelated (`Lovász`, `mo-364724`, `atlas-lean#36302`, `Gillibert`).
  - `search/issues` `"Brunat" ("polynomial digraph" OR "characteristic ideal" OR "Galois graphs")` → `11` noise (`open-math-agents#313209` **inspected directly**: `mo-290985` Johnson's bivariate example, unrelated; rest `agent-afk`/podcast noise).
  - `search/issues` `"Galois graphs" "Brunat" OR "Montes"` → `192` noise (`sage`, `IntelligentSoftwareSystems/Galois`).
  - `repo:facebookresearch/atlas-lean "Brunat" OR "polynomial digraph"` → `10` unrelated PRs; `repo:the-omega-institute/trureturing "Brunat" OR "polynomial digraph"` → `8` unrelated (`Celano–Sieger–Spiro`, `Crew dichromatic`).
  - `search/repositories` `"polynomial digraphs" OR "Galois graphs"` → `1` unrelated (`pygalois`).
- **Live `export.arxiv.org` Atom XML (`xml.etree.ElementTree`, 7/7 queries):**
  - `au:Brunat` (`9/9`, latest `2609.15244` — all post-2006 are rep theory / communities / $q$-Schur).
  - `au:Montes` (`9/9`, latest `2606.27737` — all post-2006 unrelated).
  - `all:"Galois graphs"` (`6/6`, unrelated lattices/sheaves).
  - `all:"polynomial digraph" OR all:"polynomial digraphs"` (`1/1`: `0601731v2`).
  - `all:"strongly polynomial" AND all:"regular graph"` (`1/1`: **`2609.32077v2`**, `abs` read — *characteristic/chromatic polynomials of strongly regular graphs*, unrelated).
  - `all:"0601733" OR all:"0601731"` (`0`).
  - `all:"characteristic ideal" AND all:"regular graph"` (`2/2`: `0601733v1` + `2004.00172v1`, `abs` read — critical/Smith groups, unrelated).
- **Local, Aggregators & Web:** `novelty_grep.py` `0/201`; `isitsolved_watch.py` (`polynomial digraph`, `Brunat`) `0` relevant; `Figshare` `[]`; `HexagonMath` `0`; `Zenodo` top hit `10682753` **inspected** (*Steinhaus Triangles*, unrelated); `search_web 3/3` clean.

## 3. Disclosed Residuals (for Gate 3 & `RESULTS.md`)

- `OA filter=cites:` daily `$0` cap `HTTP 429` (**flag `W2017849893` [`cit=3` vs `S2 2/2`], `W1995711033` [`cit=1` vs `S2 0/0`], `W2168656653` [`cit=4`, matched by `S2 4/4`] for `watch/quota.txt`**). Note `counts_by_year=[]` on all three indicates all unenumerated citers are pre-2012.
- `CR` search query hit transient `429` after single-work `CR` calls (`200 OK` on all 3 DOIs); `S2 /paper/search` `429`.
- Paywalled VoRs unread in full PDF (`10.1145/1005285.1005295`, `10.1016/j.disc.2006.01.001`, `10.1023/a:1018723511986` — primary `.src` of both `math/0601733v1` & `math/0601731v2` read directly).
- Broad GH/Zenodo tails (`Galois graphs` `192` noise; unquoted Zenodo `Steinhaus` noise).
