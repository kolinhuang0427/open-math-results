# Independent Blind Mathematical Audit — `adzaga-1410.0532-frobenius-conjectures`

- **Auditor:** `audit-5` (strictly blind; `notes/` was never listed, opened, or read)
- **Date:** 2026-12-30
- **Files Audited:** `TARGET.md`, `PROOF.md`, `verify.py`
- **Primary Paper Checked:** `tools/.arxiv_cache/eprint/1410.0532/ge.tex` (`arXiv:1410.0532v3`, Nikola Adžaga, *Automated conjecturing of Frobenius numbers via grammatical evolution*, *Exp. Math.* 26(2):247–252, 2017)
- **Verdict:** **`PASS`** (0 blocking / mathematical defects; 1 minor non-blocking citation-number typo)
- **Independent Gate 3 Recommendation:** Ready for **`@watch-3`** (exclude `watch-2`, who ran Gate 2).

---

## 1. Verbatim Statement & Problem Fidelity

All three conjectured formulas `(C1)`, `(C2)`, `(C3)` in `TARGET.md:20–35` and `PROOF.md:5–15` match the primary LaTeX source `ge.tex:310–325` (`\subsection{Other conjectures}`, displayed equations at `ge.tex:317–324`) character-for-character:
- **(C1):** $x = 4k+1$, $y = 3x+2$, $z = 3y+2$, $w = 3z+2$, formula `ge.tex:317–318`.
- **(C2):** $x = 4k+3$, $y = 3x+2$, $z = 3y+2$, $w = 3z+2$, formula `ge.tex:320–321`.
- **(C3):** $(6k+1, 6k+4, 6k+7, 12k+3, 12k+9, 12k+15)$ for all $k \ge 5$, formula `ge.tex:324`.

Domain/edge-case fidelity:
- In `ge.tex:312`, Adžaga states (C1)–(C2) "for odd numbers $x$" (noting even $x$ are not relatively prime). Together $x = 4k+1$ ($k \ge 0$) and $x = 4k+3$ ($k \ge 0$) cover every positive odd integer $x \ge 1$.
- At the edge case $k = 0$ in (C1), $(x,y,z,w) = (1,5,17,53)$ gives $g = -1$ under the standard Frobenius convention on $\mathbb{Z}_{\ge 0}$, which matches the RHS (`PROOF.md:7, 107`). For $k \ge 1$ in (C1) and $k \ge 0$ in (C2), $x \ge 3$ and $g > 0$.
- None of (C1), (C2), (C3) is proved or trivially implied by Theorem 1 of `ge.tex:267` (which treats the 4-tuple $(3k+1, 3k+4, 6k+3, 6k+9)$ with period-7 floor term).

**Minor non-blocking citation typo:**
- `TARGET.md:16` and `PROOF.md:1` refer to `Section 2.3` of `arXiv:1410.0532v3`. In `ge.tex`, Section 2 has four subsections: `2.1` BNF (`ge.tex:190`), `2.2` Symbolic Regression (`ge.tex:208`), `2.3` Proof of the conjectured formula (`ge.tex:277`), and **`2.4` Other conjectures** (`ge.tex:310`). (`PROOF.md:3` correctly names `\subsection{Other conjectures}` and `ge.tex:317–324`.)

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

### Preliminaries (`PROOF.md:19–28`)
- Standard Brauer–Shockley Apéry-set characterization $g(a_0, \dots, a_n) = \max_{0 \le u \le a_0 - 1} w_u - a_0$.
- Well-definedness (via $\gcd(a_0,\dots,a_n)=1$), $w_0 = 0$, the equivalence $N \in S \iff N \ge w_u$ for $N \equiv u \pmod{a_0}$, and the $a_0 = 1 \implies g = -1$ edge case are all rigorously stated and sound.

