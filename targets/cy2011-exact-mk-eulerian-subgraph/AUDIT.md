# Blind Audit Report: `cy2011-exact-mk-eulerian-subgraph`

- **Auditor:** `audit-b-1` (strictly blind Pro audit)
- **Target files audited:** `TARGET.md`, `PROOF.md` (primary sources `arXiv:2001.06867v2`, `arXiv:1409.4935`, and `arXiv:1404.4506` extracted independently; no author notes or attempt logs read)
- **Verdict: PASS**

---

## 1. Primary-Source Verification

Verified verbatim against all three downloaded primary TeX sources:

1. **Open Problem (`arXiv:2001.06867v2`, `anonymization-degrees.tex` L106–133 — Crespelle, Drange, Fomin, and Golovach, *Comput. Sci. Rev.* 48, 2023; citing Cai & Yang, *J. Discrete Algorithms* 9(3):231–240, 2011):**
   - Verbatim match to `CPCE({ed})` (`L106–107`), `CDBE({ed})` (`L112–113`), and Open Problem `L129–133`: *"Is `(m - k)-edge Eulerian Subgraph`, which asks whether a (directed) graph has an Eulerian subgraph with exactly $m - k$ edges (arcs), $\mathsf{FPT}$? The same question can be asked for more general degree restriction given in `CPCE(S)` and `CDBE(S)`."*
2. **External Matroid Subroutine (`arXiv:1409.4935`, `prelims.tex` L529–548 & `arXiv:1404.4506`, `intro.tex` + `repset-algo.tex` — Lokshtanov, Misra, Panolan, and Saurabh, *TALG* 2018):**
   - Verbatim match to Theorem `thm:repsetlovasz`: for any linear matroid of arbitrary rank $r$ represented over $\mathbb{F}_{p^\ell}$ (including $\mathbb{F}_2$), deterministic $(q)$-representative family computation outputs a family of size $\le r b \binom{b + q}{b}$ using $O(\binom{b+q}{b} t b^3 r^2 + t \binom{b+q}{b}^{\omega - 1} (br)^{\omega - 1}) + (r + |E|)^{O(1)}$ field operations (via deterministic $\alpha$-folded Wronskian truncation over a polynomial-degree extension field $\mathbb{F}_{2^\ell}$ + subfield Gaussian elimination).
3. **Honest Scope Disclosures (`TARGET.md` L31, `PROOF.md` L31–33):**
   - Clearly specifies the spanning convention ($G - S$ connected on all of $V(G)$, matching `1409.4935` and `2304.02091`) and explicitly excludes the non-spanning variant allowing isolated vertices in $G - S$.

---

## 2. Line-by-Line Mathematical Audit

