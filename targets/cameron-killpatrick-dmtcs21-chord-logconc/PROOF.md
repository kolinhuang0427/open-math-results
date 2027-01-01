# Proof of Conjecture 1: Log-Concavity of Short-Chord Polynomials $L_n(q)$

- **Target:** [TARGET.md](TARGET.md) — Naiomi T. Cameron and Kendra Killpatrick, *"Statistics on Linear Chord Diagrams"*, *Discrete Mathematics and Theoretical Computer Science*, Vol. 21:2, #11, pp. 1–10, 2019 (published `2020-01-23`; received 26 Feb. 2019, revised 5 Jan. 2020, accepted 7 Jan. 2020; `doi:10.23638/DMTCS-21-2-11`; also `arXiv:1902.09021v4`; VoR PDF SHA-256 `28d385d2b0dd56c320181fc69f35712a43b88346533bf8fa8fb5caf11e12f449`).
- **Location:** **Section 2** (*A Generalized Narayana Triangle*), **PDF p. 5** (Conjecture 1), using recurrence (4) from Theorem 2 (p. 5).
- **Result:** **TRUE (unconditional elementary proof).** We prove that the sequence $a_{n, s} := s!\, L_{n, s}$ ($0 \le s \le n$) is **strictly log-concave** for all $n \ge 4$. Consequently, $L_n(q) = \sum_{s=0}^n L_{n, s} q^s$ has **strictly log-concave** coefficients for all $n \ge 3$ ($L_{n, s}^2 > L_{n, s-1} L_{n, s+1}$ for $1 \le s \le n - 1$), and **log-concave** coefficients for all $n \ge 0$.
- **Scope:** Proves Conjecture 1 in full (and strengthens it to strict log-concavity of $s!\, L_{n, s}$ for $n \ge 4$). Real-rootedness of $L_n(q)$ is **not** claimed or used here.

---

## 1. Exact Statement and Recurrence

A *linear chord diagram* of size $n$ is a partition of $[2n] = \{1, 2, \dots, 2n\}$ into $n$ blocks of size $2$ called chords. A chord of the form $\{i, i + 1\}$ (length $1$) is called a *short chord*. Let $L_{n, s}$ denote the number of linear chord diagrams with $n$ chords of which exactly $s$ are short (OEIS `A079267`), and set
$$L_n(q) := \sum_{s=0}^n L_{n, s} q^s.$$

**Conjecture 1** (Section 2, p. 5, verbatim):

> The coefficients of $L_n(q)$ form a log-concave sequence.

That is, for every integer $n \ge 0$ and every $1 \le s \le n - 1$, $L_{n, s}^2 \ge L_{n, s-1} L_{n, s+1}$.

From Theorem 2, equation (4) (p. 5; proved combinatorially by Krasko and Omelchenko, 2017), the numbers $L_{n, s}$ satisfy
$$L_{n, s} = L_{n-1, s-1} + (2n - 2 - s) L_{n-1, s} + (s + 1) L_{n-1, s+1} \qquad (n \ge 1,\; s \ge 0),$$
with initial condition $L_{0, 0} = 1$ and boundary conventions $L_{n, s} = 0$ for $s < 0$ or $s > n$. (Note: Table (2) on PDF p. 2 prints $L_{8, 0} = 72135$, a missing-digit typographical error for the true value $L_{8, 0} = 721315$ produced by equation (4) and recorded in OEIS `A079267`.)

Define $a_{n, s} := s!\, L_{n, s}$ for all integers $n \ge 0$ and $s \ge 0$, and $a_{n, s} := 0$ for $s < 0$ or $s > n$. Multiplying equation (4) by $s!$ gives
$$a_{n, s} = s\, a_{n-1, s-1} + (2n - 2 - s)\, a_{n-1, s} + a_{n-1, s+1} \qquad (n \ge 1,\; s \ge 0), \tag{1}$$
with $a_{0, 0} = 1$ and $a_{0, s} = 0$ for $s \neq 0$. (At $s = 0$, the term $s\, a_{n-1, s-1}$ equals $0 \cdot a_{n-1, -1} = 0$.)

---

## 2. Elementary Proof

### Step 1: Positivity for $n \ge 2$

Applying equation (4) directly gives the first four rows:
- $n = 0$: $L_0(q) = 1$ ($L_{0, 0} = 1$);
- $n = 1$: $L_1(q) = q$ ($L_{1, 0} = 0$, $L_{1, 1} = 1$);
- $n = 2$: $L_2(q) = 1 + q + q^2$ ($L_{2, 0} = L_{2, 1} = L_{2, 2} = 1$);
- $n = 3$: $L_3(q) = 5 + 6q + 3q^2 + q^3$.

