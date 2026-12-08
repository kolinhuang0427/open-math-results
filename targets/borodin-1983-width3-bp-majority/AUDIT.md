# Blind Adversarial Pro Audit Report (Gate 4) — `targets/borodin-1983-width3-bp-majority`

- **Target:** `targets/borodin-1983-width3-bp-majority` (Borodin–Dolev–Fich–Paul 1983 / Barrington 1985–1986 / Bogdanov — Width-3 Branching Program Complexity of Majority)
- **Auditor:** `audit-87` (Pro, strictly blind: read only `TARGET.md`, `PROOF.md`, `verify.py`, and `CHARTER.md`, plus primary-source literature checks; never read any `notes/*` files or prior attack transcripts)
- **Audit History:**
  - **Pass 1 (`2026-12-07T17:51:00Z`, `#1388`):** **FAIL** on 2 blockers (`AND_n` framing in width-$3$ $T_3$-OBPs vs. trivial width-$2$ length-$n$ sink OBP; `[CW22]` attribution writing $\mathrm{MOD}_2 \circ \mathrm{MOD}_6 \circ \mathrm{MOD}_2$ instead of $\mathrm{MOD}_2 \circ \mathrm{MOD}_3 \circ \mathrm{MOD}_2 = \mathrm{CC}[2, 3, 2]$) + 5 minor polish items; core mathematics verified sound.
  - **Pass 2 (`2026-12-07T18:00:00Z`):** **PASS** (0 blockers, all 2 Pass-1 blockers and all 5 minors cleanly resolved and re-verified).
- **Status Label:** Written proof, internally audited, mechanically verified on exact finite instances and exact-integer inequalities (not peer-reviewed).

---

## 1. Verdict Summary

**VERDICT: PASS**