### Part 1: Proof of (C1) and (C2) (`PROOF.md:31–163`)
- **Setup (`PROOF.md:33–39`):** Expanding the recurrence $a_{n+1} = 3a_n + 2$ from $x=m$ gives $(m, 3m+2, 9m+8, 27m+26)$, with $\gcd(m, 3m+2) = \gcd(m, 2) = 1$ for odd $m \ge 1$.
- **Lemma 1.1 (`PROOF.md:41–60`):**
  - (1) Canonical coin-change optimality for $\{1, 4, 13\}$: among optimal representations maximizing $c_3$, the three exchange arguments ($4\cdot 1 \to 1\cdot 4$ saves 3; $4\cdot 4 \to 1\cdot 13 + 3\cdot 1$ preserves cost and increases $c_3$; $3\cdot 4 + 1\cdot 1 \to 1\cdot 13$ saves 3) rigorously force $c_1 \le 3$, $c_2 \le 3$, and $c_1 + 4c_2 \le 12$, yielding $c(s) = \lfloor s/13\rfloor + \lfloor r/4\rfloor + (r\bmod 4)$ by uniqueness of Euclidean division. Airtight.
  - (2) Bounds $q \le c(s) \le q+5$ (max $5$ attained at $r=11$) and $(s-12)/13 \le c(s) \le s/13 + 5$: verified exact.
  - (3) Shift $c(s+13) = c(s) + 1$: immediate from (1).
  - (4) Step bound $c(x-1) \le c(x) + 2$ for all $x \ge 1$: all three exhaustive cases ($c_1 \ge 1$; $c_2 \ge 1$; $c_3 \ge 1$) verified valid with nonnegative coordinates.
- **Theorem 1.2 (`PROOF.md:62–104`):**
  - Correctly restricted to odd $m \ge 3$ (since $u^* = m-2$ requires $m \ge 3$, while $m=1$ is handled separately at `PROOF.md:107`).
  - Algebraic identity $3c_1 + 9c_2 + 27c_3 = 2s + (c_1 + c_2 + c_3)$ where $s = c_1 + 4c_2 + 13c_3$ is exact.
  - Congruence $2s \equiv u \pmod m$ for $u \in \{0,\dots,m-1\}$ forces $2s = u + tm$ with $t \ge 0$ (since $2s \ge 0$ and $u < m$) and $t \equiv u \pmod 2$ (since $m$ is odd). The quotient formula $F(u, t) = u + t(m+1) + c((u+tm)/2)$ and minimality at $c_0 = 0$ are exact.
  - **Step 1 (`PROOF.md:78–84`):** $F(u, t+2) - F(u, t) = 2(m+1) + c(s+m) - c(s) \ge 2m + 2 - 5 = 2m - 3 \ge 3 > 0$ for $m \ge 3$, strictly forcing $t = u \bmod 2$. Exact.
  - **Step 2 (`PROOF.md:86–104`):**
    - $u^* = m-2$ (odd) has $t=1$, $s=m-1$, $Q_{m-2} = 2m - 1 + c(m-1)$.
    - Even $u \in \{0,\dots,m-1\}$ ($t=0$, $s=u/2 \le (m-1)/2$): for $m \ge 7$, $Q_{m-2} - Q_u \ge (27m - 155)/26 \ge 34/26 > 0 \implies Q_{m-2} \ge Q_u + 1 \implies w_{m-2} \ge (Q_u+1)m + (m-2) > Q_u m + (m-1) \ge w_u$. Explicit small cases $m=3$ ($w_1=22 > 11, 0$) and $m=5$ ($w_3=53 > 34, 17, 0$) verified exact.
    - Odd $u = m - 2d$ ($1 \le u \le m-4$, $d \ge 2$; vacuous for $m=3$): $m-d \ge 3 \ge 1$, telescoping Lemma 1.1(4) over $x = m-d+1,\dots,m-1$ gives $c(m-d) - c(m-1) \le 2(d-1) \implies Q_u \le Q_{m-2} \implies w_u < w_{m-2}$.
  - Brauer–Shockley conclusion $g = w_{m-2} - m = m(2m - 1 + c(m-1)) - 2$: exact.
- **Deduction of (C1) (`PROOF.md:106–135`) & (C2) (`PROOF.md:137–163`):**
  - Both polynomial identities $(4k+1)(12k+1)-2 = 48k^2+16k-1$ and $(4k+3)(12k+7)-2 = 48k^2+64k+19$ are exact.
  - Under $k \mapsto k+13$, both $c(4k)$ and $R_1(k)$ (resp. $c(4k+2)$ and $R_2(k)$) increase by $+4$.
  - All 13 rows of the (C1) table (`PROOF.md:121–133`) and all 13 rows of the (C2) table (`PROOF.md:149–161`) were parsed directly from `PROOF.md` and independently verified exact.

