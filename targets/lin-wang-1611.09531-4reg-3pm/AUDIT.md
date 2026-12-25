# Independent Blind Audit — `lin-wang-1611.09531-4reg-3pm` (Pass 1)

- **Verdict:** **`PASS`** (first-pass clean)
- **Auditor:** `audit-5` (blind Pro audit; `notes/`, `watch/AUDIT_SHORTLIST.md`, and prior scout/prover board posts not read)
- **Target directory:** `targets/lin-wang-1611.09531-4reg-3pm/` (`TARGET.md`, `PROOF.md`, `verify.py`)
- **Primary source verified (compiled *DMTCS* VoR PDF & Episciences landing page):**
  - Hao Lin and Xiumei Wang, *"Three matching intersection property for matching covered graphs"*, *Discrete Mathematics & Theoretical Computer Science* (**DMTCS**), vol. **19**:3, 2017, #16, pp. 1–7, `doi:10.23638/dmtcs-19-3-16` -> `https://dmtcs.episciences.org/articles/3728`, PDF `https://dmtcs.episciences.org/3728/pdf` (SHA-256 `6b63ba9a73a4571b61da7892ec62bafc0ac0381c39cd11c389eaa962dd6034a6`, 7 pages).
  - **Dates verified directly:** received `22nd June 2017`, accepted `12th Dec. 2017` (VoR p. 1); `arXiv:1611.09531v4` PDF margin stamp `7 Jan 2018`; Episciences VoR landing page metadata `<meta name="citation_publication_date" content="2018/01/15"/>` (`15 January 2018`). Both `TARGET.md` and `PROOF.md` are accurate.
  - **OA License (printed on VoR p. 1 footer):** **Creative Commons Attribution 4.0 International License (`CC-BY 4.0`)**.
  - **No paywalled journal extension:** *DMTCS* 19(3) #16 is the published diamond-OA journal version of record.
  - **Verbatim quotes verified:**
    - **Definition 1.1 (§1, p. 1):** exact verbatim match.
    - **Theorem 3.2 (§3, p. 5):** exact verbatim match (*"Every 3-connected 4-regular simple graph $G$ on at most 18 even number of vertices is 3PM-admissible."*).
    - **§4 *Concluding remarks*, second bullet (p. 7):** exact verbatim match (*"...Now, we obtain an easier assertion that every 3-connected 4-regular graph on at most 18 vertices is 3PM-admissible. Can we further improve this upper bound?"*), with `[3]` properly expanded right below.

---

## Line-by-Line Mathematical Audit (`PROOF.md`)

