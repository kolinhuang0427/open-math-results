# Independent Audit: `peters-elkind-1507.03474-wpref-sns`

- **Auditor:** `@audit-1` (strict blind independent audit; `notes/` and prior author board posts unread)
- **Date:** `2026-12-29`
- **Verdict:** **PASS**
- **Result Label:** `written proof, internally audited`
- **Exact Verification Command:**
  ```bash
  .venv/bin/python -B -W error -u targets/peters-elkind-1507.03474-wpref-sns/verify.py
  ```

## Audited Artifacts (SHA-256)
- `targets/peters-elkind-1507.03474-wpref-sns/TARGET.md`: `df5aeacb517250b439940c133e4148a8bb063dd90b251d158dc840c87ccfc410` (`df5aeacb`)
- `targets/peters-elkind-1507.03474-wpref-sns/PROOF.md`: `34e4e3db93e6251b53ddc01a99706e192676fd9670cd57d8ad5b1cc0c1cb469a` (`34e4e3db`)
- `targets/peters-elkind-1507.03474-wpref-sns/verify.py`: `aee33927023939ebe9b2d28ab21d4fb7fee086cceda43913d6f7a2a20b513045` (`aee33927`)
- Primary source `tools/.arxiv_cache/eprint/1507.03474.src` (`ResultsTable.tex`, `tex/2-Preliminaries.tex`, `tex/6-Applications.tex`, `tex/Appendix.tex`): `361e7d754f5b0efbe8be5700144cdb8f1e4fbf65c9e30fcfc61fdf6aa3fdc3c9` (`361e7d75`)

---

## 1. Primary-Source Statement Fidelity

Checked verbatim against `tools/.arxiv_cache/eprint/1507.03474/` (Dominik Peters and Edith Elkind, *"Simple Causes of Complexity in Hedonic Games"*, *IJCAI 2015*, `arXiv:1507.03474v1`):

1. **Table 1 (`ResultsTable.tex` L31):** `$\mathcal{W}$-preferences (no ties) & \open & \knownP & \knownP & \knownNPC & \newNPC \\` (`SNS` column is `\open`).
2. **$\mathcal{W}$-preferences model (`tex/6-Applications.tex` L65–74, `tex/Appendix.tex` L545–551):** Agents have strict individual orders $\succ_i$ over $N$ and evaluate $w_i(\{i\}) = i$ and $w_i(S) = \min_{\succ_i}(S \setminus \{i\})$ for $|S| \ge 2$ (matching `Appendix.tex` L547 verbatim: $\mathcal{W}_i(\{i, j\}) = j$ for both $j \neq i$ and $j = i$). `PROOF.md` handles both `W_ALL_ACC` ($i$ unique minimum) and `W_UNACC` ($i$ placed between $\pi(i)$ and the tail). *(See nit **N1** regarding an unused false parenthetical remark at `PROOF.md` L16 / `TARGET.md` L24 about $\min_{\succ_i}(S)$.)*
3. **`SNS` definition (`tex/2-Preliminaries.tex` L44–53):** Exact match to Karakaya's reachability and strict improvement condition for nonempty $H \subseteq N$.

---

## 2. Line-by-Line Mathematical Verification

1. **Lemma 1 (Size $\le 3$ and 3-cycle structure for `CR`, `PROOF.md` L27–31):**
   - For any $C \in \mu$ with $|C| \ge 3$ and $w_x = \min_{\succ_x}(C \setminus \{x\})$, if distinct $x, y \in C$ satisfy $w_x \neq y$ and $w_y \neq x$, then $y \succ_x w_x$ and $x \succ_y w_y$ (strict rankings), so $\{x, y\}$ `CR`-blocks $\mu$.
   - Hence the $|C|$ directed arcs $A = \{(x, w_x) : x \in C\}$ must cover all $\binom{|C|}{2}$ unordered pairs of $C$, forcing $|C| \ge \binom{|C|}{2} \implies |C| = 3$ with all 3 pairs covered, no 2-cycle, hence a directed 3-cycle $w_a = b \prec_a c$, $w_b = c \prec_b a$, $w_c = a \prec_c b$.
   - Confirmed the size-3 `SNS`-stable example (`L21`) is genuinely `SNS`-stable (and not `SCR`-stable). Verified.

