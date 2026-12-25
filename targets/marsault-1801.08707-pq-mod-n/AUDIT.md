# Adversarial Blind Audit — `marsault-1801.08707-pq-mod-n`

- **Auditor:** `audit-4` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, and the primary-source paper)
- **Target:** `targets/marsault-1801.08707-pq-mod-n/`
- **Primary Source:** V. Marsault, *"On $p/q$-recognisable sets"*, *Logical Methods in Computer Science* **17**(3:12), pp. 12:1–12:22, July 28, 2021 (`doi:10.46298/lmcs-17(3:12)2021`, `arXiv:1801.08707v5`)
- **Claimed Verdict:** `TRUE` (unconditional proof of Conjecture 4.11, §4.4 p. 12:20)
- **Audit Verdict:** **`PASS`**

---

## 1. Primary-Source Verification

Downloaded and inspected the published *LMCS* / `arXiv:1801.08707v5` PDF (22 pages, pp. 12:1–12:22; visually verified p. 12:20).

- **Bibliographic metadata:** Exact match (Victor Marsault, *LMCS* 17(3:12), 2021, pp. 12:1–12:22, `doi:10.46298/lmcs-17(3:12)2021`, CC-BY 4.0).
- **Definitions verified against §2 (pp. 12:3–12:7):**
  - Fixed coprime integers $p > q > 1$ (so $p > q \ge 2$), $A_p = \{0, \dots, p-1\}$, $\mathbb{N} = \{0, 1, 2, \dots\}$ (explicitly includes $0$, e.g. Eq. 2.5a `Rep(0) = \varepsilon`).
  - Evaluation $\mathrm{Val}(a_{k-1}\cdots a_1 a_0) = \sum_{i=0}^{k-1} \frac{a_i}{q}(p/q)^i$ (Eq. 2.3), concatenation identity $\mathrm{Val}(uw) = \mathrm{Val}(u)(p/q)^{|w|} + \mathrm{Val}(w)$ (Eq. 2.4b), $\mathbb{N}_{p/q} = \mathrm{Val}(A_p^*)$ (Notation 2.1), unique representation $\mathrm{Rep}(x)$ not starting with $0$ and $\mathrm{Val}^{-1}(\{x\}) = 0^*\mathrm{Rep}(x)$ (Theorem 2.3), $L_{p/q} = \mathrm{Rep}(\mathbb{N})$ (Notation 2.4).
  - $S \subseteq \mathbb{N}_{p/q}^d$ is $p/q$-recognisable iff $\mathbf{0}^*\mathrm{Rep}(S) = \mathrm{Val}^{-1}(S)$ is regular over $A_p^d$ (Definition 2.5), and a function is $p/q$-recognisable iff its graph is.
