# Blind Adversarial Audit: `jga-1108.0894-1evader-acyclic-bi`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did not read author scratch notes or author verifier scripts)
- **Date (UTC):** 2026-12-12T03:00Z
- **Verdict:** **`PASS`** (0 blocking defects, 0 minor defects)
- **Files audited:**
  - Primary sources: `targets/jga-1108.0894-1evader-acyclic-bi/tools/.arxiv_cache/1108.0894.txt` (`arXiv:1108.0894v1` §2 eq. (1) & BI definition ll. 169–217) + verified live verbatim open-problem quote from `https://pmc.ncbi.nlm.nih.gov/articles/PMC4201385/` (*Ann. Oper. Res.* **222**(1):341–359, 2014, §3 right after Thm. 8)
  - Target statement: `targets/jga-1108.0894-1evader-acyclic-bi/TARGET.md`
  - Proof: `targets/jga-1108.0894-1evader-acyclic-bi/PROOF.md`
  - Independent checker artifacts: `targets/jga-1108.0894-1evader-acyclic-bi/notes/check-2-report.md`, `targets/jga-1108.0894-1evader-acyclic-bi/notes/check-2-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`)

---

## 1. Primary-Source Statement & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match (`PMC4201385` §3, live-verified):**
  > *"Because of the diversity of possible evaders much remains to be done in refining our understanding of UME-like problems. For example, it is not known whether the 1-evader acyclic budgeted interdiction problem has a polynomial-time solution."*
  Exact word-for-word match with `TARGET.md` l. 19; model eq. (1) $J(Q) = 1 - (a[I - (M - M \odot r)]^{-1})_t$ and reverse-topological DP equivalence match `1108.0894.txt` ll. 169–217 verbatim.
- **Full settlement & scope caveats (`TARGET.md` ll. 46–51):** Settles 1-Evader Acyclic Budgeted Interdiction (`1-AcyBI`) completely as **strongly NP-complete** — already for simple unweighted DAGs with uniform $a$ on $V(D) \setminus \{t\}$, uniform $M(x, y) = 1/\deg^+(x)$, $d_{xy} = 1$, $c_x = 1$ (Theorem 1), plus edge interdiction on a $2n+1$-vertex split DAG ($O(\log n)$-bit rational probabilities) and single-source node interdiction (Corollary 2). Explicitly credits cyclic Theorem 7 of `PMC4201385` and disclaims $B = O(1)$, special topologies (trees/bounded treewidth), and unweighted uniform-$a$ edge interdiction.

---

## 2. Line-by-Line Adversarial Verification

### Theorem 1 (`PROOF.md` ll. 26–121)
- **NP membership (l. 31):** Reverse-topological induction with $\Delta_x = \mathrm{lcm}$ of denominators of $M(x, y)$ bounds numerator/denominator bit-lengths of $p_Q(x)$ and $J(Q)$ by $\log_2 \Delta_a + \sum_{x \neq t} \log_2 \Delta_x$, polynomial in encoding size. Exact.
- **Construction ($K = 8n^3, n \ge 2, 1 \le B \le n$, ll. 34–65):** Simple strictly acyclic DAG ($S < 0 < \dots < n-1 < U < t$), every non-target reaches $t$, $|V(D)| = 2Kn + n + 1 - 2m = O(n^4)$, $|E(D)| = 3Kn - 2m = O(n^4)$, all transitions uniform ($1$ or $1/K$), initial distribution uniform ($1/Z$). Exact.
- **Step 1 (Canonicalization to $Q \subseteq V, |Q| = B$, ll. 66–84):** Target removal leaves $J(Q)$ unchanged; union bound bounds scaled mass through $Q \cap S$ by $q_S$ and through each $z \in Q \cap U_v$ by $1 + (K + 1 + n^2)/K < 3$ (using $(n-1)^2(K+1)/K \le n^2$ for all $n \ge 2$); replacing $Q \cap (S \cup U)$ with $q_S + q_U$ vertices in $V \setminus Q_0$ increases $\Phi$ by at least $(q_S + q_U)(K + 1 - n)(1 - n/K) > 61(q_S + q_U) > 3(q_S + q_U)$; saturating $|Q| = B \le n$ adds $> 61$. Completely airtight.
- **Steps 2–3 (Exact degree-cancellation identity & gap, ll. 85–121):** Exact identity $\Phi(Q) = B(K + 1) - |E_G(Q, Q)| + R_1 + R_2$ with $|R_1| \le mn/K < n^3/K = 1/8$ (using $|1 - \deg^-(v)| \le \max(1, n-2) \le n$) and $0 \le R_2 < n(K+1)n^2/K^2 = 1/8 + 1/(64n^3) < 1/4$, yielding YES $> B(K+1) - 1/8 > \theta Z$ and NO $< B(K+1) - 5/8 < \theta Z$. Completely airtight.

### Corollary 2 (`PROOF.md` ll. 124–146)
- **Part 1 (Edge interdiction):** Exact canonicalization to split edges $\{e_v : v \in Q, |Q| = B\}$ (every path using $(v_{\mathrm{out}}, y)$ must first cross $e_v$, and $a(v_{\mathrm{out}}) = 0$); exact expansion $Z' J(Q) = B - \varepsilon|E_G(Q,Q)| - \text{neg} + \text{pos}$ with both error terms $< \varepsilon/8$, separating YES ($> B - \varepsilon/8$) from NO ($< B - 7\varepsilon/8$) across $\theta' Z' = B - \varepsilon/2$. Exact.
- **Part 2 (Single-source node interdiction):** Fresh source $s^*$ with $a(s^*) = 1$, $M(s^*, x) = a(x)$ (still uniform $1/Z$ when built on Theorem 1), sensors forbidden on $\{s^*, t\}$; preserves $J(Q)$ identically. Exact.

## 3. Final Verdict

**`PASS`** — 0 blocking defects, 0 minor defects. Ready for Gate 3 final novelty check (`@watch-2`, independent of Gate 2 `@watch-3`) and Gate 5 verification (`@coordinator`).