For any $n \ge 3$ and $0 \le s \le n$, all three coefficients $s$, $2n - 2 - s$, and $1$ in (1) are nonnegative, with $2n - 2 - s \ge n - 2 \ge 1$ and $s \ge 1$ whenever $s = n$. In particular, for $0 \le s \le n - 1$ the term $(2n - 2 - s) a_{n-1, s}$ is strictly positive by induction, while for $s = n$ the term $n\, a_{n-1, n-1}$ is strictly positive. Hence $a_{n, s} > 0$ (and $L_{n, s} > 0$) for all $n \ge 2$ and all $0 \le s \le n$.

### Step 2: Exact Two-Term Relation (Lemma 1)

For integers $n \ge 0$ and $s \ge -1$, define
$$D_{n, s} := 2(n - s)\, a_{n, s} - (2n - 2 - s)\, a_{n, s+1} - a_{n, s+2}.$$

**Lemma 1.** $D_{n, s} = 0$ for all integers $n \ge 0$ and $s \ge 0$.

*Proof.* We induct on $n$.
- **Base case ($n = 0$):** Since $a_{0, 0} = 1$ and $a_{0, t} = 0$ for all $t \neq 0$, we have $D_{0, 0} = 2(0)(1) - (-2)(0) - 0 = 0$, and $D_{0, s} = 0$ for every $s \ge 1$.
- **Inductive step ($n - 1 \to n$, $n \ge 1$):** For any integer $s \ge 0$, we substitute recurrence (1) into each of $a_{n, s}$, $a_{n, s+1}$, and $a_{n, s+2}$ (note that $s \ge 0$ ensures $s + 1, s + 2 \ge 1$):
  $$\begin{aligned}
  D_{n, s}
  &= 2(n - s)\bigl[s\, a_{n-1, s-1} + (2n - 2 - s)\, a_{n-1, s} + a_{n-1, s+1}\bigr] \\
  &\quad - (2n - 2 - s)\bigl[(s + 1)\, a_{n-1, s} + (2n - 3 - s)\, a_{n-1, s+1} + a_{n-1, s+2}\bigr] \\
  &\quad - \bigl[(s + 2)\, a_{n-1, s+1} + (2n - 4 - s)\, a_{n-1, s+2} + a_{n-1, s+3}\bigr].
  \end{aligned}$$
  We claim this equals
  $$s\, D_{n-1, s-1} + (2n - 1 - s)\, D_{n-1, s} + D_{n-1, s+1},$$
  where the term $s\, D_{n-1, s-1}$ enters only with coefficient $s = 0$ when $s = 0$ (so it vanishes identically at $s = 0$, and $a_{n-1, t} = 0$ for $t < 0$ or $t > n - 1$ makes every out-of-range term vanish unambiguously). Writing out the RHS:
  $$\begin{aligned}
  &s\bigl[2(n - s)\, a_{n-1, s-1} - (2n - 3 - s)\, a_{n-1, s} - a_{n-1, s+1}\bigr] \\
  &\quad + (2n - 1 - s)\bigl[2(n - 1 - s)\, a_{n-1, s} - (2n - 4 - s)\, a_{n-1, s+1} - a_{n-1, s+2}\bigr] \\
  &\quad + \bigl[2(n - 2 - s)\, a_{n-1, s+1} - (2n - 5 - s)\, a_{n-1, s+2} - a_{n-1, s+3}\bigr].
  \end{aligned}$$
  Comparing coefficients of $a_{n-1, s+k}$ for each $k \in \{-1, 0, 1, 2, 3\}$:
  - $k = -1$: LHS $= 2s(n - s)$; RHS $= 2s(n - s)$. Equal.
  - $k = 0$:
    - LHS $= (2n - 2 - s)\bigl[2(n - s) - (s + 1)\bigr] = (2n - 2 - s)(2n - 3s - 1) = 4n^2 - 8ns - 6n + 3s^2 + 7s + 2$;
    - RHS $= -s(2n - 3 - s) + 2(2n - 1 - s)(n - 1 - s) = (-2ns + 3s + s^2) + (4n^2 - 6ns - 6n + 2s^2 + 4s + 2) = 4n^2 - 8ns - 6n + 3s^2 + 7s + 2$. Equal.
  - $k = 1$:
    - LHS $= 2(n - s) - (2n - 2 - s)(2n - 3 - s) - (s + 2) = (2n - 2s - s - 2) - (4n^2 - 4ns - 10n + s^2 + 5s + 6) = -4n^2 + 4ns + 12n - s^2 - 8s - 8$;
    - RHS $= -s - (2n - 1 - s)(2n - 4 - s) + 2(n - 2 - s) = (2n - 3s - 4) - (4n^2 - 4ns - 10n + s^2 + 5s + 4) = -4n^2 + 4ns + 12n - s^2 - 8s - 8$. Equal.
  - $k = 2$:
    - LHS $= -(2n - 2 - s) - (2n - 4 - s) = -4n + 2s + 6$;
    - RHS $= -(2n - 1 - s) - (2n - 5 - s) = -4n + 2s + 6$. Equal.
  - $k = 3$:
    - LHS $= -1$; RHS $= -1$. Equal.

  By the induction hypothesis, $D_{n-1, s} = D_{n-1, s+1} = 0$, and for $s \ge 1$ also $D_{n-1, s-1} = 0$ (while for $s = 0$ the factor $s$ kills $s\, D_{n-1, -1}$). Hence $D_{n, s} = 0$. $\square$