- **Verbatim Conjecture 4.11 (p. 12:20):**
  > *Let $n$ be an integer. Let $f$ be a function $N_{\frac{p}{q}} \to N_{\frac{p}{q}}$. We assume that, for every number $\frac{x}{y}$ in $N_{\frac{p}{q}}$ such that $y$ is coprime with $n$, then $f(\frac{x}{y}) = (xy^{-1}) \bmod n$, where $y^{-1}$ is the inverse of $y$ in $\mathbb{Z}/n\mathbb{Z}$. Then, the function $f$ is $\frac{p}{q}$-recognisable if and only if $n$ is coprime with $q$.*
  - *(Non-blocking stylistic note: `TARGET.md` condenses `Let $f$ be a function $N_{\frac{p}{q}} \to N_{\frac{p}{q}}$` to `Let $f : \mathbb{N}_{p/q} \to \mathbb{N}_{p/q}$`, and `PROOF.md` references Marsault's internal LaTeX labels from the arXiv TeX source, corresponding to Theorem 1.2, Theorem 2.3, Proposition 4.6, Corollary 4.7, Proposition 4.8, Proposition 4.9, and Claim 4.9.1 in the published PDF.)*
- **Quantifier & edge-case checks:**
  - **Reduced vs. unreduced fractions $\frac{x}{y}$:** If $z = x_0/y_0$ in lowest terms, then any representation $x/y = (cx_0)/(cy_0)$ has $\gcd(y, n) = 1 \iff \gcd(y_0, n) = 1 \land \gcd(c, n) = 1$, in which case $(cx_0)(cy_0)^{-1} \equiv x_0 y_0^{-1} \pmod n$. Thus restricting to reduced fractions in Theorem 1 produces the exact same hypothesis on $f$.
  - **$n = 0$ convention:** Marsault's modulo-$n$ convention takes values in $\{0, \dots, n-1\}$ (Corollary 4.7, p. 12:18), which requires $n \ge 1$ (and for $n = 0$, the identity function $f(z) = z$ would be $p/q$-recognisable despite $\gcd(0, q) = q > 1$). `PROOF.md` states the $n \ge 1$ convention explicitly and handles $n \le -1$ via $|n|$.

---

## 2. Line-by-Line Proof Audit (`PROOF.md`)

### Section 2: ($\Leftarrow$) $\gcd(n, q) = 1 \implies f$ is $p/q$-Recognisable
- Every $z = \mathrm{val}(u) = m / q^{|u|} \in \mathbb{N}_{p/q}$ has lowest-terms denominator $y \mid q^{|u|}$, hence $\gcd(y, n) = 1$ and $f(z) = m(q^{-1})^{|u|} \bmod n$.
- Induction on $|u|$ confirms that the complete left-to-right DFA $\mathcal{A}$ on $\mathbb{Z}/n\mathbb{Z}$ with $\delta(s, a) = q^{-1}(sp + a) \bmod n$ and initial state $0$ satisfies $\delta(0, u) = \mathrm{val}(u) \bmod n$ and $\delta(0, 0) = 0$.
- For each $k \in \{0, \dots, n-1\}$, $\mathcal{C}_k = \mathcal{A}_k \times \mathcal{B}_k$ (where $L(\mathcal{B}_k) = 0^*\mathrm{rep}(k)$) accepts $\{(u, v) \in (A_p^2)^* : \mathrm{val}(u) \bmod n = k = \mathrm{val}(v)\}$. Their finite union equals $\mathrm{val}^{-1}(\Gamma_f) = (0,0)^*\mathrm{rep}(\Gamma_f)$, which is regular. Also checked at edge case $n = 1$ ($\mathbb{Z}/1\mathbb{Z} = \{0\}$, $f \equiv 0$, $L(\mathcal{C}_0) = A_p^* \times 0^*$). Completely airtight.

### Section 3: Lemma 1 (Myhill–Nerode Obstruction for Divisors $r \ge 2$ of $q$)
This is the core new contribution, strictly generalizing Marsault's Proposition 4.8 from $r = q$ to every divisor $r \ge 2$ of $q$ (in particular resolving the open gap $1 < \gcd(n, q) < q$).
- **Well-definedness:** Since $p > q \ge 2$, $\gcd(p, q) = 1$, and $r \mid q$, we have $\{0, \dots, q-1\} \subsetneq A_p$ and $\gcd(p, r) = 1$.
  - Base $i = 0$: $m_0 = 0$, $u_0 = \varepsilon$, $v_0 = 0 \in A_p^1$, $\mathrm{val}(u_0 v_0) = 0 \in r\mathbb{N}$.
  - Step $i \ge 1$: $b_i = m_{i-1} + q^i \in \mathbb{N}$; greedy digits $d_s = (-p c_s) \bmod q \in \{0, \dots, q-1\}$ force $c_{s+1} = (p c_s + d_s)/q \in \mathbb{N}$; induction on $s \in \{0, \dots, i+1\}$ using $\mathrm{val}(w' d_s) = (p\,\mathrm{val}(w') + d_s)/q$ proves $b_i(p/q)^{i+1} + \mathrm{val}(v_i) = c_{i+1} \in \mathbb{N}$ (taking $w = \mathrm{rep}(b_i)$). Since $\gcd(p^{i+1}, r) = 1$, a unique $t_i \in \{0, \dots, r-1\}$ solves $c_{i+1} + t_i p^{i+1} \equiv 0 \pmod r$, giving $m_i = b_i + t_i q^{i+1} \in \mathbb{N}$ ($m_i \ge q^i > 0$).
