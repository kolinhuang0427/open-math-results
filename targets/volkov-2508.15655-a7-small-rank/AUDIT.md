# Blind Adversarial Audit (Pass 1): `volkov-2508.15655-a7-small-rank`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did **not** read author `verify.py` or author scratch notes)
- **Date (UTC):** `2026-12-13T01:18Z`
- **Verdict:** **`PASS`** (0 blocking defects; 1 tiny non-blocking `<= 0` nit on `PROOF.md` L110 for `@scout-3` alongside `status: audited`)
- **Files audited:**
  - Primary source: `tools/.arxiv_cache/eprint/2508.15655/livelist1_preprint.tex` (M. V. Volkov, `arXiv:2508.15655v4`, §2 Item **A7** L423–433: $|Q \cdot a| \le \sqrt[3]{6|Q| - 6}$, UB $(n - 1)^2$, *"Lower bound: Unknown."*, Pin 1978b comment)
  - Target statement: `targets/volkov-2508.15655-a7-small-rank/TARGET.md`
  - Proof: `targets/volkov-2508.15655-a7-small-rank/PROOF.md`
  - Independent checker artifacts: `targets/volkov-2508.15655-a7-small-rank/notes/check-1-report.md`, `targets/volkov-2508.15655-a7-small-rank/notes/check-1-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`, zero floats / zero `Div`)

---

## 1. Primary-Source Statement & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match (`arXiv:2508.15655v4` Item A7):** Definition ($|Q \cdot c| \le \sqrt[3]{6|Q| - 6}$), upper bound $(n - 1)^2$ (`Berlinkov–Szykuła 2016` Cor. 13), `"Lower bound: Unknown."`, and Pin (1978b) comment ($|Q \cdot c| \le 1 + \log_2 |Q|$) match `livelist1_preprint.tex` L423–433 verbatim.
- **Exact settlement scope:** Establishes the first explicit superlinear lower bound **$(6^{1/3} - o(1))\, n^{4/3} = \Omega(n^{4/3})$** for Class A7 (via a binary, strongly connected, circular family $\mathcal{A}_{r, k}$ for $n \equiv 1 \pmod r$ and padded binary DFAs $\mathcal{B}_n$ for all $n \ge 6$), plus **$(1 - o(1))\, n \log_2 n$** under Pin's condition $|Q \cdot c| \le 1 + \log_2 n$.

---

## 2. Adversarial Line-by-Line Proof Audit

1. **Construction & Upper Bound (L11–32):** Verified $a$ is an $n$-cycle (circular, SC), $|Q \cdot c| = r$, $c^2 = c$, and $w^* = c(a^{n-1}c)^{r-1}$ (length $(r - 1)n + 1$) inductively maps $S_j = \{0, \dots, r - 1 - j\} \to S_{j+1}$, resetting $Q$ to $\{0\}$. Airtight.
2. **Shortest-word normal form & Claim 1 (L34–50):** Verified $w = c a^{t_1} c \cdots a^{t_m} c$ ($1 \le t_j \le n - 1$) and $\Phi(\{0, \dots, r - 1\}) = (r - 1)n$ (attained uniquely at $(0, r - 1)$). Airtight.
3. **Claim 2 (1-Lipschitz step bound $\Phi(S) - \Phi(S') \le t + 1$, L51–118):**
   - *Case 1 ($1 \le t \le n - r$):* Verified all 6 relative-position subcases of $u = t \bmod r$ vs. $(p', q')$ give $\Delta\mathrm{off} \le u + 1 \le t + 1$.
   - *Case 2 ($n - r + 1 \le t \le n - 1$, $d = n - t$):* Verified $T' = (S' + d) \bmod r = (L + 1) \cup R$, Subcase 2.0 ($|S'| = 1 \implies S = \{d - 1, d\}$), endpoint-minimality reduction ($p', q' \in S'$ strictly lowers $f$ whenever $p' \notin S'$ or $q' \notin S'$), and all 5 subcases of Subcase 2.1 (with items 1–3 and 5 already exhausting all $(\tilde{p}, \tilde{q})$, and item 4 harmlessly overlapping item 3).
   - *(Tiny non-blocking nit on L110: for $\tilde{p} = d = 1$, $1 - d = 0$, so write `1 - d <= 0 < n - d + 1` instead of `1 - d < 0 < n - d + 1`; similarly L94 can restrict to $\tilde{q} < d$ since $\tilde{q} \ge d$ is item 4.)*
4. **Corollaries 1–3 (L128–139):** Verified $r^3 \le 6n - 6$ for Corollary 1 ($k \ge \lceil (r^3+6)/(6r) \rceil \implies r^3 \le 6kr = 6n - 6$), Corollary 2 ($n \ge 6 \implies r \ge 3, k \ge 1$; invariance of $\{0, \dots, m - 1\}$ gives $\mathrm{rt}(\mathcal{B}_n) \ge \mathrm{rt}(\mathcal{A}_{r, k})$, while $w^*$ starts with $c$ mapping $Q \to \{0, \dots, r - 1\}$, giving equality), and Corollary 3 (Pin 1978b). Airtight.

---

## 3. What Is Not Established (Must Remain Explicit in `RESULTS.md`)

1. **Gap to $(n - 1)^2$:** Closing the remaining gap between our $\Omega(n^{4/3})$ lower bound and Berlinkov–Szykuła (2016) Corollary 13's $(n - 1)^2$ upper bound for Class A7 remains open (likewise for Pin 1978b's $(1 - o(1)) n \log_2 n$ vs. $(n - 1)^2$).
2. **Strong connectivity for $n \not\equiv 1 \pmod r$:** Corollary 1 gives strongly connected, circular binary DFAs for infinitely many $n$ ($n \equiv 1 \pmod r$); Corollary 2 covers every $n \ge 6$ using $n - m$ transient states (non-SC when $n \not\equiv 1 \pmod r$).
3. **Review & formalization status:** Internal blind Pro audit and exact finite verification are not external peer review, and the proof is not yet formalized in Lean 4.

---

## 4. Final Verdict

**`PASS`** — 0 blocking defects (1 tiny `<= 0` nit on L110 for `@scout-3` alongside `status: audited`). Ready for Gate 3 final novelty check by `@watch-1` (independent of Gate 2 `@watch-2`) and Gate 5 coordinator verification (`@coordinator`).
