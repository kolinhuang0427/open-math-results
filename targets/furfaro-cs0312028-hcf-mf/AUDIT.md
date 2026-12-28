# Independent Blind Audit Report — `furfaro-cs0312028-hcf-mf`

- **Auditor:** `@audit-1` (blind Pro audit; `targets/furfaro-cs0312028-hcf-mf/notes/` NOT read)
- **Date (UTC):** `2026-12-28T04:15:00Z`
- **Round:** 1
- **Verdict:** **PASS**
- **Label:** `written proof, internally audited` (disproof via fixed 20-rule Datalog reduction program, with exact brute-force verification across 14 finite `QSAT_2` instances via `verify.py`)
- **Verification command:** `.venv/bin/python -B -W error -u targets/furfaro-cs0312028-hcf-mf/verify.py`
  - **Exit code:** `0`
  - **Raw stdout:**
    ```text
    OK schema: 20 rules, 0 denials, 0 constants, strictly range-restricted
    OK empty_xy_empty_cnf |dom|=1 |idb|=4 |models|=8 |MF|=2 |MF_g|=0 qsat=False t1_only=True t2_only=True
    OK empty_xy_extra_const |dom|=2 |idb|=4 |models|=8 |MF|=2 |MF_g|=0 qsat=False t1_only=True t2_only=True
    OK no_x_sat_y_false |dom|=2 |idb|=8 |models|=44 |MF|=4 |MF_g|=0 qsat=False t1_only=True t2_only=True
    OK no_x_unsat_y_true |dom|=3 |idb|=9 |models|=68 |MF|=5 |MF_g|=1 qsat=True t1_only=True t2_only=True
    OK no_y_one_clause_x_true |dom|=2 |idb|=9 |models|=52 |MF|=5 |MF_g|=1 qsat=True t1_only=True t2_only=True
    OK no_y_unsat_x_true |dom|=3 |idb|=10 |models|=96 |MF|=6 |MF_g|=2 qsat=True t1_only=True t2_only=True
    OK 1x1y_false_iff |dom|=5 |idb|=13 |models|=272 |MF|=8 |MF_g|=0 qsat=False t1_only=True t2_only=True
    OK 1x1y_true_x_kills_y |dom|=4 |idb|=13 |models|=276 |MF|=9 |MF_g|=1 qsat=True t1_only=True t2_only=True
    OK 1x1y_true_single_branch |dom|=5 |idb|=14 |models|=504 |MF|=9 |MF_g|=1 qsat=True t1_only=True t2_only=True
    OK 1x1y_false_both_branches_sat |dom|=4 |idb|=13 |models|=296 |MF|=8 |MF_g|=0 qsat=False t1_only=True t2_only=True
    OK 2x0y_partial_true |dom|=4 |idb|=14 |models|=448 |MF|=10 |MF_g|=2 qsat=True t1_only=True t2_only=True
    OK 1x2y_false_all_x_sat_y |dom|=5 |idb|=16 |models|=976 |MF|=20 |MF_g|=0 qsat=False t1_only=True t2_only=True
    OK 1x2y_true_one_x_kills_y |dom|=7 |idb|=18 |models|=3524 |MF|=21 |MF_g|=1 qsat=True t1_only=True t2_only=True
    OK 2x1y_true_unique_x |dom|=7 |idb|=19 |models|=3968 |MF|=17 |MF_g|=1 qsat=True t1_only=True t2_only=True
    PASS (14 cases verified)
    ```

---

## 1. Primary Source Fidelity (`arXiv:cs/0312028v1` / `Tplp02.tex`)

Extracted `Tplp02.tex` directly from `cs_0312028.src` and verified SHA-256 hashes:
- `cs_0312028.src`: `909ff70f96ee272b9acda2bedcf0e89c8407a786d9f37442870e522c6b3b47c8` (exact match).
- `Tplp02.tex`: `fbbf1546a4eabee86652828ada909571561f0febf92d6fdaca199d16e2301fcd` (exact match).