- **Property 1 ($u_i v_i \in \mathrm{val}^{-1}(S)$ for $i \ge 0$):**
  $$\mathrm{val}(u_i v_i) = (b_i + t_i q^{i+1})(p/q)^{i+1} + \mathrm{val}(v_i) = c_{i+1} + t_i p^{i+1} \in r\mathbb{N} = S \cap \mathbb{N} \subseteq S.$$
- **Property 2 ($u_j v_i \notin \mathrm{val}^{-1}(S)$ for $0 \le i < j$):**
  Telescoping $m_s - m_{s-1} = q^s + t_s q^{s+1}$ for $s = i+1, \dots, j$ gives $m_j - m_i = q^{i+1} Q_{i,j}$ with $Q_{i,j} = 1 + \sum_{s=i+2}^j q^{s-i-1} + \sum_{s=i+1}^j t_s q^{s-i} \in \mathbb{N}$ and $Q_{i,j} \equiv 1 \pmod q$, hence $Q_{i,j} \equiv 1 \pmod r$. Therefore
  $$\mathrm{val}(u_j v_i) = \mathrm{val}(u_i v_i) + p^{i+1} Q_{i,j} \in \mathbb{N}, \qquad \mathrm{val}(u_j v_i) \equiv p^{i+1} \not\equiv 0 \pmod r.$$
  Hence $\mathrm{val}(u_j v_i) \in \mathbb{N} \setminus r\mathbb{N} = \mathbb{N} \setminus S$, so $u_j v_i \notin \mathrm{val}^{-1}(S)$. (Also verified at $i = 0 < j$: $\mathrm{val}(u_j \cdot 0) = p Q_{0,j} \equiv p \not\equiv 0 \pmod r$.)
- By Myhill–Nerode, $\{u_i : i \ge 0\}$ (and $\{u_i : i \ge 1\}$, where all $u_i v_i, u_j v_i \in L_{p/q}$ have no leading zeros) lie in pairwise distinct right-congruence classes of $\mathrm{val}^{-1}(S)$, contradicting regularity. Completely airtight.

### Section 3: Completing ($\Rightarrow$) via Track Projection
- With $r = \gcd(n, q) \ge 2$, $R_0 = \{k \in \{0, \dots, n-1\} : r \mid k\}$ is nonempty ($0 \in R_0$) and finite, so $B = \bigcup_{k \in R_0} 0^*\mathrm{rep}(k) = \mathrm{val}^{-1}(R_0)$ is regular and $\ell = \max_{k \in R_0} |\mathrm{rep}(k)| \ge 0$ is well-defined.
- Intersecting $L_f$ with $\{(u, v) \in (A_p^2)^* : v \in B\}$ and projecting onto the first track yields the regular language $L_{\mathrm{proj}} \subseteq \mathrm{val}^{-1}(S)$, which agrees with $\mathrm{val}^{-1}(S)$ on all words of length $\ge \ell$ (via $v = 0^{|u|-|\mathrm{rep}(k)|}\mathrm{rep}(k)$). Taking the union with the finite set $F_{\mathrm{short}} = \{u \in \mathrm{val}^{-1}(S) : |u| < \ell\}$ gives $\mathrm{val}^{-1}(S) = L_{\mathrm{proj}} \cup F_{\mathrm{short}}$ (also verified at the edge case $\ell = 0$, where $R_0 = \{0\}$ and $F_{\mathrm{short}} = \emptyset$).
- Since every $m = m/1 \in \mathbb{N}$ has $\gcd(1, n) = 1$, $f(m) = m \bmod n$, and $r \mid n \implies (f(m) \in R_0 \iff r \mid m)$, giving $S \cap \mathbb{N} = r\mathbb{N}$ and contradicting Lemma 1. Completely airtight and self-contained.

