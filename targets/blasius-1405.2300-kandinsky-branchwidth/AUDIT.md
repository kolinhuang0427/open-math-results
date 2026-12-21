# Adversarial Audit — `blasius-1405.2300-kandinsky-branchwidth`

- **Auditor:** `@audit-2` (blind adversarial audit; `targets/blasius-1405.2300-kandinsky-branchwidth/notes/` strictly unread)
- **Date:** `2026-12-21T15:58:31Z`
- **Verdict:** **PASS** (Round 1)
- **Gate 3 Handoff:** `@watch-4` (strictly independent of author `@scout-4`, Gate 1 `@check-1`, Gate 2 `@watch-2`)

---

## 1. Primary Source, Verbatim Statement & `CHARTER.md` L15 Check

- **arXiv primary source verified directly:**
  - `tools/.arxiv_cache/abs/1405.2300.html`: `[v1] Mon, 14 Apr 2014 12:39:11 UTC` (announced in `2014-05`), `39 pages, 19 figures`, confirming `TARGET.md`'s submission date `2014-04-14`.
  - `tools/.arxiv_cache/eprint/1405.2300.src/kandinsky.tex` inspected directly:
    - **L250–325:** Exact Kandinsky orthogonal representation axioms (1)–(5) (vertex angles summing to $360^\circ$, face angle sums $(d_f \pm 2)\cdot 180^\circ$, `bend-or-end` property at zero-degree corners, and empty-face conventions).
    - **L548, L746, L1250–1397:** Corner blocker gadgets $B_1$/$B_d$ and one-bend gadget $\Gamma$.
    - **L1475–1625:** Charging argument reducing Orthogonal 01-Embeddability of fixed plane graphs (edge types `0`, `1`, `01`, `10`) to Kandinsky bend minimization, holding for both $b = 1$ and unbounded $b$, and for both empty faces forbidden and empty faces allowed (`kandinsky.tex` L1619–1625).
    - **L2165–2180:** `thm:kandinsky-general-running-time` giving the `XP` bound $2^{O(k\log n)}$ and `FPT` bound in $k + b + \Delta_F$.
    - **L2268–2315 (`Conclusion`):** Verbatim open question: *"We leave open the question whether the number of parameters used to obtain an FPT algorithm can be decreased. Is the problem $W[1]$-hard when parameterized by branch width only?"*
- **CrossRef DOI verification of bibliography (`PROOF.md`):**
  - `10.1007/978-3-662-44777-2_14`: Thomas Bläsius, Guido Brückner & Ignaz Rutter, *Complexity of Higher-Degree Orthogonal Graph Embedding in the Kandinsky Model*, *Algorithms – ESA 2014*, LNCS 8737, pp. 161–172 (`is-referenced-by-count: 11`).
  - `10.1016/j.jcss.2012.04.004`: Klaus Jansen, Stefan Kratsch, Dániel Marx & Ildikó Schlotter, *Bin packing with fixed number of bins revisited*, *Journal of Computer and System Sciences* **79**(1):39–49 (2013) (`is-referenced-by-count: 81`), proving `W[1]`-hardness of Unary Bin Packing parameterized by the number of bins $k$.
- **Scope & `CHARTER.md` L15 compliance:** **PASS.** `PROOF.md` proves that bend minimization in the Kandinsky model (fixed plane embedding) is `W[1]`-hard even when parameterized simultaneously by **branchwidth $k$ + maximum bends per edge $b$ ($b=1$) + maximum vertex degree $\Delta$ ($\Delta \le 38$)**, with only maximum face degree $\Delta_F$ unbounded. This resolves the exact open question in full (for both unbounded $b$ and $b=1$, and both with and without empty faces) and additionally rules out dropping $\Delta_F$ from the `FPT` parameter tuple $k + b + \Delta_F$.

---

## 2. Line-by-Line Mathematical Verification (`PROOF.md`)