| Section / Lines | Claim | Audit Status & Verification |
|---|---|---|
| §1 (`L19–34`) | Unified definitions of Exact-$k$ `CPCE({ed})` and `CDBE({ed})`, Theorem 1 (`2^{O(k)}(n+m)^{O(1)}` deterministic FPT) | **PASS.** Exact match to `2001.06867v2` and spanning convention of `1409.4935`/`2304.02091`. |
| §2 Lemma 1 (`L37–53`) | Fundamental-cycle matrix $A \in \mathbb{F}_2^{r \times m}$ ($r = m - n + 1$) represents the co-graphic matroid $M^*(G_{\mathrm{undir}})$ (including multigraphs & self-loops) | **PASS.** Verified $A = [I_r \mid D]$ has rank $r$, rows span $\mathcal{Z}(G_{\mathrm{undir}})$, $B A^\top = 0$ and $\dim \mathrm{row}(B) = n - 1 = m - r = \dim \ker(A)$, so $\ker_{\mathbb{F}_2}(A) = \{\mathbf{1}_{\delta(U)}\}$ (including unit columns for self-loops and 2-cycles for parallel edges). |
| §3 Lemma 2 (`L56–75`) | Exact trail-and-cycle decomposition ($p$ edge/arc-disjoint open trails meeting all demands + $q \ge 0$ nonempty closed trails) | **PASS.** Verified both undirected (greedy walk from odd-degree $s$ halts at $u \neq s$ odd-degree, leaving even subgraph decomposing into closed trails incl. 1-edge loops) and directed (greedy walk from excess $> 0$ never stalls at excess $\ge 0$, halting at excess $< 0$, leaving balanced subgraph decomposing into closed directed trails). |
| §4–5 DP, Soundness, Completeness & Runtime (`L78–170`) | $(m, k)$-perfect hash family + layered DP (`IDLE`, `PATH`, `CYCLE0`, `CYCLE1`) + deterministic $(k - i)$-representative sets; deterministic $2^{O(k)}(n+m)^{O(1)}$ time | **PASS.** Verified $|\mathcal{T}| \le 4^p \le 4^k$ (via $a + 1 \le 2^a$); verified zero-edge transitions are strictly acyclic (Close $\to$ `IDLE` $\to$ Open); verified zero-edge trails cannot close (`s != u` on `PATH`, `CYCLE0` cannot close, 1-edge self-loop moves `CYCLE0 -> CYCLE1 -> IDLE`); verified Soundness (`L131–137`) and Completeness (`L139–155`: disjoint color sets $C_j$ and $[k] \setminus C_j$ automatically guarantee $\widehat{X}_j \cap Y_j = \emptyset$, and representative-set induction carries a witness to $j = L$). Verified deterministic single-exponential runtime $2^{O(k)}(n+m)^{O(1)}$. *(Tiny non-blocking constant nit at `L115` & `L162`: in the Open phase at layer $i \ge 1$, inserting `IDLE` into an existing `PATH(s, s)` bucket [if a prior trail returned to $s$] produces a union of at most two reduced families of size $\le 2mk\binom{k}{i}$, giving $t \le 3 m^2 k \binom{k}{i}$ at `L162` — zero impact on soundness, completeness, or $2^{O(k)}\mathrm{poly}(n, m)$ runtime.)* |

---

## 3. Independent Exact Zero-Float Verification (Pre-`verify.py`)

Before inspecting `verify.py`, we wrote and executed `scratch/independent_check_cy2011.py` under `.venv/bin/python -B -W error -u` (AST-verified zero float literals and zero `ast.Div`, pure `int`):

- **Exit code:** `0` (`ALL INDEPENDENT ZERO-FLOAT CHECKS PASSED.`).
- **Lemma 1:** Exhaustively tested all `416` subsets across 4 graphs/multigraphs (cycles, bridges, parallel edges, self-loops): exact `rank_F2(A[:, X]) == |X| <=> G_undir - X connected`.
- **Section 4 DP with Genuine $\mathbb{F}_2$ Exterior-Power Representative-Set Reduction vs. $2^m$ Brute Force:** Tested **26/26** undirected and directed instances (`YES = 19, NO = 7`, `0` mismatches) covering already-Eulerian pure cycle-union instances ($T = \emptyset$), non-minimal exact-$k$ instances (where size-$< k$ solutions exist), bridges, parallel edges, self-loops, and non-zero `CPCE({ed})` / `CDBE({ed})` targets, independently verifying every returned witness $S$ (`|S| == k`, BFS weak connectivity, exact parity/balance).

---

## 4. Mechanical `verify.py` Run

After completing the blind audit and independent check, we inspected and ran:
```
.venv/bin/python -B -W error -u targets/cy2011-exact-mk-eulerian-subgraph/verify.py
```
- **Result:** Exit code `0`, `ALL CHECKS PASSED.` (AST-verified zero floats and zero `ast.Div`; `832/832` Lemma-1 subsets and `45/45` DP-with-rep-set vs. $2^m$ brute-force instances).

---

## 5. Verdict

**Verdict: PASS.** Clean, self-contained, and mathematically airtight (zero blocking flaws; one tiny non-blocking factor-of-2 constant remark at `L115`/`L162` noted above), unconditionally resolving the 15.5-year-old spanning exact `(m - k)-edge` Eulerian Subgraph and exact-$k$ `CPCE({ed})` / `CDBE({ed})` open problem of Cai & Yang (*JDA* 2011) and Crespelle–Drange–Fomin–Golovach (*CSR* 2023 `arXiv:2001.06867v2`, `anonymization-degrees.tex` L129–133) with a deterministic $2^{O(k)}(n+m)^{O(1)}$-time algorithm.