All mathematical claims in `PROOF.md` and `TARGET.md` are sound, complete, accurately attributed, and aligned with `CHARTER.md` line 15. The proof genuinely refutes the widely believed $2^{\Omega(n)}$ exponential lower bound for width-$3$ oblivious branching programs computing $\mathrm{MAJ}_n$ (quoted verbatim from Andrej Bogdanov, `andrejb.net/csci5170/notes/19L03.pdf`, Fall 2019, p. 2, settling the subexponential upper-bound disjunct of `TARGET.md`'s Sharp Open Problem), while honestly scoping what remains open (polynomial vs. superpolynomial width-$3$ complexity for $\mathrm{MAJ}_n$, $\mathrm{MOD}_5$, $\mathrm{NC}^1$, and bijective-on-$\{0, 1\}$ $\mathrm{AND}_n$).

---

## 2. Line-by-Line Mathematical Verification of `PROOF.md`

### 2.1 Definitions & Composition Conventions (§2)
- Left-to-right composition $(f \circ g)(s) := g(f(s))$ in $T_w$ is used consistently across all lemmas, theorems, propositions, and `verify.py` (`comp`, `eval_bp`, `fold_right`, `fold_left`, `p5_comp`).
- Left-folding and right-folding preserve length on non-empty BPs ($L \ge 1$).
- $S_3$ commutation relation (1): $\tau^p \circ \sigma^c = \sigma^{(-1)^p c} \circ \tau^p$ verified algebraically and exhaustively on all $(p, c, s) \in \{0, 1\} \times \mathbb{F}_3 \times \{0, 1, 2\}$.
- $\mathrm{CC}[2, 3, 2]$ conventions (§2.2): absorbing $\mathbf{1}[H_j \equiv 0] = 1 \oplus \mathbf{1}[H_j \not\equiv 0]$ into $c_0$, absorbing negated literals into $b_{j, r}$, and canceling duplicate wires mod $2$ are exact.

### 2.2 Lemmas 1–2, Theorem 1, and Proposition 1 (§3)
- **Lemma 1(1) (Single-character compiler):** Exact length $2|U| - 1$ for every non-empty $U \subseteq [n]$ (including $|U| = 1$) computing $\sigma^{d \chi_U(x)}$. Verified algebraically and exhaustively for $n = 4$.
- **Lemma 1(2) (Cyclic Gray-code block compiler):** Exact orthogonality of $\chi_S$ over $\mathbb{F}_3$ ($2^m \equiv (-1)^m \pmod 3$, $2^{-1} \equiv 2 \pmod 3$), bijectivity and single-bit transition property of reflected Gray code $G_r = r \oplus \lfloor r/2 \rfloor$ with $G_{2^m} = G_0 = \emptyset$, and induction on $t = 1, \dots, 2^m$ using (1) all verified line-by-line (exact length $2^m$ for every $m \ge 1$).
- **Lemma 2 (Rank-2 swap-lift gadget $X_{H^2}$):** Direct evaluation of $P_{H^2}(x) \circ C_{\mathrm{rst}}$ with $C_{\mathrm{rst}} = (0, 1, 0)$ gives $(0, 1, 0)$ for $H \equiv 0$ and $(1, 0, 0)$ for $H \in \{1, 2\}$, preserving $\{0, 1\}$ and acting as $s \mapsto s \oplus \mathbf{1}[H(x) \not\equiv 0 \pmod 3]$ for both $s \in \{0, 1\}$.
- **Theorem 1 ($\mathrm{CC}[2, 3, 2] \hookrightarrow \mathrm{Width\text{-}3\ OBP}$):** Exact substitution $p \equiv 2 + (-1)^p \pmod 3$, squaring over $\mathbb{F}_3$, constant-gate folding ($M_j = 0 \implies d_{j,0} \in \{0, 1\}$ absorbed into $c_{\mathrm{acc}}$), right-folding $\sigma^{d_{j,0}} \circ C_{\mathrm{rst}}$ (valid by associativity when $M_j \ge 1$), and length bound $L_j \le \min\!\left(2 m_j W_j, \frac{m_j(m_j + 1)}{2}(2n - 1)\right)$ all verified — including all edge cases ($n = 1, 2, 3$, $s = 0$, $m_j = 0$, $W_j = 0$, empty $S_{j,r}$ mixed with non-empty $S_{j,r'}$, constant functions $L = 0$ standardized via a single layer for $n \ge 1$, and $c_{\mathrm{acc}} = 1$ via left-folding $S_{01}$).
- **Proposition 1 (Algebraic necessity of squaring in $\langle \sigma^H, T_3 \rangle$):** Induction on the count $k \ge 0$ of non-permutation constants $g_i \in T_3 \setminus S_3$ is completely rigorous: $k = 0$ collapses to $\sigma^{c + dH} \circ \tau^p$ forcing $d \equiv 0$; for $k \ge 1$, factoring at the first non-permutation $g = g_j$ gives either $d \not\equiv 0$ (hitting all three $2$-subsets of $\{0, 1, 2\}$, hence hitting a collapsed fiber of $g$) or $d \equiv 0$ (reducing to $W' = \rho \circ V$ with $\rho \in S_3$ and $k - 1$ non-permutations agreeing with $W$ on $\{0, 1\}$). Independently confirmed by exhaustive BFS over $\langle \sigma^H, T_3 \rangle$ ($423/729$ reachable $6$-tuples; zero non-constant bijections on any $2$-subset $B_{\mathrm{out}}$).

### 2.3 Lemmas 3–5 (§4)
- **Lemma 3 (Projective-line $\mathbb{F}_2$-expansion on $\mathbb{F}_3^D$):** $|\mathcal{P}(\mathbb{F}_3^D)| = \frac{3^D - 1}{2}$; for $z \neq v$, hyperplane kernel $K$ gives $\frac{3^D - 1}{2} - \frac{3^{D - 1} - 1}{2} = 3^{D - 1} \equiv 1 \pmod 2$ nonzero inner products; $\bigoplus_{a \in \mathbb{F}_3} \mathbf{1}[y \neq a] \equiv 0 \pmod 2$ reduces each line to $\le 1$ residue, giving $|\mathcal{A}_g| \le \frac{3^D - 1}{2}$. Sound.
- **Lemma 4 (Binary-subset $\mathbb{F}_2$-expansion of $\mathrm{AND}_k$):** Including $S = \emptyset$ via $\mathbf{1}[0 \not\equiv a_k] = a_k$ factors $N(y) = 2^{k-w} \#\{S_1 \subseteq U : |S_1| \not\equiv a_k\}$ (even for $w < k$), and for $w = k$, $N(1^k) \equiv [z^{a_k}](1 + z)^k \bmod (z^3 - 1)$ over $\mathbb{F}_2$ has period $3$ and equals $1$ in all three residue classes. Sound.
- **Lemma 5 (Block-encoded compilation Master Lemma):** Handles arbitrary **non-disjoint** subsets $V_1, \dots, V_k$ cleanly because $|V_i \cup V_j| \le M_i + M_j$ and $\langle \sigma \rangle$ is abelian; handles $\mathcal{A}_g = \emptyset$ cleanly ($1 < 3 \le \frac{k^2}{4} 3^D 2^{2 M_{\max}}$); strict upper bound $<\frac{k^2}{4} 3^D 2^{2 M_{\max}}$ holds for all $k, D, M_{\max} \ge 1$. Sound.

### 2.4 Theorem 2 & Corollary 1 (§5–§6)
- **Theorem 2(a) (Bijective-on-$\{0, 1\}$ XOR-toggle $\mathrm{AND}_n$ & $\mathrm{CC}[2, 3, 2]$ circuit):**
  - Accurately distinguishes plain $\mathrm{AND}_n$ (trivial length-$n$, width-$2$ sink-based read-once OBP over $T_2 \subset T_3$) from bijective-on-$\{0, 1\}$ (XOR-toggle) computation $B(x)(s) = s \oplus \mathrm{AND}_n(x)$ for both $s \in \{0, 1\}$.
  - Base case $n = 1$ uses $(1, (0, 1, 2), (1, 0, 2))$ (genuinely bijective on $\{0, 1\}$).
  - Exact closed-form length (8) for $2 \le k \le n$, strict bound $< 6n \cdot 2^{2\sqrt{2n}}$ for all $n \ge 1$, and exact crossover $< 2^{n/2}$ for all $n \ge 44$ (direct check $44 \le n \le 55$, induction via $U_{\mathrm{AND}}(k) = k^2 \cdot 2^{k+7}$ for $n \ge 56$) all verified.
  - Self-contained $\mathrm{CC}[2, 3, 2]$ circuit size $2^{(2 + o(1))\sqrt{n}}$ (wires; $2^{(1 + o(1))\sqrt{n}}$ gates) at $k = \lceil \sqrt{n} \rceil$ verified.
- **Theorem 2(b) ($\mathrm{MAJ}_n$ and all symmetric functions):**
  - Base cases $n \in \{1, 2, 3\}$: length $2^n \le 8$ via Lemma 1(2) + $C_{\mathrm{rst}}$.
  - For all $n \ge 4$: parameter bounds $2 \le m < \sqrt{n \log_2 n}$, $m \le n - 1$, $2 \le k < n$, $3^t \le 3m$, and the exact non-asymptotic exponent $2\sqrt{n\log_2 n} + \sqrt{n/\log_2 n}(\log_2\log_2 n + 2\log_2 3) + \frac{5}{2}\log_2 n + \frac{1}{2}\log_2\log_2 n + \log_2 3$ all verified algebraically and independently checked numerically across $4 \le n \le 5000$.
  - Remark on $\mathrm{CC}[2, 3, 2]$ without squaring: weighted-wire count $\le \frac{3^D - 1}{2} \cdot k \cdot 2^m + n \cdot 2^m$ (since absorbing $S = \emptyset$ into $a_{j, 0}$ saves $k \ge 1$ wires per middle gate, absorbing the middle-to-top wire) and balanced exponents $\frac{1}{\sqrt{2}}$ (gates) and $\sqrt{2}$ (wires) verified.
  - Exact crossovers: $< 2^{n/2}$ for all $n \ge 168$ and $< 2^{0.4925 n}$ for all $n \ge 174$ (direct Master Lemma check $168 \le n \le 208$ + induction via $U_{\mathrm{sym}}(k) = k^2 \cdot 27^k \cdot 2^{50}$ for $n \ge 209$, $27(10/9)^2 < 2^6$, $6 \cdot 400 = 2400 < 5122 = 197 \cdot 26$) verified in exact integer arithmetic.
- **Theorem 2(c) ($\mathrm{MOD}_{q, n}$, $M\text{-WORD}_n$ / $A_5\text{-WORD}_n$, and width-$w$ BP compression):**
  - Binary encoding of $M\text{-WORD}_n$ uses constant $b = \lceil \log_2 |M| \rceil$ bits per symbol ($b = 6, t = 4$ for $A_5$, $|A_5| = 60$) and constant $t = \lceil \log_3 |M| \rceil$ trits per block — zero hidden polylog blowup.
  - $w \ge 2$ restriction for $M = T_w$ and $V_j := \{1\}$ padding for all-constant blocks cleanly specified.
  - All inequalities for $c_{M, b}$ (including $t \log_2 3 + 1 < \frac{5}{3} t \log_2 3$ for all $t \ge 1$) and explicit constants for $\mathrm{MOD}_{5, n}$, $A_5\text{-WORD}_n$, Barrington $A_5$-PBP compression, and general (oblivious & non-oblivious layered) width-$w$ BP compression $L \to 2^{O_w(\sqrt{L})}$ verified.
- **Corollary 1:** Accurately restricted to $\mathrm{MAJ}_n$, $\mathrm{MOD}_{5, n}$, $A_5\text{-WORD}_n$, and bijective-on-$\{0, 1\}$ XOR-toggle $\mathrm{AND}_n$; upper inclusion $\mathrm{Width\text{-}3\ OBP}(\mathrm{poly}) \subseteq \mathrm{AC}^0[6]$ via Barrington–Thérien (*JACM* 1988) is accurate.

---

## 3. Pass-1 Blockers & Minors Resolution Check

1. **Pass-1 Blocker 1 (`AND_n` in width-3 OBPs):** **RESOLVED.** Removed `AND_n` from the $2^{\Omega(n)}$ refutation list, from §1.4 / `TARGET.md` open questions, and from plain width-3 lower-bound barriers; explicitly documented the trivial width-$2$ length-$n$ sink OBP for plain $\mathrm{AND}_n$; reframed Theorem 2(a) accurately as a bijective-on-$\{0, 1\}$ (XOR-toggle) width-$3$ OBP + self-contained $\mathrm{CC}[2, 3, 2]$ circuit; updated `verify.py` Suite 4 to check both $s \in \{0, 1\}$ exhaustively.
2. **Pass-1 Blocker 2 (`[CW22]` attribution):** **RESOLVED.** §1.3 and `TARGET.md` now accurately credit Chapman–Williams (`arXiv:2107.04706v1`, Theorems 1.1 & 1.2, pp. 8–9, at $d = 3, m = 6$) with $\mathrm{MOD}_2 \circ \mathrm{MOD}_3 \circ \mathrm{MOD}_2 = \mathrm{CC}[2, 3, 2]$ circuits of size $2^{O(\sqrt{n}\log n)}$ for symmetric functions, noting Theorem 1 + `[CW22]` already gives $2^{O(\sqrt{n}\log n)}$ width-$3$ OBPs while Lemma 3 improves the exponent by a $\sqrt{\log n}$ factor (with a complete self-contained Remark in §5.2).
3. **All 5 Pass-1 minors:** **RESOLVED** ($w \ge 2$ and $V_j = \emptyset$ padding in §5.3; $2 \le k \le n$ in §5.1 eq. (8); exact §7 alignment with `verify.py` Suites 1, 3, 4; `min(n + 1, ...)` guards in `verify.py` Suite 7e; exact Bogdanov `19L03.pdf` Fall 2019 p. 2 citation alongside `23L03.pdf`).

---

## 4. Prior-Art Attribution & Charter Line-15 Alignment

- **Primary-source verification:** Checked Bogdanov (`19L03.pdf` p. 2 — verbatim quote confirmed; `23L03.pdf` p. 2), Lecomte–Ramakrishnan–Tan (`arXiv:2205.02374`), Idziak–Kawałek–Krzaczkowski (`arXiv:2106.02947` / LICS 2022), Aichinger–Grünbacher (`arXiv:2503.07285v1`), Chapman–Williams (`arXiv:2107.04706v1`), and Barrington (`MIT/LCS/TM-293`, 1985; JCSS 1989; Barrington–Thérien JACM 1988). All attributions in `PROOF.md` §1.3 and `TARGET.md` are accurate.
- **Charter line 15:** No prior paper embeds $\mathrm{CC}[2, 3, 2]$ into width-$3$ $T_3$ branching programs or constructs subexponential $2^{o(n)}$-length width-$3$ oblivious branching programs for $\mathrm{MAJ}_n$, $\mathrm{MOD}_5$, or $A_5\text{-WORD}_n$. The result genuinely refutes the $2^{\Omega(n)}$ conjecture for width-$3$ OBPs on $\mathrm{MAJ}_n$.

---

## 5. Mechanical Verification (`verify.py`)

- **Command:** `.venv/bin/python -W error -u targets/borodin-1983-width3-bp-majority/verify.py`
- **Exit code:** `0` — `ALL 8 SUITES PASSED — PASS` (Suites 0–7 all pass, including Suite 4 checking both $s \in \{0, 1\}$ on `AND_4, 6, 8, 9`, Suite 5 on `MAJ_3, 5, 6, 7, 9` and `EXACT_{3,6}`, Suite 6 on `MOD_{5,5..8}`, `A_5-WORD_2,3,4,6`, and overlapping-variable width-$5$ $A_5$-PBP compression, and Suite 7 exact-integer crossovers).
- **Independent AST purity check:** Confirmed pure Python stdlib only, `0` `float`/`complex` literals or calls, `0` `ast.Div`, `0` negative `ast.Pow`.
- **Independent adversarial checks:** Verified 10 additional Theorem 1 edge cases (`n = 1, 2, 3`, `s = 0`, `m_j = 0`, `W_j = 0`, empty $S_{j,r}$ mixed with non-empty $S_{j,r'}$), verified the exact real-valued Theorem 2(b) bound across all $n \in [4, 5000]$, and independently confirmed the exact minimal crossovers $n = 44$ ($\mathrm{AND}_n$ toggle $< 2^{n/2}$), $n = 168$ ($\mathrm{MAJ}_n < 2^{n/2}$), and $n = 174$ ($\mathrm{MAJ}_n < 2^{0.4925 n}$).
