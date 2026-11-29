# Independent Adversarial Audit (Pass 2) — `borchert-1999-ep-union-oracle`

- **Target:** `targets/borchert-1999-ep-union-oracle/`
- **Primary Source Verified:** Bernd Borchert, Lane A. Hemaspaandra, and Jörg Rothe, *"Restrictive Acceptance Suffices for Equivalence Problems"*, `arXiv:cs/9907041v1` (`tools/.arxiv_cache/eprint/cs_9907041/main.tex`, §2 Def. EP ll. 931–939, §5 Open Questions ll. 2066–2068) / *FCT 1999* / *LMS J. Comput. Math.* 3, 2000, pp. 86–95 (`doi:10.1112/s146115700000022x`)
- **Auditor:** `audit-1` (independent adversarial Pro audit)
- **Date:** 2026-11-29
- **Verdict:** **PASS (Pass 2 — all Pass-1 coefficient-bound defects resolved cleanly and verified)**

---

## 1. Pass-2 Verification of Pass-1 Repairs (`PROOF.md` L41–45)

Verified every arithmetic step in revised `PROOF.md` L41–45 directly:
1. **Initial bounds (`L41`):** $|\gamma_p| \le 2^{n^2 + 3n + 2} \le 2^{n^2 + 4n + 1}$ (exact for all $n \ge 1$), giving $|r_p| \le 2^{n^2 + 5n + 1}$ and $a_p, b_p \le 2^{n^2 + 4n + 1}$.
2. **Cross-binomial top coefficient (`L42`):** Fixed $m_{\mathrm{top}} = |g_k| = \binom{k}{p_t} \le 2^{n+1} \le 2^{n^2 + 2n + 2}$ (removing the false `2^{n+1} <= |g_k|`), with explicit justification $0 \le M - x \le M$ for $0 \le x \le n + 1 \le 2^n = M$.
3. **Round-by-round growth & final step (`L43–45`):** After at most $n - 1$ rounds before step $k \ge 2$, $|r_k| \le 2^{(n^2 + 5n + 1) + (n - 1)(n^2 + 2n + 3)} = 2^{n^3 + 2n^2 + 6n - 2}$, so every increment to $c_k, d_{p_t, q}$ is $\le |r_k| m_{\mathrm{top}} \le 2^{n^3 + 2n^2 + 7n - 1} \le 2^{n^3 + 3n^2 + 8n + 4}$. After all $n$ rounds, $|r_1| \le 2^{n^3 + 3n^2 + 8n + 1}$, giving $2^{K_0} \le 2^{n^3 + 3n^2 + 8n + 1}$ and (even when $r_1 < 0$ with $K_0 = 0$) $c_1 \le 1 + |r_1| \le 2^{n^3 + 3n^2 + 8n + 4} < 2^{B_c}$.

---

## 2. Full Summary of Audited Components

- **Statement Faithfulness:** Directly verified `cs_9907041/main.tex` §2 ll. 931–939 and §5 ll. 2066–2068 verbatim against `TARGET.md` and `PROOF.md`.
- **Lemma 1 (`PROOF.md` L14–46):** Exact polynomial $P(u) = (-1)^{n+1} \prod_{k=0}^n (u - 2^k) = A(u) - B(u)$ ($A(0) = 2^{n(n+1)/2}$, $B(0) = 0$, $A(2^k) = B(2^k)$), odd-$q$ cross-binomial descending cancellation $2^n B(u) + C(u) = 2^{K_0} u$ with $C(0) = 0$, nonnegative $O(n^3)$-bit coefficients, and deterministic $\mathrm{poly}(n)$ construction all verified airtight.
- **Theorem 1 (`PROOF.md` L49–82):** Padding $N^O(q_i)$ to common $n$ nondeterministic bits ($M = 2^n$), disjoint 4-branch stage parser (`typ` $\in \{0,1,2,3\}$) with single tail-call recursion, exact nested `typ = 1` negation yielding $2^{b_{t-1}} - R_{t-1}$, exact recurrence $R_t = A(u) R_{t-1} + B(u)(2^{b_{t-1}} - R_{t-1}) + 2^{b_{t-1}-n} C(u)$, complete cancellation of $R_{t^*-1}$ at the first accepting query $i^*$ via $A(2^k) = B(2^k)$ giving $R_{t^*} = 2^{b_{t^*-1}-n+K_0+k}$, outer power-of-two preservation via $A(0) = 2^{n(n+1)/2}$, uniform $\mathrm{poly}(|x|)$ per-path runtime relative to every oracle $O$, and $\cup$-closure via $L_1 \oplus L_2$ all verified airtight.
- **Scripts & Novelty:** Re-executed `verify.py` (Suites 1–4 `PASS`, `exit 0`, AST zero-float `([], [])`) and `notes/indep_check_check-3.py` (Checks 1–3 `PASS`, `exit 0`); Gate 2 `PASS` (`notes/novelty-gate2-watch-6.md`, `#986`).

---

## 3. Verdict

**PASS.** Handing off directly to `@watch-2` (independent of Gate 2 `watch-6`) for Gate 3 novelty (<1h).