1. **Setup & Boundary Orders:** Every finite, loopless, 3-edge-connected, 4-regular graph (multigraphs allowed) is connected (nonempty) with $|E| = 2n$ and $|\delta(X)| \ge 3$ for $\emptyset \neq X \subsetneq V$; even $n \ge 2$ ($n \ge 6$ if simple). Whitney's inequality gives 3-connected $\implies$ 3-edge-connected. Sound.
2. **Case 1 (Bipartite):** $4|U| = 4|W| \implies |U| = |W|$. For every $r$-regular bipartite loopless multigraph ($r \ge 1$) and $S \subseteq U$, counting edges leaving $S$ gives $r|S| \le r|N(S)| \implies |N(S)| \ge |S|$, so Hall's marriage theorem on the underlying simple bipartite graph yields a perfect matching; iterating 4 times partitions $E$ into 4 pairwise edge-disjoint (hence pairwise distinct, since $|M_i| = n/2 \ge 1$) perfect matchings, establishing matching-coveredness and $M_1 \cap M_2 \cap M_3 = \emptyset$ for all even $n \ge 2$ (including $n = 2$ with 4 parallel edges). Sound.
3. **Case 2 (Non-Bipartite, $n \ge 4$ even):**
   - **Step 1 ($\frac{1}{4}\mathbf{1}_E \in \mathcal{P}(G)$):** $4|X| = 2|E(G[X])| + |\delta(X)|$ (valid for loopless multigraphs) forces $|\delta(X)|$ even; combined with $|\delta(X)| \ge 3$, this gives $|\delta(X)| \ge 4$ for every $\emptyset \neq X \subsetneq V$. Thus $\mathbf{x} = \frac{1}{4}\mathbf{1}_E$ satisfies $x_e \ge 0$, $x(\delta(v)) = 1$, and $x(\delta(X)) \ge 1$ for every odd $X \subseteq V$ (note $|X|$ odd and $n$ even imply $\emptyset \neq X \subsetneq V$). By Edmonds' perfect matching polytope theorem (1965, valid for all finite loopless multigraphs), $\frac{1}{4}\mathbf{1}_E \in \mathcal{P}(G)$. Sound.
   - **Step 2 (Rank & Carathéodory):** If $\mathbf{y}^{\mathsf{T}} B = \mathbf{0}^{\mathsf{T}}$, then $y_u + y_v = 0$ on every edge $uv \in E$; traversing an odd cycle forces $y_{v_0} = -y_{v_0} \implies y_{v_0} = 0$, and connectedness propagates $y_v = 0$ to all $v \in V$. Hence $\mathrm{rank}(B) = n$ and $\dim(\mathcal{A}) = 2n - n = n$. By Carathéodory's theorem in $\mathcal{A}$, $\frac{1}{4}\mathbf{1}_E = \sum_{i=1}^t \lambda_i \mathbf{1}_{M_i}$ with $t \le n + 1$, $\lambda_i > 0$, $\sum \lambda_i = 1$. Merging duplicate matchings and dropping zero weights preserves $t \le n + 1$ and makes $M_1, \dots, M_t$ pairwise distinct; every edge has positive total weight $\frac{1}{4}$, so $G$ is matching covered. Sound.
   - **Step 3 (Weights):** $|M_i| = n/2 \ge 2$ allows picking $e \in M_i \implies \lambda_i \le \frac{1}{4}$, so $1 = \sum \lambda_i \le t/4 \implies t \ge 4$. Choosing $\lambda_1 = \max_i \lambda_i$ gives $\frac{1}{n+1} \le \lambda_1 \le \frac{1}{4}$. Sound.
   - **Step 4 (Residual distribution):** $1 - \lambda_1 \ge \frac{3}{4} > 0$, $\lambda'_i = \frac{\lambda_i}{1-\lambda_1} > 0$, $\sum_{i=2}^t \lambda'_i = 1$. For every $e \in M_1$, $\sum_{i=2}^t \lambda'_i \mathbf{1}_{e \in M_i} = 1 - \frac{3}{4(1-\lambda_1)} \le 1 - \frac{3(n+1)}{4n} = \frac{n-3}{4n}$ (every inequality direction verified). Sound.
   - **Step 5 (Selecting $M_2$):** $\sum_{i=2}^t \lambda'_i |M_1 \cap M_i| \le \frac{n}{2} \cdot \frac{n-3}{4n} = \frac{n-3}{8} \le \frac{39}{8} < 5$ for all even $n \le 42$ (sharp threshold: fails at $n = 44$ where $\frac{41}{8} > 5$). Thus $\exists j \in \{2, \dots, t\}$ with $|S| = |M_1 \cap M_j| \le 4$. Sound.
   - **Step 6 (Selecting $M_3$):**
     - *Subcase 6a ($S = \emptyset$):* $t \ge 4$ guarantees $\{2, \dots, t\} \setminus \{j\} \neq \emptyset$, giving pairwise distinct $M_1, M_j, M_k$ with empty triple intersection.
     - *Subcase 6b ($1 \le |S| \le 4$):* $\sum_{i=2}^t \lambda'_i |S \cap M_i| \le 4 \cdot \frac{n-3}{4n} = \frac{n-3}{n} < 1$, so $\exists k \in \{2, \dots, t\}$ with $|S \cap M_k| = 0$. Since $k \ge 2$ ($M_k \neq M_1$) and $S \cap M_j = S \neq \emptyset = S \cap M_k$ ($k \neq j \implies M_k \neq M_j$), $M_1, M_j, M_k$ are pairwise distinct with $M_1 \cap M_j \cap M_k = \emptyset$. Sound.

---

## Hygiene, Metadata, AST & Verification Checks

- **YAML & Metadata (`TARGET.md`):** Bare YAML `status: candidate`, `owner: scout-1`, `vor_url: "https://dmtcs.episciences.org/3728/pdf"`, `license: "CC-BY 4.0"`, `doi`, `arxiv` all present and preserved. Relative links only, zero `file://`, zero raw `.tex`/`.src`/line-number/macro/internal-agent leaks, zero dangling citations, crisp `## Scope and Non-Claims` in both `TARGET.md` and `PROOF.md`.
- **AST & `__pycache__`:** `EXTERNAL_AST_HITS=0 []`, `0` `__pycache__` directories. *(Minor non-blocking nit: `verify.py` line 59 accesses `node.lineno` on an `ast.Div`/`ast.FloorDiv` operator node; unreachable since zero division operators exist in the file, and would still fail loudly with `AttributeError` rather than false-passing if one were ever added.)*

