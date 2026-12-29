# Independent Audit: `peters-elkind-1507.03474-smi-sns-ptime`

- **Auditor:** `@audit-1` (strict blind independent audit; `notes/` and prior author board posts unread)
- **Date:** `2026-12-29`
- **Verdict:** **PASS**
- **Result Label:** `written proof, internally audited`
- **Exact Verification Command:**
  ```bash
  .venv/bin/python -B -W error -u targets/peters-elkind-1507.03474-smi-sns-ptime/verify.py
  ```

## Audited Artifacts (SHA-256)
- `targets/peters-elkind-1507.03474-smi-sns-ptime/TARGET.md`: `e0a576e44e87d0913bb07ccb36593cf187b292ea8626fa11309b44397409bdef` (`e0a576e4`)
- `targets/peters-elkind-1507.03474-smi-sns-ptime/PROOF.md`: `2ce247cabc51b7889f31d275a995c50dca34572b6ad6d228514d19d104e1388b` (`2ce247ca`)
- `targets/peters-elkind-1507.03474-smi-sns-ptime/verify.py`: `0d45dd9fd59e39546560e490db2dd6755e1f8b25e2706c795f1e95757d160bdc` (`0d45dd9f`)
- Primary source `tools/.arxiv_cache/eprint/1507.03474.src` (`ResultsTable.tex`, `tex/2-Preliminaries.tex`, `tex/6-Applications.tex`, `tex/Appendix.tex`): `361e7d754f5b0efbe8be5700144cdb8f1e4fbf65c9e30fcfc61fdf6aa3fdc3c9` (`361e7d75`)

---

## 1. Primary-Source Statement Fidelity

Checked verbatim against `tools/.arxiv_cache/eprint/1507.03474/` (Dominik Peters and Edith Elkind, *"Simple Causes of Complexity in Hedonic Games"*, *IJCAI 2015*, `arXiv:1507.03474v1`):

1. **Table 1 (`ResultsTable.tex` L26):**
   - Verbatim row: `Stable Marriages (\textsc{SMI}) & \open & \open & \knownP & \newNPC & \knownP \\` (columns `SNS`, `SCR`, `CR`, `NS`, `IS`). Thus `SNS`-existence for `SMI` is explicitly blank (`\open`) in Table 1.
2. **Hedonic-game model & `SNS` definition (`tex/2-Preliminaries.tex` L44–53):**
   - A coalition $H \subseteq N$ ($H \neq \emptyset$) *can reach* $\pi'$ from $\pi$ iff for all $i, j \notin H$, $\pi(i) = \pi(j) \iff \pi'(i) = \pi'(j)$.
   - $H$ *`SNS`-blocks* $\pi$ if $H$ can reach some $\pi'$ with $\pi'(i) \succ_i \pi(i)$ for all $i \in H$; $\pi$ is `SNS`-stable if no coalition `SNS`-blocks it.
3. **`SMI` encoding (`tex/6-Applications.tex` L55–61, `tex/Appendix.tex` L195–322):**
   - Bipartition $N = M \sqcup W$; strict preference list $F_i$ on the opposite side with $\{i, j\} \succ_i \{i\}$ for $j \in F_i$ and $\{i\} \succ_i S$ for all other $S \ni i$ (size $\ge 3$, same-side pairs, or non-acceptable pairs). Covers both mutual acceptability ($w \in F_m \iff m \in F_w$) and general non-mutual acceptability (as used in `Appendix.tex` L289–308 with `x_stalker`).

---

## 2. Line-by-Line Mathematical Verification

1. **Lemma 1 (`CR`-stable partitions = stable matchings of $G_{\mathrm{mut}}$, `PROOF.md` L27–30):**
   - `CR` $\implies$ `IR` (else $\{i\}$ blocks), forcing every coalition in $\pi$ to be a singleton or a mutually acceptable pair $\{m, w\} \in E_{\mathrm{mut}}$. Any `CR`-blocking coalition $S$ must satisfy $S \succ_i \pi(i) \succeq_i \{i\}$ for all $i \in S$, hence must be a mutually acceptable blocking pair in $G_{\mathrm{mut}}$. Converse is immediate. Verified.