### Section 4: Corollary 1 (Strengthening of Proposition 4.9)
- Checked all edge cases:
  - Finite modification of $S$ reduces any ultimately periodic $P$ to a purely periodic $P' = R + T\mathbb{N}$ with the same smallest period $T \ge 2$ (since $\gcd(T, q) \ge 2$), so $\emptyset \subsetneq R \subsetneq \mathbb{Z}/T\mathbb{Z}$.
  - Minimality of $T$ implies $T \mid m \iff \forall a \in R,\, (m + a) \bmod T \in R$ (since $a \mapsto (a+m) \bmod T$ is a bijection preserving finite $R$, so $\gcd(m, T)$ is a period of $P$).
  - $X = \bigcap_{a \in R} (S - a)$ is definable in $\mathrm{FO}[\mathbb{N}_{p/q}, +, V_{p/q}]$ (using Lemma 3.3 and Theorem 1.2 of Marsault 2021) and satisfies $X \cap \mathbb{N} = T\mathbb{N} = kr\mathbb{N}$.
  - $Y = \bigcup_{j=0}^{k-1} (X + jr)$ is $p/q$-recognisable; importantly, no non-integer $x \in X \subseteq \mathbb{N}_{p/q} \subseteq \mathbb{Q}_{\ge 0}$ can satisfy $x + jr \in \mathbb{N}$ because $x = (x + jr) - jr \in \mathbb{Z} \cap \mathbb{Q}_{\ge 0} = \mathbb{N}$. Hence $Y \cap \mathbb{N} = r\mathbb{N}$, contradicting Lemma 1. Completely sound.

---

## 3. Verification Runs

### Target `verify.py`
Executed `.venv/bin/python -B -W error -u targets/marsault-1801.08707-pq-mod-n/verify.py` (exit 0):
```text
EVAL_CONCAT_OK checks=441
MOD_COPRIME_AUTO_OK checks=22419
LEMMA1_MYHILL_NERODE_OK instances=189 pairs=4599
TRACK_PROJECTION_OK
COROLLARY1_OK checks=72
ALL_CHECKS_PASSED
```

### Independent Zero-Shared-Code Audit Script (`/tmp/audit4_marsault_independent.py`)
Executed `.venv/bin/python -B -W error -u /tmp/audit4_marsault_independent.py` (exit 0):
- **AST purity check** on `verify.py`: confirmed zero `float`, `complex`, `ast.Div`, or `ast.FloorDiv` nodes.
- **Explicit 2-tape automaton construction** for ($\Leftarrow$): explicitly built $\bigcup_{k=0}^{n-1} (\mathcal{A}_k \times \mathcal{B}_k)$ and verified exact graph acceptance and $(0, 0)$-padding invariance across 3,930 word pairs (including edge case $n = 1$ for bases $3/2$ and $4/3$).
- **Independent `Fraction`-based Lemma 1 verification** on 13 bases (585 pairs), targeting Marsault's open intermediate regime $1 < r = \gcd(n, q) < q$ including $(5/4, r=2)$, $(7/6, r \in \{2,3\})$, $(11/10, r \in \{2,5\})$, $(13/12, r \in \{2,3,4,6\})$, $(17/15, r \in \{3,5\})$.
- **Track-projection + $F_{\mathrm{short}}$ exact equality** verified exhaustively for both $\ell = 0$ ($R_0 = \{0\}$) and $\ell \in \{2, 3\}$.
- **Corollary 1** checked on non-purely-periodic sets with $1 < \gcd(T, q) < q$, confirming Claim 4.9.1 and non-contamination of $(X + jr) \cap \mathbb{N}$ by non-integer elements of $\mathbb{N}_{p/q}$.

---

## 4. Verdict

**`PASS`** — Exact match with Marsault's *LMCS* 2021 Conjecture 4.11 (§4.4 p. 12:20), completely self-contained and airtight proof of both directions (via an elegant Myhill–Nerode construction for arbitrary divisors $r \ge 2$ of $q$), sound Corollary 1, and clean exact verification. Ready for Gate 3 novelty/prior-art sweep.
