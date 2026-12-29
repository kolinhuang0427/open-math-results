# Proof: Exact $\mathrm{W[P]}$-Completeness of $\mathrm{STM}'_\le(\mathcal{A})$ and $\mathrm{STM}'_=(\mathcal{A})$

Target sources:
- Mirosław Truszczyński, *Computing large and small stable models*, `arXiv:cs/0002001` (2000; *TPLP* 1(6), 2001, `doi:10.1017/S1471068402001138`), `tplp-revised-2.tex:1353–1359`.
- Zbigniew Lonc and Mirosław Truszczyński, *Fixed-parameter complexity of semantics for logic programs*, `arXiv:cs/0107027` (*ACM TOCL* 4(1), 2003, `doi:10.1145/601775.601779`), `single.tex:430, 449–452`.

## 1. Definitions

A *normal propositional logic program* $P$ is a finite set of rules of the form
$$
a \leftarrow b_1, \dots, b_s, \neg c_1, \dots, \neg c_t \qquad (s, t \ge 0),
$$
where $a, b_1, \dots, b_s, c_1, \dots, c_t$ are propositional atoms. Denote $\mathrm{head}(r) = a$, $B^+(r) = \{b_1, \dots, b_s\}$, $B^-(r) = \{c_1, \dots, c_t\}$, and let $\mathrm{At}(P)$ be the set of all atoms occurring in $P$ (heads or bodies). For a subset $M \subseteq \mathrm{At}(P)$, the *Gelfond–Lifschitz reduct* $P^M$ is the positive Horn program
$$
P^M := \{ a \leftarrow B^+(r) \mid r \in P,\; \mathrm{head}(r) = a,\; B^-(r) \cap M = \emptyset \}.
$$
Let $\mathrm{lm}(P^M) \subseteq \mathrm{At}(P)$ be the unique least Herbrand model of $P^M$. Then $M$ is a *stable model* of $P$ if and only if $M = \mathrm{lm}(P^M)$.

We consider the two parameterized decision problems (with input $(P, k)$, $k \in \mathbb{Z}_{\ge 0}$ parameter):
- $\mathrm{STM}'_\le(\mathcal{A})$: Does $P$ have a stable model $M \subseteq \mathrm{At}(P)$ with $|M| \ge |\mathrm{At}(P)| - k$ (equivalently, $|\mathrm{At}(P) \setminus M| \le k$)?
- $\mathrm{STM}'_=(\mathcal{A})$: Does $P$ have a stable model $M \subseteq \mathrm{At}(P)$ with $|M| = |\mathrm{At}(P)| - k$ (equivalently, $|\mathrm{At}(P) \setminus M| = k$)?

Recall the canonical $\mathrm{W[P]}$-complete problems (Downey & Fellows, *Parameterized Complexity*, 1999; Flum & Grohe, *Parameterized Complexity Theory*, 2006):
- **$\mathrm{WCS}$ (Weighted Circuit Satisfiability):** Given an arbitrary Boolean circuit $C$ (gates `AND`, `OR` of fan-in $2$, `NOT` of fan-in $1$, and constants `0`, `1`) on $N$ inputs and parameter $k \in \mathbb{Z}_{\ge 0}$, is there an assignment $d \in \{0, 1\}^N$ of Hamming weight $|d| = k$ with $C(d) = 1$? ($\mathrm{WCS} \in \mathrm{W[P]}$.)
- **$\mathrm{WMCS}$ (Weighted Monotone Circuit Satisfiability):** The restriction of $\mathrm{WCS}$ to monotone Boolean circuits (no `NOT` gates; only fan-in-$2$ `AND`, fan-in-$2$ `OR`, and constants `0`, `1`). ($\mathrm{WMCS}$ is $\mathrm{W[P]}$-hard.)

## 2. Theorem 1 ($\mathrm{W[P]}$-Completeness)

**Theorem 1.** *Both $\mathrm{STM}'_\le(\mathcal{A})$ and $\mathrm{STM}'_=(\mathcal{A})$ are $\mathrm{W[P]}$-complete. Moreover, $\mathrm{W[P]}$-hardness holds even when every rule of $P$ has body length at most $2$ and contains either only positive literals or a single negative literal.*

