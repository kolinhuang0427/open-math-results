# Independent Audit: `peters-elkind-1507.03474-wbpref-sns`

- **Auditor:** `@audit-1` (strict blind independent audit; `notes/` and prior author board posts unread)
- **Date:** `2026-12-29`
- **Verdict:** **PASS**
- **Result Label:** `written proof, internally audited`
- **Exact Verification Command:**
  ```bash
  .venv/bin/python -B -W error -u targets/peters-elkind-1507.03474-wbpref-sns/verify.py
  ```

## Audited Artifacts (SHA-256)
- `targets/peters-elkind-1507.03474-wbpref-sns/TARGET.md`: `9836995545825045c8e6eb93bf8e97a049b8da519ee38274d6ee9242b4be4099` (`98369955`)
- `targets/peters-elkind-1507.03474-wbpref-sns/PROOF.md`: `a6ef36595b2509112aaa56e65defd2d5d513fe52a53c051c9836e37a3de81617` (`a6ef3659`)
- `targets/peters-elkind-1507.03474-wbpref-sns/verify.py`: `929f581710ce1be596a72e862b2e43b4d5fbd8b2369b3522230df6c2d56e49fb` (`929f5817`)
- Primary source `tools/.arxiv_cache/eprint/1507.03474.src` (`ResultsTable.tex`, `tex/2-Preliminaries.tex`, `tex/6-Applications.tex`, `tex/Appendix.tex`): `361e7d754f5b0efbe8be5700144cdb8f1e4fbf65c9e30fcfc61fdf6aa3fdc3c9` (`361e7d75`)

---

## 1. Primary-Source Statement Fidelity

Checked verbatim against `tools/.arxiv_cache/eprint/1507.03474/` (Dominik Peters and Edith Elkind, *"Simple Causes of Complexity in Hedonic Games"*, *IJCAI 2015*, `arXiv:1507.03474v1`):

1. **Table 1 (`ResultsTable.tex` L35):** `$\mathcal{WB}$-preferences (no ties)\:\:\:& \open & \knownP & \knownP & \newNPCwasopen & \newNPC \\` (`SNS` column is `\open`).
2. **$\mathcal{WB}$-preferences model (`tex/6-Applications.tex` L76–81, `tex/Appendix.tex` L545–555):** Agents have strict individual orders $\succ_i$ over $N$ and compare coalitions lexicographically by `(worst member, best member)` over $S \setminus \{i\}$ for $|S| \ge 2$ and $(i, i)$ for $\{i\}$ (matching `Appendix.tex` L547/L555: $\mathcal{W}_i(\{i, j\}) = j$ for both $j \neq i$ and $j = i$). `PROOF.md` handles both `WB_ALL_ACC` ($i$ minimum) and `WB_UNACC` ($i$ placed between $\pi(i)$ and the tail).
3. **`SNS` definition (`tex/2-Preliminaries.tex` L44–53):** Exact match to Karakaya's reachability and strict improvement condition for nonempty $H \subseteq N$.

---

## 2. Line-by-Line Mathematical Verification

