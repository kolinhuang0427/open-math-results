# Explicit Quasi-Flag Simplicial Complex With a Non-Flag $f$-Vector (`arXiv:1004.0170v2`)

**Claim answered:** Constantinescu and Varbaro (`arXiv:1004.0170v2` / *Math. Scand.* **112(1)**:86–111, 2013), `L185` and `Remark` `L567`: *"We are not aware of any example of quasi-flag simplicial complex whose $f$-vector is not flag."*

**Scope note:** This explicitly constructs a $5$-vertex **quasi-flag** simplicial complex (under the literal `Definition \ref{quasi-flag}`, `L526–L532`) whose $f$-vector is **not** the $f$-vector of any flag simplicial complex, and proves $n = 5$ is strictly minimal. It does **not** settle `Conjecture \ref{conjalexvabba}` (`L168`) or `Conjecture \ref{conjalexvabba1}` (`L204`).

All claims below are verified exhaustively in exact integer arithmetic by [verify.py](verify.py).

---

## 1. The Counterexample ($n = 5$)

Let $\Delta$ be the $2$-dimensional simplicial complex on $\{1,2,3,4,5\}$ with $5$ facets (maximal faces under inclusion, `L249`):
$$\mathcal{F}(\Delta) = \bigl\{\{1,2\},\,\{1,3\},\,\{1,4\},\,\{4,5\},\,\{2,3,5\}\bigr\}.$$

Its complete face sets by dimension ($\dim(F) = |F| - 1$, `L250–L252`) are:
- $(-1)$-face ($\emptyset$, cardinality $0$): $1$ face ($f_{-1} = 1$).
- $0$-faces (vertices, cardinality $1$): $\{1\}, \{2\}, \{3\}, \{4\}, \{5\}$ ($f_0 = 5$).
- $1$-faces (edges, cardinality $2$): $\{1,2\}, \{1,3\}, \{1,4\}, \{2,3\}, \{2,5\}, \{3,5\}, \{4,5\}$ ($f_1 = 7$).
- $2$-face (triangle, cardinality $3$): $\{2,3,5\}$ ($f_2 = 1$).

Hence **$f(\Delta) = (1, 5, 7, 1)$**. (Note $\Delta$ itself is not flag since $\{1,2,3\}$ is an empty triangle.)

---

## 2. Proof That $\Delta$ Is Quasi-Flag (`Definition \ref{quasi-flag}`)

Choose $v = 5 \in \{1,2,3,4,5\}$ and $W = \{2,3,4\} \subseteq \{1,2,3,4,5\}$.

1. **Deletion $\Delta \setminus 5$:** Removing $5$ leaves the complex on $\{1,2,3,4\}$ with facets
   $$\mathcal{F}(\Delta \setminus 5) = \bigl\{\{1,2\},\,\{2,3\},\,\{1,3\},\,\{1,4\}\bigr\}.$$
   Its $f$-vector is $f(\Delta \setminus 5) = (1, 4, 4)$. This equals the $f$-vector of the $4$-cycle $C_4$ (facets $\{\{1,2\},\{2,3\},\{3,4\},\{1,4\}\}$), which is triangle-free and hence **flag**, therefore **quasi-flag** by `Remark` (`L560`, via `Remark \ref{alternativeflag}`, `L470`).

2. **Link $\mathrm{lk}_\Delta(5)$:** The faces of $\Delta$ containing $5$ are $\{5\}, \{2,5\}, \{3,5\}, \{4,5\}, \{2,3,5\}$, so
   $$\mathrm{lk}_\Delta(5) = \bigl\{\emptyset,\,\{2\},\,\{3\},\,\{4\},\,\{2,3\}\bigr\}.$$
   The induced subcomplex $\Delta_W = \{F \in \Delta : F \subseteq \{2,3,4\}\}$ consists of the exact same faces:
   - vertices in $\{2,3,4\}$: $\{2\}, \{3\}, \{4\}$;
   - edges of $\Delta$ inside $\{2,3,4\}$: only $\{2,3\}$ (neither $\{2,4\}$ nor $\{3,4\}$ is in $\Delta$);
   - triangles of $\Delta$ inside $\{2,3,4\}$: none (since $\{2,3,5\}$ contains $5$).
   Hence $\mathrm{lk}_\Delta(5) = \Delta_{\{2,3,4\}}$. Moreover, $\mathrm{lk}_\Delta(5)$ is itself **flag** (it is the clique complex of $K_2 \sqcup K_1$, $f$-vector $(1, 3, 1)$), hence **quasi-flag**.

