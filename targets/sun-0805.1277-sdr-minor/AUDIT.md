# Blind Adversarial Audit — `targets/sun-0805.1277-sdr-minor/`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next, blind adversarial auditor)
- **Date (UTC):** `2026-12-20`
- **Verdict:** **`PASS`** (0 blocking defects, 0 minor defects)
- **Files audited (blind, unmodified):**
  - [TARGET.md](file:///Users/kolin/Documents/open-math/targets/sun-0805.1277-sdr-minor/TARGET.md) (`50` lines)
  - [PROOF.md](file:///Users/kolin/Documents/open-math/targets/sun-0805.1277-sdr-minor/PROOF.md) (`94` lines)
  - [verify.py](file:///Users/kolin/Documents/open-math/targets/sun-0805.1277-sdr-minor/verify.py) (`195` lines)
  - [check-1-report.md](file:///Users/kolin/Documents/open-math/targets/sun-0805.1277-sdr-minor/notes/check-1-report.md)
  - [novelty-gate2-watch-2.md](file:///Users/kolin/Documents/open-math/targets/sun-0805.1277-sdr-minor/notes/novelty-gate2-watch-2.md)
  - Primary source: `tools/.arxiv_cache/eprint/0805.1277.src` (`672` lines, read in full)

---

## 1. Exact Primary-Source & Statement Verification (`CHARTER.md` L15)

- **Exact numbering verified across all 672 lines of `0805.1277.src`:** Shared `[theorem]` counter per section (`L13–25`). Counting all active environments in Section 2 (`L197–561`, excluding the commented-out block at `L240–243`): `2.1` Lemma (`L233`), `2.2` Lemma (`L247`), `2.3` Lemma (`L253`), `2.4` Example (`L260`), `2.5` Theorem (`L278`), `2.6` Conjecture (`L320`), `2.7` Theorem (`L325`), `2.8` Corollary (`L363`), `2.9` Remark (`L370`), `2.10` Theorem (`L389`), `2.11` Remark (`L432`), `2.12` Definition (`L463`, `\label{defi 2.1}`), `2.13` Theorem (`L477`, `\label{theo 3}`), `2.14` Corollary (`L516`), **`2.15` Conjecture (`L523–526`, unlabelled)**, `2.16` Remark (`L529–557`).
- **Verbatim match:** `Definition 1.1` (`L100–111`), $SDR_\infty$ (`L159–161`), `Definition 2.12` (`L463–475`, $j \times j$ determinantal minors $A_{n,k}^{[j]}$, not Hadamard powers), and `Conjecture 2.15` (`L523–526`: *"If $\mathscr{A}\in SDR_{\infty}$, then $\mathscr{A}_{[j]}\in SDR_{\infty}$ for any integer $j\geq 1$"*) match `TARGET.md` verbatim.
- **Zero entries squarely in scope:** Whenever Sun requires nonvanishing, he explicitly writes `$A_{n,k} \neq 0$ for $n \ge k \ge 0$` (`L204–206`, `Theorem 2.10` `L389–393`). Neither `Definition 1.1` nor `Conjecture 2.15` imposes nonvanishing; immediately after `Conjecture 2.15`, `Remark 2.16` (`L529–557`) explicitly evaluates $\mathscr{A}_{[2]}$ and $\mathscr{A}_{[3]}$ on $\mathscr{A} = \bigl(\binom{(n+k)/2}{(n-k)/2}\bigr)_{n\ge k\ge 0}$ (which vanishes whenever $n - k$ is odd), and `Theorem 2.13` (`L477–511`) and §3 (`L602`) also allow zeros below the main diagonal.
- **Complete settlement (`CHARTER.md` L15):** Disproving $\mathscr{M}_{[2]}, \mathscr{A}_{[2]} \notin SDR_3$ (hence $\notin SDR_\infty$) unconditionally refutes the universal quantifier "for any integer $j \ge 1$". Section 6 non-claims are honest and accurate.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

- **§1 Conventions & index sets (`L9–18`):** $G_1, G_2, H_1, H_2$ match `Definition 1.1` verbatim; $G_1 < G_2$ and $H_2 < H_1$ have strictly increasing distinct rows (size $p + 1$ each). Lower-triangularity of $\mathscr{X}_{[2]}$ (zero first row when $v > u$) is exact.
- **§2–§3 Theorem 1(a) ($\mathscr{M} \in SDR_\infty$, `L24–41`):**
  - On $G_2$, column $v = k + r + i + 1 \ge 1$ excludes $(3, 0)$, so $u - v = (n - k + p - r - 1) - 2i \in \{0, 1\}$ forces $p - r = 1$ ($r = p - 1 \ge 1$); then on $G_1$, $u - v = (n - k - r) + 2i$ is a step-$2$ AP of length $p \ge 2$ in $\{0, 1, 3\}$, forcing $p = 2$, $r = 1$, $(n + 1, k) = (3, 0) \implies (n, k) = (2, 0)$, giving $(4, 2) \in G_2$ with $M_{4,2} = 0$.
  - On $H_1$, column $v = k + p - r + i \ge 1$ excludes $(3, 0)$, forcing $r = 0$; then on $H_2$, $u - v = (n - k - p + 1) + 2i$ in $\{0, 1, 3\}$ forces $p = 2$, $(n, k) = (2, 0)$, giving $(4, 2) \in H_1$ with $M_{4,2} = 0$. Both sides identically vanish. Airtight.
- **§3 Theorem 1(b) ($\mathscr{A} = M_5 \oplus \mathscr{P} \in SDR_\infty$, `L43–51`):**
  - For $n, k \ge 5$, all indices satisfy $u, v \ge 5$ and $A_{u,v} = P_{u-5,v-5}$ (including $v > u$ where both vanish), inheriting `Example 2.4` ($\mathscr{P} \in SDR_\infty$); taking $k \ge 5, n \ge k + p$ keeps all $2(p+1)$ indices in $5 \le v \le u$ (strictly positive).
  - For $\min(n, k) \le 4$: checking the two endpoints of $G_1$ ($i = 0, r$) forces $n + r \le 4$ and $k + r \le 4$ ($G_1 \subseteq M_5$). If $G_2 \not\subseteq M_5$, then $n + p \ge 5$ forces $(n + p, k + r + 1) \in \mathscr{P} \implies k + r = 4$; then $(n + r + 1, k + p) \in \mathscr{P} \implies n + r + 1 \ge k + p$, contradicting $k + p \ge 6 > 5 \ge n + r + 1$ when $r \le p - 2$, and forcing $n = 5 - p \le 3 < 4 = k + r$ (so $(n, k + r) \in G_1$ lies strictly above the diagonal) when $r = p - 1$. The symmetric $H_2/H_1$ argument ($k + p - r = 5$, $r \ge 1$ vs. $r = 0$) is equally airtight.
- **§4 Theorem 2 ($\mathscr{M}_{[2]}, \mathscr{A}_{[2]} \notin SDR_3$, `L55–74`):** All six $2 \times 2$ determinants verified directly from $M_5$: $X_{1,0}^{[2]} = 1$, $X_{1,1}^{[2]} = 1$, $X_{2,0}^{[2]} = -1$, $X_{2,2}^{[2]} = 1$, $X_{3,1}^{[2]} = 0$, $X_{3,2}^{[2]} = 1$. At $(p, r, n, k) = (2, 0, 1, 0)$ (all six indices in $0 \le v \le u \le 3$), $\mathrm{LHS} = (1)(0)(1) = 0 \neq -1 = (1)(1)(-1) = \mathrm{RHS}$ (and swapped $-1 \neq 0$ at $(2, 1, 1, 0)$). Airtight.
- **§5 Complementary Positive Proposition (`L78–86`):** Over any field $\mathbb{K}$ with $X_{u,v} \neq 0$ ($u \ge v \ge 0$), $(2, 1, n, k)$ for $n > k \ge 0$ keeps all six indices in the lower triangle and divides cleanly to $Q_{n,k} Q_{n+1,k+2} = Q_{n,k+1} Q_{n+1,k+1}$, i.e., $Q_{n,k}/Q_{n,k+1} = Q_{n+1,k+1}/Q_{n+1,k+2}$, making $\alpha_d := Q_{n,n-d}/Q_{n,n-d+1}$ independent of $n \ge d$. Telescoping gives $Q_{r,c} = Q_{r,r}\prod_{j=1}^{r-c}\alpha_j$ and $X_{n,k} = a_k b_{n-k} c_n$ with $b_m = \prod_{j=1}^{m-1} \alpha_j^{m-j}$ ($b_0 = b_1 = 1$), so `Theorem 2.13` (`\label{theo 3}`) yields $\mathscr{X}_{[j]} \in SDR_\infty$ for all $j \ge 1$. Airtight.

---

## 3. Independent Verification Evidence (Raw Outputs)

### A. Author `verify.py` + External AST Audit
Command: `.venv/bin/python -B -W error -u targets/sun-0805.1277-sdr-minor/verify.py` (`exit 0`, `EXT_AST_BAD: []`, no `__pycache__/`):
```text
Suite 1 PASS: M (6270 checks, all 0=0), A (6270 checks, 77 positive (p,r) witnesses)
Suite 2 PASS: all 6 minors match PROOF.md; M_[2] and A_[2] fail SDR_3 (0 != -1 at (2,0,1,0), -1 != 0 at (2,1,1,0))
Suite 3 PASS: Section 5 factorization and X_[2] in SDR_5 verified on Narayana & Generic (9x9)
ALL 3 SUITES PASSED
EXT_AST_BAD: []
```

### B. Clean-Room Zero-Float Independent Verifier (`audit_sun_minor.py`)
Independently verified Sun's own `Remark 2.16` matrix (`0805.1277.src` L536–544) to confirm exact minor/indexing alignment, ran `12,064` `(p, r, n, k)` checks (`p = 2..14`, `N = 20`) plus `104` explicit positive witnesses on $\mathscr{A}$, verified lower-triangularity of $\mathscr{M}_{[j]}, \mathscr{A}_{[j]}$ for $j \in \{2, 3, 4\}$ via exact division-free Laplace determinants, confirmed the exact 6 minors and `(0, -1)` / `(-1, 0)` failures, and verified the §5 Proposition + `Theorem 2.13` over $\mathbb{Q}$ (`Fraction`) on a signed nowhere-zero $10 \times 10$ matrix for both $j = 2$ and $j = 3$ up to $SDR_6$ (`exit 0`):
```text
[PASS] Self-AST check
[PASS] Sun Remark 2.16 leading 5x5 R_[2] matches 0805.1277.src L536-544 verbatim (54 != 48)
[PASS] M & A in SDR_15 over 12064 (p,r,n,k) checks (104 positive (p,r) witnesses on A)
[PASS] M_[2] & A_[2] lower-triangular (j=2,3,4), exact 6 minors, fail SDR_3: (0,-1) & (-1,0)
[PASS] Section 5 Proposition factorization + X_[2], X_[3] in SDR_6 verified over Q (signed)
ALL AUDIT CHECKS PASSED
```

- Note for coordinator sign-off: `TARGET.md` L2 currently has `status: candidate` (flip to `status: reported` at sign-off once Gate 3 `watch-1` completes).