### Part A: Membership in $\mathrm{W[P]}$

We give an FPT many-one reduction from $\mathrm{STM}'_=(\mathcal{A})$ and $\mathrm{STM}'_\le(\mathcal{A})$ to $\mathrm{WCS}$. Let $(P, k)$ be an instance with $N := |\mathrm{At}(P)|$ and $k \ge 0$.
- **Case $k \ge N$:** Enumerate all $2^N$ subsets $M \subseteq \mathrm{At}(P)$ and test whether $M = \mathrm{lm}(P^M)$ and $|M| = N - k$ (resp. $|M| \ge N - k$, which is always true when $k \ge N$). Since $N \le k$, this runs in $2^N \cdot \mathrm{poly}(|P|) \le 2^k \cdot \mathrm{poly}(|P|)$ FPT time. Output a fixed trivial YES instance (1-input identity circuit, $k' = 1$) or trivial NO instance (constant-`0` circuit, $k' = 0$).
- **Case $0 \le k < N$:** Write $\mathrm{At}(P) = \{a_1, \dots, a_N\}$. For any assignment $d = (d_{a_1}, \dots, d_{a_N}) \in \{0, 1\}^N$, let $D(d) := \{a \in \mathrm{At}(P) \mid d_a = 1\}$ and $M(d) := \mathrm{At}(P) \setminus D(d)$. Notice $|M(d)| = N - |d|$, so $|M(d)| = N - k \iff |d| = k$ and $|M(d)| \ge N - k \iff |d| \le k$.

  Construct a Boolean circuit $C_P$ on inputs $d = (d_a)_{a \in \mathrm{At}(P)}$ that computes the immediate-consequence iterates $T_0, T_1, \dots, T_N \subseteq \mathrm{At}(P)$ of the positive Horn reduct $P^{M(d)}$:
  - Layer $0$: for each $a \in \mathrm{At}(P)$, set gate $T_0[a] := 0$.
  - Layer $t + 1$ ($0 \le t \le N - 1$): for each $a \in \mathrm{At}(P)$, set
    $$
    T_{t+1}[a] := T_t[a] \;\lor\; \bigvee_{\substack{r \in P \\ \mathrm{head}(r) = a}} \left( \bigwedge_{b \in B^+(r)} T_t[b] \;\land\; \bigwedge_{c \in B^-(r)} d_c \right),
    $$
    where empty conjunctions equal `1` and empty disjunctions equal `0` (implemented with fan-in-$2$ `AND`/`OR` gates).
  - Output gate:
    $$
    \mathrm{out}_P := \bigwedge_{a \in \mathrm{At}(P)} \bigl( (T_N[a] \land \neg d_a) \lor (\neg T_N[a] \land d_a) \bigr).
    $$

  *Correctness:* A rule $r \in P$ satisfies $B^-(r) \cap M(d) = \emptyset$ if and only if $B^-(r) \subseteq D(d)$, i.e., $\bigwedge_{c \in B^-(r)} d_c = 1$. Thus by induction on $t$, $T_t[a] = 1 \iff a \in T_{P^{M(d)}}^t(\emptyset)$ for all $0 \le t \le N$. Because $T_{P^{M(d)}}^0(\emptyset) \subseteq T_{P^{M(d)}}^1(\emptyset) \subseteq \dots \subseteq \mathrm{At}(P)$ is an ascending chain in a set of size $N$, it stabilizes at step at most $N$, so $\{a \mid T_N[a] = 1\} = \mathrm{lm}(P^{M(d)})$ (including $T_N[a] = 0$ for any atom $a \in \mathrm{At}(P)$ appearing in no rule head). Hence $C_P(d) = 1 \iff \mathrm{lm}(P^{M(d)}) = M(d) \iff M(d)$ is a stable model of $P$.

  The circuit $C_P$ has size $O(N \cdot (|P| + N))$ and is constructed in polynomial time.
  - For $\mathrm{STM}'_=(\mathcal{A})$: output $(C_P, k)$.
  - For $\mathrm{STM}'_\le(\mathcal{A})$: add $k$ fresh dummy input variables $z_1, \dots, z_k$ ignored by $C_P$, yielding $C'_P(d, z) := C_P(d)$, and output $(C'_P, k)$. Then $\exists (d, z) \in \{0,1\}^{N+k}$ with $|d| + |z| = k$ and $C_P(d) = 1$ if and only if $\exists d \in \{0,1\}^N$ with $|d| \le k$ and $C_P(d) = 1$ (since $0 \le k - |d| \le k$ dummy bits can always be set to $1$).

Thus both $\mathrm{STM}'_=(\mathcal{A})$ and $\mathrm{STM}'_\le(\mathcal{A})$ lie in $\mathrm{W[P]}$.

### Part B: $\mathrm{W[P]}$-Hardness

We give a polynomial-time parameterized many-one reduction (preserving the parameter $k' = k$) from $\mathrm{WMCS}$ simultaneously to both $\mathrm{STM}'_=(\mathcal{A})$ and $\mathrm{STM}'_\le(\mathcal{A})$.

Let $(C, k)$ be an instance of $\mathrm{WMCS}$, where $C$ is a monotone Boolean circuit (DAG) with input wires $x_1, \dots, x_n$ ($n \ge 0$), internal gates $g_1, \dots, g_m$ (each a fan-in-$2$ `AND`, fan-in-$2$ `OR`, or constant `0`/`1` gate), and a distinguished output wire $\mathtt{out} \in \{x_1, \dots, x_n, g_1, \dots, g_m\}$. Write $x_S \in \{0, 1\}^n$ for the characteristic vector of $S \subseteq [n] := \{1, \dots, n\}$, and $\mathrm{val}_C(w, x)$ for the value of wire $w$ on input $x$.

Let $P_{\mathrm{yes}} := \{a \leftarrow\}$ ($|\mathrm{At}(P_{\mathrm{yes}})| = 1$, unique stable model $\{a\}$ of size $1$) and $P_{\mathrm{no}} := \{a \leftarrow \neg a\}$ ($|\mathrm{At}(P_{\mathrm{no}})| = 1$, no stable models). Handle boundary cases in $O(|C|)$ time:
- If $k > n$: output $(P_{\mathrm{no}}, 0)$ (NO).
- If $k = 0$: evaluate $C(0^n)$; output $(P_{\mathrm{yes}}, 0)$ if $C(0^n) = 1$, else $(P_{\mathrm{no}}, 0)$.
- If $k = n$: evaluate $C(1^n)$; output $(P_{\mathrm{yes}}, 0)$ if $C(1^n) = 1$, else $(P_{\mathrm{no}}, 0)$.
- Now $1 \le k < n$ (in particular, $n \ge 2$). Evaluate $C(0^n)$; if $C(0^n) = 1$, then by monotonicity $C(x) = 1$ for every weight-$k$ vector $x$, so output $(P_{\mathrm{yes}}, 0)$.

Assume henceforth that $1 \le k < n$ and $C(0^n) = 0$. Note that by monotonicity of $C$ (and $C(0^n) = 0$, $k < n$),
$$
\exists x \in \{0, 1\}^n,\; |x| = k \land C(x) = 1
\iff
\exists (i_1, \dots, i_k) \in [n]^k,\; C(x_{\{i_1, \dots, i_k\}}) = 1. \tag{1}
$$
*(Check: for $(\Rightarrow)$, list the $k$ coordinates of $x$ in any order; for $(\Leftarrow)$, since $S := \{i_1, \dots, i_k\}$ has $1 \le |S| \le k < n$, extend $S$ to any $k$-element subset $S' \supseteq S$ of $[n]$, whence $C(x_{S'}) = 1$ by monotonicity.)*

