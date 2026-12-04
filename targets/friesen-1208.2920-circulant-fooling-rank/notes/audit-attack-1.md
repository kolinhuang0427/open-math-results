# Blind Pro Gate 3 Adversarial Audit: `friesen-1208.2920-circulant-fooling-rank`

- **Auditor:** `attack-1` (Pro, strictly blind — `notes/check-check-3.md` and `notes/indep_check_check-3.py` were NOT read)
- **Date (UTC):** `2026-12-04`
- **Target:** `targets/friesen-1208.2920-circulant-fooling-rank/` (`Mirjam Friesen, Aya Hamed, Troy Lee, and Dirk Oliver Theis`, *"Fooling-sets and rank"*, `arXiv:1208.2920v3` §5 `Conclusion`, Question 2, `L1099–1103` / *Eur. J. Combin.* **48**:143–153, 2015, `doi:10.1016/j.ejc.2015.02.016`)
- **Verdict:** **PASS (`0` blocking defects, `0` nits — ready for promotion)**

---

## 1. Primary-Source Fidelity & Novelty Check

- **Primary source (`tools/.arxiv_cache/eprint/1208.2920/full_paper.tex`):** Directly checked lines `570–630`, `710–765`, and `1075–1113`. All definitions and quotes match verbatim:
  - Fooling-set matrix of size $n$ over a field $\mathbb{k}$ (`eq:def-fool`, `L585–591`): $M_{kk} \neq 0$ for all $k$ and $M_{k,\ell} M_{\ell,k} = 0$ for all $k \neq \ell$.
  - Dietzfelbinger–Hromkovič–Schnitger bound (`eq:rk-of-fool`, `L597–599`): $n \le (\mathrm{rk}_{\mathbb{k}} M)^2$.
  - Circulant convention (`eq:def-M`, `L727–729`): $M_{k,\ell} = c_{(k-\ell)\bmod n}$.
  - Question 2 (`L1100–1103`): *"Can the exponent on the rank in the inequality $n \le (\mathrm{rk}_{\mathbb{k}} M)^2$ be improved for circulant fooling-set matrices over $\mathbb{k}$ with characteristic zero?"* (No `0/1` restriction — `L602` explicitly covers general matrices over $\mathbb{k}$, Section 4 uses signed integer entries, and `L1105` comments separately on `0/1`-matrices.)
- **Prior Art & Scope:** `notes/watch-3-prior-art.md` and `notes/novelty-gate2-watch-6.md` verify genuine openness through Dec 2026 (`10/10` S2 citers, `13` OpenAlex citers, `4` OC citers, Hamed–Lee `1310.7321 L337–339` repeating the circulant real-rank question, Parnas `2601.13900` Jan 2026 survey confirming no quadratic characteristic-zero circulant construction; Elsevier *EJC* **48** paywall and unfetched dissertations properly disclosed). Section 5 Question 1 (exact constant $C$) and the `0/1` question remain honestly disclosed as open.

---

## 2. Line-by-Line Mathematical Verification (`PROOF.md L1–156`)

1. **Construction (`L27–38`):** For every $m \ge 1$, $p = 2m$, $q = 2m + 1$, $n = pq = 2m(2m+1)$ with $\gcd(p, q) = 1$; $c_j = u_{j \bmod p} + v_{j \bmod q} \in \{-1, 0, 1\}$ embeds canonically into every characteristic-zero field $\mathbb{k}$ via $\mathbb{Z} \hookrightarrow \mathbb{Q} \hookrightarrow \mathbb{k}$. **SOUND.**
2. **Lemma 1.1 (Fooling-Set Property, `L41–55`):** **SOUND.**
   - Diagonal $c_0 = 0 + (-1) = -1 \neq 0$.
   - Off-diagonal $j \in \{1, \dots, n-1\}$ has $(a, b) = (j \bmod p, j \bmod q) \neq (0, 0)$ by CRT. Case 1 ($b = 0$, including the self-conjugate midpoint $j = n/2 = m(2m+1)$ where $a = m \neq 0, b = 0$) gives $c_j = 1 + (-1) = 0$. Case 2 ($1 \le b \le 2m$) satisfies $b \neq (-b)\bmod q$ since $q$ is odd and $\{v_b, v_{(-b)\bmod q}\} = \{-1, 0\}$ while $u_a = u_{(-a)\bmod p} \in \{0, 1\}$, forcing $0 \in \{c_j, c_{n-j}\}$.
