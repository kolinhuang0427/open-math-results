# Audit Report — `salimov-dmtcs522-iet-strong-recurrence`

- **Auditor:** `audit-2` (independent blind R1 audit; `targets/salimov-dmtcs522-iet-strong-recurrence/notes/` was **not** read prior to forming this verdict)
- **Date:** 2026-12-28
- **Verdict:** **PASS** (`0` blocking issues, `1` minor non-blocking attribution note `N1`)
- **Verification label:** `written proof, internally audited` *(the disproof of Salimov §5 is an analytic ergodic-theory proof combining Avila–Forni 2007 Theorem A, Katok–Stepin 1967, and Keane 1975 with ergodicity of $T \times T$, Poincaré recurrence, Cauchy–Schwarz, and Fubini's theorem; `verify.py` is honestly disclosed as a finite-analogue sanity check only)*
- **Gate 3 advisory:** Prior Gate 2 watcher is `watch-4`; route Gate 3 novelty verification to a disjoint watcher (`watch-1`, `watch-2`, or `watch-3`).

## Audited Artifact Checksums (SHA-256)

| File | SHA-256 |
| :--- | :--- |
| `targets/salimov-dmtcs522-iet-strong-recurrence/TARGET.md` | `24c0130e7dafb02719366a9bab502701b9537947a4b2d4670c13432340c81a4c` |
| `targets/salimov-dmtcs522-iet-strong-recurrence/COUNTEREXAMPLE.md` | `b7b43a28075c19c56c65415f3c6a35c530748946e1ac430607370c186e294476` |
| `targets/salimov-dmtcs522-iet-strong-recurrence/verify.py` | `a19299321cfa244927d2fd922fdaf5c9436ea87f763bc88e4e8e0e9e4d253647` |
| Primary VoR PDF (`dmtcs522.pdf`, *DMTCS* **12:4** (2010), pp. 1–8, 8 pp., 250,719 B, downloaded from `https://dmtcs.episciences.org/522/pdf`) | `faaff0544b95941a73ed872c56a7e600eb3e870dad1ea67e36a160bc79f2bada` |

---

## 1. Primary-Source Fidelity Check

Downloaded and visually inspected all 8 pages of the publisher Version of Record (`dmtcs522.pdf`, SHA-256 `faaff0544b95941a73ed872c56a7e600eb3e870dad1ea67e36a160bc79f2bada`, exact match to `TARGET.md:18`):

1. **Exact verbatim open problem verified (§5 Conclusion, pp. 7–8):** Matches `TARGET.md:27` and `COUNTEREXAMPLE.md:9` verbatim (modulo merging the two opening paragraphs of §5 into one quote).
2. **Exact definitions verified (§1–§2, pp. 1–2):**
   - One-sided infinite words $x = x_0 x_1 \cdots \in \Sigma^{\mathbb{N}_0}$ ($\mathbb{N}_0 = \mathbb{N} \cup \{0\}$).
   - Uniform occurrence of a subword $u$: occurs infinitely many times with distances between contiguous occurrence positions bounded by a constant; $x$ is *uniformly recurrent* if every subword occurs uniformly.
   - Direct product $x \otimes y = \langle x_0, y_0 \rangle \langle x_1, y_1 \rangle \cdots \in (\Sigma \times \Delta)^{\mathbb{N}_0}$.
   - *Strong recurrence:* $x \otimes y$ is uniformly recurrent for every uniformly recurrent $y$.
   - Note that Theorem 1 shows an off-diagonal symbol $\langle \phi(a), \phi(b) \rangle$ occurs **infinitely often** in $\phi(x) \otimes \phi(y)$ with **unbounded gaps**, refuting both Salimov's literal p. 1 definition and any weakened tail / "infinitely-often" variant.
3. **Attribution & scope honesty:** Properly credits Charlier, Puzynina, and Vandomme (*Discrete Math.* 2020, `arXiv:1907.00192`, Lemma 24 & Remark 26, citing Furstenberg 1981) for the $d = 2$ unidimensional rotation case, restricts the original claim strictly to non-rotation irreducible $d$-IETs ($d \ge 3$), and explicitly disclaims the Lebesgue-null set of non-weakly-mixing parameters, Toeplitz words, and general Sturmian generalizations.

---

## 2. Line-by-Line Mathematical Verification

### Section 1: Theorem 1 — Non-Rotation Irreducible $d$-IETs ($d \ge 3$) (`COUNTEREXAMPLE.md:19–65`)

1. **Hypotheses & cited theorems (`COUNTEREXAMPLE.md:21, 33, 37`):**
   - **Avila–Forni (2007, *Ann. of Math.* **165**(2):637–664, Theorem A):** Independently verified the exact statement: for every irreducible permutation $\pi$ of $\{1, \dots, d\}$ that is not a rotation ($\pi(i+1) - \pi(i) \not\equiv 1 \pmod d$ for some $i \in \{1, \dots, d-1\}$; note any subdivision of a $2$-IET circle rotation satisfies $\pi(i+1) - \pi(i) \equiv 1 \pmod d$ for all $i$), $T_{\lambda, \pi}$ is measure-theoretically weakly mixing with respect to Lebesgue measure for Lebesgue-almost every $\lambda \in \mathbb{R}_+^d$ (and hence for Lebesgue-almost every $\lambda \in \Delta_{d-1}$ by scale-invariance conjugacy under $(r, \hat{\lambda}) \mapsto r\hat{\lambda}$). For $d = 3, \pi = (3, 2, 1)$, Katok–Stepin (1967) independently yields the same result.
   - **Keane (1975, *Math. Z.* **141**:25–31, §3):** For every irreducible $\pi$ and $\mathbb{Q}$-linearly independent $\lambda \in \Delta_{d-1}$ (a full-measure set), $T_{\lambda, \pi}$ satisfies IDOC ($T^n(\beta_i) \neq \beta_j$ for all $n \ge 1$, $1 \le i, j \le d-1$) and is minimal on $[0, 1)$. Minimality of the left-limit map $T_-$ on $(0, 1]$ holds immediately via reflection conjugacy $x \mapsto 1 - x$ to the right-continuous IET $(\tilde{\lambda}, \tilde{\pi})$ with $\tilde{\lambda}_r = \lambda_{d+1-r}$ and $\tilde{\pi}(r) = d + 1 - \pi(d + 1 - r)$ (which is likewise irreducible with $\mathbb{Q}$-linearly independent lengths; see `N1`).
2. **Self-contained $d = 3, \pi = (3, 2, 1)$ verification (`COUNTEREXAMPLE.md:34`):**
   - Translations $\tau_1 = \lambda_2 + \lambda_3$, $\tau_2 = \lambda_3 - \lambda_1$, $\tau_3 = -\lambda_1 - \lambda_2$ are exact.
   - IDOC check: $\beta_j - \beta_i \in \{0, \pm \lambda_2\}$, while $\sum k_r \tau_r = -(k_2+k_3)\lambda_1 + (k_1-k_3)\lambda_2 + (k_1+k_2)\lambda_3$; $\mathbb{Q}$-independence forces $k_2 + k_3 = k_1 + k_2 = 0$, hence $k_1 = k_2 = k_3 = 0$, contradicting $n \ge 1$.
   - First-return representation via rotation $R_\alpha(t) = t + \alpha \bmod L$ ($L = 1 + \lambda_2$, $\alpha = \lambda_2 + \lambda_3$): verified on all three intervals $I_1$ (return time 1), $I_2$ (return time 2: $t + \alpha \in [1, L)$, $t + 2\alpha - L = t + \lambda_3 - \lambda_1 \in [\lambda_3, \lambda_2 + \lambda_3)$), and $I_3$ (return time 1: $t + \alpha - L = t - \lambda_1 - \lambda_2 \in [0, \lambda_3)$); $\alpha/L \notin \mathbb{Q}$ by $\mathbb{Q}$-independence.
   - Boundary left-limit identities $T_-(\beta_1) = 1$, $T_-(1) = \lambda_3 = T(\beta_1)$, $T_-(\beta_2) = \lambda_2 + \lambda_3 = T(0) = T^2(\beta_2)$ are exact; together with IDOC and bijectivity of $T$ ($T(\beta_2) = 0 \implies T^m(\beta_i) \neq 0$ for all $m \ge 2$ and $T(\beta_1) = \lambda_3 > 0$), every $T_-$-orbit is either a $T$-orbit or enters $\{T^m(\beta_1) : m \ge 1\}$ or $\{T^m(\beta_2) : m \ge 2\}$ and is therefore dense in $[0, 1)$.
3. **Uniform recurrence of every $\omega(z)$ (`COUNTEREXAMPLE.md:35–36`):**
   - Every factor $u$ occurring in $\omega(z)$ has nonempty cylinder $J_u = \bigcap_{j=0}^{\ell-1} T^{-j}(I_{u_j})$, a finite union of half-open intervals $[c, d)$, hence containing a nonempty open interval $(a, b)$.
   - By induction on $m \ge 0$, right-continuity with slope $+1$ implies $T^m(s) \to T^m(t)^+$ as $s \to t^+$ for $t \in [0, 1)$, and $T^m(s) \to T_-^m(t)^-$ as $s \to t^-$ for $t \in (0, 1]$ (since $T^m(s)$ approaches $T_-^m(t) \in (\beta_{i-1}, \beta_i]$ strictly from the left, hence lies in the interior $(\beta_{i-1}, \beta_i)$ where $T = T_-$ is a pure translation).
   - Minimality of $T$ and $T_-$ plus compactness of $[0, 1]$ yield $M \in \mathbb{N}_0$ with $[0, 1) \subseteq \bigcup_{n=0}^M T^{-n}((a, b)) \subseteq \bigcup_{n=0}^M T^{-n}(J_u)$, proving uniform recurrence of every $\omega(z)$ ($z \in [0, 1)$). Completely airtight.
4. **Step 2 — Ergodicity of $T \times T$, Poincaré recurrence, Cauchy–Schwarz, and Fubini (`COUNTEREXAMPLE.md:40–65`):**
   - $S_{\mathrm{orb}} = \bigcup_{k \in \mathbb{Z}} T^k(\{\beta_0, \dots, \beta_{d-1}\})$ is countable (since $T$ is bijective on $[0, 1)$), so $m(S_{\mathrm{orb}}) = 0$, and $z \notin S_{\mathrm{orb}}$ ensures genuinely non-singular two-sided orbits.
   - Weak mixing of measure-preserving $([0, 1), T, m)$ is equivalent to ergodicity of $([0, 1)^2, T \times T, m \times m)$.
   - For any measurable $A$ with $(m \times m)(A) > 0$, $B_A = \limsup_{n \to \infty} (T \times T)^{-n}(A)$ satisfies $(T \times T)^{-1}(B_A) = B_A$; Poincaré recurrence gives $(m \times m)(B_A) \ge (m \times m)(A) > 0$, so ergodicity forces $(m \times m)(B_A) = 1$.
   - Positivity of the countable family: $(m \times m)(I_a \times I_b) = \lambda_a \lambda_b > 0$, and $(m \times m)(U_L) = \sum_{u \in \mathcal{L}_L} m(J_u)^2 \ge |\mathcal{L}_L|^{-1} \ge d^{-L} > 0$ by Cauchy–Schwarz since $\{J_u : u \in \mathcal{L}_L\}$ partitions $[0, 1)$.
   - Thus $\Omega = ([0, 1) \setminus S_{\mathrm{orb}})^2 \cap \bigcap_{L \ge 1} B_{U_L} \cap \bigcap_{a,b} B_{I_a \times I_b}$ has full measure $1$, independently of $\phi$.
   - For any $(z, z') \in \Omega$ and any non-constant $\phi : \{1, \dots, d\} \to \Sigma$: letter-to-letter projections preserve uniform recurrence; choosing $a, b$ with $\phi(a) \neq \phi(b)$, $\langle \phi(a), \phi(b) \rangle$ occurs infinitely often (from $B_{I_a \times I_b}$) while arbitrarily long blocks consist solely of diagonal pairs $\langle c, c \rangle$ (from $B_{U_L}$ for all $L \ge 1$). Hence $\phi(\omega(z)) \otimes \phi(\omega(z'))$ fails uniform recurrence under both the literal and tail/"infinitely-often" definitions.
   - By Fubini's theorem, for $m$-a.e. $z \in [0, 1) \setminus S_{\mathrm{orb}}$, a full-measure set of $z'$ witnesses failure simultaneously for every non-constant $\phi$. Completely airtight.