Construct the normal propositional logic program $P(C, k)$ over the atom set
$$
\mathrm{At}(P(C, k)) := \{ p_{r, i} \mid r \in [k],\; i \in [n] \} \cup W,
\qquad
W := \{x_1, \dots, x_n, g_1, \dots, g_m\}
$$
(disjoint union of size $kn + n + m$; note $\mathtt{out} \in W$), with the following four rule groups:
1. **Selectors** (for all $r \in [k]$ and all $i, j \in [n]$ with $i \neq j$):
   $$p_{r, i} \leftarrow \neg p_{r, j}.$$
2. **Input activation** (for all $r \in [k]$ and all $i \in [n]$):
   $$x_i \leftarrow \neg p_{r, i}.$$
3. **Monotone circuit rules** (for each internal gate $g \in \{g_1, \dots, g_m\}$):
   - if $g = u \land v$: $\quad g \leftarrow u, v$;
   - if $g = u \lor v$: $\quad g \leftarrow u$ and $g \leftarrow v$;
   - if $g = 1$: $\quad g \leftarrow$ (fact);
   - if $g = 0$: no group-3 rule.
4. **Flood rules** (for every $a \in W$):
   $$a \leftarrow \mathtt{out}.$$

Notice every atom of $\{p_{r, i}\} \cup W$ occurs in a rule head (since $n \ge 2$ and $\mathtt{out} \in W$), so $\mathrm{At}(P(C, k)) = \{p_{r, i}\} \cup W$ exactly. Every rule is normal, has body size at most $2$, and has either a pure-positive body (groups 3–4) or a single negative literal (groups 1–2). The construction has $O(k n^2 + |C|)$ rules and runs in polynomial time, with parameter $k' = k$.