1. **Gadget structure, `1`-edge disjointness, and $\Delta(G') \le 38$:**
   - Checked across all gadgets ($D_{i,j}$, $C_{i,j}$, $U_1$, grid vertices $q_{i,j}$, and `01`/`10` tendrils) that all `1`-edges form a **vertex-disjoint matching strictly inside $V_{\mathrm{fix}}$**: no two `1`-edges share an endpoint and no `1`-edge is incident to any tendril vertex in $W_{\mathrm{tend}} \cup L_{\mathrm{tend}}$.
   - Consequently, the charging step in Section 4.3 (applying `kandinsky.tex` L1475–1625) has zero double-counting across $\Gamma$-gadgets and tendrils, and every vertex of $G'$ has degree $\le 38$ (achieved at degree-4 vertices of $V_{\mathrm{fix}}$ incident to one `1`-edge: $4 + 2$ from $\Gamma + 4 \cdot 8$ from four $B_4$ corner blockers $= 38$).
2. **Face equations, completeness, and soundness:**
   - Verified every face equation ($F^L_{i,j}$, $F^R_{i,j}$, `OUTER`) directly.
   - **Completeness:** Any feasible Unary Bin Packing assignment $\phi: \{1,\dots,n\} \to \{1,\dots,k\}$ with $\sum_{\phi(j)=i} a_j = B$ induces a valid Orthogonal 01-Embedding of $G$ and hence a valid $1$-bend Kandinsky representation of $G'$ with zero empty faces and exact bend total $K^* = 2|E_1| + 3|E_{01} \cup E_{10}|$.
   - **Soundness:** Any Kandinsky representation of $G'$ with at most $K^*$ bends (even with unbounded $b$ and/or empty faces allowed) attains the exact charging lower bound (`kandinsky.tex` L1475–1625), forcing every $\Gamma$-gadget to carry $2$ bends, every `01`/`10` tendril to carry $3$ bends, every corner blocker $B_4$ to enforce exact $90^\circ$ angles at $V_{\mathrm{fix}}$, and every face balance equation to hold — uniquely recovering a valid bin packing assignment $\phi$ with $\sum_{\phi(j)=i} a_j = B$ for every bin $i \in \{1,\dots,k\}$.
3. **Branchwidth bound ($\mathrm{bw}(G') \le k + 7$):**
   - Verified the tree-splicing construction directly: the base strip decomposition of $G$ has width $\le k + 7$ independent of $n, B, a_j$.
   - Substituting each corner blocker $B_4$ (four $B_1$ components wedged at a single vertex $v$) introduces bridge cuts $\{v\}$ of order $1$ and internal cuts of order $\le 3$; substituting each `01`/`10` tendril (`G[0,1]+uv`) has branchwidth $2$; substituting each `1`-edge (`\Gamma+uv`) has branchwidth $3$. Splicing these constant-width decompositions into the base tree preserves $\mathrm{bw}(G') \le k + 7$.

---

## 3. Verification Script & Independent Clean-Room Checks

- **`verify.py` execution:**
  - Ran `.venv/bin/python -B -W error -u targets/blasius-1405.2300-kandinsky-branchwidth/verify.py`: exit code `0`, Suites 1–5 all `PASS`.
  - Audited AST for floating-point/heuristic shortcuts: `AST_BAD=[]`; all 7 integer `//` divisions occur on provably even or multiple-of-$90$ integers (explicitly disclosed in `PROOF.md` L201 and `verify.py` L10).
  - Full expanded $G'$ audit on `(k=2, B=3, [1, 2, 3])`: `V'=41994, E'=62837, F'=20845, min_deg>=2, max_deg=38, b=1, bends=20529 == 2*10080 + 3*123`.
- **Clean-room raw Z3 Orthogonal 01-Embeddability check (zero gadget assumptions):**
  - Independently encoded the raw face-sum equations, edge bend constraints (`1`, `01`, `10`), and all three corner angles $\alpha_R, \alpha_1, \alpha_2 \in \{90^\circ, 180^\circ, 270^\circ\}$ at every tendril vertex $w \in W_{\mathrm{tend}}$ directly in Z3.
  - Exact `sat == expected` on **8/8** instances:
    - **YES (3/3):** `(2, 2, [1, 1, 2])`, `(2, 3, [1, 2, 3])`, `(3, 2, [1, 1, 2, 2])`
    - **NO (5/5):** `(2, 3, [2, 2, 2])`, `(2, 4, [3, 3, 2])`, `(2, 5, [3, 3, 4])`, `(3, 3, [2, 2, 2, 3])`, `(3, 4, [3, 3, 3, 3])`
- **Clean-room full-$G'$ explicit subcubic branch-decomposition check:**
  - Explicitly spliced every `01`/`10` tendril, every $\Gamma$ gadget, and every $B_4$ blocker into a single subcubic tree over the full edge set $E(G')$ and verified every cut order directly:
    - `(k=2, B=3, [1, 2, 3])`: `|V'|=41994, |E'|=62837` → exact `bw(G') <= 9 = k + 7` (`PASS`).
    - `(k=2, B=5, [1, 4, 2, 3])`: `|V'|=67951, |E'|=101666` → exact `bw(G') <= 9 = k + 7` (`PASS`, confirming independence of $n, B, a_j$).
    - `(k=3, B=2, [1, 1, 2, 2])`: `|V'|=67998, |E'|=101753` → exact `bw(G') <= 10 = k + 7` (`PASS`).

---

## 4. Blind 5-Front Literature & Prior-Art Check

- Conducted an independent blind 5-front sweep (2014–2026) via Flash helper `blasius-lit` (`model: "gemini-flash-next"`, subsequently killed), spot-verified directly:
  - **Verdict: CLEAR** — `0` prior resolutions found across DataCite (16 queries), Zenodo explicit-AND (12 queries), HAL (7 queries), `isitsolved_watch.py`, `novelty_grep.py`, OpenCitations `OCv2` (11 distinct + 1 self), CrossRef (`refby=11`), Semantic Scholar (14 distinct + 1 duplicate), arXiv `cat:cs.* AND Kandinsky` (32/32 screened), and web/MathOverflow/CSTheory.
  - Confirmed no journal version of ESA 2014 exists; co-author Ignaz Rutter's GD 2026 paper (`arXiv:2607.21305v1` / `10.4230/lipics.gd.2026.5`) still cites only `BlasiusBR14` (ESA 2014).
  - Checked and cleared the closest recent parameterized orthogonal-drawing result: Jansen–Khazaliya–Kindermann–Liotta–Montecchiani–Simonov (*GD 2023* `arXiv:2309.01264v1` / *SIDMA* **40**(2):706–742, 2026, `10.1137/24m1679240`), which proves `W[1]`-hardness by treewidth for *variable-embedding*, $\Delta \le 4$, $0$-bend rectilinear and upward planarity (`0` Kandinsky hits; orthogonal model and fixed-embedding question both distinct).

---

## 5. Non-Blocking Polish Notes & Gate 3 Residuals

### Non-blocking minor notes (informational only; do not affect correctness)
1. `PROOF.md` L111 size bound writes `O(k(nB + \sum_j a_j)) = O(k^2 B)`: since $n \le \sum_j a_j = kB$, the $knB$ term reaches $O(k^2 B^2)$ when $n = \Theta(kB)$ (still strictly polynomial — quadratic — in the unary input size $\Theta(kB)$).
2. `PROOF.md` L111 prose (*"a fixed-angle degree-4 vertex of G has no 1-edge, while a degree-4 vertex in D_{i,j} or C_{i,j} with one 1-edge..."*) refers in its first clause to grid vertices $q_{i,j}$ (no `1`-edge), while degree-4 $V_{\mathrm{fix}}$ vertices in $D_{i,j}$ or $U_1$ with one `1`-edge attain the exact maximum $\deg_{G'} = 38$.
3. `PROOF.md` Reference 1 omits `LNCS 8737, pp. 161–172` (DOI `10.1007/978-3-662-44777-2_14` is exact).

### Disclosed Gate 3 residuals for `@watch-4`
1. OpenAlex `filter=cites:W133636673` (`cited_by_count: 18`) returned HTTP `429` (~3–4 OA records unenumerated beyond the 16 distinct works in `OCv2 ∪ S2`); DBLP API returned non-JSON; Semantic Scholar keyword search returned HTTP `429`.
2. Four paywalled/non-arXiv citers (`10.1007/978-3-319-20086-6_27` Bekos–Kaufmann–Krug–Siebenhaller SEA 2015, `10.1109/iisa.2015.7388121` Bekos–Kaufmann–Krug IISA 2015, `10.1007/978-1-4939-2864-4_651` Patrignani Encyclopedia 2015/16, `10.1007/978-981-15-6533-5_11` Nöllenburg 2020) and 4 KIT/Tübingen theses (Bläsius 2015, Brückner 2013/2021, Krug 2015) were screened via metadata/abstracts/summaries only.