### Section 2: Background & Contrast ($d = 2$ Rotation / Sturmian Words) (`COUNTEREXAMPLE.md:69–82`)
Independently audited every line of the contrast section as well:
- **Singular Fibonacci pair (`COUNTEREXAMPLE.md:73–75`):** $x_n = \lfloor n\alpha \rfloor - \lfloor (n-1)\alpha \rfloor$, $y_n = \lceil n\alpha \rceil - \lceil (n-1)\alpha \rceil$ ($\alpha = (\sqrt{5}-1)/2$) gives $(x_0, y_0) = (1, 0)$, $(x_1, y_1) = (0, 1)$, and $x_n = y_n = f'_{n-2}$ for all $n \ge 2$ (verified both analytically and to 60-digit precision for $n = 0..249$).
- **Non-singular rotation codings via Ellis–Numakura (`COUNTEREXAMPLE.md:76–82`):**
  - Verified the sharp gap bound $G + |v| - 1$ for every factor $v$ of a uniformly recurrent word $y$ (since the prefix $y[0..p_0+|v|-2]$ recurs at $q > p_0$, forcing $p_0 \le G - 1$, hence every length-$(G+|v|-1)$ factor of $y$ contains $v$), proving minimality of $(Y, \sigma)$.
  - Verified every topological-semigroup detail: $E(Z, \tau)$ is compact Hausdorff with continuous right-multiplication and continuous left-multiplication by $\tau^n$; $I = \{p \in E : p(z_k, y^{(k)}) \in M\}$ is a non-empty compact left ideal; minimality of $Y$ forces $K = \{p \in I : \pi_Y(p(z_k, y^{(k)})) = y^{(k)}\} \neq \emptyset$; pointwise limits preserve dependence of $\pi_Y(p(t, w))$ solely on $w$, making $K$ a compact subsemigroup; Ellis–Numakura yields an idempotent $u = u^2 \in K$; passing to a subnet with $n_i\alpha \bmod 1 \to \beta$ gives $\pi_X(u(t, w)) = t + \beta$, so $u^2 = u \implies \beta = 0 \implies (z_k, y^{(k)}) = u(z_k, y^{(k)}) \in M$; non-singularity + minimality/compactness of $M$ yield bounded gaps for every factor $(x \otimes y)[k..k+L-1]$. Completely airtight.

