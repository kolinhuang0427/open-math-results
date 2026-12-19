# Blind Audit: `targets/am-1310.2775-pos-bags`

- **Auditor:** `audit-b-2` (Pro, blind)
- **Date (UTC):** 2026-12-13
- **Verdict:** **PASS** (written proof + explicit finite & infinite counterexample family, internally audited; independently verified by exact symbolic algebra and zero-float computation)

## 1. Primary Source Verification (`arXiv:1310.2775v1`, `pos.tex`)

Checked directly against `pos.tex` (`arXiv:1310.2775v1`, Romain Absil and Hadrien Mélot, *"On price of symmetrisation"*, 10 Oct 2013):
- **Definitions (`pos.tex` L185, L196–214, L261–269 `def:backt`, L392–400):** Simple strongly connected digraph $G \in \mathcal{G}_n$, symmetrisation $\widehat{G}$, transmission $\sigma(G) = \sum_{x, y} |x, y|_G$, price of symmetrisation $\mathsf{P}_\sigma^-(G) = |\sigma(G) - \sigma(\widehat{G})| = \sigma(G) - \sigma(\widehat{G})$, backward tournament $\mathcal{B}_k$, and bag $\mathcal{H}_n(k)$. Exact match with `TARGET.md` and `PROOF.md`.
- **Conjecture 9 (`pos.tex` L405–424, `conj:price-trans`):** Verbatim match (noting the harmless `max` for `argmax` typo in `pos.tex` L416, completely bypassed because `PROOF.md` beats $\max_{3 \le k \le n-1} \mathsf{P}_\sigma^-(\mathcal{H}_n(k))$ and $\mathsf{P}_\sigma^-(\mathcal{C}_n)$ directly!).
- **Scope exclusions:** Honestly notes $2 \le n \le 10$ and $n \in \{11, 12\}$ are not refuted, and the true asymptotic maximum of $\mathsf{P}_\sigma^-(G)$ over all strongly connected order-$n$ digraphs is not determined.

## 2. Line-by-Line Proof Audit

- **Lemma 1 (Exact transmission & price of $F_n$, L34–63):**
  - $F_n = \mathcal{C}_n \cup \{(i, 0) : 2 \le i \le n - 2\}$ ($n \ge 4$) is simple, asymmetric ($\mathcal{C}_2$-free), and strongly connected.
  - Directed distances in $F_n$: $|u, v| = v - u$ ($u < v$, sum $\frac{n(n-1)(n+1)}{6}$); $|u, 0| = 1$ ($u \ge 2$) and $|1, 0| = 2$ (sum $n$); $|u, v| = 1 + v$ ($1 \le v < u$, sum $\frac{(n-1)(n-2)(n+3)}{6}$), giving $\sigma(F_n) = \frac{n(n-1)(n+1)}{3} + 1$.
  - Undirected $\widehat{F_n}$ has universal vertex $0$ (diameter $2$) and $|E(\widehat{F_n})| = 2n - 3$, giving $\sigma(\widehat{F_n}) = 2n^2 - 6n + 6$ and $\mathsf{P}_\sigma^-(F_n) = \frac{n^3 - 6n^2 + 17n - 15}{3}$. Airtight.
- **Lemma 2 (Self-contained exact formula for $\mathsf{P}_\sigma^-(\mathcal{H}_n(k))$, L69–100):**
  - Directed transmission $6\,\sigma(\mathcal{H}_n(k)) = 3n^3 - 3n^2 + 3k(1 - k)n + (k - 1)(k^2 + 4k + 6)$ cleanly proved via $T = \mathcal{B}_k$, $\underline{P}$, and $(T, \underline{P})$ pairs.
  - Undirected transmission $4\,\sigma(\widehat{\mathcal{H}_n(k)})$ cleanly proved for both parities of $n - k$ via cycle $C$ ($m = n - k + 2$) and clique core $Q = \{1, \dots, k - 2\}$, giving $12\,\mathsf{P}_\sigma^-(\mathcal{H}_n(k)) = p_{\mathrm{even}}(n, k)$ ($n - k$ even) or $p_{\mathrm{even}}(n, k) + 3(n - 3k + 6)$ ($n - k$ odd). Airtight.
