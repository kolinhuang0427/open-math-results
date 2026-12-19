# Blind Adversarial Audit Report: `targets/yakaryilmaz-1309.4767-2pca-usquare/`

- **Auditor:** `@audit-2`
- **Audit UTC:** `2026-12-12T05:08Z`
- **Verdict:** **PASS** (0 blocking defects)
- **Files Audited (strictly blind):** Primary sources `arXiv:1309.4767v2` (`log-sapce_counter_is_useful_-_Yakaryilmaz.tex` L330–365) and `arXiv:1311.0849v2` (`paper21.tex` L105–145), `TARGET.md`, `PROOF.md`, `verify.py`, and Gate 2 receipt `notes/novelty-gate2.md`. Author/check scratch notes in `notes/` were **not** read.

---

## 1. Primary-Source Fidelity (`arXiv:1309.4767v2` & `arXiv:1311.0849v2`)

- Verified verbatim against both primary sources:
  - `arXiv:1309.4767v2` §4 (`L352`): *"Moreover, $\mathtt{USQUARE}$ is a nonstochastic language [Tur81], not recognizable by 2PFAs with unbounded-error. Indeed, it is not known whether using a counter can help for 2PFAs."*
  - `arXiv:1311.0849v2` §1 (`L119–122`): *"up to our knowledge, there is not any known nondeterministic, alternating, or probabilistic one-counter automaton for it [$\mathtt{USQUARE} = \{a^{n^2} \mid n \ge 1\}$]."*
  - `2PCA` model definition (two-way read-only tape $\cent a^n \$$, single integer counter with zero/nonzero test $\Theta = \{0, \pm\}$ and updates $\{-1, 0, +1\}$, never leaving $\tilde{w}$) matches `paper21.tex` L133–145 verbatim.
- **Scope Honesty:** `TARGET.md` L19 transparently discloses that `L350`'s sublinear-counter ($o(n)$) unary question and bounded-error `2PCA` recognition of `USQUARE` remain open (this machine uses $0 \le c \le n$ and strict cutpoint $\frac{1}{2}$). *(Tiny non-blocking nit: `TARGET.md` L20's parenthetical mentions general $p \in \mathbb{Z}_{\ge 0}[x]$ via rational coins, whereas `PROOF.md` L125 writes out the $\{a^{m^d} : m \ge 1\}$ remark only; Theorem 1 itself is exclusively `USQUARE`.)*

---

## 2. Adversarial Line-by-Line Proof Audit

- **Subroutine 1 — `SAMPLE_INV_I` (Lemma 1, L31–42):** Maintains $h + c = i$, $0 \le h, c \le i \le n$ (never leaves tape or decrements $c$ below $0$); simple symmetric random walk on $\{0, \dots, i\}$ starting at $h = 1$ absorbs w.p. $1$ in $i - 1$ expected steps (0 steps at $i = 1$), hits $i$ ($c = 0$) w.p. $1/i$, restores $(0, i)$ on both branches, total expected steps $i + 1 \le 2i$. Airtight.
- **Subroutine 2 — `SAMPLE_INV_N` (Lemma 2, L43–54):** Leaves $c = i$ untouched; handles $n = 1$ in 4 steps returning $B = 1$ w.p. $1$; for $n \ge 2$, random walk on $\{1, \dots, n + 1\}$ starting at $h = 2$ (using 2-step peek-left on Tails so head stays in $[0, n + 1]$ and never steps left of $\cent$) absorbs w.p. $1$, hits $n + 1$ w.p. $1/n$, restores $h = 0$, total expected steps $\le 2n + 2 \le 4n$. Airtight.
- **Subroutine 3 — `CHECK_ADVANCE` (L55–64):** Deterministic walk right to $h = i, c = 0$, peek at $i + 1$, return `DONE` if `$` (at $(0, 0)$) or `CONT` if `a` (walking left incrementing $c$ to $(0, i + 1)$ with $i + 1 \le n$), taking $2i + 2 \le 2n + 2$ steps. Airtight.
- **Full Machine $\mathcal{P}$ & Exact Acceptance Probability (L67–120):**
  - Finite-state control (1-bit `sgn`, 2-bit call counter, fixed phase states), only fair $\frac{1}{2}$-coin flips, $0 \le c \le n$ on every path, prob-$1$ halting in $O(n^2)$ expected steps.
  - Hand-verified $n = 0$ ($\Pr[\mathrm{acc}](\varepsilon) = 0$) and backward induction for Branch 0:
    $$M_i(s) = \left(-\frac{1}{4i^4} - \frac{1}{4n^2} + \frac{1}{2i^2 n}\right) M_{i+1}(s) = -\frac{(n - i^2)^2}{4i^4 n^2} M_{i+1}(s),$$
    with initial `sgn` $= (-1)^n$ cancelling $(-1)^n$ to yield $\Delta(\text{Branch } 0) = -\frac{\prod_{i=1}^n (n - i^2)^2}{4^n (n!)^4 n^{2n}}$.
  - Branch 1 yields $\Delta(\text{Branch } 1) = +\frac{1/2}{4^n (n!)^4 n^{2n}}$; averaging with prob $\frac{1}{2}$ gives
    $$\Pr[\mathcal{P} \text{ accepts } a^n] = \frac{1}{2} + \frac{1}{4 \cdot 4^n (n!)^4 n^{2n}}\left(\frac{1}{2} - \prod_{i=1}^n (n - i^2)^2\right),$$
    strictly $> \frac{1}{2}$ iff $n = m^2$ ($m \ge 1$) and strictly $< \frac{1}{2}$ otherwise. Completely airtight.

---

## 3. Computational Verification, Gate 2 Novelty, & Scope

- **Direct Re-Run of `verify.py`:** `.venv/bin/python -B -W error -u targets/yakaryilmaz-1309.4767-2pca-usquare/verify.py` exited with code `0` (exact `Fraction` Gaussian elimination, zero floats, zero Monte Carlo), printing `PASS` (`SAMPLE_INV_I` for $1 \le i \le n \le 8$, `SAMPLE_INV_N` for $1 \le n \le 8$, `CHECK_ADVANCE` for $1 \le n \le 8$, full DP == closed form for $n = 0..6$, and strict cutpoint $\frac{1}{2}$ on `USQUARE` $n = 0..25$ and `UCUBE` $n = 1..30$).
- **Gate 2 Novelty (`notes/novelty-gate2.md`):** Checked `2026-12-12T05:02:34Z–05:04:10Z` by `gate2-1`, verdict **PASS** (2/2 S2 citers of *CIAA 2014* `10.1007/978-3-319-08846-4_11` full-eprint grepped, `gh search code "1309.4767"`, arXiv API, 8 web queries, live `isitsolved`, 632 watch files; 0 prior constructions found).
- **What Is Not Established:** Does not resolve sublinear-counter ($o(n)$) unary recognition (`L350`) or bounded-error `2PCA` recognition of `USQUARE`. Not yet peer-reviewed or formalized in Lean 4.

**Conclusion:** Complete, elementary, fair-coin $O(n^2)$-expected-time `2PCA` resolving Yakaryılmaz's 13-year-old `L352` open problem and De Biasi–Yakaryılmaz's §1 problem. Ready for Gate 3 freshness check (`<1h`).