---

## 3. Computational & Clean-Room Verification

### Provided `verify.py` Execution (Finite-Analogue Sanity Check Only)
Command:
```text
.venv/bin/python -B -W error -u targets/salimov-dmtcs522-iet-strong-recurrence/verify.py
```
Exit code: `0`. Verbatim stdout:
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=1 bad_names=0 bad_attrs=0 nodes=2590
DMTCS522_PUSH_OK fib_len=610 fib_q=2178309 disc=1 diffs=[0, 1] factor_checks=800 iet3_grid_D=85 ul6_words=13 ul6_sumsq=20755560091 demo_off12=1699 demo_best_diag=13 ALL_CHECKS_PASSED
```

### Independent Clean-Room Sanity Checks
1. Verified the singular Fibonacci Sturmian pair using 60-digit `Decimal` arithmetic over $n = 0..249$, confirming $x = 10f'$, $y = 01f'$, and differences solely at $\{0, 1\}$.
2. Independently computed the exact 3-IET cylinder partition for $L = 1..6$ on `(100003, 141421, 173205)` via iterated inverse images of discontinuity cut points, confirming $|\mathcal{L}_L| = 2L + 1$, $|\mathcal{L}_6| = 13$, and $\sum m(J_u)^2 = 20755560091$ (`CLEANROOM_DMTCS522_OK`).
3. Tested numerical orbits of all irreducible permutations for $d = 3, 4, 5$ ($3 + 13 + 71 = 87$ permutations) with rationally independent square-root lengths, confirming zero IDOC collisions.

---

## 4. Non-Blocking Notes

- **`N1` (`COUNTEREXAMPLE.md:33`, minor attribution precision):** The sentence attributes minimality of both $T$ and the left-limit map $T_-$ on $(0, 1]$ to Keane (1975, §3). Strictly speaking, Keane (1975) states minimality for the right-continuous map $T$ on $[0, 1)$; minimality of $T_-$ on $(0, 1]$ follows immediately by conjugating via $x \mapsto 1 - x$ to the reversed irreducible $\mathbb{Q}$-linearly independent IET $(\tilde{\lambda}, \tilde{\pi})$ (and is proved directly in `COUNTEREXAMPLE.md:34` for $d = 3, \pi = (3, 2, 1)$). Does not affect correctness.