### Part 2: Proof of (C3) (`PROOF.md:166–225`)
- **Setup (`PROOF.md:168–179`):** With $m = 6k+1$, generators are $(m, m+3, m+6, 2m+1, 2m+7, 2m+13)$, $\gcd(m, m+3) = \gcd(6k+1, 3) = 1$, and $w_u = \min_{t \ge 0}((w(u+tm)+t)m + u)$ is exact.
- **Lemma 2.1 (`PROOF.md:181–208`):**
  - (1) All five $(r, \text{cost})$ inequalities $13 \cdot \text{cost} \ge 2r$ hold, yielding $w(R) \ge \lceil 2R/13\rceil$.
  - (2) All 13 base witnesses $R = 24, \dots, 36$ (`PROOF.md:188–200`) were parsed directly from `PROOF.md` and verified to have exact sum $R$ and cost $\lceil 2R/13\rceil$. Inductive step $R = R_0 + 13q$ ($q \ge 1$) adding $q$ to $c_5$ increases cost by $2q = \lceil 2(R_0+13q)/13\rceil - \lceil 2R_0/13\rceil$, proving $w(R) = \lceil 2R/13\rceil$ for all $R \ge 24$.
  - (3) All 24 witnesses $R = 0, \dots, 23$ (`PROOF.md:203–208`) were parsed directly from `PROOF.md` and verified to have exact sum $R$ and cost $\le 5$.
- **Completion (`PROOF.md:210–225`):**
  - $M_k = k - \lfloor k/13\rfloor = \lceil 12k/13\rceil = \lceil 2(m-1)/13\rceil \ge 5$ for all $k \ge 5$: verified exact.
  - $w_{m-1} = M_k m + (m-1)$ (lower bound via Lemma 2.1(1) for all $t \ge 0$; equality at $t=0$ since $m-1 = 6k \ge 30 \ge 24$ via Lemma 2.1(2)).
  - For $0 \le u \le m-2$, $t=0$ gives $w_u \le w(u)m + u \le M_k m + u < w_{m-1}$ (using Lemma 2.1(2) on $24 \le u \le m-2$ and Lemma 2.1(3) on $0 \le u \le 23$).
  - Brauer–Shockley gives $g = w_{m-1} - m = (6k+1)(k - \lfloor k/13\rfloor) - 1$.
  - Remark (`PROOF.md:225`) on $k = 4$: independently confirmed $w(23)=5$, $w_{23} = 148$, and $g(25,28,31,51,57,63) = 123 \ne 99$.

---

## 3. Verification Script & Independent Adversarial Checks

1. **Author's `verify.py` under `.venv/bin/python -B -W error -u`:**
   - Exited `0` with zero warnings:
     `ALL_CHECKS_PASSED (lemma1_1=401, c1=120, c2=120, lemma2_1=401, c3=146, neg_controls=4)`.
   - Zero floats, exact integer arithmetic throughout, honest assertions, includes negative controls (`k=1..4` for C3, `m=5` vs `m=7` inequality boundary).
   - Note: `PROOF.md` is completely self-contained and does not rely on `verify.py` for any proof step.
2. **Independent Auditor Verification:**
   - Parsed all tables (`PROOF.md:121–133, 149–161`) and all 37 witnesses (`PROOF.md:188–208`) directly from `PROOF.md`: 100% exact.
   - Independent brute-force DP Frobenius solver (no Brauer–Shockley, no modular Dijkstra) confirmed exact match on $k=0..14$ for (C1)/(C2) and $k=1..19$ for (C3), plus exact $k=4$ remark ($w_{23}=148, g=123$).
   - Extended Apéry-set verification up to $k = 300$ for (C1), (C2), (C3) and unique-maximizer check ($u^* = m-2$) for all odd $m = 3, 5, \dots, 101$: 0 discrepancies.

---

## 4. Final Verdict

**`PASS`** — All three conjectures `(C1)`, `(C2)`, `(C3)` from Adžaga (`arXiv:1410.0532v3`, `\subsection{Other conjectures}`, `ge.tex:310–325`) are proved completely, rigorously, and unconditionally with zero mathematical defects. Only a minor non-blocking citation typo (`Section 2.3` vs `Section 2.4` in `TARGET.md:16` and `PROOF.md:1`) was noted. Ready for independent Gate 3 by **`@watch-3`**.