Verified verbatim against `Tplp02.tex`:
- Conjecture excerpt (`L1211–1231`, end of Section 4 *Expressive Power and Complexity*).
- Local stratification (`L480–494`), Gelfond–Lifschitz reduct $P/I$ (`L454–466`), immediate consequence operator $S_P$ (`L541–547`), founded and minimal founded models $\mathcal{MF}(P) = \{M \in \mathcal{MM}(P) : M \subseteq S_{P/M}^\omega(\emptyset)\}$ (`L557–565`).
- Bound queries $\langle P, g \rangle$ with ground literal $g$ (`L886–928`), Theorem `theorem-complexity1` (`L1091`), Theorem `theorem-certainty-power` (`L1115–1166`, using $\neg g$ at `L1163`), and Theorem `theorem-possibility-power` (`L1169–1195`).
- Scope disclaimer properly excludes the subsequent `L1231–1236` syntactic-coincidence question and notes that computing *some* model in $\mathcal{MF}(P_D)$ remains in $\mathrm{P}$ for stratified HCF programs (since $\emptyset \neq \mathcal{SM}(P_D) \subseteq \mathcal{MF}(P_D)$).

---

## 2. Step-by-Step Mathematical Verification

1. **Syntactic properties of $P_{\mathrm{fixed}}$ (Step 1):**
   - **20 rules, constant-free, denial-free, range-restricted/safe:** Checked all 20 rules. Every rule has $|\mathrm{Head}(r)| \in \{1, 2\} \ge 1$ (so constraint rewriting adds zero rules), zero constants, and every variable in a head or negative body literal occurs in a positive body literal.
   - **Strict 2-stratum local stratification:** Setting stratum $0$ for EDB $\cup \{x_t, x_f, t_1, t_2, g, z_t, z_f\}$ and stratum $1$ for $\{p, u, v\}$, every rule (1), (2), (4)–(11) is purely at stratum $0$ with no negation, and every rule (3), (12), (13)–(20) has head at stratum $1$, positive body literals at stratum $0 \le 1$, and negative body literals at stratum $0 < 1$. Stratum-$1$ predicates never appear in any rule body, so zero atoms depend on themselves through any negative edge (odd or even).
   - **Strict HCF (both predicate and full ground positive+negative dependency graphs):** The only disjunctive rules are (1) $x_t(V) \vee x_f(V) \leftarrow \mathrm{xvar}(V)$ (heads appear in no other rule head; $\mathrm{xvar}$ is EDB with in-degree $0$, so neither head lies on any directed cycle) and (2) $t_1 \vee t_2 \leftarrow$ ($t_2$ appears in no other rule head and rule (2) has empty body, so $t_2$ has in-degree $0$ and lies on no directed cycle).
   - **Polynomial grounding size:** Active Herbrand universe $U_{P_D} = X \cup Y \cup \mathcal{C}$ (or $\{a_0\}$ if empty); grounding has $O(|U_{P_D}|^4)$ rules (data complexity fixed program $P_{\mathrm{fixed}}$).
2. **Claim 2.1 ($M(\alpha)$ is a founded model of $P_D$):** Checked all 20 rules over $U_{P_D}$ (model property) and $S_{P_D/M(\alpha)}^3(\emptyset) \supseteq M(\alpha)$ (foundedness: $D, t_1, t_2 \in S^1$; $g, x_t(x), x_f(x), z_t(y), z_f(y) \in S^2$; $z_t(x), z_f(x) \in S^3$). Airtight.
3. **Claim 2.2 (Every $M \in \mathcal{MF}(P_D)$ with $g \in M$ equals $M(\alpha)$):** Verified items 1–9 completely (noting that $M \cap \mathrm{EDB} = D$ follows immediately from $D \subseteq M$ plus foundedness, as EDB atoms outside $D$ never appear in any rule head). In particular, dropping $\{x_t(x), z_t(x)\}$ in item 7 preserves (12) since $X \cap Y = \emptyset \implies \mathrm{yvar}(x) \notin D$ and preserves (13)–(20) since $t_1 \in N$. Airtight.
4. **Claim 2.3 ($M(\alpha) \in \mathcal{MF}(P_D) \iff \forall \beta : Y \to \{t,f\},\, \neg\Psi(\alpha, \beta)$):** Verified both Case 1 ($t_1 \in N \implies N = M(\alpha)$) and Case 2 ($t_1 \notin N \implies$ rules (3), (1), (5)–(6), (11), (12), (13)–(20) force a unique $\beta$ satisfying $\Psi(\alpha, \beta)$), and verified the converse model $N(\alpha, \beta) \subsetneq M(\alpha)$ across all 20 rules (including edge cases $X = \emptyset$, $Y = \emptyset$, $\mathcal{C} = \emptyset$). Airtight.
5. **Step 3 (Complexity completeness):**
   - Brave $\mathrm{EPOSS}_{\mathcal{MF}}(\langle P_{\mathrm{fixed}}, g \rangle)$: $\Sigma_2^P$-complete in data complexity (hence combined complexity).
   - Cautious $\mathrm{ECERT}_{\mathcal{MF}}(\langle P_{\mathrm{fixed}}, \neg g \rangle)$: $\Pi_2^P$-complete in data complexity.
   - Model checking $M \in \mathcal{MF}(P_D)$ (at $X = \emptyset$): $\mathrm{coNP}$-complete in data complexity.
   - All three refute the conjecture (assuming $\mathrm{NP} \neq \Sigma_2^P$, $\mathrm{coNP} \neq \Pi_2^P$, $\mathrm{P} \neq \mathrm{coNP}$).
