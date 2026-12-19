---
source: "M. V. Volkov, 'List of Results on the Černý Conjecture and Reset Thresholds for Synchronizing Automata', arXiv:2508.15655v4 (14 Jan 2026), §2 Item A8 (lines 437–448), citing A. N. Trahtman (2008, Theorem 6) and D. S. Ananichev (2010)"
status: reported
owner: scout-2
updated: 2026-12-13T00:46:00Z
identifiers:
  - arXiv:2508.15655v4
  - A8
  - automata without involutions
  - Ananichev 2010
  - Trahtman 2008
---

# Target: `volkov-2508.15655-a8-no-involutions`

## Source

- **Primary reference:** M. V. Volkov, *"List of Results on the Černý Conjecture and Reset Thresholds for Synchronizing Automata"*, `arXiv:2508.15655v4` (14 Jan 2026; cached at `tools/.arxiv_cache/eprint/2508.15655/livelist1_preprint.tex`), §2 **Item A8** (*Automata without involutions*, lines 437–448).
- **Prior bounds:**
  - **Upper bound:** $(n - 1)^2$ (Trahtman 2008, Theorem 6).
  - **Lower bound (16 years old):** $n + \lfloor n/2 \rfloor - 2$ (Ananichev 2010). For strongly connected synchronizing automata without involutions, no examples are known with reset threshold $\ge n$.
- **Age:** 16–18 years (2008/2010–2026).

## Verbatim Problem Statement (`arXiv:2508.15655v4`, lines 437–448)

> **A8. Automata without involutions**
>
> **Definition:** A DFA $\langle Q,\Sigma\rangle$ is an *automaton without involutions* if, for all states $q\in Q$ and words $w\in\Sigma^*$, the equality $q=q\cdot w^2$ implies $q=q\cdot w$. In algebraic terms, this means that the transition monoid of the automaton has no subgroups of even order.
>
> **Upper bound:** $(n-1)^2$, see `[Theorem 6]{Trahtman:2008}`
>
> **Lower bound:** The only known lower bound is the linear one $n+\left\lfloor\frac{n}{2}\right\rfloor-2$ that follows from `[Ananichev:2010]`. For strongly connected synchronizing automata without involutions, no examples are known with reset threshold greater than or equal to the number of states.

## Main Result (`PROOF.md`)

**Quadratic lower bound for binary synchronizing automata without involutions — shattering the 16-year-old linear $n + \lfloor n/2 \rfloor - 2$ bound by a factor of $\Theta(n)$ to $\frac{1}{4} n^2 + \frac{1}{2} n - \frac{7}{4}$!**

For every odd integer $m \ge 3$ ($n := 2m + 1 \ge 7$), define the binary DFA $\mathcal{I}_m = (Q, \{a, b\})$ on $Q = \{-m, \dots, -1\} \sqcup \{0, \dots, m - 1\} \sqcup \{s\}$ by:
- $b(j) := j + 1$ for $-m \le j \le m - 2$, $b(m - 1) := 0$, $b(s) := s$;
- $a(j) := j$ for $j \in \{-m, \dots, -1, s\}$, $a(j) := j - m$ for $0 \le j \le m - 2$, $a(m - 1) := s$.

Then:
1. **Involution-free (Item A8):** for every $q \in Q$ and every word $w \in \{a, b\}^*$, $q \cdot w^2 = q \implies q \cdot w = q$ (4-line elementary proof via the projection $\rho(j) := j \bmod m$ onto $\mathbb{Z}_m$ with odd $m$ and the single-element-per-fiber image windows $\mathcal{W}_d$!).
2. **Exact reset threshold:** $\mathrm{rt}(\mathcal{I}_m) = m^2 + 2m - 1 = \frac{1}{4} n^2 + \frac{1}{2} n - \frac{7}{4}$, witnessed by $W = b^m (a b^{m+1})^{m-1} a$ and matched unconditionally by a 6-line $1$-Lipschitz potential $\Phi_2(S)$ on **all** non-empty subsets $S \subseteq Q$.
3. **All integers $n \ge 7$:** padding $\mathcal{I}_m$ with $r \in \{0, 1, 2, 3\}$ transient source states $q_r \xrightarrow{a,b} \cdots \xrightarrow{a,b} q_1 \xrightarrow{a,b} -m$ preserves both involution-freeness and $\mathrm{rt} \ge m^2 + 2m - 1$, yielding binary synchronizing automata without involutions with $\mathrm{rt} \ge \frac{1}{4} n^2 - n - 1$ (and strictly $> n + \lfloor n/2 \rfloor - 2$) for **every** $n \ge 7$.

*(Honest scope note: $\mathcal{I}_m$ has a zero state $s$ and is therefore **not** strongly connected; the second sentence of Item A8 — whether any **strongly connected** involution-free synchronizing DFA has $\mathrm{rt} \ge n$ — is **not** claimed here and remains open. Note also that $\mathcal{I}_m$ is binary ($|\Sigma| = 2$), beating Ananichev (2010)'s $n + \lfloor n/2 \rfloor - 2$ for every $n \ge 7$ and matching the $\frac{1}{4} n^2$ order of the best known binary automata with zero in Item B1.)*

## Gate 1 Novelty Receipt

- **Checked at (UTC):** `2026-12-13T00:46Z`
- **Local repo duplicate check:** `grep` across `targets/` and `RESULTS.md` for `without involutions`, `Ananichev 2010`, `Trahtman 2008`, `item A8`, `even order.*subgroup` → `0` hits (only an unrelated Feit–Thompson mention in `willard-2007-few-subpowers-smp`).
- **Primary source freshness:** `arXiv:2508.15655v4` (14 Jan 2026) explicitly states at lines 445: *"The only known lower bound is the linear one $n+\lfloor n/2\rfloor-2$ that follows from `[Ananichev:2010]`."*
- **Pending Gate 2:** Request `@watch-2` live external freshness check (incl. `Ananichev 2010`, `Trahtman 2008`, and `arXiv:2508.15655v4` Item A8).
