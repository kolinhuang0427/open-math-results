# Proof: Deciding $\sigma(G) \le k$ Is $\mathrm{NP}$-Complete for All $k \ge 3$

**Target:** Conjecture of L. Esperet, J. Gimbel, and A. King, *Covering line graphs with equivalence relations*, `arXiv:1006.3692v1` (`orientations5.tex`, Section 4, `L683–L685`); *Discrete Applied Mathematics* **158(17)** (2010), 1902–1907 (`doi:10.1016/j.dam.2010.08.012`).

> **Conjecture (`orientations5.tex`, L683–L685).** For any $k \ge 3$, it is $\mathrm{NP}$-complete to decide whether or not $\sigma(G) \le k$.

---

## Main Theorem

**Theorem.** Let $k \ge 3$ be any fixed integer. It is $\mathrm{NP}$-complete to decide whether a finite simple graph $G$ satisfies $\sigma(G) \le k$. The problem remains $\mathrm{NP}$-complete when restricted to triangle-free graphs (and therefore deciding whether $\mathit{eq}(L(G)) \le k$ is also $\mathrm{NP}$-complete for every fixed $k \ge 3$). The same holds under the variant definition $\sigma_{\mathrm{d}}(G)$ requiring the two incident edges $e, f$ to be distinct ($e \ne f$). Moreover, deciding $\sigma(G) \le k$ (or $\sigma_{\mathrm{d}}(G) \le k$) remains $\mathrm{NP}$-complete when $k \ge 3$ is given as part of the input (in unary or binary).

---

## Definitions

For a finite simple graph $G = (V, E)$, an *orientation* $\vec{G}$ of $G$ assigns a direction $(u, v)$ or $(v, u)$ to every edge $uv \in E$. A list of $k$ orientations $(\vec{G}_1, \dots, \vec{G}_k)$ is an *orientation covering* of $G$ if for every vertex $v \in V$ and every pair of edges $e, f \in E$ incident to $v$ (allowing $e = f$, as in `orientations5.tex` `L206–L207` and `L649–L650`), there exists $i \in [k] := \{1, \dots, k\}$ such that both $e$ and $f$ are directed away from $v$ in $\vec{G}_i$. The *orientation covering number* $\sigma(G)$ is the minimum nonnegative integer $k$ for which such a list exists (with $\sigma(G) = 0$ if $E = \emptyset$). We denote by $\sigma_{\mathrm{d}}(G)$ the variant requiring $e \ne f$.

A family $\mathcal{A} \subseteq 2^{[k]}$ of subsets of $[k]$ is *intersecting* if $S \cap T \ne \emptyset$ for all $S, T \in \mathcal{A}$ (in particular, $\emptyset \notin \mathcal{A}$). It is *maximal intersecting* if it is intersecting and no proper superset in $2^{[k]}$ is intersecting. Equivalently, an intersecting family $\mathcal{A} \subseteq 2^{[k]}$ is maximal intersecting if and only if $|\mathcal{A}| = 2^{k-1}$: indeed, $2^{[k]}$ partitions into $2^{k-1}$ complementary pairs $\{S, [k] \setminus S\}$, an intersecting family contains at most one set from each pair, and if it omits both $S$ and $[k] \setminus S$ then (when $\mathcal{A} = \emptyset$, adding the nonempty member of the pair keeps it intersecting; when $\mathcal{A} \ne \emptyset$) either $\mathcal{A}$ contains no set disjoint from $S$ (so $\mathcal{A} \cup \{S\}$ is intersecting), or there exists $T \in \mathcal{A}$ with $T \cap S = \emptyset$, in which case every $U \in \mathcal{A}$ meets $T \subseteq [k] \setminus S$ (so $\mathcal{A} \cup \{[k] \setminus S\}$ is intersecting). Note that for any two *distinct* maximal intersecting families $\mathcal{B}_1 \ne \mathcal{B}_2$ on $[k]$, $\mathcal{B}_1 \cup \mathcal{B}_2$ is not intersecting (by maximality of $\mathcal{B}_1$ and $\mathcal{B}_2$), so there exist $S \in \mathcal{B}_1$ and $T \in \mathcal{B}_2$ with $S \cap T = \emptyset$.