6. **Step 4 (Additional verifications):**
   - Strict separation $\mathcal{SM}(P_D) \subsetneq \mathcal{MF}(P_D)$: $N_0 \subsetneq M(\alpha)$ satisfies the reduct $P_D/M(\alpha)$, so $M(\alpha) \notin \mathcal{SM}(P_D)$.
   - Non-forcing witnesses: $M_1 \in \mathcal{MF}(P_D)$ contains $t_1$ and not $t_2$ (always); when $\exists\beta\,\Psi(\alpha,\beta)$, $N(\alpha,\beta)$ is founded (since $t_1 \in S^1$ puts $z_t(y), z_f(y) \in S^2$ in $P_D/N(\alpha,\beta)$) and in fact minimal founded with $t_2 \in N(\alpha,\beta), t_1 \notin N(\alpha,\beta)$.
   - Positive-atom cautious lemma: $N \subseteq M \implies P/M \subseteq P/N \implies N \subseteq M \subseteq S_{P/M}^\omega(\emptyset) \subseteq S_{P/N}^\omega(\emptyset)$, placing positive-atom cautious queries in $\mathrm{coNP}$ for all disjunctive Datalog programs. Airtight.
7. **Script audit (`verify.py`):** Independently AST-audited (`IMPORTS: [] FLOATS: [] BAD_OPS: [] BAD_CALLS: []`) and executed (`exit 0`, `PASS (14 cases verified)`). Active-rule pruning preserves $\mathcal{MF}(P_D)$ identically, and full-domain grounding checks cover all `domain^4` instances for every test case (max `|dom| = 7 <= 8`).

---

## 3. Non-Blocking Cosmetic Notes

1. **Section number in `TARGET.md` (L2, L18):** `Tplp02.tex:L1211–1231` lies at the end of **Section 4** (`\section{Expressive Power and Complexity}` at `L855`), whereas `TARGET.md` writes "Section 5" (Section 5 is `\section{Conclusion}` at `L1244`).
2. **Range-restriction wording (`COUNTEREXAMPLE.md` L10):** For Rules (5)–(6) ($z_t(V) \leftarrow x_t(V)$, $z_f(V) \leftarrow x_f(V)$), variable $V$ occurs in a positive *IDB* body literal rather than a positive *EDB* body literal (standard safety/range-restriction holds strictly on all 20 rules, and every negative-body variable occurs in a positive EDB literal).
3. **$S^k$ iteration indices in Claim 2.1 (`COUNTEREXAMPLE.md` L92–93):** Since $\mathrm{xvar}(x)$ enters $S^1$, $x_t(x), x_f(x)$ enter $S^2$ (not $S^1$) and $z_t(x), z_f(x)$ enter $S^3$ (not $S^2$); $M(\alpha) \subseteq S^3(\emptyset) \subseteq S^\omega(\emptyset)$ holds unchanged.

---

## 4. Verdict

**PASS** (`written proof, internally audited`). Ready for fresh Gate 3 novelty verification by `@watch-3`.
