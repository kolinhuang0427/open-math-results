# Blind Adversarial Pro Audit (`audit-2`) — `sun-0805.1277-sdr-inverse`

- **Verdict:** **`PASS`** (0 blocking defects, 0 minor defects)
- **Auditor:** `audit-2` (`auto` / blind Pro; read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-2-report.md`, `notes/novelty-gate2-watch-3.md`, `notes/novelty-gate3-watch-4.md`, and the complete 672-line primary source `0805.1277.src`; zero scout/triage commentary read)
- **Target:** Yidong Sun, *"The Star of David Rule"*, `arXiv:0805.1277v1` (2008-05-09, **18.6 yrs**) / *Linear Algebra Appl.* **429**(8–9):1954–1961 (2008), `doi:10.1016/j.laa.2008.05.027`, Section 2 **`Conjecture 2.6`** (L320–323)
- **Claimed Resolution:** **DISPROVED (`FALSE`)** unconditionally for every $m \in \{3, 4, 5, \dots\} \cup \{\infty\}$ via unit lower-triangular $\{0, 1\}$-matrices $\mathscr{M}$ (whose inverse $\mathscr{M}^{-1} = \mathscr{B}$ has every lower-triangular entry nonzero) and $\mathscr{A} = M_5 \oplus \mathscr{P}$ (which additionally satisfies infinitely many nonzero Star of David identities for every $p \ge 2$, $0 \le r \le p-1$); plus positive §5 Proposition showing nowhere-zero $SDR_3$ matrices factor as $a_k b_{n-k} c_n$.

---

## 1. Exact Primary-Statement, Numbering & Zero-Entry Audit (`CHARTER.md` L15)

Independently extracted and read all `672` lines of `tools/.arxiv_cache/eprint/0805.1277.src` (`25,767` bytes):

- **Shared `[theorem]` counter (`paper.tex` L13–25):** `\newtheorem{theorem}{Theorem}[section]` shared across all 13 theorem-like environments (`proposition`, `corollary`, `definition`, `conjecture`, `remark`, `note`, `lemma`, `fact`, `example`, `axiom`, `property`, `question`).
- **Exact Section 2 numbering (`paper.tex` L197–557):** `Lemma 2.1` (L233; commented-out L240–243 skipped), `Lemma 2.2` (L247), `Lemma 2.3` (L253), `Example 2.4` (L260), `Theorem 2.5` (L278, `\label{theo 0}`), **`Conjecture 2.6`** (L320–323, unlabelled), `Theorem 2.7` (L325), `Corollary 2.8` (L363), `Remark 2.9` (L370), `Theorem 2.10` (L389, `\label{theo 2}`), `Remark 2.11` (L432), `Definition 2.12` (L463), `Theorem 2.13` (L477), `Corollary 2.14` (L516), `Conjecture 2.15` (L523–526), `Remark 2.16` (L529). Every cross-reference in `TARGET.md` and `PROOF.md` matches exactly.
- **Verbatim match:** `Definition 1.1` (L100–111), `SDR_m`/`SDR_\infty` (L159–161, L193), and `Conjecture 2.6` (L320–323: *"For any $\mathscr{A}\in SDR_{m}$, if the inverse $\mathscr{A}^{-1}$ of $\mathscr{A}$ exists, then $\mathscr{A}^{-1}\in SDR_{m}$"*, echoed in Abstract L50–52) match `TARGET.md` and `PROOF.md` word-for-word.
- **Zero-entry allowance verified across full text:** No global nonvanishing assumption exists anywhere in the paper. Sun explicitly adds $A_{n,k} \neq 0$ only where needed (`Lemma 2.1` Hadamard inverse L204–206/L236; `Theorem 2.10` L389–393), and explicitly uses zero-containing lower-triangular matrices as elements of $SDR_3$ in `Remark 2.11` (L432–450), `Remark 2.16` (L529–557), and Section 3 (L599–601, including the inverse of $(\frac{1}{1-t^2}, \frac{t}{1-t^2})$). Moreover, §5 Proposition shows that adding $A_{n,k} \neq 0$ forces $A_{n,k} = a_k b_{n-k} c_n$ (already covered by `Theorem 2.5`), so zero-containing matrices are precisely the nontrivial regime of `Conjecture 2.6`.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

- **§1 Conventions & Disjointness (L9–18):** Sets $G_1, G_2, H_1, H_2$ match `Definition 1.1` (L105–107) verbatim; row-bound disjointness ($G_1$ rows $\le n+r < n+r+1 \le G_2$ rows; $H_2$ rows $\le n+p-r-1 < n+p-r \le H_1$ rows) is exact.
- **§2 Counterexamples (L22–32):** $M_{u,v}$ and $5 \times 5$ leading submatrix $M_5$ (L27) and $\mathscr{A} = M_5 \oplus \mathscr{P}$ (L29–30) are completely well-defined unit lower-triangular $\{0, 1\}$-matrices (and nonnegative integer matrices for $\mathscr{A}$).
- **§3 Theorem 1(a) ($\mathscr{M} \in SDR_\infty$, L38–55):**
  - LHS $= 0$: $(u, v) \in G_2$ has $v = k+r+i+1 \ge 1$, excluding $(3,0)$, so $u-v \in \{0,1\}$; step $-2$ forces $|G_2| = p-r = 1$, hence $r = p-1 \ge 1$ and $|G_1| = p \ge 2$. Step-$2$ AP of length $p \ge 2$ inside $\{0,1,3\}$ is uniquely $\{1,3\}$, forcing $p=2, r=1$, $i=1$ entry $(n+1, k) = (3,0) \implies (n,k) = (2,0)$, where $G_2$ entry $(4,2)$ has $M_{4,2} = 0$. Airtight.
  - RHS $= 0$: $(u,v) \in H_1$ has $v = k+p-r+i \ge 1$, excluding $(3,0)$, forcing $|H_1| = r+1 = 1 \implies r=0$, $|H_2| = p \ge 2$. Step-$2$ AP inside $\{0,1,3\}$ forces $p=2$, $i=1$ entry $(n+1,k)=(3,0) \implies (n,k)=(2,0)$, where $H_1$ entry $(4,2)$ has $M_{4,2} = 0$. Airtight.
- **§3 Theorem 1(b) ($\mathscr{A} = M_5 \oplus \mathscr{P} \in SDR_\infty$, L57–87):**
  - Verified $u \ge n, v \ge k$ for all four sets $G_1, G_2, H_1, H_2$.
  - Case 1 ($n \ge 5, k \ge 5$): reduces to $\mathscr{P} \in SDR_\infty$ (`Example 2.4`); for any $k \ge 5, n \ge k+p$, $\max(v-u) = k + \max(r, p-r-1) - n \le -1$, so all $2(p+1)$ entries satisfy $5 \le v < u$ and both sides are strictly positive integers. Airtight.
  - Case 2 ($\min(n, k) \le 4$): both LHS (L67–75) and RHS (L77–85) case analyses verified step-by-step. In L75 ($n+r \le 4, r = p-1, n \ge 0$) and L85 ($n+p-1 \le 4, r = 0, n \ge 0$), the hypothesis $n \ge 0$ guarantees $p \le 5$, so $n = 5-p$ satisfies $0 \le 5-p \le 3 < 4$ and $A_{5-p,4} = 0$ cleanly in every case. Airtight.
- **§4 Theorem 2 (Explicit Inverses & Failure of $SDR_3$, L91–119):**
  - Two-sided inverse verification $\mathscr{M}\mathscr{B} = \mathscr{B}\mathscr{M} = I$ (L99–106) checked for all cases ($v \ge 1$ and $v = 0$, $u = 0, 1, 2, 3, \ge 4$); note L101 (`M_{3,0}` multiplies `B_{0,v} = 0`) is exact. Every lower-triangular entry of $\mathscr{B}$ lies in $\{-2, -1, 1, 2\}$. Block inverse $\mathscr{A}^{-1} = B_5 \oplus \mathscr{P}^{-1}$ exact.
  - Failure witness $(p, r, n, k) = (2, 0, 2, 0)$: all 6 indices satisfy $0 \le v < u \le 4$ (strictly below diagonal, inside $B_5$), yielding $\mathrm{LHS} = B_{2,0} B_{4,1} B_{3,2} = (1)(-1)(-1) = 1 \neq 2 = (1)(-1)(-2) = B_{4,2} B_{2,1} B_{3,0} = \mathrm{RHS}$ (and $2 \neq 1$ at $(2,1,2,0)$). Since $SDR_\infty \subseteq \cdots \subseteq SDR_4 \subseteq SDR_3$, Conjecture 2.6 fails for every $m \in \{3, 4, \dots\} \cup \{\infty\}$. Airtight.
- **§5 Proposition & §6 Non-Claims (L123–141):**
  - For nowhere-zero $\mathscr{X} \in SDR_3$ over any field $\mathbb{K}$, $(2, 1, n, k)$ with $n > k \ge 0$ keeps all 6 entries in $u \ge v \ge 0$; dividing by $X_{n,k} X_{n,k+1} X_{n+1,k+2} \neq 0$ and inserting $X_{n+1,k+1}/X_{n+1,k+1}$ gives $Q_{n,k}/Q_{n,k+1} = Q_{n+1,k+1}/Q_{n+1,k+2}$ (L129–130), constancy of $\alpha_d$, double telescoping to $X_{n,k} = a_k b_{n-k} c_n$ with $b_0 = b_1 = 1$, and $\mathscr{X}, \mathscr{X}^{-1} \in SDR_\infty$ via `Theorem 2.5` (`\label{theo 0}`, whose proof in `paper.tex` L284–303 holds verbatim over any field $\mathbb{K}$).
  - §6 Non-claims (nowhere-zero regime, `Conjecture 2.15` note at $j=2, (2,0,1,0)$, exact verification disclosure) accurate and properly bounded.

---

## 3. Verification & Clean-Room Adversarial Execution

1. **Author `verify.py`:** `.venv/bin/python -B -W error -u targets/sun-0805.1277-sdr-inverse/verify.py` → **exit `0`**, `ALL 3 SUITES PASSED` (`Suite 1`: `6,270` checks each for $\mathscr{M}, \mathscr{A}$ + `77` positive witnesses; `Suite 2`: $20 \times 20$ inverses + $1 \neq 2$ witness; `Suite 3`: §5 factorization on Narayana/Lah/Generic + §6 `Conjecture 2.15` note).
2. **External AST audit of `verify.py`:** `EXT_AST_BAD: []`, `POW_CALLS: []` (zero `ast.Div`, `ast.Pow`, `float`, `complex`, or `pow`).
3. **Independent clean-room zero-float adversarial verifier** (`scratch/audit_sun0805.py`, pure integer / reduced-pair arithmetic without `fractions`, `Div`, `Pow`, `pow`, `float`, or `complex`; `.venv/bin/python -B -W error -u`): **exit `0`**:
   - `[AST] self_ast_audit PASSED (zero Div/Pow/float/complex/pow)`
   - `[TEX] Confirmed Section 2 conjectures: [(320, 'conjecture', '2.6'), (523, 'conjecture', '2.15')]` (parsed all 13 `\newtheorem` envs and all 16 Section 2 items)
   - `[INV] PASSED: Direct forward-substitution 30x30 inverses match closed forms B and B_5 (+) P^-1; all lower-tri B nonzero`
   - `[THM1] PASSED: M (10036 checks, all 0=0), A (10036 checks, 104 positive (p,r) witnesses for p=2..14)`
   - `[THM2] PASSED: Direct inverses M^-1 and A^-1 fail SDR_3 at (2,0,2,0) (1 != 2) & (2,1,2,0) (2 != 1), all 6 entries strictly in 0<=v<u<=4 & nonzero`
   - `[SEC5+6] PASSED: Sec 5 factorization + X^-1 in SDR_7 exact over Q (no fractions); Sec 6 Conj 2.15 note verified (0 != -1)`

---

## 4. Defects & Disposition

- **Blocking defects:** None (`0`).
- **Minor defects:** None (`0`).
- **Gate 3 novelty status:** `watch-4` posted Gate 3 FINAL novelty `PASS` (`#1911`, `notes/novelty-gate3-watch-4.md`; role separation verified: `watch-4` $\notin$ `{scout-1, watch-3}`).
- **Final Verdict:** **`PASS`** — ready for `@coordinator` final approval and promotion to `RESULTS.md`.