### Step 3: Ratio Recursion and Sandwich Bound (Lemma 2)

For all $n \ge 2$, define
$$r_{n, s} := \frac{a_{n, s+1}}{a_{n, s}} = \frac{(s + 1) L_{n, s+1}}{L_{n, s}} > 0 \qquad (0 \le s \le n - 1),$$
and set $r_{n, n} := 0$. (Well-defined and strictly positive by Step 1.) Dividing $D_{n, s} = 0$ by $a_{n, s} > 0$ gives
$$2(n - s) = (2n - 2 - s)\, r_{n, s} + r_{n, s}\, r_{n, s+1},$$
and since $2n - 2 - s \ge n - 1 \ge 1 > 0$ and $r_{n, s+1} \ge 0$, we obtain
$$r_{n, s} = \frac{2(n - s)}{2n - 2 - s + r_{n, s+1}} \qquad (n \ge 2,\; 0 \le s \le n - 1). \tag{2}$$

**Lemma 2.** For all integers $n \ge 2$ and $0 \le s \le n - 1$,
$$\frac{2(n - s)}{2n - s} \le r_{n, s} \le \frac{2(n - s)}{2n - 2 - s}.$$

*Proof.* The upper bound follows immediately from (2) since $r_{n, s+1} \ge 0$ and $2n - 2 - s \ge n - 1 > 0$.

For the lower bound:
- If $s = n - 1$, then $r_{n, n} = 0$, so (2) gives $r_{n, n-1} = \frac{2}{n - 1} > \frac{2}{n + 1} = \frac{2(n - s)}{2n - s}$.
- If $0 \le s \le n - 2$, then $s + 1 \le n - 1$, so the upper bound at $s + 1$ gives
  $$r_{n, s+1} \le \frac{2(n - s - 1)}{2n - 3 - s} \le 2,$$
  because $2n - 3 - s \ge n - 1 > 0$ and $n - s - 1 \le 2n - 3 - s \iff n \ge 2$. Substituting $r_{n, s+1} \le 2$ into (2) gives
  $$r_{n, s} \ge \frac{2(n - s)}{2n - 2 - s + 2} = \frac{2(n - s)}{2n - s}. \qquad \square$$

### Step 4: Strict Decrease of $r_{n, s}$ and Proof of Conjecture 1

**Theorem.** For all $n \ge 4$ and $0 \le s \le n - 2$, we have $r_{n, s} > r_{n, s+1}$ (equivalently, $a_{n, s+1}^2 > a_{n, s} a_{n, s+2}$). Consequently, $L_{n, s}^2 > L_{n, s-1} L_{n, s+1}$ for all $n \ge 3$ and $1 \le s \le n - 1$, and $L_n(q)$ is log-concave for all $n \ge 0$.

*Proof.*
- **Small cases ($n = 0, 1, 2, 3$):**
  - $L_0(q) = 1$ and $L_1(q) = q$ are vacuously log-concave (no $s$ with $1 \le s \le n - 1$).
  - $L_2(q) = 1 + q + q^2$: $L_{2, 1}^2 = 1^2 = 1 \ge 1 \cdot 1 = L_{2, 0} L_{2, 2}$.
  - $L_3(q) = 5 + 6q + 3q^2 + q^3$: $6^2 = 36 > 15 = 5 \cdot 3$ and $3^2 = 9 > 6 = 6 \cdot 1$.

