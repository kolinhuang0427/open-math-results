# Independent Blind Audit: `lehel-0711.3958-d11-maxdicut-np`

- **Auditor:** `audit-1`
- **Date:** 2026-12-27
- **Target files audited (blind; `notes/` not read):**
  - [TARGET.md](file:///Users/kolin/Documents/open-math/targets/lehel-0711.3958-d11-maxdicut-np/TARGET.md)
  - [PROOF.md](file:///Users/kolin/Documents/open-math/targets/lehel-0711.3958-d11-maxdicut-np/PROOF.md)
  - [verify.py](file:///Users/kolin/Documents/open-math/targets/lehel-0711.3958-d11-maxdicut-np/verify.py)
- **Primary source verified directly:**
  - Jenő Lehel, Frédéric Maffray, and Myriam Preissmann, *Maximum directed cuts in digraphs with degree restriction*, `arXiv:0711.3958v1` [cs.DM] (submitted `2007-11-26`; published *J. Graph Theory* **61**(2):140–156, 2009, `doi:10.1002/jgt.20374`), local TeX [main.tex](file:///Users/kolin/Documents/open-math/tools/.arxiv_cache/eprint/0711.3958/main.tex) (`1289` lines). Verified verbatim: digraph/cut/$D(k,\ell)$ definitions (`L42–72`) and Problem at `L1112–1119` (in `\section{Problems}`, `L1052`). *(Disclosure: Wiley VoR `doi:10.1002/jgt.20374` is paywalled and was not downloaded; `arXiv:0711.3958v1` is verified verbatim.)*

---

## Verdict: **PASS**

- **Label:** `written proof, internally audited`
- **Exact verification command:** `.venv/bin/python -B -W error -u targets/lehel-0711.3958-d11-maxdicut-np/verify.py` (exit `0`, prints `PASS`)

The proof is completely self-contained, elementary, and **mathematically sound** in every step, with clean scope disclosure (explicitly leaving open the exact optimal approximation constant $\varepsilon$ in the second sentence of `L1114–1116` while settling the complexity status — `NP`-complete and `APX`-hard, ruling out a PTAS unless $\mathrm{P} = \mathrm{NP}$ — for $D(1, 1)$ and both of its triangle-free variants at `L1118–1119`).

---

## Detailed Audit Verification

### 1. Primary Source Statement Fidelity (`main.tex`)
- **Verbatim quote (`main.tex` L1112–1119):** Matches `TARGET.md` and `PROOF.md` word-for-word.
- **Definitions (`main.tex` L42–72):** Digraphs have no loops or parallel edges; a directed cut for bipartition $(X, Y)$ is $\{xy \in E(D) : x \in X, y \in Y\}$; $D(1, 1)$ is the family of all digraphs where every vertex $v$ satisfies $d^-(v) \le 1$ or $d^+(v) \le 1$ (no upper bound on the unrestricted degree).
- **Scope:** Both `TARGET.md` and `PROOF.md` transparently state that the exact optimal constant $\varepsilon$ in the second sentence (`L1114–1116`) is not determined and remains open. *(Minor cosmetic nit: `TARGET.md` frontmatter writes `Section "Open Problems"` for `\section{Problems}` at `L1052`, and still carries `status: screened` from pre-promotion; neither affects mathematical validity.)*

### 2. Mathematical Verification
- **Section 1 (`NP` membership):** Bipartition $(X, Y)$ certificate verified in linear time. **PASS.**
- **Section 2 (4-arc NAND gadget $H(u, v)$):**
  - Arcs $u \to a$, $a \to b$, $v \to b$, $b \to c$.
  - Upper bound $W_H(x) \le 2 - x(u)x(v)$ verified across both $x(b) = 1$ (using $e(u,a) + e(a,b) \le 1$, $e(b,c) = 0$, $e(v,b) = 1 - x(v)$, and $e(u,a) = 0$ when $x(u)=1$) and $x(b) = 0$ (using $e(a,b) = e(v,b) = 0$, $e(u,a) \le 1 - x(u)$, $e(b,c) \le 1$).
  - Tightness verified explicitly for all four inputs $(x(u), x(v)) \in \{0, 1\}^2$: $(1, 0, 1)$ attains $2$ on $(0, 0)$ and $(0, 1)$; $(0, 1, 0)$ attains $2$ on $(1, 0)$; $(0, 0, 1)$ attains $1$ on $(1, 1)$. **PASS.**
- **Section 3 (Reduction from `INDEPENDENT SET` to $D(G)$):**
  - *Simple (no loops, parallel arcs, or antiparallel arcs):* Verified from simplicity of $G$ and disjointness of private gadget triples $(a_e, b_e, c_e)$ across distinct edges.
  - *Connected:* Every $v \in V$ connects to $s$, and every $(a_e, b_e, c_e)$ connects to $u_e, v_e \in V$.
  - *Acyclic (no directed triangles):* Strict 5-layer topological order $L_0 = \{s\}$, $L_1 = V$, $L_2 = \{a_e\}$, $L_3 = \{b_e\}$, $L_4 = \{c_e\}$; every arc strictly increases layer index.
  - *Undirected girth $\ge 5$ (no undirected triangles):* Deleting degree-$1$ vertices $c_e$ leaves $\{s\} \cup L_1 \cup \{a_e, b_e\}$. Removing $L_1$ leaves a forest (isolated $s$ and disjoint edges $a_e - b_e$), each component attaching at most once to any given $v \in L_1$ (since $u_e \neq v_e$). Thus any simple cycle visits $k \ge 2$ vertices of $L_1$, decomposing into $k$ internally disjoint paths of length $2$ (via $s$, at most one such segment) or length $3$ (via $a_e - b_e$), giving length $\ge 5$ (for $k = 2$, $2 + 3 = 5$; without $s$, $\ge 6$).
  - *Membership in $D(1, 1)$:* Verified exact $(d^-, d^+)$ pairs: $s : (0, n)$, $v \in V : (1, \deg_G(v))$, $a_e : (1, 1)$, $b_e : (2, 1)$, $c_e : (1, 0)$ — every vertex has $d^- \le 1$ or $d^+ \le 1$.
  - *Exact identity $\operatorname{maxdicut}(D(G)) = 2m + \alpha(G)$:* Setting $x(s) = 0$ never decreases cut size ($d^-(s) = 0$); independent maximization over disjoint gadget triples gives $|I| + \sum_{e} (2 - x(u_e)x(v_e)) = 2m + |I| - |E(G[I])|$; greedy edge-endpoint deletion gives an independent set $I' \subseteq I$ with $|I'| \ge |I| - |E(G[I])|$. Together with `NP`-completeness of `INDEPENDENT SET` on connected cubic graphs (Garey–Johnson–Stockmeyer 1976), establishes `NP`-completeness. **PASS.**
- **Section 4 (`APX`-hardness):**
  - On connected cubic graphs ($m = 3n/2$), greedy maximal IS yields $\alpha(G) \ge n/4$, so $3n + \alpha(G) \le 13\alpha(G)$.
  - Given any bipartition cutting $C \ge (1 - \varepsilon)(3n + \alpha(G))$, forcing $x(s) = 0$ and pruning one endpoint of each edge in $G[I]$ yields an independent set $I'$ with $|I'| \ge |I| - |E(G[I])| \ge C - 3n \ge (1 - 13\varepsilon)\alpha(G)$ in polynomial time.
  - Because `MAX-IS` is `APX`-complete on cubic graphs (Alimonti–Kann 2000) — and a PTAS on connected cubic graphs would immediately yield a PTAS on all cubic graphs component-by-component — `MAX-DICUT` on simple, connected, acyclic, girth-$\ge 5$ digraphs in $D(1, 1)$ is `APX`-hard (no PTAS unless $\mathrm{P} = \mathrm{NP}$). **PASS.**

### 3. Verification Script Audit (`verify.py`)
- **Command run:** `.venv/bin/python -B -W error -u targets/lehel-0711.3958-d11-maxdicut-np/verify.py`
- **Exit code:** `0`
- **Raw output:**
  ```text
  TEST 1 PASS: 4-arc NAND gadget exact over all 32 assignments
  TEST 2 PASS: exact maxdicut(D(G)) = 2|E| + alpha(G) and girth >= 5 on K2,P3,K3,P4,K1,3,C4
  TEST 3 PASS: cubic K4, Q3 D(G) girth >= 5, D(1,1), witness achieves 2m + alpha
  PASS
  ```
- **Code audit:** Zero imports, zero floats, zero divisions. Exhaustively verifies the 4-arc NAND gadget over all $32$ assignments; checks all structural properties (simple, no antiparallel arcs, layered DAG, connected, $D(1,1)$, no $C_3$, no $C_4$) and exact $\operatorname{maxdicut}(D(G)) = 2m + \alpha(G)$ on `K2, P3, K3, P4, K1,3, C4`; verifies structural properties, $4\alpha \ge n$, and explicit max-cut witness on cubic `K4` and `Q3`. **PASS.**