By `Definition \ref{quasi-flag}` (`L526–L532`), $\Delta$ is **quasi-flag**.

*(Remark on the definition: `Definition \ref{quasi-flag}` deliberately writes "has the $f$-vector of a quasi-flag simplicial complex" rather than "is quasi-flag" because `Theorem \ref{balanced-quasi-flag}` (`L555`) applies induction to the $f$-vectors of $\Gamma_1$ (with $\mathrm{LT}(I) = J_{\Gamma_1}$) and $\Gamma_2 = (\Gamma_1)_W$. If one strengthened both items to require $\Delta \setminus v$ and $\mathrm{lk}_\Delta(v)$ themselves to be quasi-flag, induction on $n$ would imply every such complex is flag: if $\Delta \setminus v$ is flag and $\mathrm{lk}_\Delta(v) = \Delta_W$, any clique $K$ in the $1$-skeleton of $\Delta$ either avoids $v$ (so $K \in \Delta \setminus v \subseteq \Delta$) or has $K \setminus \{v\} \subseteq W$ forming a clique in $\Delta \setminus v$ (so $K \setminus \{v\} \in \Delta_W = \mathrm{lk}_\Delta(v)$, hence $K \in \Delta$).)*

---

## 3. Proof That $(1, 5, 7, 1)$ Is Not a Flag $f$-Vector

Suppose $\Gamma$ is a flag simplicial complex with $f(\Gamma) = (1, 5, 7, 1)$. Then $\Gamma$ is the clique complex of its $1$-skeleton $G$, a simple graph on $5$ vertices with $7$ edges and exactly $1$ triangle.

The complement graph $\overline{G}$ has $5$ vertices and $\binom{5}{2} - 7 = 3$ edges. Up to isomorphism, there are exactly four $5$-vertex graphs with $3$ edges:
1. $K_{1,3} \sqcup K_1$: $G$ consists of a $K_4$ plus a pendant edge, containing **$4$** triangles.
2. $K_3 \sqcup 2K_1$: removing the triangle on $\{1,2,3\}$ leaves $\{1,4,5\}, \{2,4,5\}, \{3,4,5\}$, i.e., **$3$** triangles.
3. $P_4 \sqcup K_1$ (complement edges $\{1,2\},\{2,3\},\{3,4\}$): $G$ has triangles $\{1,3,5\}, \{1,4,5\}, \{2,4,5\}$, i.e., **$3$** triangles.
4. $P_3 \sqcup K_2$ (complement edges $\{1,2\},\{2,3\},\{4,5\}$): $G$ has triangles $\{1,3,4\}, \{1,3,5\}$, i.e., **$2$** triangles.

In every case $G$ has at least $2$ triangles, never $1$. (Verified exhaustively across all $2^{10} = 1{,}024$ labeled graphs on $5$ vertices in [verify.py](verify.py), where every $5$-vertex, $7$-edge flag complex has $f$-vector in $\{(1,5,7,2), (1,5,7,3), (1,5,7,4,1)\}$.)

---

## 4. Minimality ($n = 5$)

No quasi-flag simplicial complex on $n \le 4$ vertices has a non-flag $f$-vector:
- For $n \le 2$, every simplicial complex is flag.
- For $n = 3$, the only non-flag complex is the empty triangle $f = (1,3,3)$, which is not quasi-flag (no vertex link is induced, as noted in `L561`). Moreover, every flag $f$-vector on $3$ vertices ($(1,3), (1,3,1), (1,3,2), (1,3,3,1)$) determines a **unique** simplicial complex up to isomorphism, which is flag.
- Consequently, for any quasi-flag complex $\Delta$ on $4$ vertices with witness vertex $v$, the deletion $\Delta \setminus v$ has $3$ vertices and a flag $f$-vector, so $\Delta \setminus v$ is **itself** flag; since $\mathrm{lk}_\Delta(v) = \Delta_W$ is an induced subcomplex of the flag complex $\Delta \setminus v$, $\Delta$ itself must be flag!

Therefore $n = 5$ is the unique minimum number of vertices.

---

## 5. Verification

Run from the repository root:
```bash
.venv/bin/python -B -W error -u targets/constantinescu-1004.0170-quasi-flag-fvec/verify.py
```
Zero external dependencies; pure integer arithmetic. Verifies the antichain/maximal-face facet set $\mathcal{F}(\Delta)$, `Definition \ref{quasi-flag}`, exhaustive non-flagness across all $1{,}024$ labeled $5$-vertex graphs, and exhaustive minimality across all $127$ simplicial complexes on $n \le 4$ vertices (`1, 1, 2, 9, 114`). Exits `0` and prints `PASS`.
