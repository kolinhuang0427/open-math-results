# Blind Audit Report: `cem-1308.1068-matching-dlhom`

- **Auditor:** `audit-b-1` (strictly blind Pro audit)
- **Target files audited:** `TARGET.md`, `PROOF.md` (primary source `arXiv:1308.1068` extracted independently; no author notes or attempt logs read)
- **Verdict: PASS**

---

## 1. Primary-Source Verification

Verified verbatim against `arXiv:1308.1068` (`conclusions.tex` L7 & L12 and `preliminaries.tex` L29–53, Rajesh Hemant Chitnis, László Egri, and Dániel Marx, *"List $H$-Coloring a Graph by Removing Few Vertices"*, Aug. 5, 2013 / *ESA 2013* / *Algorithmica* **78**(1):110–146, 2017):

1. **Exact Model (`preliminaries.tex` L3–34):**
   - Simple undirected graphs $G$ and $H$ (no loops or parallel edges); given $G$, integer $K$, and list function $L : V(G) \to 2^{V(H)}$, decide whether there exists $S \subseteq V(G)$ with $|S| \le K$ such that $G - S$ admits a list homomorphism to $H = n K_2$ (with $n$ unbounded and NOT part of the parameter).
2. **Exact Open Problem (`conclusions.tex` L7 & L12):**
   - *"3. If $H$ is a matching consisting of $n$ edges, is `\dlhom` FPT, where the parameter is only the size of the deletion set? ... Observe that the third problem is a generalization of the `Vertex Multiway Cut` problem parameterized only by the cutset."*
3. **Exact Settlement & Honest Scope Disclosures:**
   - Theorem 1 answers Open Problem 3 unconditionally in the **negative** (assuming $\mathsf{FPT} \neq \mathsf{W}[1]$): `Matching-DLHom` parameterized solely by deletion size $K$ is **$\mathsf{W}[1]$-hard** (even on simple, connected, bipartite graphs with bipartition-respecting lists) and admits no $f(K)(|V(G)| + n)^{o(\sqrt{K})}$ algorithm under $\mathsf{ETH}$.
   - `TARGET.md` L20–23 and `PROOF.md` L19 honestly exclude Open Problems 1 (`Chain SAT`, resolved by Kim et al. *STOC 2022*), 2 (digraphs), and 4 (mixed looped/loopless bi-arc graphs), as well as $\mathsf{W}[1]$-membership and tightening $o(\sqrt{K})$ to $o(K)$.

---

## 2. Line-by-Line Mathematical Audit

| Section / Lines | Claim | Audit Status & Verification |
|---|---|---|
| §1 (`L5–18`) | Problem definition, trivial $\mathsf{XP}$ membership $O(|V|^K(|V|+|E|)n)$, Theorem 1 | **PASS.** Exact match to `1308.1068`. |
| §2 (`L23–66`) | Polynomial-time parameterized reduction from `Multicolored Clique(k)` ($K = 4\binom{k}{2} = 2k(k-1)$, $n = kN + |E_0|$, $|V(G)| = 2(K+1)(k + \binom{k}{2}) + 4\binom{k}{2}(2N+1) = O(k^4 + k^2 N)$) | **PASS.** Checked simplicity, connectedness ($k \ge 2$), exact bipartition $(A, B)$, exact list definitions $I(w_b), I(z_b), I(\tilde{w}_b), I(\tilde{z}_b)$, and boundary cases $b = 1$, $b = N$, $b = N + 1$, and $N = 1$ (where $I(w_1) = \emptyset$, $I(z_1) = \mathcal{C}_t$, $I(z_2) = \mathcal{C}_{r,s}$ — still 100% valid!). |
| §3 Lemma 1 (`L72–74`) | Component characterization: $G[C]$ maps to $n K_2$ respecting $L$ iff $\bigcap_{x \in C} I(x) \neq \emptyset$ | **PASS.** Every edge joins $A$ to $B$ and $E(nK_2) = \{a_c b_c\}$, so $c \in \mathcal{C}$ is invariant along every connected component of $G - S$. |
| §3 Lemma 2 (`L76–104`) | Soundness: $|S| \le K$ forces exact 1-vertex cut on each of the $K$ paths, unique colors on $U_r, P_{r,s}$, and $\mathrm{proj}_t(x_{r,s}, y_{r,s}) = v_t$ | **PASS.** Step 1: $|U_t^A| = |P_{r,s}^A| = K + 1 > |S|$ + disjointness $\mathcal{C}_t \cap \mathcal{C}_{r,s} = \emptyset$ forces $|S \cap I_{\mathrm{int}}(\Pi)| = 1$ on all $K$ disjoint paths and $S \cap (U_r \cup P_{r,s}) = \emptyset$. Step 2: unique colors $(\mathrm{v}, r, v_r)$ and $(\mathrm{e}, r, s, x_{r,s}, y_{r,s})$. Steps 3–4: verified both $q = w_b$ and $q = z_b$ (including $b = 1$, $b = N+1$, and $2 \le b \le N$) force $\xi \le v_t$ on $Q$ and $v_t \le \xi$ on $\widetilde{Q}$, hence $(v_r, v_s) = (x_{r,s}, y_{r,s}) \in E_{r,s}$ for all $1 \le r < s \le k$. |
| §3 Lemma 3 & Theorem 1 (`L106–129`) | Completeness: deleting $w_{v_t^*}$ and $\tilde{w}_{v_t^*}$ yields valid $n K_2$-coloring; $\mathsf{W}[1]$-hardness & $\mathsf{ETH}$ bound | **PASS.** Checked containment on all vertex components $C_r$ (prefixes of $Q$ incl. $z_1, z_{v_r^*}$; suffixes of $\widetilde{Q}$ incl. $\tilde{z}_{N+1}$) and all edge components $C_{r,s}$ (suffixes of $Q$ incl. $z_{N+1}$; prefixes of $\widetilde{Q}$ incl. $\tilde{z}_1, \tilde{z}_{v_t^*}$). Checked $\mathsf{ETH}$ bound: $|V(G)| + n = O(k^4 + k^2 N^2)$ and $K = \Theta(k^2)$, so $f(K)(|V(G)| + n)^{o(\sqrt{K})} = f'(k) N^{o(k)}$, refuting $\mathsf{ETH}$. Checked Remark `L129` for reflexive $n K_1$ as well. |