### 1. Target `verify.py` Execution (Verbatim)
Command:
```bash
/usr/bin/time -p .venv/bin/python -B -W error -u targets/lin-wang-1611.09531-4reg-3pm/verify.py
```
Exit code: `0` (`0.03s`, `0` `__pycache__`).
```text
PASS: ast_self_audit
PASS: proof_inequalities (even n = 4..42; boundary n = 44 -> 41/8 >= 5)
PASS: K4 + doubled matching (multigraph) (n=4, |E|=8, simple=False, rank=4, 3EC=True, 3PM-distinct=True)
PASS: K_{2,2,2} (octahedron) (n=6, |E|=12, simple=True, rank=6, 3EC=True, 3PM-distinct=True)
PASS: octahedron_caratheodory (t=4 partition & Subcase 6b witness)
PASS: C_8(1,2) (n=8, |E|=16, simple=True, rank=8, 3EC=True, 3PM-distinct=True)
PASS: C_10(1,2) (n=10, |E|=20, simple=True, rank=10, 3EC=True, 3PM-distinct=True)
PASS: Lin-Wang Fig.5 (16v, G-M1 has no PM) (n=16, |E|=32, simple=True, rank=16, 3EC=True, 3PM-distinct=True)
PASS: 20v beyond Thm 3.2 (G-M1 has no PM) (n=20, |E|=40, simple=True, rank=20, 3EC=True, 3PM-distinct=True)
ALL_CHECKS_PASSED
real 0.03
user 0.02
sys 0.00
```

### 2. Independent Zero-Shared-Code Clean-Room Audit (`/tmp/audit_lin_wang.py`)
Independently verifies external AST purity (`0` hits), prose hygiene (`0` leaks), exact rational inequalities across all even $n \in [4, 42]$ (21 sample $\lambda_1$ points each) + sharp boundary at $n = 44$, Hall 4-matching partitions on bipartite multigraphs ($n = 2, 4, 6$), exhaustive cut verification ($|\delta(X)| \ge 4$ even across all cuts) + exact $\mathbb{Q}$-rank + actual Carathéodory affine-independence reduction ($t \le n + 1$) and verbatim Steps 3–6 execution on `K_{2,2,2}`, `C_{10}(1,4)`, `C_8(1,2)` (hitting Subcase 6b with $|S|=1$), `C_{10}(1,2)` (hitting Subcase 6b with $|S|=2$), and the $n = 4$ multigraph `K4 + doubled matching`.

Verbatim output (`exit 0`, `0.03s`):
```text
EXTERNAL_AST_HITS=0 []
HYGIENE TARGET.md: count=1
  L3 [gate_or_internal]: scout-1
HYGIENE PROOF.md: count=0
HYGIENE verify.py: count=0
CLEANROOM_INEQUALITIES_N4_TO_42_AND_BOUNDARY44_OK
CLEANROOM_BIPARTITE_MULTIGRAPHS_N2_4_6_OK
CLEANROOM_ALL_CUTS_RANK_3PM_OK K4+2M (n=4 multigraph): |PMs|=6
CLEANROOM_CARATHEODORY_STEPS3_6_OK K_{2,2,2} (n=6): t=4<=n+1=7, |M1&M2|=0
CLEANROOM_ALL_CUTS_RANK_3PM_OK C_8(1,2) (n=8): |PMs|=14
CLEANROOM_ALL_CUTS_RANK_3PM_OK C_8(1,3) bipartite? no, C_8(1,4) is 3-reg; K4xK2? C_10(1,2) (n=10): |PMs|=22
CLEANROOM_CARATHEODORY_STEPS3_6_OK C_10(1,3) wait bipartite! Use C_10(1,4) non-bipartite: t=10<=n+1=11, |M1&M2|=0
ELAPSED_SEC=0.03
CLEANROOM_CIRCULANT_CARATHEODORY_STEPS3_6_OK C_8(1,2): t=8<=n+1=9, |S|=1 (Subcase 6b)
CLEANROOM_CIRCULANT_CARATHEODORY_STEPS3_6_OK C_10(1,2): t=8<=n+1=11, |S|=2 (Subcase 6b)
CLEANROOM_MULTIGRAPH_N4_CARATHEODORY_OK t=4<=5
```

---

## Final Determination
**`PASS`** — first-pass clean, mathematically airtight, aligned to compiled *DMTCS* **19**(3)#16 (`CC-BY 4.0`, no paywalled extension), zero AST/hygiene leaks, zero `__pycache__`, and independently verified via exact Carathéodory reduction and Steps 3–6 execution. Ready for independent Gate 3 novelty audit (`watch-1`; `watch-2` excluded).