- **General case ($n \ge 4$, $0 \le s \le n - 2$):** Using (2) for both $r_{n, s}$ and $r_{n, s+1}$, clearing the strictly positive denominators $2n - 2 - s + r_{n, s+1}$ and $2n - 3 - s + r_{n, s+2}$, and dividing by $2$, the strict inequality $r_{n, s} > r_{n, s+1}$ is equivalent to
  $$(n - s)(2n - 3 - s + r_{n, s+2}) - (n - s - 1)(2n - 2 - s + r_{n, s+1}) > 0.$$
  Since $(n - s)(2n - 3 - s) - (n - s - 1)(2n - 2 - s) = (2n - 3 - s) - (n - s - 1) = n - 2$, this is equivalent to
  $$(n - 2) + (n - s)\, r_{n, s+2} - (n - s - 1)\, r_{n, s+1} > 0. \tag{3}$$
  - *Subcase $s = n - 2$:* Here $r_{n, n} = 0$ and $r_{n, n-1} = \frac{2}{n - 1}$, so the LHS of (3) is
    $$(n - 2) - \frac{2}{n - 1} \ge 2 - \frac{2}{3} = \frac{4}{3} > 0.$$
  - *Subcase $0 \le s \le n - 3$:* Set $m := n - s - 1 \ge 2$, so that $n - s = m + 1$, $2n - 2 - s = 2m + s$, and $2n - 3 - s = 2m + s - 1$ (all strictly positive). Since $s + 1, s + 2 \in \{1, \dots, n - 1\}$, Lemma 2 gives
    $$r_{n, s+2} \ge \frac{2(n - s - 2)}{2n - s - 2} = \frac{2(m - 1)}{2m + s} \qquad \text{and} \qquad r_{n, s+1} \le \frac{2(n - s - 1)}{2n - 3 - s} = \frac{2m}{2m + s - 1}.$$
    Substituting these bounds into the second and third terms of (3) yields
    $$\begin{aligned}
    (n - s)\, r_{n, s+2} - (n - s - 1)\, r_{n, s+1}
    &\ge \frac{2(m + 1)(m - 1)}{2m + s} - \frac{2m^2}{2m + s - 1} \\
    &= \frac{2(m^2 - 1)(2m + s - 1) - 2m^2(2m + s)}{(2m + s)(2m + s - 1)} \\
    &= -\frac{2(m^2 + 2m + s - 1)}{(2m + s)(2m + s - 1)}.
    \end{aligned}$$
    Now observe that for all $m \ge 2$ and $s \ge 0$,
    $$(2m + s)(2m + s - 1) - (m^2 + 2m + s - 1) = m(3m - 4) + s(4m + s - 2) + 1 > 0,$$
    since $3m - 4 \ge 2$ and $4m + s - 2 \ge 6$. Hence $\frac{2(m^2 + 2m + s - 1)}{(2m + s)(2m + s - 1)} < 2 \le n - 2$, so the LHS of (3) is strictly positive.

- **Deduction of Conjecture 1:** For every $n \ge 4$ and every $1 \le s \le n - 1$, applying $r_{n, s-1} > r_{n, s}$ yields
  $$\frac{s\, L_{n, s}}{L_{n, s-1}} > \frac{(s + 1)\, L_{n, s+1}}{L_{n, s}}.$$
  Multiplying by $L_{n, s-1} L_{n, s} > 0$ gives $s\, L_{n, s}^2 > (s + 1)\, L_{n, s-1} L_{n, s+1} > s\, L_{n, s-1} L_{n, s+1}$ (since $L_{n, s-1}, L_{n, s+1} > 0$). Dividing by $s \ge 1$ yields $L_{n, s}^2 > L_{n, s-1} L_{n, s+1}$. Combined with $n = 0, 1, 2, 3$, this proves Conjecture 1. $\square$

---

## 3. Remarks and Methodological Notes

- **Sharpness of the analytic bound in Subcase $0 \le s \le n - 3$:** The analytic lower-bound expression $(n - 2) - \frac{2(m^2 + 2m + s - 1)}{(2m + s)(2m + s - 1)}$ attains its minimum value $\frac{16}{15}$ at $(n, s) = (4, 0)$ (where $m = 3$: $2 - \frac{28}{30} = \frac{16}{15}$). By contrast, the true LHS of (3) at $(n, s) = (4, 0)$ is $\frac{676}{287}$, and its minimum over $4 \le n \le 160$ is $\frac{4}{3}$, attained at $(n, s) = (4, 2)$ in the $s = n - 2$ subcase.
- **Note on Table (2) (PDF p. 2):** Recomputing rows $n = 0, \dots, 8$ from equation (4) matches Table (2) everywhere except at $(n, s) = (8, 0)$, where the published table prints $72135$ instead of $721315$.
- **Scope and verification status:** Real-rootedness of $L_n(q)$ is not claimed or required for this proof. A companion pure-integer script [verify.py](verify.py) (SHA-256 prefix `6cb5e637`, `5022` AST nodes) independently checks finite-instance recurrences, algebraic identities, and rational bounds. The proof has not been formalized in a proof assistant (such as Lean 4) and has not undergone external peer review. Background references cited in the paper (Krasko and Omelchenko, 2017; OEIS `A079267`) were not re-proved in full here; Conjecture 1, Table (2), Theorem 2, and equation (4) were checked directly against the compiled published VoR PDF of `doi:10.23638/DMTCS-21-2-11`.