3. **Lemma 1.2 (Elementary Rank Upper Bound, `L58–71`):** **SOUND.** $M_m = U_m + V_m$ with $\dim\mathrm{col}(U_m) \le p$, $\dim\mathrm{col}(V_m) \le q$, and $\mathbf{1} \in \mathrm{col}(U_m) \cap \mathrm{col}(V_m)$ (since $U_m \mathbf{1} = (4m^2 - 1)\mathbf{1} \neq 0$ and $V_m \mathbf{1} = -2m(m+1)\mathbf{1} \neq 0$ in $\mathrm{char}(\mathbb{k}) = 0$), so $\mathrm{rk}_{\mathbb{k}}(M_m) \le p + q - 1 = 4m$.
4. **Lemma 1.3 (Exact Rank $\mathrm{rk}_{\mathbb{k}}(M_m) = 4m$, `L74–105`):** **SOUND.**
   - Over $F = \overline{\mathbb{k}}$ ($\mathrm{char}(F) = 0$), $x^n - 1$ is separable with $n$ distinct roots $\mu_n(F)$; Vandermonde eigenbasis $(w_\zeta)_\ell = \zeta^{-\ell}$ diagonalizes $M_m$ with eigenvalues $P_m(\zeta) = \sum_{j=0}^{n-1} c_j \zeta^j$.
   - CRT decomposition over the 4 disjoint regimes verified exact: (1) $P_m(1) = 2m^2 - 2m - 1$ (odd, nonzero in char $0$); (2) $p - 1$ roots with $\zeta^p = 1, \zeta \neq 1$: $P_m(\zeta) = -q \neq 0$; (3) $q - 1$ roots with $\zeta^q = 1, \zeta \neq 1$: $P_m(\zeta) = -p(\zeta^{m+1}-1)/(\zeta-1) \neq 0$ since $\gcd(m+1, 2m+1) = 1$; (4) remaining $(p-1)(q-1)$ roots give $P_m(\zeta) = 0$. Total rank $= 1 + (p-1) + (q-1) = 4m$.
   - Substituting $r = 4m$ yields $n = \frac{1}{4} r^2 + \frac{1}{2} r > \frac{1}{4} r^2$, settling Question 2 negatively over every field of characteristic $0$.
5. **Theorem 2 (Prime-Order Linear Barrier, `L114–130`):** **SOUND.** Verified $p = 2$ ($\mathrm{rk}_{\mathbb{Q}} = 2$), odd primes $p \ge 3$ ($\Phi_p$ irreducible over $\mathbb{Q}$, $\Phi_p \mid P \implies c_1 = c_{p-1} = c_0 \neq 0$, contradiction $\implies \mathrm{rk}_{\mathbb{Q}} \ge p - 1$, sharp via $c = (1, -1, 0, \dots, 0)$), and Tao (2005) remark over $\mathbb{C}$ ($\mathrm{rk}_{\mathbb{C}} \ge (p+1)/2$, independently confirmed sharp for $p = 3, 5, 7$).
6. **Section 4 ($m = 1$ Walkthrough, `L133–156`):** **SOUND.** Vector $c = (-1, 0, 0, 0, -1, 1)$, all 6 rows of $M_1$, all $6$-th root evaluations of $P_1(x)$, and $\gcd(P_1, x^6 - 1) = \Phi_6(x)$ verified exact.

---

## 3. Direct Verification & Independent Adversarial Tests

All commands executed directly under `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1`:
1. **`verify.py` direct execution:** `exit 0`, `10.62s` real (`2.56s` user, `0.41s` sys), `93,028,352` B (`~88.7 MiB`) max RSS; Suites `0–4` all PASS (`FRIESEN_1208_2920_CIRCULANT_FOOLING_RANK_PASS`).
2. **External AST & hygiene audit:** `251` lines, `floats=[]`, `divs=[]`, `fdivs=[]`, `imports=[(13,'ast'),(14,'math'),(15,'pathlib'),(16,'sympy'),(17,'z3')]`, `pycache=[]`.
3. **Independent adversarial checks:**
   - Verified fooling-set property (including $c_{n/2} = 0$) for $m = 1 \dots 20$ ($n \le 1,640$) and exact $\mathbb{Q}[x]$ polynomial GCD rank $= 4m$ for $m = 1 \dots 12$ ($n \le 600$).
   - Verified exact Hadamard identity $M_m \circ M_m^T = I_n$ and direct `SymPy` matrix rank $= 4m$ over both $\mathbb{Q}$ and $\mathbb{Q}(\sqrt{2}, i)$ for $m = 1, 2$.
   - Verified Theorem 2's $\mathbb{C}$-remark bound $\mathrm{rk}_{\mathbb{C}}(M) = (p+1)/2$ is attained for odd primes $p \in \{3, 5, 7\}$.
