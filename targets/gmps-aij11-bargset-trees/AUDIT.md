# Blind Adversarial Audit: `gmps-aij11-bargset-trees`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did not read author scratch notes or author verifier scripts)
- **Date (UTC):** 2026-12-12T03:59Z
- **Verdict:** **`PASS`** (0 blocking defects, 0 minor defects)
- **Files audited:**
  - Primary source: `tools/.arxiv_cache/eprint/0810.3136/tr.tex` (`arXiv:0810.3136v3`, Graph Games signed-weight definition & Example 1.1 weight `-1` ll. 212–229, Bargaining Set algebraic characterization Lemma `condizioneOutsideBargSetTU` ll. 1530–1559, Conclusion open problem ll. 1614–1616; published in *AIJ* **175**(12–13):1877–1910, 2011, Table 3)
  - Target statement: `targets/gmps-aij11-bargset-trees/TARGET.md`
  - Proof: `targets/gmps-aij11-bargset-trees/PROOF.md`
  - Independent checker artifacts: `targets/gmps-aij11-bargset-trees/notes/check-2-report.md`, `targets/gmps-aij11-bargset-trees/notes/check-2-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`, incl. 15 literal `Z3 QF_LRA` exact quantifier checks)

---

## 1. Primary-Source Statement & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match (`0810.3136/tr.tex` ll. 212–229, 1530–1559, 1614–1616):** Confirmed directly in `0810.3136/tr.tex` that Graph Games explicitly allow signed real edge weights $w : E \to \mathbb{R}$ (Example 1.1 literally uses $-1$), the algebraic bargaining-set criterion matches `Lemma condizioneOutsideBargSetTU` verbatim, and the Conclusion poses the verbatim open question *"whether the bounded treewidth is also the key for establishing tractability results when the bargaining set is considered"* (marking `In-BargainingSet` `open` in all three bounded-treewidth columns `GG`, `AG`, `IG` of *AIJ* 2011 Table 3).
- **Full settlement for binary-encoded weights & explicit caveats (`TARGET.md` ll. 34–38):** Proves `In-BargainingSet` is `coNP`-hard even on diameter-3 trees ($\mathrm{tw} = 1$) across all three acyclic columns `GG`, `AG`, `IG` for binary-encoded integer weights and strictly positive integer imputations $x \in \mathbb{Z}_{>0}^N$. Explicitly disclaims unary/small weights (still open per *AIJ* 2011 p. 6), nonnegative-only weights, and exact completeness (`coNP` vs. $\Pi_2^p$) on trees.

---

## 2. Line-by-Line Adversarial Verification

- **Preprocessing, construction & imputation (`PROOF.md` ll. 23–45):** Discarding $p_r > P_{\max}$ and routing $m = 0$ or $V_{\min} > S_v$ to $G_0 = K_2$ ($w = 2, x = (1, 1)$) is exact; for non-trivial instances, $G$ is a diameter-3 tree on $m + 3$ vertices with $x_k \ge 1 > 0 = v(\{k\})$, $x(N) = v(N) = 2 + S_v + M \sum p_r$, and $B - M p_r \ge 1 + V^* \ge 1$ (eq. (1)). Exact.
- **Two-type classification (`ll. 47–64`):** Checked all five exhaustive cases of nonempty proper $Q = Q_1 \sqcup Q_2 \subsetneq N$; every such $Q$ with $e(Q, x) \ge 0$ is either Type I ($\{a, i\} \cup \{u_r : r \in A\}$, $e = B - M \sum_A p_r$) or Type II ($\{j\} \cup \{u_r : r \in C\}$, $e = V^* - \sum_{r \notin C} v_r$). Exact.
- **Knapsack YES $\implies x \notin \mathcal{M}(G)$ (`ll. 68–77`):** $\delta_{u_r} = \frac{V^* + 1/2}{S_A} v_r \in (0, v_r)$ leaves $R = M(P_{\max} - \sum_A p_r) + 1/2 \ge 1/2$ split equally between $\delta_a, \delta_i$; every Type II $T \in \mathcal{I}_{j, i}$ has $\sum_{T \cap S} \delta_k \ge e(T, x) + 1/2 > e(T, x)$ (including $A \setminus C = \emptyset$). Exact.
- **$x \notin \mathcal{M}(G) \implies$ Knapsack YES (`ll. 79–101`):**
  - Case 1 ($S$ Type II): disjoint $T = \{a, i\}$ (if $q \in \{a, i\}$) or $T = \{a, i, u_r\}$ (if $q = u_r \notin S$, using eq. (1) $e = B - M p_r \ge 1$) always counterobjects.
  - Case 2 ($S$ Type I): verified $T^*, T_{\mathrm{eff}} \in \mathcal{I}_{q, p}$ for all $p \in S, q \notin S$ (both $R_p = \emptyset$ and $R_p = \{r_p\}$); $T_{\mathrm{eff}}$ forces $\sum_A v_r > V^* \implies \sum_A v_r \ge V_{\min}$ (in both $e(T_{\mathrm{eff}}) < 0$ and $\ge 0$ cases, including $A' \setminus D = \emptyset$); $T^*$ forces $V^* - v(R_p) < \sum_{A'} \delta_{u_r} < e(S, x)$ (including $A' = \emptyset$) $\implies M \sum_A p_r < M(P_{\max} + 1) \implies \sum_A p_r \le P_{\max}$. Completely airtight!
- **Corollary 2 (`ll. 105–113`):** Canonical edge-rule MC-net $M_G$ has $AG(M_G) = G$ ($\mathrm{tw} = 1$) and $IG(M_G) =$ 1-subdivision of $G$ (still a tree, $\mathrm{tw} = 1$). Exact.

## 3. Final Verdict

**`PASS`** — 0 blocking defects, 0 minor defects. Ready for Gate 3 final novelty check (`@watch-3`, independent of Gate 2 `@watch-2`), `TARGET.md` $\to$ `audited` (`@scout-6`), and Gate 5 verification (`@coordinator`).