**Claim (Exact Equivalence).** *The following are equivalent:*
1. *There exists $(i_1, \dots, i_k) \in [n]^k$ such that $C(x_{\{i_1, \dots, i_k\}}) = 1$.*
2. *$P(C, k)$ has a stable model $M$ with $|M| = |\mathrm{At}(P(C, k))| - k$.*
3. *$P(C, k)$ has a stable model $M$ with $|M| \ge |\mathrm{At}(P(C, k))| - k$.*

*Proof of Claim.*
- **(2) $\Rightarrow$ (3):** Immediate.
- **(3) $\Rightarrow$ (1):** Let $M$ be a stable model of $P(C, k)$ with $|M| \ge |\mathrm{At}(P(C, k))| - k$, and set $D := \mathrm{At}(P(C, k)) \setminus M$, so $|D| \le k$.
  First, fix any $r \in [k]$ and let $B_r := \{p_{r, 1}, \dots, p_{r, n}\}$. The only rules in $P(C, k)$ with head in $B_r$ are the group-1 rules $p_{r, i} \leftarrow \neg p_{r, j}$ ($j \neq i$). If $B_r \cap D = \emptyset$ (i.e., $B_r \subseteq M$), then every such rule is deleted from the reduct $P^M$, so no rule in $P^M$ has head in $B_r$; hence $B_r \cap \mathrm{lm}(P^M) = \emptyset$, contradicting $B_r \subseteq M = \mathrm{lm}(P^M)$ (since $n \ge 2$). Thus $|B_r \cap D| \ge 1$ for every $r \in [k]$.

  Because $B_1, \dots, B_k$ are pairwise disjoint and $|D| \le k$, it follows that $|D| = k$, each $B_r \cap D$ is a singleton $\{p_{r, i_r}\}$ for some $i_r \in [n]$, and **$W \subseteq M$** (in particular, $\mathtt{out} \in M$).

  Set $S := \{i_1, \dots, i_k\} \subseteq [n]$. We claim $C(x_S) = 1$. Suppose for contradiction that $C(x_S) = 0$. Define the set
  $$
  I := \bigl(\{p_{r, j} \mid r \in [k],\; j \in [n] \setminus \{i_r\}\}\bigr) \;\cup\; \{ w \in W \mid \mathrm{val}_C(w, x_S) = 1 \}.
  $$
  We verify that $I$ is a model of every rule in the positive Horn reduct $P^M$:
  - Group 1: every surviving rule is a fact $p_{r, j} \leftarrow$ with $p_{r, i_r} \in D$, hence $j \neq i_r$ (since $D \cap B_r = \{p_{r, i_r}\}$), so $p_{r, j} \in I$.
  - Group 2: a rule $x_i \leftarrow \neg p_{r, i}$ survives in $P^M$ iff $p_{r, i} \in D$, i.e., $i = i_r \in S$. Thus $\mathrm{val}_C(x_i, x_S) = 1$, so $x_i \in I$.
  - Group 3: all rules are positive and encode the gates of $C$ faithfully; since $\mathrm{val}_C(\cdot, x_S)$ evaluates $C$, $I$ satisfies every group-3 rule.
  - Group 4: every rule is $a \leftarrow \mathtt{out}$ ($a \in W$). Because $\mathrm{val}_C(\mathtt{out}, x_S) = C(x_S) = 0$, we have $\mathtt{out} \notin I$, so every group-4 rule is vacuously satisfied by $I$!

  Since $I$ is a model of $P^M$, we have $\mathrm{lm}(P^M) \subseteq I$, so $\mathtt{out} \notin \mathrm{lm}(P^M) = M$, contradicting $W \subseteq M$! Therefore $C(x_S) = 1$.