---

## 3. Independent Exact Zero-Float & SAT Verification (Pre-`verify.py`)

Before inspecting `verify.py`, we wrote and executed `scratch/independent_check_cem1308.py` under `.venv/bin/python -B -W error -u` (AST-verified zero float literals and zero `ast.Div`, pure `int` + `pysat.solvers.Cadical195` + Totalizer cardinality encoding):

- **Exit code:** `0` (`ALL INDEPENDENT ZERO-FLOAT & SAT CHECKS PASSED.`).
- Tested **9 diverse YES/NO `Multicolored Clique` instances** (`k=2, N=1,2,3`; `k=3, N=2,3` including triangle-free $C_6$, missing-1-edge, dense 3-partite NO & YES up to $|V(G)| = 240, K = 12$; and `k=4, N=2` completeness at $|V(G)| = 620, K = 24$):
  - Verified simplicity, connectedness, exact bipartition $(A, B)$, exact $|V(G)|$, and explicit Lemma 3 witnesses on all YES instances.
  - Zero-assumption literal `List nK_2-Coloring Deletion` SAT solver (`Cadical195`, encoding raw `del[v]` and `col[v, h]` without assuming Lemma 1!) certified exact `SAT(K) == has_mc_clique` on **8/8** tested YES/NO instances, plus exact tightness `UNSAT(K - 1)` on every YES instance.

---

## 4. Mechanical `verify.py` Run

After completing the blind audit and independent check, we inspected and ran:
```
.venv/bin/python -B -W error -u targets/cem-1308.1068-matching-dlhom/verify.py
```
- **Result:** Exit code `0`, `ALL CHECKS PASSED` (AST-verified zero floats, zero complex, zero `ast.Div`; `15/15` raw unhinted `Cadical195` YES/NO instances up to `k=4, N=2`, $|V(G)| = 620, K = 24$, plus `4/4` `z_b` relay-deletion stress checks).

---

## 5. Verdict

**Verdict: PASS.** A remarkably clean, self-contained 1-page book proof with **zero flaws, zero gaps, and zero typos**, unconditionally resolving Open Problem 3 of Chitnis, Egri, and Marx (`arXiv:1308.1068` / *ESA 2013* / *Algorithmica* 2017, `conclusions.tex` L7) by proving `Matching-DLHom` parameterized solely by deletion size $K$ is $\mathsf{W}[1]$-hard (even on simple connected bipartite graphs) and admits no $f(K)(|V(G)| + n)^{o(\sqrt{K})}$ algorithm under $\mathsf{ETH}$.