1. **Membership (§2, `PROOF.md` L22–24):** `SNS`-VERIFICATION $\in \mathsf{coNP}$ (witness $(H, \pi')$ verified in $O(n^2)$) and `SNS`-EXISTENCE $\in \Sigma_2^P$. Verified.
2. **Construction & Invariants (I1)–(I5) (§3, `PROOF.md` L28–55):**
   - Given `3-CNF` $\varphi = C_0 \land \dots \land C_{q-1}$ ($q \ge 2$), each $L_{j,a}$ has length $s \ge 1$ (by Step 3), so $E_0$ is simple with $|V_0| = O(q^2)$ and $|E_0| = O(q^2)$; subdivision gives $|N| = |V_0| + 2|E_0| = O(q^2)$ (even).
   - Verified `above(i)` partition: $i \in V_0 \implies \mathrm{above}(i) \subseteq D_{\mathrm{node}}$; $i = w_e \in W_{\mathrm{node}} \implies \mathrm{above}(w_e) = \{\pi(y)\} \subseteq V_0$; $i \in D_{\mathrm{node}} \implies \mathrm{above}(i) = \emptyset$.
   - Verified all five invariants:
     - **(I1):** $|\{a, \pi(a)\} \cap \mathrm{above}(i)| \le 1$ (since $D_{\mathrm{node}}$ contains no matched pairs and $|\mathrm{above}(w_e)| = 1$).
     - **(I2):** $(i, v) \in E \implies (\pi(v), \pi(i)) \notin E$ (every edge touches $W_{\mathrm{node}}$, whose partner in $D_{\mathrm{node}}$ is isolated).
     - **(I3):** $A_{\mathrm{above}}$ is acyclic (all arcs flow strictly $W_{\mathrm{node}} \to V_0 \to D_{\mathrm{node}}$).
     - **(I4):** $i, \pi(i) \notin \mathrm{above}(i)$ (each vertex and its partner lie outside the target layer of `above`).
     - **(I5):** $\mathrm{above}(i) \cap \mathrm{above}(\pi(i)) = \emptyset$ (for $i \in W_{\mathrm{node}} \cup D_{\mathrm{node}}$, one partner is in $D_{\mathrm{node}}$; for $i \in V_0$, $i \neq \pi(i)$ and each $d_e \in D_{\mathrm{node}}$ belongs to $\mathrm{above}(x)$ for the unique source $x$ of edge $e \in E_0$).
3. **Claim A (`PROOF.md` L60–61):** Independently verified in full, including tautological clauses ($x \lor \neg x$) and repeated literals within a clause:
   - Every internal path vertex in $G_0$ has in-degree $1$ and out-degree $1$, so every simple directed cycle in $G_0$ traverses $h_0 \to h_1 \to \dots \to h_{q-1} \to h_0$ ($q \ge 2$) choosing exact one literal occurrence $(j, a_j)$ per clause $C_j$.
   - Hubs and placeholders pair with isolated vertices; the only non-isolated pairs are complementary literal pairs across distinct clauses $j_1 < j_2$, so pair-independence $\iff$ mutual consistency of chosen literals $\iff$ $\varphi$ satisfiable.
   - Subdivision inserts $w_e$ paired with isolated $d_e$, preserving simple cycles and pair-independence bijectively (every cycle has length $\ge 4q \ge 8 \ge 2$).
4. **Claim B (`PROOF.md` L63–81):**
   - ($\Leftarrow$): Simple pair-independent cycle $v_0 \to \dots \to v_{r-1} \to v_0$ yields $H = \{v_0, \dots, v_{r-1}\}$ ($H \cap \pi(H) = \emptyset$) replacing $\{v_t, \pi(v_t)\}$ with $\{v_t, \pi(v_{t+1})\}$, reaching $\pi'$ and strictly improving every $v_t \in H$.
   - ($\Rightarrow$): For any `SNS`-blocking $(H, \pi')$ of $\pi_{\mathrm{pair}}$:
     - Since $\pi(i) \succ_i i$ under both `WB_ALL_ACC` and `WB_UNACC`, $|\pi'(i)| \ge 2$ for all $i \in H$.
     - **$\pi(i) \notin \pi'(i)$:** If $\pi(i) \in \pi'(i)$, then $w_i(\pi') = \pi(i)$ and $\emptyset \neq \pi'(i) \setminus \{i, \pi(i)\} \subseteq \mathrm{above}(i)$. Taking $z \in \pi'(i) \setminus \{i, \pi(i)\}$: $z \in H$ contradicts **(I1)** (whether $\pi(z) \in \pi'(i)$ or $\pi(z) \notin \pi'(i)$); hence $z \in N \setminus H$. Then $\pi(i) \notin H$ contradicts reachability (two non-deviators $z, \pi(i)$ merged from distinct pairs), while $\pi(i) \in H$ yields $z \in \mathrm{above}(i) \cap \mathrm{above}(\pi(i))$, contradicting **(I5)**.
     - **$\pi(i) \notin \pi'(i)$ for all $i \in H$:** Strictness forces $\emptyset \neq \pi'(i) \setminus \{i\} \subseteq \mathrm{above}(i)$. Any $z \in (\pi'(i) \setminus \{i\}) \cap H$ gives $(i, \pi(z)) \in E$ and $(z, \pi(i)) \in E$, contradicting **(I2)**. Thus $\pi'(i) \setminus \{i\} \subseteq N \setminus H$, so reachability + **(I1)** forces $\pi'(i) = \{i, x_i\}$ with $x_i \in N \setminus H$, $h_i = \pi(x_i) \in H$, $(i, h_i) \in E$, and $h_i \neq i$ by **(I4)**. Injectivity of $f(i) = h_i$ on finite $H$ yields a simple pair-independent cycle in $G$, so $\varphi$ is satisfiable by Claim A.
5. **Claim C (`PROOF.md` L83–100):**
   - For any `CR`-stable $\mu \neq \pi_{\mathrm{pair}}$, let $W = \{i \in N : (\pi(i), \pi(i)) >_{\mathrm{lex}} \mathrm{wb}_i(\mu)\}$.
   - **Step 1 ($W \neq \emptyset$):** If $W = \emptyset$, then $w_i(\mu) \succeq_i \pi(i) \succ_i i$ for all $i$. Any block $C \in \mu$ with $|C| \ge 3$ gives $z_i \in C \setminus \{i, \pi(i)\} \subseteq \mathrm{above}(i)$ for every $i \in C$, forming a cycle in $A_{\mathrm{above}}$, contradicting **(I3)**. Otherwise $\mu$ is a perfect matching $\neq \pi_{\mathrm{pair}}$; any $\{i, z\} \in \mu$ with $z \neq \pi(i)$ has $z \in \mathrm{above}(i)$, and checking $i \in V_0$ vs $i \in W_{\mathrm{node}}$ forces $w_z(\mu) = i \prec_z \pi(z)$, so $z \in W$, contradiction.
   - **Step 2:** $i \in W \implies \pi(i) \notin W$ (else $\{i, \pi(i)\}$ `CR`-blocks $\mu$).
   - **Step 3:** $x \in \pi(W) \implies \mu(x) \setminus \{x\} \subseteq W$ (every $z \in \mu(x) \setminus \{x\}$ satisfies $z \succeq_x \pi(x)$, so either $z = \pi(x) \in W$ or $z \in \mathrm{above}(x)$, which again forces $w_z(\mu) \preceq_z x \prec_z \pi(z) \implies z \in W$).
   - **Step 4:** $\pi' = \{\{i, \pi(i)\} : i \in W\} \cup \{B \setminus W : B \in \mu,\; B \setminus W \neq \emptyset,\; B \cap \pi(W) = \emptyset\}$ is a valid partition (by Steps 2–3, no $u \notin W \sqcup \pi(W)$ can share a $\mu$-block with $\pi(W)$), reachable from $\mu$ by $W$, strictly improving every $i \in W$. Thus $W$ `SNS`-blocks $\mu$.
6. **Conclusion (§5):** $\varphi \in \mathsf{3\text{-}UNSAT} \iff$ game admits an `SNS`-stable partition $\iff \pi_{\mathrm{pair}}$ is `SNS`-stable. Both `coNP`-hardness of `SNS`-EXISTENCE and `coNP`-completeness of `SNS`-VERIFICATION follow under both `WB_ALL_ACC` and `WB_UNACC`.

---

## 3. Computational Verification

1. **Verbatim `verify.py` execution:**
   Command: `.venv/bin/python -B -W error -u targets/peters-elkind-1507.03474-wbpref-sns/verify.py` (exit `0`)
   ```text
   PASS: invariants_I1_I5=OK, 3cnf_cases=14, exhaustive_n8_partitions=16560, ast_clean=True
   ```
2. **AST inspection:** `345` lines, `3343` AST nodes, imports `['ast', 'itertools', 'random']` (pure stdlib), `0` floats, `0` `/` divisions, `0` `//` divisions, `0` `**` powers, `22` `assert` statements, `trailing_nl=True`.

---

## 4. Defects & Minor Nits

- **Blocking defects:** **None (`0`).**
- **Minor non-blocking nits (`N1–N3`):**
  - **N1 (`PROOF.md` L61):** Claim A parenthetically references sibling slug `peters-elkind-1507.03474-wpref-sns` (though the summary sentence right after it captures the complete argument, which we verified independently above).
  - **N2 (`PROOF.md` L66):** Claim B($\Leftarrow$) reuses $h_0, \dots, h_{r-1}$ for vertices of an arbitrary cycle in $G$, overlapping with the hub notation $h_0, \dots, h_{q-1}$ from §3 (harmless).
  - **N3 (`verify.py` L23):** Unused import `random`.

---

## 5. Caveats & Gate 3 Residuals

- **R1 (Scope — `WB`-preferences on $S \setminus \{i\}$ & upper bound):** As honestly flagged in `TARGET.md`, this settles `SNS`-VERIFICATION ($\mathsf{coNP}$-complete) and proves `SNS`-EXISTENCE is $\mathsf{coNP}$-hard (and in $\Sigma_2^P$) for `$\mathcal{WB}$-preferences (no ties)` under both `WB_ALL_ACC` and `WB_UNACC` (`ResultsTable.tex` L35 `\open`); whether `SNS`-EXISTENCE is also $\mathsf{NP}$-hard or $\Sigma_2^P$-complete remains open.
- **R2 (2015–2026 literature novelty check):** Gate 3 should confirm via Semantic Scholar / OpenAlex / zbMATH / MathSciNet citers of Peters & Elkind (*IJCAI 2015*, `arXiv:1507.03474`), Cechlárová–Hajduková (2004a), and Aziz–Brandl (2012) (2015–2026) that no subsequent paper already proved $\mathsf{coNP}$-hardness of `SNS`-existence for $\mathcal{WB}$-preferences (no ties).