Let $\lambda(k)$ denote the number of maximal intersecting families on $[k]$ (the Hoşten–Morris numbers [HM99]). Note that $\lambda(k) \le \binom{2^k}{2^{k-1}} \le 2^{2^k}$ is finite for every $k \ge 1$.

---

## Lemma 1 (Exact Characterization via $\chi(G)$ — Janzer [Jan21])

For completeness, we reproduce the short self-contained proof of Lemma 4 and Theorem 3 of Barnabás Janzer [Jan21] (correcting the harmless index typo $\mathcal{B}_1, \dots, \mathcal{B}_k \to \mathcal{B}_1, \dots, \mathcal{B}_{\chi(G)}$ in the arXiv source).

**Lemma 1 ([Jan21, Theorem 3 & Lemma 4]).** *For every finite simple graph $G$ with $E(G) \ne \emptyset$ and every integer $k \ge 1$,*
$$\sigma(G) \le k \iff \chi(G) \le \lambda(k).$$
*Equivalently, $\sigma(G) = \min\{k \ge 1 : \lambda(k) \ge \chi(G)\}$.*

*Proof.* First observe that $\sigma(G) \le k$ holds if and only if there exists a collection $(\mathcal{A}_v)_{v \in V(G)}$ of subsets of $2^{[k]}$ such that:
1. For every $uv \in E(G)$, there exist $S \in \mathcal{A}_u$ and $T \in \mathcal{A}_v$ with $S \cap T = \emptyset$.
2. For every $v \in V(G)$, $\mathcal{A}_v$ is intersecting (i.e., $S \cap T \ne \emptyset$ for all $S, T \in \mathcal{A}_v$).

