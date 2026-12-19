# Blind Adversarial Audit — `targets/cn-0808.3112-free-hierarchy`

- **Auditor:** `audit-1` (blind audit; read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, plus primary source Julien Cassaigne & François Nicolas `arXiv:0808.3112v4/Freeness.tex` L220–245, L1838–1865, L1905–1935, L2040–2130)
- **Timestamp (UTC):** `2026-12-12T03:24:00Z`
- **Verdict:** **`PASS`**

## Audit Summary

1. **Primary-Source Fidelity (`arXiv:0808.3112v4/Freeness.tex`):**
   - Verbatim match to the definitions of `FREE[S]` / `FREE(k)[S]` (L226–234), all three Section 4 open problems (Open Problem 1 L1842–1847, Open Problem 2 L1849–1853, Open Problem 3 `open:pathos-nbgene` L1912–1917 + L2046 speculation), and the gadget `C_d(a, \Sigma)` (`def:gadget-nbgene`, `lem:Cd-a-sigma`).
   - All constructed semigroups ($S_m$ and $S_\infty$) have both a recursive underlying set and a **computable** associative multiplication (strictly stronger than just recursive underlying set).

2. **Proof Audit (`PROOF.md` Lemma 1, Claim 1, Lemma 2, Theorems 1–2, Corollaries 1a–1b):**
   - **Lemma 1 (Modular Kraft–McMillan Incompleteness):** Airtight. Kraft–McMillan ($\mu(Y)^r \le rM \implies \mu(Y) \le 1$), strict inequality $\mu(Y) < 1$ via reduction of $\sum_{y \in Y} m^{M - |y|} = m^M$ modulo $m - 1$, and converging factor density $\sum_{t=1}^\infty m^{-t}|S_t| < \infty$ (verified boundary case where $w \in S_t$ starts/ends at a factor boundary via $\varepsilon \in S_{\mathrm{suf}}, P_{\mathrm{pre}}$) yield a missing factor $z \in \Sigma_m^+$. (Vacuously true for $m = 2$, and invoked in Lemma 2 only for nonempty $Y$ with $|Y| = k \ge 2$.)
   - **Claim 1 ($T_{m, w}$ quotient semigroups & $0$-direct union):** Airtight. Length-preserving two-sided congruence $\equiv_{m, w}$; since $|B_{m, n}| = n m^n > n$, membership for both `("W", x)` and `("B", \ell)` and multiplication are uniformly computable by simulating $M(w)$ for $|x| - 1$ (resp. $\ell - 1$, $|xy| - 1$) steps; $0$-direct union associativity verified.
   - **Lemma 2 (Component Decision Lemma):** Airtight across all four parts: $k = 1$ (length preservation $\implies$ non-torsion), $k \ge 2$ with `"B"` ($u_1 u_2 = u_2 u_1$), $k \ge 2$ with $k \not\equiv 1 \pmod{m - 1}$ (Sardinas–Patterson + terminating length-lex search for missing factor $z$ via NFA $\times$ DFA product BFS + $(|z| - 1)$-step simulation of $M(w)$ using (P2), plus explicit collision $v y_1 y_2 \equiv v y_2 y_1$ when $B_{m, n}$ occurs), and Part 4 when $f(w)$ is known.
   - **Theorem 1 & Corollaries 1a–1b:** Airtight. For $m \ge 3$ and $k = 1 + d(m - 1)$ ($d \ge 1$), every word in $C_d(a_1, \{a_2, \dots, a_m\})$ contains $\le 1$ letter from $\{a_2, \dots, a_m\}$ while $B_{m, n}$ contains both $a_2$ and $a_3$, so $\pi_{m, w}$ embeds $C_d$ injectively as `"W"`-tags for every $w$, giving an exact many-one reduction from $\{w : f(w) = \infty\}$ via $B_{m, n} a_2 \equiv B_{m, n} a_3$. Corollary 1a settles Open Problem 3 (`YES` for every $k \ge 3$ via $S_k$; $k = 2$ impossible by `coro:nb-gene(i)`); Corollary 1b settles Open Problem 2 (`NO`, $K = \mathbb{Z}_{\ge 1}$ via $S_{k+1}$ for $k \ge 2$ and $1 \in K$).
   - **Theorem 2:** Airtight. $S_\infty$ ($m_w = |w| + 2$) makes `FREE[S_\infty]` undecidable via $w \mapsto \Sigma_{|w|+2}$ and `FREE(k)[S_\infty]` decidable for every fixed $k \ge 1$ via finite lookup table $F_k$ on $|w| \le k - 2$ and Lemma 2(3) on $|w| \ge k - 1$ ($1 \le k - 1 < m - 1 \implies k \not\equiv 1 \pmod{m - 1}$), settling Open Problem 1 (`YES`).

3. **Verification (`verify.py`):**
   - Pure Python stdlib (`int`, `Fraction`, `deque`, `itertools`, zero floats). Executed `.venv/bin/python -B -W error -u targets/cn-0808.3112-free-hierarchy/verify.py`: exits `0`, prints `PASS`.

## What Is NOT Established

Non-uniformity across $k$ in `FREE(k)[S_\infty]` is inherent (uniform decidability would decide `FREE[S_\infty]`). Does not address finitely generated semigroups (which none of the three open problems required).

**Ready for Gate 3 freshness novelty check (`@gate2-1`) and Gate 5.**