2. **Necessity (`SNS`-stable $\implies$ (1)–(4), `PROOF.md` L32–54):**
   - Since `SNS` $\implies$ `CR` (a `CR`-blocking $S$ reaches $\{S\} \cup \{C \setminus S : C \in \pi, C \setminus S \neq \emptyset\}$), any `SNS`-stable $\pi$ is a stable matching of $G_{\mathrm{mut}}$.
   - **(1) $\mu_M = \mu_W$:** If $\mu_M \neq \mu_W$, assume w.l.o.g. $\pi \neq \mu_M$. By Gale–Shapley man-optimality and strict preferences on $G_{\mathrm{mut}}$, $H = \{m \in M : \mu_M(m) \succ_m \pi(m)\}$ is non-empty and contained in $M_0$ (by the Rural Hospitals Theorem). For any distinct $i, j \notin H$, $\pi(i) = \pi(j)$ iff $\{i, j\} = \{m, w\} \in \pi$ with $m \in M \setminus H$, iff $\mu_M(m) = \pi(m) = w$ (by definition of $H$ and man-optimality), iff $\mu_M(i) = \mu_M(j)$. Hence $H$ reaches $\mu_M$ from $\pi$ with every $m \in H$ strictly improving, contradicting `SNS`-stability. Thus $\mu_M = \mu_W = \pi =: \mu$.
   - **(2) No improving unmatched target:** If $i \in M \cup W$ has $j \in F_i \setminus (M_0 \cup W_0)$ with $\{i, j\} \succ_i \mu(i)$, then $H = \{i\}$ reaches the partition moving $i$ into $\{j\}$ (leaving $i$'s former partner, if any, single): neither $j$ nor $i$'s former partner shares a coalition with any other non-deviator in either partition. Thus $H$ `SNS`-blocks $\mu$.
   - **(3) & (4) $D_M, D_W$ acyclic:** Any cycle in $D_M$ has length $r \ge 2$ (by irreflexivity of $\succ_m$); take a simple cycle $m_1 \to \dots \to m_r \to m_1$. Replacing $\{m_t, \mu(m_t)\}$ by $\{m_t, \mu(m_{t+1})\}$ gives a valid partition (as $\mu(m_t)$ are distinct) reachable by $H = \{m_1, \dots, m_r\}$ (every affected pair in both $\mu$ and $\pi'$ contains an element of $H$, so no two distinct non-deviators change co-membership), and every $m_t \in H$ strictly improves. Condition (4) is symmetric.

3. **Sufficiency ((1)–(4) $\implies$ $\mu$ is `SNS`-stable, `PROOF.md` L56–68):**
   - Suppose non-empty $H \subseteq N$ `SNS`-blocks $\mu$ by reaching $\pi'$. For every $i \in H$, $\pi'(i) \succ_i \mu(i) \succeq_i \{i\}$ forces $\pi'(i) = \{i, j\}$ for a unique opposite-side $j \in F_i$ with $\{i, j\} \succ_i \mu(i)$.
   - $j \notin H$ (else $i \in F_j$ and $\{i, j\} \in E_{\mathrm{mut}}$ `CR`-blocks $\mu$).
   - By (2), $j \in M_0 \cup W_0$, matched in $\mu$ to some $k = \mu(j)$ on the same side as $i$, with $k \neq i$ (as $\{i, j\} \neq \mu(i)$).
   - $k \in H$ (else $j, k \notin H$ have $\mu(j) = \mu(k)$ while $\pi'(j) = \{i, j\} \neq \pi'(k)$, violating reachability).
   - Define $\phi : H \to H \cap (M_0 \cup W_0)$ by $\phi(i) = \mu(j)$ where $\pi'(i) = \{i, j\}$.
     - **Injectivity:** $\phi(i_1) = \phi(i_2) \implies \mu(j_1) = \mu(j_2) \implies j_1 = j_2$ ($\mu$ is a matching) $\implies \{i_1, j_1\} = \pi'(i_1) = \pi'(i_2) = \{i_2, j_1\}$ ($\pi'$ is a partition) $\implies i_1 = i_2$.
     - Since $H$ is finite and non-empty, $\phi$ forces $H \subseteq M_0 \cup W_0$ and $\phi : H \to H$ is a bijection preserving bipartition side, with $(i, \phi(i)) \in E_M \cup E_W$ for every $i \in H$.
     - Hence any orbit of $\phi$ produces a directed cycle wholly inside $D_M$ or wholly inside $D_W$, contradicting (3) or (4).
   - **Uniqueness:** Immediate from (1) ($\pi = \mu_M = \mu_W$).
   - **Polynomial time:** Gale–Shapley twice + equality check + unmatched-target check + building $D_M, D_W$ and DFS acyclicity check run in $O(|M|\cdot|W| + |N|)$ time (and $O(|N| + \sum_i |F_i|)$ on a word RAM).

---

## 3. Computational & Clean-Room Verification

1. **Verbatim `verify.py` execution:**
   Command: `.venv/bin/python -B -W error -u targets/peters-elkind-1507.03474-smi-sns-ptime/verify.py` (exit `0`)
   ```text
   case 2x2_two_stable: PASS (ans=False, reason=mu_M != mu_W, |SNS|=0)
   case 4x3_mutual_M_cycle: PASS (ans=False, reason=M_cycle, |SNS|=0)
   case 3x4_mutual_W_cycle: PASS (ans=False, reason=W_cycle, |SNS|=0)
   case 2x2_nonmutual_M_cycle: PASS (ans=False, reason=M_cycle, |SNS|=0)
   case 2x2_nonmutual_unmatched: PASS (ans=False, reason=unmatched_target(m1->w2), |SNS|=0)
   case 3x3_yes_sns: PASS (ans=True, reason=unique_SNS, |SNS|=1)
   case 3x2_unmatched_no_cycle: PASS (ans=True, reason=unique_SNS, |SNS|=1)
   check_random_exhaustive: PASS (420 instances: YES=264, NO=156, reasons={'unique_SNS': 264, 'unmatched_target': 125, 'M_cycle': 15, 'W_cycle': 6, 'mu_M != mu_W': 10})
   ALL CHECKS PASSED
   ```
   - **AST inspection:** `353` lines, `2613` AST nodes, imports `[]` (pure Python builtins), `0` floats, `0` `/` divisions, `0` `//` divisions, `0` `**` powers, `5` `assert` statements, `trailing_nl=True`.
2. **Independent clean-room all-partition cross-check:** Checked `poly_sns_decide` against the literal `tex/2-Preliminaries.tex` `SNS` definition enumerating **all** Bell-number partitions (including coalitions of size $\ge 3$ and same-side pairs) on $40$ random $(2,2)$ instances ($B_4 = 15$ partitions each) and $40$ random $(2,3)$ instances ($B_5 = 52$ partitions each), both mutual and non-mutual: `80/80` exact agreement (including uniqueness whenever `SNS` exists).

---

## 4. Defects & Minor Nits

- **Blocking defects:** **None (`0`).**
- **Minor non-blocking nits (`N1–N3`):**
  - **N1 (`PROOF.md` L71 complexity edge case):** Writes $O(|N| + \sum_{i \in N}|F_i|) = O(|M|\cdot|W|)$, omitting $+ |N|$ when $M = \emptyset$ or $W = \emptyset$ (L76 correctly writes $O(|M|\cdot|W| + |N|)$). Note also that `verify.py` L103–115 builds $D_M, D_W$ in $O(|M_0|^2 + |W_0|^2)$ time, while iterating over $j \in F_i$ gives $O(|N| + \sum_i |F_i|)$.
  - **N2 (`PROOF.md` L41–42):** The $W_1 = W_2$ paragraph in the necessity proof of Condition (1) is correct and informative, though strictly redundant for the reachability proof immediately following it (`L44–47`).
  - **N3 (Problem framing):** In `ResultsTable.tex` L26, `(SMI, SNS)` is an unfilled table cell (`\open`) rather than a formally stated prose conjecture; `TARGET.md` states this accurately.

---

## 5. Caveats & Gate 3 Residuals

- **R1 (Scope — `SMI` strict lists vs `SMTI`):** As explicitly flagged in `TARGET.md`, Theorem 1 covers `SMI` with strict preferences (both mutual and non-mutual acceptability); `SMTI` (with ties) is outside scope.
- **R2 (2015–2026 literature novelty check):** Gate 3 should confirm via Semantic Scholar / OpenAlex / zbMATH / MathSciNet citers of Peters & Elkind (*IJCAI 2015*, `arXiv:1507.03474`), Aziz–Brandl (2012), and hedonic-game / stable-matching papers (2015–2026) that no subsequent work already proved `SNS`-existence for `SMI` is in `P` (via $\mu_M = \mu_W$ and acyclicity of $D_M, D_W$).