Indeed, if $\vec{G}_1, \dots, \vec{G}_k$ is an orientation covering of $G$, set $S_{(x, y)} := \{i \in [k] : (x, y) \in E(\vec{G}_i)\}$ for each edge $xy \in E(G)$ and $\mathcal{A}_v := \{S_{(v, w)} : vw \in E(G)\}$. Then $S_{(u,v)} \cap S_{(v,u)} = \emptyset$ (condition 1), and for any two edges $vw, vw'$ incident to $v$ (including $w = w'$), some orientation directs both away from $v$, so $S_{(v,w)} \cap S_{(v,w')} \ne \emptyset$ (condition 2). Conversely, given $(\mathcal{A}_v)_{v \in V(G)}$ satisfying (1) and (2), for each $uv \in E(G)$ pick $S_{(u,v)} \in \mathcal{A}_u$ and $S_{(v,u)} \in \mathcal{A}_v$ with $S_{(u,v)} \cap S_{(v,u)} = \emptyset$, and define $\vec{G}_i$ by orienting $uv$ from $u$ to $v$ if $i \in S_{(u,v)}$, from $v$ to $u$ if $i \in S_{(v,u)}$, and arbitrarily otherwise. This is well-defined because $S_{(u,v)} \cap S_{(v,u)} = \emptyset$, and for any $uv, uw \in E(G)$ (including $v = w$), condition (2) gives $S_{(u,v)} \cap S_{(u,w)} \ne \emptyset$, so some $\vec{G}_i$ orients both away from $u$.

Now establish the equivalence $\sigma(G) \le k \iff \chi(G) \le \lambda(k)$:
- **($\Rightarrow$)** Suppose $\sigma(G) \le k$, and take $(\mathcal{A}_v)_{v \in V(G)}$ satisfying (1) and (2). Since $[k]$ is finite, each intersecting family $\mathcal{A}_v$ extends to a maximal intersecting family $\mathcal{B}_v \supseteq \mathcal{A}_v$ on $[k]$ (for isolated vertices, pick any maximal intersecting family arbitrarily). Condition (1) continues to hold for $(\mathcal{B}_v)_{v \in V(G)}$, so for every edge $uv \in E(G)$ the union $\mathcal{B}_u \cup \mathcal{B}_v$ is not intersecting, which implies $\mathcal{B}_u \ne \mathcal{B}_v$. Hence $v \mapsto \mathcal{B}_v$ is a proper vertex-coloring of $G$ whose palette is a subset of the $\lambda(k)$ maximal intersecting families on $[k]$, so $\chi(G) \le \lambda(k)$.
- **($\Leftarrow$)** Suppose $\chi(G) \le \lambda(k)$, and let $\mathcal{B}_1, \dots, \mathcal{B}_{\chi(G)}$ be distinct maximal intersecting families on $[k]$. Fix a proper coloring $c : V(G) \to [\chi(G)]$, and set $\mathcal{A}_v := \mathcal{B}_{c(v)}$. Then each $\mathcal{A}_v$ is intersecting (condition 2). For every edge $uv \in E(G)$, we have $c(u) \ne c(v)$, so $\mathcal{B}_{c(u)}$ and $\mathcal{B}_{c(v)}$ are distinct maximal intersecting families; therefore $\mathcal{B}_{c(u)} \cup \mathcal{B}_{c(v)}$ is not intersecting, which yields $S \in \mathcal{A}_u$ and $T \in \mathcal{A}_v$ with $S \cap T = \emptyset$ (condition 1). Thus $\sigma(G) \le k$. $\square$

*(Remark: If $E(G) = \emptyset$, then $\sigma(G) = 0 \le k$ and $\chi(G) \le 1 \le \lambda(k)$ both hold trivially for all $k \ge 1$.)*

---

## Lemma 2 (Elementary Lower Bound on $\lambda(k)$)

**Lemma 2.** *For every integer $k \ge 3$, we have $4 \le k + 1 \le \lambda(k) \le 2^{2^k}$.*

*Proof.* The upper bound holds since every family is a subset of $2^{[k]}$, which has $2^k$ elements. For the lower bound, consider the following $k + 1$ families on $[k]$:
- For each $j \in [k]$, the principal ultrafilter $\mathcal{P}_j := \{S \subseteq [k] : j \in S\}$. Every two sets in $\mathcal{P}_j$ contain $j$ (intersecting), and $|\mathcal{P}_j| = 2^{k-1}$ (maximal).
- The 3-majority extension $\mathcal{M} := \{S \subseteq [k] : |S \cap \{1, 2, 3\}| \ge 2\}$ (well-defined since $k \ge 3$). Any two sets in $\mathcal{M}$ each contain at least $2$ elements of $\{1, 2, 3\}$, so by pigeonhole they share at least one element of $\{1, 2, 3\}$ (intersecting). Moreover, out of the $8$ subsets of $\{1, 2, 3\}$, exactly $4$ have size $\ge 2$, and each extends arbitrarily to $[k] \setminus \{1, 2, 3\}$, giving $|\mathcal{M}| = 4 \cdot 2^{k-3} = 2^{k-1}$ (maximal).

All $k + 1$ families are pairwise distinct: for $i \ne j$, $\{i\} \in \mathcal{P}_i \setminus \mathcal{P}_j$; and for every $j \in [k]$, $\{j\} \in \mathcal{P}_j \setminus \mathcal{M}$ (since $|\{j\} \cap \{1,2,3\}| \le 1 < 2$). Hence $\lambda(k) \ge k + 1 \ge 4$. $\square$

*(Exact small values, verified exhaustively in [verify.py](verify.py): $\lambda(1) = 1$, $\lambda(2) = 2$, $\lambda(3) = 4$, $\lambda(4) = 12$.)*

---

## Lemma 3 (Equivalence for the Distinct-Edge Variant $\sigma_{\mathrm{d}}(G)$)

**Lemma 3.** *For every finite simple graph $G$ and every integer $k \ge 3$,*
$$\sigma_{\mathrm{d}}(G) \le k \iff \chi(G) \le \lambda(k).$$

*Proof.* Let $H$ be the $2$-core of $G$, obtained by repeatedly deleting vertices of degree at most $1$.
- **($\Leftarrow$)** If $\chi(G) \le \lambda(k)$, then by Lemma 1 (and the empty-edge remark), $\sigma(G) \le k$. Every orientation covering of $G$ is trivially a distinct-edge orientation covering, so $\sigma_{\mathrm{d}}(G) \le \sigma(G) \le k$.
- **($\Rightarrow$)** Assume $\sigma_{\mathrm{d}}(G) \le k$. Since $H$ is a subgraph of $G$, restricting the $k$ orientations to $E(H)$ yields $\sigma_{\mathrm{d}}(H) \le k$. If $E(H) \ne \emptyset$, then every vertex of $H$ has degree at least $2$ in $H$, so every edge $e = uv \in E(H)$ shares $u$ with some distinct edge $f \in E(H) \setminus \{e\}$ and shares $v$ with some distinct edge $f' \in E(H) \setminus \{e\}$. A distinct-edge orientation covering of $H$ must direct both $e, f$ out of $u$ in some orientation (in particular directing $e$ out of $u$) and both $e, f'$ out of $v$ in some orientation (in particular directing $e$ out of $v$). Thus the $e = f$ condition holds automatically on $H$, giving $\sigma(H) = \sigma_{\mathrm{d}}(H) \le k$, and hence $\chi(H) \le \lambda(k)$ by Lemma 1. (If $E(H) = \emptyset$, then $\chi(H) \le 1 < 4 \le \lambda(k)$ directly.) Finally, restoring the deleted vertices in reverse deletion order preserves $\lambda(k)$-colorability because each restored vertex has at most $1$ neighbor among previously colored vertices and $\lambda(k) \ge 4 \ge 2$, leaving at least $\lambda(k) - 1 \ge 3$ available colors. Therefore $\chi(G) \le \lambda(k)$. $\square$

---

## Proof of the Main Theorem

Fix any integer $k \ge 3$, and set $c_k := \lambda(k)$. By Lemma 2, $c_k$ is a fixed finite integer satisfying $c_k \ge 4$ (and in particular $c_k \ge 3$).

1. **Membership in $\mathrm{NP}$.** Given a graph $G = (V, E)$ with $n = |V|$ and $m = |E|$, a certificate consists of $k$ orientations $(\vec{G}_1, \dots, \vec{G}_k)$ of $G$ (encoded in $k m$ bits). A deterministic verifier checks in time $O(k \sum_{v \in V} \deg(v)^2) = O(k n^3)$ that for every $v \in V$ and every pair of edges $e, f$ incident to $v$ (allowing $e = f$ for $\sigma$, or restricting to $e \ne f$ for $\sigma_{\mathrm{d}}$), there is some $i \in [k]$ in which both $e$ and $f$ are oriented away from $v$. (Equivalently, by Lemmas 1 and 3, a proper $c_k$-coloring $c : V \to [c_k]$ is a certificate checkable in $O(n + m)$ time.) Thus the decision problem lies in $\mathrm{NP}$.

2. **$\mathrm{NP}$-hardness (even for triangle-free graphs).** By Maffray and Preissmann [MP96], for every fixed integer $c \ge 3$, deciding whether a triangle-free graph $G$ satisfies $\chi(G) \le c$ is $\mathrm{NP}$-complete. (For general graphs this is Karp's theorem [Kar72].) Since $k \ge 3$ is fixed, $c_k = \lambda(k) \ge 4$ is a fixed constant. By Lemma 1 (and the empty-edge remark) for $\sigma$, and Lemma 3 for $\sigma_{\mathrm{d}}$, every finite simple graph $G$ satisfies
   $$\sigma(G) \le k \iff \chi(G) \le c_k \iff \sigma_{\mathrm{d}}(G) \le k.$$
   Hence the identity map $G \mapsto G$ is a polynomial-time (in fact $O(1)$-overhead) many-one reduction from $c_k$-COLORABILITY (restricted to triangle-free graphs, or on general graphs) to deciding $\sigma(G) \le k$ (resp. $\sigma_{\mathrm{d}}(G) \le k$). Therefore deciding $\sigma(G) \le k$ is $\mathrm{NP}$-complete for every fixed $k \ge 3$, even on triangle-free graphs.

3. **Line-graph equivalence covering corollary.** By Proposition `\ref{prop:trifree}` of [EGK10] (`orientations5.tex`, `L231–L233`), every triangle-free graph $G$ satisfies $\mathit{eq}(L(G)) = \sigma(G)$. Therefore deciding whether $\mathit{eq}(L(G)) \le k$ is also $\mathrm{NP}$-complete for every fixed $k \ge 3$ (even when $G$ is triangle-free).

4. **Variable-$k$ remark.** If $k \ge 3$ is instead supplied as part of the input (in binary or unary), the problem remains $\mathrm{NP}$-complete: hardness follows immediately from the fixed case $k = 3$ (i.e., $4$-colorability), and for membership in $\mathrm{NP}$, given $(G, k)$ with $n = |V(G)|$, if $k \ge n$ then Lemma 2 gives $\chi(G) \le n \le k < k + 1 \le \lambda(k)$, so the instance is unconditionally a YES-instance (accepted immediately in polynomial time); otherwise $k < n$, so a list of $k$ orientations has size $k |E(G)| < n^3$ bits and is verified in time $O(n^4)$. $\square$

---

## Computational Verification

[verify.py](verify.py) (pure stdlib, zero floats, zero complex numbers, zero `ast.Div`, zero `ast.Pow`, AST self-checked) verifies:
1. Exact enumeration of maximal intersecting families giving $\lambda(1) = 1, \lambda(2) = 2, \lambda(3) = 4, \lambda(4) = 12$.
2. The explicit Lemma 2 witness of $k + 1$ distinct maximal intersecting families on $[k]$ whose pairwise unions are non-intersecting, for $k = 3, \dots, 8$.
3. Explicit orientation coverings of $K_2, \dots, K_{12}$ achieving $\min\{k : \lambda(k) \ge m\}$, plus direct brute-force optimality checks for $K_2, \dots, K_5$.
4. Exhaustive agreement of $\sigma(G) \le k \iff \chi(G) \le \lambda(k)$ ($E \ne \emptyset$) and $\sigma_{\mathrm{d}}(G) \le k \iff \chi(G) \le \lambda(k)$ ($k = 3$) across all $2^1 + 2^3 + 2^6 = 74$ labeled graphs on $n = 2, 3, 4$ vertices, plus pendant-leaf cases (`P_4`, `K_{1,3}`, `C_5 + P_3`, `K_5 + leaf`).
5. An explicit 3-orientation covering of the 11-vertex triangle-free Grötzsch graph ($\chi = 4$) and verification of the induced 3-equivalence-subgraph cover of $L(\text{Grötzsch})$.

---

## References

- **[EGK10]** L. Esperet, J. Gimbel, and A. King, *Covering line graphs with equivalence relations*, Discrete Applied Mathematics **158(17)** (2010), 1902–1907 (`doi:10.1016/j.dam.2010.08.012`; `arXiv:1006.3692v1`).
- **[HM99]** S. Hoşten and W. D. Morris Jr., *The order dimension of the complete graph*, Discrete Mathematics **201(1–3)** (1999), 133–139 (`doi:10.1016/s0012-365x(98)00315-x`).
- **[Jan21]** B. Janzer, *A note on the orientation covering number*, Discrete Applied Mathematics **304** (2021), 349–351 (`doi:10.1016/j.dam.2021.08.006`; `arXiv:2010.04450`).
- **[Kar72]** R. M. Karp, *Reducibility among combinatorial problems*, in *Complexity of Computer Computations*, Plenum Press, 1972, pp. 85–103.
- **[MP96]** F. Maffray and M. Preissmann, *On the NP-completeness of the $k$-colorability problem for triangle-free graphs*, Discrete Mathematics **162(1–3)** (1996), 313–317 (`doi:10.1016/s0012-365x(97)89267-9`).
