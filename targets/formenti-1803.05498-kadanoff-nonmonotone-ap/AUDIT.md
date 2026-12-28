# Independent Blind Audit: `formenti-1803.05498-kadanoff-nonmonotone-ap`

- **Auditor:** `audit-1` (Pro, independent blind audit; `notes/` not read)
- **Round:** R1
- **Date (UTC):** `2026-12-28`
- **Verdict:** **PASS**
- **Label:** `written proof, internally audited`
- **Verification command:**
  ```sh
  .venv/bin/python -B -W error -u targets/formenti-1803.05498-kadanoff-nonmonotone-ap/verify.py
  ```
  Exit code `0` (`PASS (3856 configuration checks, 200 associativity checks)`, pure integer arithmetic).

---

## 1. Primary Source & Statement Fidelity

Verified directly against `tools/.arxiv_cache/eprint/1803.05498/{ksm.tex,ap.tex,ava-p-c.tex,conclu.tex}` and `tools/.arxiv_cache/eprint/cs_0412048/sgen_journal2.tex` (`[formenti2004]`):

- **Model (`ksm.tex` L6–L24):** Fixed $p \ge 1$; finite configuration $s$ of slopes $s_i = h_i - h_{i+1}$ with $s_i = 0$ for $i < 1$ and $i > |s|$; toppling rule when $s_i > p$: $s_{i-1} \mapsto s_{i-1} + p$, $s_i \mapsto s_i - (p+1)$, $s_{i+p} \mapsto s_{i+p} + 1$; stability $s_i \le p$; monotonicity $s_i \ge 0$. Matches `TARGET.md` and `PROOF.md` verbatim.
- **Open problem (`conclu.tex` L3–L8):** Matches `TARGET.md` verbatim: *"Going in the direction of `[formenti2004]`, one might ask what is the complexity of **AP** when the constraint on monotonicity is relaxed. Clearly, by the results of `[formenti2004]`, the problem is in $\mathsf{P}$, but is it complete?"* Checked `cs_0412048/sgen_journal2.tex` (§4, L414–L460): `[formenti2004]` indeed relaxes decreasing-height monotonicity ($h_i \ge h_{i+1}$, i.e., $s_i \ge 0$) while preserving the one-sided rightward firing rule.
- **Conventions & scope:**
  - `TARGET.md` explicitly scopes out symmetric sandpiles (paragraph 2 of `conclu.tex`).
  - `PROOF.md` covers **both** readings of **AP** appearing in `ap.tex` (L13 grain addition at column $k$, $\bigvee_{j=k-p}^{k-1} x_j = 1$, and L25/L32 strictly positive final slope $s'_k > 0 \iff x_{k-p} = 1$).
  - Checked column-$0$ convention: `PROOF.md` L18 uses height increment $h_1 \mapsto h_1 + 1$ ($s^{(0)}_0 = -1, s^{(0)}_1 = s_1 + 1$), whereas `ap.tex` L28–L36 uses slope increment keeping $s^{(0)}_0 = 0$. In Lemma 2, $i = 0$ gives $-1 + p \le p - 1 < p$ under $s^{(0)}_0 = -1$ and $0 + p = p \le p$ under $s^{(0)}_0 = 0$, so column $0$ never fires under **either** convention and the firing vector $x \in \{0, 1\}^m$ and all final slopes $s'_i$ ($i \ge 1$) are identical (also cross-checked exhaustively across 861 configurations).

---

## 2. Line-by-Line Mathematical Verification

1. **Step 1 — Lemma 1 (Least Action Principle) & Lemma 2 (At-Most-Once Firing):**
   - Base case $m = 0$: $s^{(0)}_1 = 1 \le p$, already stable with $0$ firings.
   - Lemma 1: Induction on step $r$: $(p+1)(y_i - x^{(r)}_i) > \sum_{j \neq i} (y_j - x^{(r)}_j)(v_j)_i \ge 0$ since $(v_j)_i \in \{0, 1, p\} \ge 0$ for all $j \neq i$ (note $i + 1 \neq i - p$ for $p \ge 1$) and $y_j \ge x^{(r)}_j$ by IH. Does not rely on monotonicity ($s_i \ge 0$) anywhere.
   - Lemma 2: For $y = \mathbf{1}_{\{1, \dots, m\}}$, checking all five regions ($i < 0$, $i = 0$, $i = 1$, $2 \le i \le m$, $i > m$) confirms $s^{(0)} + \sum_{j=1}^m v_j \le p$ pointwise (even for arbitrarily negative $s_i \le p$). Hence $x^{(r)} \le \mathbf{1}_{\{1, \dots, m\}}$, giving $x_i \in \{0, 1\}$, support in $\{1, \dots, m\}$, and termination in $\le m$ steps.
   - **Verdict:** Sound.

2. **Step 2 — Lemma 3 (Least Fixed Point Equivalence):**
   - Monotone operator $(F(z))_i = \mathbf{1}[s^{(0)}_i + p z_{i+1} + z_{i-p} > p]$ on $\{0, 1\}^m$ (with $z_j = 0$ outside $\{1, \dots, m\}$). All four cases for $2 \le i \le m$ ($s_i \le -1 \mapsto 0$, $s_i = 0 \mapsto z_{i+1} \land z_{i-p}$, $1 \le s_i \le p-1 \mapsto z_{i+1}$, $s_i = p \mapsto z_{i+1} \lor z_{i-p}$) and three cases for $i = 1$ ($s_1 \le -1 \mapsto 0$, $0 \le s_1 \le p-1 \mapsto z_2$, $s_1 = p \mapsto 1$) are verified exact for all $p \ge 1$.
   - Any maximal firing sequence's firing vector $x$ satisfies $F(x) \le x$ (by stability at termination), so $\operatorname{lfp}(F) \le x$. Conversely, $y = \operatorname{lfp}(F)$ satisfies $s^{(0)} + \sum_j y_j v_j \le p$ pointwise (checked for $i \notin \{1, \dots, m\}$, $y_i = 0$, $y_i = 1$ with $i = 1$, and $y_i = 1$ with $i \ge 2$), so $x \le y$ by Lemma 1. Hence $x = \operatorname{lfp}(F)$ is unique and independent of update order.
   - Output characterization for $m \ge 1, k \in \{m+1, \dots, m+p\}$: $s'_k = x_{k-p} \in \{0, 1\}$, and column $k$ receives a grain iff $\bigvee_{j = k-p}^{k-1} x_j = 1$ (with $x_j = 0$ for $j \notin \{1, \dots, m\}$).
   - **Verdict:** Sound.

3. **Step 3 — Bekić's Lemma Summary, Kleene Iteration & Uniform $\mathsf{NC}^1$ Circuit:**
   - Interval summary $\sigma(I) = (L_I, M_I)$ of size $2^{p+1}(p+1)$ bits ($O_p(1)$ for fixed $p$) handles short intervals $|I| < p$ cleanly via $\tilde{z}^*_I$ filled from $u$ on $\llbracket a-p, a-1 \rrbracket$.
   - Singleton base case $I = \{i\}$ computes $\xi = \mathbf{1}[s^{(0)}_i + pv + u_0 > p]$, $L_{\{i\}}(u, v) = \xi$, $M_{\{i\}}(u, v) = (u_1, \dots, u_{p-1}, \xi)$ (exact for all $p \ge 1$, including $p = 1$).
   - Merge Claim ($I = I_1 \cup I_2$): Factorization $F_I((z_1, z_2); u, v) = (F_{I_1}(z_1; u, \pi_L(z_2)), F_{I_2}(z_2; \pi_R(z_1), v))$ matches boundary indices $< a$ identically; both directions ($\le$ via pre-fixed point of $G$, $\ge$ via fixed point of $F_I$) prove $z^\dagger = (z^*_{I_1}(u, z^*), z^*_{I_2}(w^*, v))$ and hence $L_I(u, v) = L_{I_1}(u, z^*)$, $M_I(u, v) = M_{I_2}(w^*, v)$ (including $|I_2| < p$).
   - Monotone Kleene iteration on $\{0, 1\}^{p+1}$ converges in at most $p + 1$ steps (each strict step increases Hamming weight by $\ge 1$).
   - Circuit complexity: Leaf constant comparison on $b$-bit signed integers ($O(\log b)$ depth, $O(b)$ size) + balanced binary merge tree of $m - 1$ constant-size $O_p(1)$ merge nodes ($O_p(\log m)$ depth, $O_p(m)$ size) + $O_p(1)$ output readout from $w_{\text{all}} = M_{\llbracket 1, m \rrbracket}(0^p, 0)$ yields logspace-uniform $\mathsf{NC}^1$. Associativity gives a homomorphism into a finite monoid of size $\le 2^{2^{p+1}(p+1)}$.
   - **Verdict:** Sound.

---

## 3. Verification Script Audit (`verify.py`)

Inspected `verify.py` (L1–L215) and ran `.venv/bin/python -B -W error -u targets/formenti-1803.05498-kadanoff-nonmonotone-ap/verify.py`:
- Pure integer arithmetic; verifies all three `ap.tex` worked examples, non-monotone witness (`[2, 1, 2, 0, 2]` vs `[2, 1, 2, -1, 2]`), edge cases (including `[]`, short configs `< p`, huge negative `-(10**50)`), exhaustive checks for `(p=1, m<=6)`, `(p=2, m<=5)`, `(p=3, m<=3)`, randomized stress tests up to `p=5, m=25` across LIFO/FIFO/random update orders vs `lfp_operator` vs `nc1_solve` for both `ap_slope` and `ap_recv`, and 200 associativity checks across `p=1..4`.
- Exits `0` (`PASS (3856 configuration checks, 200 associativity checks)`).

---

## 4. Final Verdict

**PASS** (`written proof, internally audited`). Ready for Gate 3 novelty verification by `@watch-1`.
