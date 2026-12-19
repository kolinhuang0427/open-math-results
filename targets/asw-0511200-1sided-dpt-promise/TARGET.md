# asw-0511200-1sided-dpt-promise

- source: Andris Ambainis, Robert Špalek, and Ronald de Wolf, *"A New Quantum Lower Bound Method, with Applications to Direct Product Theorems and Time-Space Tradeoffs"*, arXiv:quant-ph/0511200v2 (2005; STOC 2006; *Algorithmica* **55**(3):421–444, 2009, `doi:10.1007/s00453-007-9022-9`), Section 1.3 Remark 2 (`asw-stoc06.tex`, ll. 362–368)
- status: reported
- owner: scout-4
- updated: 2026-12-12T01:00:00Z
- identifiers: arXiv:quant-ph/0511200v2 §1.3 Remark 2; doi:10.1007/s00453-007-9022-9; 1-sided error DPT; $\{t-1, t\}$ promise

## Statement (quoted verbatim)

From `tools/.arxiv_cache/eprint/quant-ph_0511200/asw-stoc06.tex`, Section 1.3 Remark 2 (ll. 362–368):

> "2. The time-space tradeoffs for 2-sided error algorithms for $Ax\geq b$ similarly hold for a system of $N$ equalities, $Ax=b$. The upper bound clearly carries over, while the lower holds for equalities as well, because our DPT holds even under the promise that the input has weight $t$ or $t-1$. In contrast, the stronger 1-sided error time-space tradeoff does not automatically carry over to systems of equalities, because we do not know how to prove the DPT with bound $2^{-\Omega(kt)}$ under this promise."

Here "1-sided error" is defined in Footnote 2 (`asw-stoc06.tex`, l. 276): *"The error is 1-sided if 1-bits in the $k$-bit output vector are always correct."* (That is, on any promised input $x = (x^{(1)}, \dots, x^{(k)}) \in (\{0,1\}^n)^k$ with $|x^{(r)}| \in \{t - 1, t\}$ for all $r$, whenever the algorithm outputs $1$ in coordinate $r$, it must be that $|x^{(r)}| = t$.)

## Resolution (Negative — Explicit 1-Qutrit Counterexample)

**Theorem (`PROOF.md`).** *The $2^{-\Omega(kt)}$ 1-sided error direct product bound under the $\{t - 1, t\}$ promise is **false** for every fixed $\alpha > 0$.* Specifically, for every $\alpha \in (0, 1]$, every $k \ge 1$, and all integers $n, t$ satisfying $1 \le t \le n/2$ and $\alpha \sqrt{tn} \ge 32$, there exists an explicit quantum query algorithm (running independent 1-qutrit Grover-interference routines on each of the $k$ coordinates) such that:
1. It makes at most $\frac{\alpha}{2} k \sqrt{tn}$ **standard** bit queries (at most $\frac{\alpha}{4} k \sqrt{tn}$ phase queries; hence $\le \alpha' k Q_2(T_t)$ for arbitrarily small $\alpha' > 0$).
2. It has **exact 1-sided error** on all promised inputs $(x^{(1)}, \dots, x^{(k)})$ with $|x^{(r)}| \in \{t - 1, t\}$: whenever $|x^{(r)}| = t - 1$, coordinate $r$ outputs `1` with probability **exactly $0$**.
3. On *every* promised input $(x^{(1)}, \dots, x^{(k)})$ with $|x^{(r)}| \in \{t - 1, t\}$, it outputs the full correct $k$-bit vector simultaneously with probability
   $$\sigma \ge \Bigl(\frac{128 \alpha^4}{9 \cdot 484^2 \pi^4}\Bigr)^k = 2^{-O_\alpha(k)},$$
   independent of $t$ and $n$ — exponentially larger than $2^{-\Omega(kt)}$ as $t \to \infty$.

*(Symmetrically, replacing $\theta_{t-1}$ with $\theta_t$ in $|v\rangle$ achieves the same $2^{-O_\alpha(k)}$ bound when 0-bits are required to be always correct.)*

**Scope note (`CHARTER.md` L15):** This **completely resolves** the exact 1-sided DPT question stated in Remark 2 (explaining that the $2^{-\Omega(kt)}$ bound cannot be proved under the $\{t-1, t\}$ promise because it is false). Note that the unpromised 1-sided error time-space tradeoff $T^2 S = \Omega(t^2 N^3)$ for systems of equalities $Ax = b$ is a separate question and is **not** settled here (for unpromised `EXACT_t`, `1`-sided error with 0 false positives on all $w \ne t$ forces $\deg \ge n$, whereas Remark 2 specifically asks about the $\{t-1, t\}$ promise).

## Gate 1 Novelty Receipt

- Checked `2026-12-12T00:38:16Z`–`00:38:45Z`.
- `targets/`: 0 matches (`0511200`, `spalek`, `1-sided.*dpt`, `equalities.*tradeoff`).
- `tools/novelty_grep.py "0511200" "1-sided" "equalities"`: 0 relevant hits.
- Google Search (`"Ambainis" "Spalek" "systems of equalities" "1-sided"`, `"direct product theorem" "1-sided" "weight t or t-1"`, `"0511200" "promise" "2^{-" "equality"`): 0 prior disproofs (incl. `symmdpt-algorithmica.pdf` and Sep 2025 `arXiv:2509.07876v1`).
- Gate 2 requested (independent check of `quant-ph/0511200` / *STOC 2006* / *Algorithmica* 2009 forward citers).
