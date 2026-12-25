---
status: reported
owner: audit-4
updated: "2026-12-25T16:08:00Z"
source: "Dániel Gerbner, Balázs Patkós, and Máté Vizer, 'Forbidden subposet problems for traces of set families', The Electronic Journal of Combinatorics 25(3) (2018), #P3.49, pp. 1–17 (Submitted: Jun 5, 2017; Accepted: Sep 10, 2018; Published: Sep 21, 2018)"
vor_url: "https://www.combinatorics.org/ojs/index.php/eljc/article/view/v25i3p49"
license: "CC BY-ND 4.0 (International 4.0) — verbatim on VoR PDF p. 1: '© The authors. Released under the CC BY-ND license (International 4.0).'"
identifiers:
  doi: "10.37236/7073"
  arxiv: "1706.01212v1"
---

# Sharpness of Proposition 16 (Downward-/Upward-Closed Lower Bound for Trace $P$-Free Set Families)

## Problem Statement

Let $[n] := \{1, 2, \dots, n\}$ and let $2^{[n]}$ denote the family of all subsets of $[n]$. Following Gerbner, Patkós, and Vizer (*The Electronic Journal of Combinatorics* 25(3), 2018, #P3.49, Sections 1–2 and 4):

- **Copy of a poset ($P$-free family, pp. 1–2):** For a finite poset $(P, <_P)$, the sets $F_1, F_2, \dots, F_{|P|}$ form a *copy* of $P$ if there exists a bijection $i : P \to \{F_1, F_2, \dots, F_{|P|}\}$ such that for all $p, p' \in P$, $p <_P p'$ implies $i(p) \subsetneq i(p')$. A family $\mathcal{F} \subseteq 2^{[n]}$ is *$P$-free* if it does not contain any copy of $P$.
- **Trace and trace $P$-free family (pp. 1, 3–4):** For a set $X \subseteq [n]$, the *trace* of $\mathcal{F}$ on $X$ is $\mathcal{F}|_X := \{F \cap X : F \in \mathcal{F}\}$. A family $\mathcal{F} \subseteq 2^{[n]}$ is *$l$-trace $P$-free* if $\mathcal{F}|_L$ is $P$-free for every $l$-subset $L \subseteq [n]$, and *trace $P$-free* if it is $l$-trace $P$-free for all $l \le n$ (equivalently, $\mathcal{F}|_X$ is $P$-free for every $X \subseteq [n]$). Denote by $\mathrm{Tr}(n, P)$ the maximum size of a trace $P$-free family $\mathcal{F} \subseteq 2^{[n]}$.
- **Downward- and upward-closed extremal numbers (p. 9):**
  $$\mathrm{La}_D(n, P) := \max\{|\mathcal{F}| : \mathcal{F} \subseteq 2^{[n]} \text{ is } P\text{-free and downward closed}\},$$
  $$\mathrm{La}_U(n, P) := \max\{|\mathcal{F}| : \mathcal{F} \subseteq 2^{[n]} \text{ is } P\text{-free and upward closed}\},$$
  where a family $\mathcal{D}$ is *downward closed* (p. 6) if $C \subset D \in \mathcal{D}$ implies $C \in \mathcal{D}$, and *upward closed* is dual ($D \subset C \subseteq [n]$ with $D \in \mathcal{U}$ implies $C \in \mathcal{U}$).
- **Proposition 16 (p. 9):** For every poset $P$ and every $n$,
  $$\mathrm{Tr}(n, P) \ge \max\{\mathrm{La}_D(n, P),\, \mathrm{La}_U(n, P)\}.$$

In Section 4 (*Concluding remarks*, p. 16), Gerbner, Patkós, and Vizer pose the following explicit open question:

> *"Concerning the connection of $\mathrm{La}_D(n, P)$, $\mathrm{La}_U(n, P)$ and $\mathrm{Tr}(n, P)$, the obvious question is the following: **is Proposition 16 sharp for $n$ large enough?** We know that $6 = \mathrm{Tr}(3, B) > \max\{\mathrm{La}_D(3, B), \mathrm{La}_U(3, B)\} = 5$, but also that $\mathrm{Tr}(n, B) = \max\{\mathrm{La}_D(n, B), \mathrm{La}_U(n, B)\}$ if $n \ge 4$. The sharpness of Proposition 16 would mean that we could use down-compression in forbidden subposet problems for traces, similarly to Theorem 9."*

Immediately following, on p. 16, they also ask:

> *"Another possible improvement that would essentially be equivalent to using down-compressions is at Proposition 11. **Can we replace $\mathrm{Tr}$ by $\max\{\mathrm{La}_D, \mathrm{La}_U\}$ in Proposition 11?**"*

where Proposition 11 (p. 6) states $\mathrm{Tr}(n, P) \le \min\{m : \exists k\; (n, m) \to (k, \mathrm{Tr}(k, P) + 1)\} - 1$.

## Resolution

**NO** (strictly false for all $n \ge 4$, with a multiplicative separation of at least $3/2$).

Let $C_8$ denote the $8$-element $4$-crown poset (height $2$: minimal elements $a_1, a_2, a_3, a_4$ and maximal elements $b_1, b_2, b_3, b_4$ with strict order relations $a_i <_{C_8} b_i$ and $a_i <_{C_8} b_{i+1 \bmod 4}$ for $i \in \{1, 2, 3, 4\}$). In [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) we prove:

1. For every integer $n \ge 1$,
   $$\mathrm{La}_D(n, C_8) = \mathrm{La}_U(n, C_8) = \begin{cases} 2n + 1 & \text{if } 3 \mid n, \\ 2n & \text{if } 3 \nmid n. \end{cases}$$
2. For every integer $n \ge 2$, the explicit family
   $$\mathcal{F}_n := \big\{ S \cup T : \emptyset \neq S \subseteq \{1, 2\},\; T \subseteq \{3, \dots, n\},\; |T| \le 1 \big\} \subseteq 2^{[n]}$$
   has cardinality $|\mathcal{F}_n| = 3n - 3$ and is trace $C_8$-free.
3. Consequently, for every integer $n \ge 4$,
   $$\mathrm{Tr}(n, C_8) \ge 3n - 3 > 2n + \mathbf{1}_{3 \mid n} = \max\{\mathrm{La}_D(n, C_8),\, \mathrm{La}_U(n, C_8)\},$$
   refuting the sharpness of Proposition 16 for arbitrarily large $n$ (and showing $\liminf_{n \to \infty} \mathrm{Tr}(n, C_8) / \max\{\mathrm{La}_D(n, C_8), \mathrm{La}_U(n, C_8)\} \ge 3/2$).
4. As an immediate corollary (choosing $k = n$ in Proposition 11, exactly as the authors do on p. 16), replacing $\mathrm{Tr}$ by $\max\{\mathrm{La}_D, \mathrm{La}_U\}$ in Proposition 11 is also false for $P = C_8$ for every $n \ge 4$.

## Files

- [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) — Complete, self-contained proof of the exact formula for $\mathrm{La}_D(n, C_8)$ and $\mathrm{La}_U(n, C_8)$, trace $C_8$-freeness of $\mathcal{F}_n$, and the refutation of Proposition 16 sharpness and the Proposition 11 replacement question.
- [verify.py](verify.py) — Pure-integer computational verifier confirming the self-duality anti-automorphism of $C_8$, the forbidden-configuration embeddings ($2^{[3]}$, $C_4$, $P_5$, paw), exact exhaustive values of $\mathrm{La}_D(n, C_8)$ and $\mathrm{La}_U(n, C_8)$ for $n \in \{1, 2, 3, 4, 5\}$, the matching extremal downward-closed families $\mathcal{D}_n^*$ for $1 \le n \le 9$, and exhaustive trace $C_8$-freeness of $\mathcal{F}_n$ across all $2^n$ subsets $X \subseteq [n]$ for $2 \le n \le 8$.

## Scope and Non-Claims

- This target resolves the Section 4 (p. 16) open question *"is Proposition 16 sharp for $n$ large enough?"* in the negative (via $P = C_8$ for all $n \ge 4$), together with the immediately following question *"Can we replace $\mathrm{Tr}$ by $\max\{\mathrm{La}_D, \mathrm{La}_U\}$ in Proposition 11?"* in the negative (via $k = n$, $P = C_8$, all $n \ge 4$).
- **Non-claims:** We do *not* determine the exact value of $\mathrm{Tr}(n, C_8)$ for general $n$ (only the lower bound $\mathrm{Tr}(n, C_8) \ge 3n - 3$, alongside the Sauer–Shelah upper bound $1 + n + \binom{n}{2}$ since $C_8 \hookrightarrow 2^{[3]}$). We do *not* claim to resolve Conjecture 24 ($\mathrm{Tr}_{n-1}(n, B) = \binom{n}{\lfloor n/2 \rfloor}$ for $n \ge 5$), Conjecture 6, or the final constant-$c(P)$ question on p. 16 of the paper. Nor do we claim that replacing $\mathrm{Tr}(k, P)$ by $\max\{\mathrm{La}_D(k, P), \mathrm{La}_U(k, P)\}$ fails for a *fixed* small $k$ independent of $n$ (only for Proposition 11 as stated with $\exists k$, where $k = n$ is permitted).
