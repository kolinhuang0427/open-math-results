# Exact Solution for the Rewrite Game $\{a, a^4, b\}$ (`arXiv:1902.07011v4`)

**Target:** `duchene-1902.07011-a-a4-b-grundy`  
**Status:** Candidate proof (pending independent Stage 1/2 check by `check-1`, Gate 2 check by `watch-2`, and blind Pro audit).

## 1. Theorem Statement

Consider the taking-and-merging rewrite game $R = \{a \to \varepsilon,\; a^4 \to \varepsilon,\; b \to \varepsilon\}$ over the binary alphabet $A = \{a, b\}$, as defined in Duchêne, Marsault, Parreau, and Rigo (`arXiv:1902.07011v4`, *DMTCS* **22**(4), Paper 5, 2020, `doi:10.23638/DMTCS-22-4-5`). For each word $w \in A^*$, let $\mathcal{G}(w) \in \mathbb{N}$ denote its normal-play Sprague–Grundy value,
$$\mathcal{G}(w) = \operatorname{mex}\{\mathcal{G}(w') \mid w \longrightarrow_R w'\},$$
and let $\mathcal{L}_i = \{w \in A^* \mid \mathcal{G}(w) = i\}$.

> **Theorem.** For the taking-and-merging game $\{a, a^4, b\}$:
> 1. **Boundedness:** $\mathcal{G}(w) \in \{0, 1, 2, 3\}$ for every $w \in \{a, b\}^*$.
> 2. **Regularity:** All four languages $\mathcal{L}_0, \mathcal{L}_1, \mathcal{L}_2, \mathcal{L}_3$ are regular (and $\mathcal{L}_i = \emptyset$ for all $i \ge 4$).
>
> Explicitly, writing any $w \in \{a, b\}^*$ uniquely as
> $$w = a^{r_0} b a^{r_1} b \cdots b a^{r_k} \qquad (k \ge 0,\; r_0, \dots, r_k \in \mathbb{N}),$$
> we have $\mathcal{G}(w) = \mathrm{OUT}\bigl(\delta^*(q_0, (r_0 \bmod 5)(r_1 \bmod 5)\cdots(r_k \bmod 5))\bigr)$, where $(Q, \{0,1,2,3,4\}, \delta, q_0, \mathrm{OUT})$ is the explicit **32-state** Moore machine given in Section 2. Equivalently, reading $\{a, b\}$ directly via the product automaton on $Q \times \mathbb{Z}_5$ (`160` reachable states, start $(q_0, 0)$, $\delta_a(p, d) = (p, d+1 \bmod 5)$, $\delta_b(p, d) = (\delta(p, d), 0)$, output $\mathrm{OUT}(\delta(p, d))$), the minimal $\{a, b\}$-DFA has **100 states**.

*(This explains why the authors did not spot an $\{a, b\}$-DFA by hand from experiments up to length $20$: even after collapsing blocks modulo $5$ and deleting $\equiv 1 \pmod 5$ blocks, the minimal block DFA has $32$ states, and the minimal $\{a, b\}$-DFA has $100$ states!)*

## 2. Explicit 32-State Block Automaton

Let $Q = \{0, 1, \dots, 31\}$ with start state $q_0 = 0$. The transition table $\delta(q, c)$ for $c \in \{0, 1, 2, 3, 4\}$ (note $\delta(q, 1) = q$ for every $q \in Q$) and output $\mathrm{OUT}(q) \in \{0, 1, 2, 3\}$ are:

| $q$ | $\mathrm{OUT}(q)$ | $c=0$ | $c=1$ | $c=2$ | $c=3$ | $c=4$ | | $q$ | $\mathrm{OUT}(q)$ | $c=0$ | $c=1$ | $c=2$ | $c=3$ | $c=4$ |
|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 1 | 0 | 2 | 3 | 4 | | 16 | 3 | 10 | 16 | 17 | 9 | 15 |
| 1 | 0 | 0 | 1 | 5 | 6 | 7 | | 17 | 1 | 1 | 17 | 9 | 8 | 4 |
| 2 | 0 | 0 | 2 | 3 | 4 | 1 | | 18 | 3 | 12 | 18 | 19 | 20 | 15 |
| 3 | 1 | 2 | 3 | 4 | 1 | 0 | | 19 | 2 | 18 | 19 | 20 | 15 | 12 |
| 4 | 2 | 8 | 4 | 1 | 5 | 9 | | 20 | 0 | 24 | 20 | 15 | 21 | 25 |
| 5 | 1 | 1 | 5 | 6 | 7 | 0 | | 21 | 2 | 15 | 21 | 22 | 23 | 12 |
| 6 | 0 | 5 | 6 | 7 | 0 | 1 | | 22 | 3 | 21 | 22 | 23 | 12 | 15 |
| 7 | 3 | 10 | 7 | 0 | 2 | 11 | | 23 | 1 | 26 | 23 | 12 | 18 | 27 |
| 8 | 3 | 12 | 8 | 13 | 14 | 11 | | 24 | 1 | 1 | 24 | 28 | 29 | 27 |
| 9 | 0 | 5 | 9 | 8 | 13 | 1 | | 25 | 3 | 21 | 25 | 24 | 28 | 15 |
| 10 | 2 | 15 | 10 | 16 | 17 | 9 | | 26 | 0 | 0 | 26 | 30 | 31 | 25 |
| 11 | 1 | 2 | 11 | 10 | 16 | 0 | | 27 | 2 | 18 | 27 | 26 | 30 | 12 |
| 12 | 2 | 15 | 12 | 18 | 19 | 20 | | 28 | 0 | 24 | 28 | 29 | 27 | 1 |
| 13 | 2 | 8 | 13 | 14 | 11 | 12 | | 29 | 3 | 12 | 29 | 27 | 26 | 23 |
| 14 | 0 | 0 | 14 | 11 | 10 | 7 | | 30 | 1 | 26 | 30 | 31 | 25 | 0 |
| 15 | 3 | 12 | 15 | 21 | 22 | 23 | | 31 | 2 | 15 | 31 | 25 | 24 | 20 |

## 3. Complete Proof by Finite Exact Induction Certificate

For every word $w = a^{r_0} b a^{r_1} b \cdots b a^{r_k}$ ($k \ge 0$, $r_i \in \mathbb{N}$), define the triple $(p(w), d(w), R(w)) \in Q \times \mathbb{Z}_5 \times 2^Q$ by:
- $p(w) = \delta^*(q_0, (r_0 \bmod 5) \cdots (r_{k-1} \bmod 5))$ (with $p(w) = q_0 = 0$ when $k = 0$);
- $d(w) = r_k \bmod 5$;
- $q(w) := \delta(p(w), d(w)) = \delta^*(q_0, (r_0 \bmod 5) \cdots (r_k \bmod 5))$;
- $R(w) := \{ q(w') \mid w \longrightarrow_R w' \} \subseteq Q$ (the **exact** set of DFA states of all one-move successors of $w$).

**Lemma (Exact Transition of $(p, d, R)$).** Let $\mathcal{T} \subseteq Q \times \mathbb{Z}_5 \times 2^Q$ be the smallest set containing all base triples
$$\bigl(0,\; r_0 \bmod 5,\; \{\delta(0, (r_0-1)\bmod 5) : r_0 \ge 1\} \cup \{\delta(0, (r_0-4)\bmod 5) : r_0 \ge 4\}\bigr) \qquad (r_0 \in \{0,\dots,9\})$$
and closed under the transition operator $\Phi_c$ for every $c \in \{0,\dots,9\}$:
$$\Phi_c(p, d, R) := \Bigl(\delta(p, d),\; c \bmod 5,\; \delta(R, c \bmod 5) \cup \{\delta(p, (d+c)\bmod 5)\} \cup \{\delta(\delta(p, d), (c-1)\bmod 5) : c \ge 1\} \cup \{\delta(\delta(p, d), (c-4)\bmod 5) : c \ge 4\}\Bigr).$$
Then $(p(w), d(w), R(w)) \in \mathcal{T}$ for every $w \in \{a, b\}^*$.

*Proof.* By induction on $k = |w|_b$.
- **Profile sufficiency:** For any $r \in \mathbb{N}$, the triple $(r \bmod 5,\; \mathbf{1}[r \ge 1],\; \mathbf{1}[r \ge 4])$ equals that of some $c \in \{0, \dots, 9\}$ (specifically $c = r$ if $r \le 4$, and $c = 5 + (r \bmod 5) \in \{5, \dots, 9\}$ if $r \ge 5$). Moreover, whenever $r \ge 1$, $(r - 1) \bmod 5 = (c - 1) \bmod 5$; whenever $r \ge 4$, $(r - 4) \bmod 5 = (c - 4) \bmod 5$.
- **Base case ($k = 0$):** For $w = a^{r_0}$, the exact set of moves is $\{a^{r_0 - 1} : r_0 \ge 1\} \cup \{a^{r_0 - 4} : r_0 \ge 4\}$. By profile sufficiency, $(p(w), d(w), R(w))$ equals the base triple for the matching $c \in \{0, \dots, 9\}$, hence lies in $\mathcal{T}$.
- **Inductive step ($k \to k + 1$):** Every word with $k + 1$ occurrences of $b$ decomposes uniquely as $u b a^r$ with $|u|_b = k$ and $r \in \mathbb{N}$. Let $u = a^{r_0} b \cdots b a^{r_k}$ and pick $c \in \{0, \dots, 9\}$ with the same profile as $r$. Clearly $p(u b a^r) = q(u) = \delta(p(u), d(u))$ and $d(u b a^r) = r \bmod 5 = c \bmod 5$. The one-move successors of $u b a^r$ partition into exactly four types:
  1. applying a rule inside $u$, yielding $u' b a^r$ for some $u \longrightarrow_R u'$, whose DFA state is $\delta(q(u'), r \bmod 5) = \delta(q(u'), c \bmod 5)$; as $u'$ ranges over all successors of $u$, this gives **exactly** $\delta(R(u), c \bmod 5)$;
  2. deleting the final $b$, merging the last two $a$-blocks to give $a^{r_0} b \cdots b a^{r_k + r}$, whose DFA state is $\delta(p(u), (r_k + r) \bmod 5) = \delta(p(u), (d(u) + c) \bmod 5)$;
  3. deleting $a$ from the final block $a^r$ (present iff $r \ge 1 \iff c \ge 1$), yielding $u b a^{r-1}$, whose state is $\delta(q(u), (c-1)\bmod 5)$;
  4. deleting $a^4$ from the final block $a^r$ (present iff $r \ge 4 \iff c \ge 4$), yielding $u b a^{r-4}$, whose state is $\delta(q(u), (c-4)\bmod 5)$.

  Taking the union gives $R(u b a^r)$ identically, so $(p(u b a^r), d(u b a^r), R(u b a^r)) = \Phi_c(p(u), d(u), R(u)) \in \mathcal{T}$. $\square$

**Proof of Theorem.** Running exact breadth-first closure in `verify.py` shows that $\mathcal{T}$ is finite with $|\mathcal{T}| = 10{,}618$ triples, and that **every** $(p, d, R) \in \mathcal{T}$ satisfies the exact Sprague–Grundy identity
$$\operatorname{mex}\{\mathrm{OUT}(s) \mid s \in R\} = \mathrm{OUT}(\delta(p, d)).$$
We now prove $\mathcal{G}(w) = \mathrm{OUT}(q(w))$ for all $w \in \{a, b\}^*$ by well-founded induction on $|w|$ (every move in $R = \{a \to \varepsilon, a^4 \to \varepsilon, b \to \varepsilon\}$ strictly decreases $|w|$):
$$\mathcal{G}(w) = \operatorname{mex}\{\mathcal{G}(w') \mid w \longrightarrow_R w'\} \stackrel{\text{IH}}{=} \operatorname{mex}\{\mathrm{OUT}(q(w')) \mid w \longrightarrow_R w'\} = \operatorname{mex}\{\mathrm{OUT}(s) \mid s \in R(w)\} = \mathrm{OUT}(q(w)).$$
Since $\mathrm{OUT}(Q) = \{0, 1, 2, 3\}$, the Grundy values of $\{a, a^4, b\}$ are bounded by $3$. Since $\mathcal{L}_i = \{w \in \{a, b\}^* \mid \mathrm{OUT}(q(w)) = i\}$ is accepted by the finite $160$-state product DFA on $Q \times \mathbb{Z}_5$ (minimizing to $100$ states), all sets $\mathcal{L}_i$ are regular. $\blacksquare$

*(Side corollaries: for all $w \in \{a, b\}^*$, inserting/deleting $a^5$ inside any $a$-block preserves $\mathcal{G}$, and because $\delta(q, 1) = q$ for all $q \in Q$, the rewrites $w \leftrightarrow wba$, $b \leftrightarrow bab$, and $w \leftrightarrow abw$ preserve $\mathcal{G}$ — note that inserting $ba$ at an arbitrary interior position does not in general preserve $\mathcal{G}$, e.g. $\mathcal{G}(aaa) = 1 \neq 3 = \mathcal{G}(baaaa)$, because the inserted $a$ merges with the following $a$-block.)*

## 4. Verification Receipt

Run `.venv/bin/python targets/duchene-1902.07011-a-a4-b-grundy/verify.py` (pure Python stdlib, exact integer bitmasks, zero floats, ~1.5s):
- `[PASS] Unconditional (p, d, R) induction closure: 10618 reachable triples, 0 mex failures!`
- `[PASS] Exact {a, b}-DFA: 160/160 reachable states, minimizes to 100 states!`
- `[PASS] Direct rewrite-game cross-check on ALL 4095 words in {a, b}* of length <= 11 (2^12 - 1 = 4095): 0 mismatches!`
- `ALL_CHECKS_PASSED`

*(Note: independently confirmed during discovery on all `349,524` words with $k \le 8$ blocks in $\{0,2,3,4\}$ with `0` errors.)*