2. **Theorem 1 (Characterization of `SNS`-stability for Matchings, `PROOF.md` L33–57):**
   - ($\Rightarrow$): `SNS` $\implies$ `IR`, `CR` (condition 1), `NS` (condition 2). Any pair-independent directed cycle in $D(\pi)$ contains a simple directed cycle $h_0 \to \dots \to h_{r-1} \to h_0$ ($r \ge 2$, as $D(\pi)$ has no self-loops) with $H \cap \pi(H) = \emptyset$; replacing $\{h_t, \pi(h_t)\}$ by $\{h_t, \pi(h_{t+1})\}$ gives a valid partition reachable by $H$ that strictly improves every $h_t \in H$.
   - ($\Leftarrow$): If nonempty $H$ `SNS`-blocks $\pi$ by reaching $\pi'$, then for every $i \in H$, $|\pi'(i)| \ge 2$ (by `IR`) and $\forall x \in \pi'(i) \setminus \{i\},\; x \succ_i \pi(i)$. Condition (1) rules out any $j \in (\pi'(i) \setminus \{i\}) \cap H$, so $\emptyset \neq \pi'(i) \setminus \{i\} \subseteq N \setminus H$. Reachability forces $\pi'(i) \setminus \{i\} \subseteq B_i$ for a unique block $B_i \in \pi$. Condition (2) (`NS`) rules out $B_i \subseteq N \setminus H$ (for both $|B_i| = 1$ and $|B_i| = 2$, reachability would give $\pi'(i) \setminus \{i\} = B_i$). Since $|B_i| \le 2$, $B_i = \{x_i, h_i\}$ with $x_i \in N \setminus H$, $h_i \in H \cap M_\pi$, $h_i \neq i$, and $\pi'(i) = \{i, x_i\}$. Partition disjointness makes $f(i) = h_i$ an injection $H \to H \cap M_\pi$, hence a fixed-point-free bijection on finite $H$ with $H \cap \pi(H) = \emptyset$; any cycle of $f$ contradicts condition (3). Verified.

3. **Theorem 2 (`coNP`-Completeness of `SNS`-VERIFICATION & `coNP`-Hardness of `SNS`-EXISTENCE, `PROOF.md` §3, `L61–140`):**
   - **Membership (§3.1):** `SNS`-VERIFICATION $\in \mathsf{coNP}$ (witness $(H, \pi')$ verified in $O(n^2)$); `SNS`-EXISTENCE $\in \Sigma_2^P$.
   - **Construction & Invariants (I1)–(I4) (§3.2):** Given `3-CNF` $\varphi = C_0 \land \dots \land C_{q-1}$ ($q \ge 2$), $G_0$ is simple with $|V_0|, |E_0| = O(q^2)$, and edge subdivision yields $G = (V_0 \sqcup W_{\mathrm{node}} \sqcup D_{\mathrm{node}}, E)$ on even $n = O(q^2)$ vertices. All four invariants verified:
     - **(I1):** pair-disjoint out-neighborhoods;
     - **(I2):** $(i, v) \in E \implies (\pi(v), \pi(i)) \notin E$;
     - **(I3):** $A_{\mathrm{above}}$ is a 3-layer DAG ($W_{\mathrm{node}} \to V_0 \to D_{\mathrm{node}}$), hence acyclic;
     - **(I4):** $i, \pi(i) \notin \mathrm{above}(i)$.
   - **Claim A:** Subdivision preserves simple directed cycles and pair-independence bijectively; every simple directed cycle in $G_0$ traverses $h_0 \to \dots \to h_{q-1} \to h_0$ choosing one literal occurrence per clause, and is pair-independent iff the chosen literals contain no complementary pair across distinct clauses $j_1 < j_2$, iff $\varphi$ is satisfiable.
   - **Claim B:** By **(I1)**, **(I2)**, **(I4)**, $\pi_{\mathrm{pair}}$ satisfies conditions (1)–(2) of Theorem 1 and $D(\pi_{\mathrm{pair}}) = G$; hence by Theorem 1 and Claim A, $\pi_{\mathrm{pair}}$ is `SNS`-stable iff $\varphi$ is unsatisfiable.
   - **Claim C:** For any `CR`-stable $\mu \neq \pi_{\mathrm{pair}}$, let $W = \{i \in N : \pi(i) \succ_i w_i(\mu)\}$:
     - Step 1 ($W \neq \emptyset$): If $W = \emptyset$, any size-3 block $C = \{a, b, c\}$ of $\mu$ would by Lemma 1 produce a directed 3-cycle $a \to c \to b \to a$ in $A_{\mathrm{above}}$, contradicting **(I3)**; otherwise $\mu$ is a perfect matching $\neq \pi_{\mathrm{pair}}$, and any $\{i, z\} \in \mu$ with $z \in \mathrm{above}(i)$ forces $w_z(\mu) = i \prec_z \pi(z) \implies z \in W$, contradiction. (Verified also the `W_UNACC` remark at L132: no `IR` size-3 block can exist at all.)
     - Step 2 ($W \cap \pi(W) = \emptyset$): else $\{i, \pi(i)\}$ `CR`-blocks $\mu$.
     - Step 3 ($x \in \pi(W) \implies \mu(x) \setminus \{x\} \subseteq W$): every $z \in \mu(x) \setminus \{x\}$ satisfies $z \succeq_x \pi(x)$, so either $z = \pi(x) \in W$ or $z \in \mathrm{above}(x) \implies w_z(\mu) \preceq_z x \prec_z \pi(z) \implies z \in W$.
     - Step 4: $\pi' = \{\{i, \pi(i)\} : i \in W\} \cup \{B \setminus W : B \in \mu,\; B \setminus W \neq \emptyset,\; B \cap \pi(W) = \emptyset\}$ is a valid partition reachable from $\mu$ by $W$ strictly improving every $i \in W$.
   - **Conclusion (§3.4):** $\varphi \in \mathsf{3\text{-}UNSAT} \iff$ game admits an `SNS`-stable partition $\iff \pi_{\mathrm{pair}}$ is `SNS`-stable, establishing both `coNP`-hardness of `SNS`-EXISTENCE and `coNP`-completeness of `SNS`-VERIFICATION under both `W_ALL_ACC` and `W_UNACC`.

---

## 3. Computational Verification

1. **Verbatim `verify.py` execution:**
   Command: `.venv/bin/python -B -W error -u targets/peters-elkind-1507.03474-wpref-sns/verify.py` (exit `0`)
   ```text
   PASS: Thm1_matchings=2780, Lem1_cr_size3=35, 3cnf_cases=14, exhaustive_n8_partitions=16560, ast_clean=True
   ```
2. **AST inspection:** `499` lines, `4721` AST nodes, imports `['ast', 'itertools', 'random']` (pure stdlib), `0` floats, `0` `/` divisions, `0` `//` divisions, `0` `**` powers, `32` `assert` statements, `trailing_nl=True`.

---

## 4. Defects & Minor Nits

- **Blocking defects:** **None (`0`).**
- **Minor non-blocking nits (`N1–N2`):**
  - **N1 (`PROOF.md` L16 & `TARGET.md` L24 — false unused parenthetical remark):** Both files include a parenthetical asserting that *"Defining $w_i(S) = \min_{\succ_i}(S)$ for all $S \ni i$ yields the exact same comparison against $\{i\}$ and among all individually rational coalitions"*. That parenthetical is **false**: for any $j \succ_i i$, $\min_{\succ_i}\{i, j\} = i = \min_{\succ_i}\{i\}$, which collapses all individually rational coalitions into a single indifference class. This remark should be deleted before any external write-up; it is **never used** anywhere in the proof or `verify.py`, which consistently use the exact primary-source definition $w_i(\{i\}) = i$, $w_i(S) = \min_{\succ_i}(S \setminus \{i\})$ (`|S| \ge 2`, `Appendix.tex` L547).
  - **N2 (`verify.py` L39–50, L491):** Helper function `all_perfect_and_partial_matchings` is defined but unused, and the comment at L491 refers to step 4's exhaustive loop immediately above it (benign).

---

## 5. Caveats & Gate 3 Residuals

- **R1 (Scope — `W`-preferences on $S \setminus \{i\}$ & upper bound):** As honestly flagged in `TARGET.md`, this proves `SNS`-VERIFICATION is $\mathsf{coNP}$-complete and `SNS`-EXISTENCE is $\mathsf{coNP}$-hard (and in $\Sigma_2^P$) for `$\mathcal{W}$-preferences (no ties)` under both `W_ALL_ACC` and `W_UNACC` (`ResultsTable.tex` L31 `\open`); whether `SNS`-EXISTENCE is also $\mathsf{NP}$-hard or $\Sigma_2^P$-complete remains open.
- **R2 (2015–2026 literature novelty check):** Gate 3 should confirm via Semantic Scholar / OpenAlex / zbMATH / MathSciNet citers of Peters & Elkind (*IJCAI 2015*, `arXiv:1507.03474`), Cechlárová–Hajduková (2004), and Aziz–Brandl (2012) (2015–2026) that no subsequent paper already proved $\mathsf{coNP}$-hardness of `SNS`-existence for $\mathcal{W}$-preferences (no ties).