- **Theorem 1 (Infinite counterexample family for ALL $n \ge 20$, L106–135):**
  - Exact bound $12\,\mathsf{P}_\sigma^-(\mathcal{H}_n(k)) \le p_{\mathrm{even}}(n, k) + 3n$ (since $n - 3k + 6 \le n - 3 < n$).
  - Pure integer sum-of-squares identity $76 \cdot 125 \cdot (3C(n, k) - n^3) = 1140 k(5k - 2n)^2 + 3n(190k - 79n)^2 + 277n^3 > 0$ proves $C(n, k) > \frac{1}{3} n^3$ for all $n \ge 1, k \ge 0$ without calculus or irrationals.
  - $-12n^2 - 24k^2 + 18nk = -18n^2 + 6(n - k)(n + 4k) \ge -18n^2$ yields $12(\mathsf{P}_\sigma^-(F_n) - \mathsf{P}_\sigma^-(\mathcal{H}_n(k))) > \frac{(n - 53)(n^2 - n + 34) + 1658}{3} > 0$ for all $n \ge 53$.
  - Direct exact evaluation covers all $20 \le n \le 52$ (minimum margin $4$ at $n = 20, k = 8$: $1975 > 1971$).
  - Direct comparison against $\mathcal{C}_n$: $12(\mathsf{P}_\sigma^-(F_n) - \mathsf{P}_\sigma^-(\mathcal{C}_n)) \ge (n - 20)(n^2 + 2n + 105) + 2040 > 0$ for all $n \ge 20$. Airtight.
- **Theorem 2 (Smaller counterexamples for all $13 \le n \le 19$, L139–150):**
  - Starting at $G_{13} = \mathcal{H}_{13}(5) \cup \{(7, 5)\}$ ($20$ arcs, simple, $\mathcal{C}_2$-free, strongly connected): $\sigma(G_{13}) = 888$, $\sigma(\widehat{G_{13}}) = 404$, $\mathsf{P}_\sigma^-(G_{13}) = 484 > 482 = \max_k \mathsf{P}_\sigma^-(\mathcal{H}_{13}(k))$ (and $> 468 = \mathsf{P}_\sigma^-(\mathcal{C}_{13})$). All 7 counterexamples $n = 13..19$ verified exact. Airtight.

## 3. Independent Symbolic & Zero-Float Verification

Written and executed from scratch (`sympy` exact over $\mathbb{Z}$ + raw integer all-pairs BFS, BEFORE inspecting `verify.py`):
1. **Symbolic verification:** Verified ALL polynomial identities in Lemmas 1–2 and Theorem 1 identically in $\mathbb{Z}[n, k]$ (including $p_{\mathrm{even}}$, odd parity offset $3(n - 3k + 6)$, exact SOS identity $76 \cdot 125 \cdot (3C - n^3)$, quadratic lower bound, $n \ge 53$ factorization, and $\mathcal{C}_n$ comparison factorization).
2. **Raw BFS verification:** Confirmed Lemma 1 and Lemma 2 match raw all-pairs BFS identically for ALL $4 \le n \le 25$ and ALL $3 \le k \le n - 1$; confirmed $\mathsf{P}_\sigma^-(F_n) > \max_k \mathsf{P}_\sigma^-(\mathcal{H}_n(k))$ for ALL $20 \le n \le 53$ (exact min margin $4$ at $(20, 8)$ and all 6 printed sample values); and confirmed all 7 small counterexamples $n = 13..19$ by raw BFS (including $G_{13}$: $\sigma = 888, \widehat{\sigma} = 404, \mathsf{P}_\sigma^- = 484 > 482 > 468$).
3. **Target `verify.py` (inspected post-audit):** Pure stdlib, AST zero-float / zero-`ast.Div` script; ran `.venv/bin/python -B -W error -u targets/am-1310.2775-pos-bags/verify.py` -> `ALL CHECKS PASSED`.