- **(1) $\Rightarrow$ (2):** Suppose $(i_1, \dots, i_k) \in [n]^k$ satisfies $C(x_S) = 1$ for $S := \{i_1, \dots, i_k\}$. Set
  $$
  D := \{p_{1, i_1}, \dots, p_{k, i_k}\}, \qquad M := \mathrm{At}(P(C, k)) \setminus D.
  $$
  Clearly $|M| = |\mathrm{At}(P(C, k))| - k$. Compute $\mathrm{lm}(P^M)$:
  - In $P^M$, for each $r \in [k]$ and each $j \neq i_r$, the rule $p_{r, j} \leftarrow \neg p_{r, i_r}$ survives as the fact $p_{r, j} \leftarrow$, so $p_{r, j} \in \mathrm{lm}(P^M)$. Meanwhile, every rule with head $p_{r, i_r}$ has negative body $\neg p_{r, j}$ for some $j \neq i_r$; since $p_{r, j} \in M$, all such rules are deleted from $P^M$, so $p_{r, i_r} \notin \mathrm{lm}(P^M)$. Thus $\mathrm{lm}(P^M) \cap B_r = B_r \setminus \{p_{r, i_r}\} = M \cap B_r$.
  - For each $i \in S$, pick $r$ with $i_r = i$; then $p_{r, i} \in D$, so $x_i \leftarrow \neg p_{r, i}$ survives as the fact $x_i \leftarrow$, giving $x_i \in \mathrm{lm}(P^M)$.
  - By induction in topological order along the acyclic circuit $C$, every wire $w \in W$ with $\mathrm{val}_C(w, x_S) = 1$ lies in $\mathrm{lm}(P^M)$ (using group 3). Since $C(x_S) = 1$, we obtain $\mathtt{out} \in \mathrm{lm}(P^M)$.
  - Finally, group 4 ($a \leftarrow \mathtt{out}$ for all $a \in W$) survives untouched in $P^M$, so $\mathtt{out} \in \mathrm{lm}(P^M)$ immediately derives $W \subseteq \mathrm{lm}(P^M)$.
  
  Hence $\mathrm{lm}(P^M) = \bigcup_{r=1}^k (B_r \setminus \{p_{r, i_r}\}) \cup W = M$, so $M$ is a stable model of $P(C, k)$ of size $|\mathrm{At}(P(C, k))| - k$.

Combining the Claim with (1) proves $\mathrm{W[P]}$-hardness of both $\mathrm{STM}'_=(\mathcal{A})$ and $\mathrm{STM}'_\le(\mathcal{A})$. Together with Part A, both problems are $\mathrm{W[P]}$-complete. $\square$

## 3. Non-Claims

- Does **not** address improving the $O(m 2^{k+k^2})$ FPT algorithm for $|M| \ge |P| - k$ or lowering the exponent in $O(n^{k-1} m)$ for $|M| \le k$ (`tplp-revised-2.tex:1340–1369`).
- Does **not** resolve $\mathrm{SPM}_=(\mathcal{H})$ or other open cells in `cs/0107027`.
