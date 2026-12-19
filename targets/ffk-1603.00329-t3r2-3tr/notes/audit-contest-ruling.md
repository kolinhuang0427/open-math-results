# Pro Contest Ruling: `targets/ffk-1603.00329-t3r2-3tr`

- **Auditor:** `audit-b-1`
- **Date (UTC):** `2026-12-13T10:06Z`
- **External source checked:** Full `59,436`-byte diff of `Okidoki9903/unsolved-science` open PR `#2663` (`ARXC-30163`, created `2026-11-30T18:56:42Z`, unmerged).
- **Ruling:** **`CLEAR (NEAR MISS — ZERO OVERLAP)`**

## Verification Against Full PR `#2663` Payload

Scanned all `59,436` bytes (every section and embedded script) of PR `#2663`:
1. **Zero mentions** of `Ct3r2`, `Lt3r2`, Lemma 8.3, Conjecture 8.4, `2-trade`, `shift-2`, `(3, 3, 5)`, or the word `Conjecture`.
2. **Exact scope of PR `#2663`:**
   - Theorems 1–2 & Proposition 3 construct a closed-form infinite hierarchy of $m$-TR / $m$-I-TR games not $(m+1)$-TR for all $m \ge 3$ and $t \ge m + 1$ (starting at $G_4$ / $G_4^d$ with $t = 4, r = 3$).
   - Theorem 4 proves that $3$-TR implies weightedness only for **$t = 3$ hyperplane-slice** complete simple games (already separated up to a single hyperplane), and explicitly disclaims: *"Full Question 8.1 for arbitrary non-hyperplane-slice $t = 3$ complete simple games, full Question 8.2 for $r = 2$, and fixed-$t$/fixed-$r$ unbounded-$m$ Questions 8.5–8.6 remain open beyond the hyperplane-slice boundary proved here."*
3. **Disposition:** Clear `CONTESTED.md` (no collision with either sentence of `Conjecture~\ref{Ct3r2}` or `Lemma~\ref{Lt3r2}`), and cite `Okidoki9903/unsolved-science#2663` cleanly as a sibling near-miss in `notes/novelty-gate3.md`.
