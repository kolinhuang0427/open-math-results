# Blind Audit Report — `baeten-1011.6429-encap-omission`

- **Auditor:** `audit-3` (independent Pro auditor, blind R1 review; `notes/` unread)
- **UTC timestamp:** `2026-12-29T02:36Z`
- **Verdict:** **PASS**
- **Verification label:** `written proof, internally audited`
- **Exact verification command:** `.venv/bin/python -B -W error -u targets/baeten-1011.6429-encap-omission/verify.py` (exit `0`)

## 1. Audited Artifact Checksums (SHA-256)

| File | SHA-256 |
| --- | --- |
| `targets/baeten-1011.6429-encap-omission/TARGET.md` | `9ea74c507892eaba0867165b9e5ad460f75769ebdd76899b92209c9d4466af7d` |
| `targets/baeten-1011.6429-encap-omission/PROOF.md` | `5568c603effe455bc35dfc15ce87d60edba1529354d5e5d0081d3f293659fcc8` |
| `targets/baeten-1011.6429-encap-omission/verify.py` | `fd885e36d37ca841bc43911ee492305c06d03fc11b3fd221235cf1435a8ac69c` |
| `tools/.arxiv_cache/pdf/1011.6429v1.pdf` (`EPTCS 41`, pp. 1–15, primary source) | `bb0559d10a98fae1df21f90d84bc244fa4641a30a025d7003214e80e1b1d6244` |

## 2. Primary-Source Statement Fidelity

Verified directly against `tools/.arxiv_cache/pdf/1011.6429v1.pdf` (all 15 pages, high-resolution visual verification of pp. 12 and 14) and `tools/.arxiv_cache/eprint/1011.6429v1.src` (`express_final.tex`):

1. **Verbatim Conclusion conjecture (Section 6, p. 14; `express_final.tex:1540–1547`):**
   > *"An interesting question that remains is whether it is possible to omit constructions from $\mathrm{ACP}^*_{0,1}(\mathcal{A}, \gamma)$ without losing expressiveness. We conjecture that $\partial_H(\_)$ cannot be omitted without losing expressiveness: encapsulating $c$ in the $\mathrm{ACP}^*_{0,1}(\mathcal{A}, \gamma)$ expression $1 \cdot (a \cdot b)^* \cdot b \parallel c$, which is used in Section 4 to show that $\mathrm{PA}^*_{0,1}(\mathcal{A})$ is less expressive than $\mathrm{ACP}^*_{0,1}(\mathcal{A}, \gamma)$, yields a transition system that we think cannot be expressed in $\mathrm{ACP}^*_{0,1}(\mathcal{A}, \gamma)$ without encapsulation."*
   Quoted faithfully in `TARGET.md` and `PROOF.md`.
2. **Exact SOS rules (`1011.6429v1.pdf`, Table 1, p. 4):** All 17 operational rules for $\downarrow$ and $\xrightarrow{a}$ (including `comm` rule 15 and `encap` rules 16–17) and the omission of left merge and communication merge (§2, p. 3) match `PROOF.md` §1 verbatim.
3. **Cross-reference disambiguation (§4, Fig. 5, p. 12):** Confirmed visually that Section 4 (`fig:PAszoprecACPszoexample`) defines $p_0 = 1 \cdot (a \cdot b)^* \cdot d \parallel c$ (ending in $d$, not $b$) with $\gamma(b, c) = e$. `PROOF.md` cleanly settles **both** expressions: proving the conjecture **TRUE** for the literal Conclusion expression $w_b = \partial_{\{c\}}(1 \cdot (a \cdot b)^* \cdot b \parallel c)$ and **FALSE** for the cross-referenced Section 4 expression $\partial_{\{c\}}(1 \cdot (a \cdot b)^* \cdot d \parallel c)$.

## 3. Line-by-Line Mathematical Verification

- **Section 1 (SOS & Unit Laws):**
  - If $q \downarrow$ and $q \not\to$, then $\{(u \cdot q, u) \mid u\} \cup \mathrm{id}$ and $\{(u \parallel q, u) \mid u\} \cup \mathrm{id}$ (and symmetrically for $q \parallel u$) are exact strong bisimulations: neither `seqcstepr`, `merge2`, nor `comm` can fire from $q$, while $q \downarrow$ preserves termination. Conversely $r \sim 1 \Rightarrow (r \downarrow \land r \not\to)$ and $r \sim 0 \Rightarrow (r \not\downarrow \land r \not\to)$.
- **Section 2 (Structural Lemmas 1–4 for $\mathrm{ACP}^-$):**
  - **Lemma 1 (Regularity):** Structural induction on $p$ cleanly bounds $\mathrm{Reach}(p)$ as finite (in the star case, $\{p_1^*\} \cup \{p_1' \cdot p_1^* \mid p_1' \in \mathrm{Reach}(p_1)\}$ is closed under both `seqcstepl` and `seqcstepr` + `starstep`; the parallel case uses Lemma 2 without circularity). Hence every SCC is finite.
  - **Lemma 2 (Parallel steps):** Straightforward induction on transition-sequence length via `merge1`, `merge2`, `comm`; each step preserves top-level $\parallel$ and advances at least one factor.
  - **Lemma 3 (Monotonicity of $\#$):** Single-step induction over all $\mathrm{ACP}^-$ rules (rules 2, 3, 4, 7, 8, 10, 12, 13, 15) is airtight — including `seqcstepr` on $p_1 \cdot w^*$ (which forces `starstep` $w^* \to w' \cdot w^*$, preserving `# = 0` and the exact right factor $w^*$) and `comm` (preserving `# = 0` and top-level $\parallel$). Induction on path length preserves the same right factor $q$ (form 1) or top-level $\parallel$ (form 2) whenever $\#(p) = \#(p')$.
  - **Lemma 4 (Non-trivial SCC decomposition):**
    - In the sequential branch ($s = p_1 \cdot q$), every $t \in C$ has $s \to^+ t \to^+ s$, forcing $t = p_t \cdot q$ for the same $q$. If $\forall p, p' \in C',\, p \to^+ p'$, maximality of $C$ under repeated `seqcstepl` forces $C'$ to be a non-trivial SCC (case 2). Otherwise, taking the first non-`seqcstepl` step along $p \cdot q \to^+ p' \cdot q$ yields $u \cdot q \in C$ with $u \downarrow$ and $q \to^+ p' \cdot q$; Lemma 3 gives $\#(q) \ge \#(p' \cdot q)$, forcing $q$ to be a star expression ($q \downarrow$), hence $u \cdot q \downarrow$ (case 1).
    - In the parallel branch ($s = p_1 \parallel p_2$), Lemma 2 and interleaving via `merge1`/`merge2` give $C = C_1 \parallel C_2$ with at least one of $C_1, C_2$ non-trivial (case 3).
- **Section 3 (Part 1 — Impossibility for $w_b$ in $\mathrm{ACP}^-$):**
  - Explicit hand derivation from Table 1 confirms the exact 6-state deterministic LTS $\mathcal{A}$ ($s_0, \dots, s_5$) for $w_b = \partial_{\{c\}}((1 \cdot (a \cdot b)^*) \cdot b \parallel c)$ (and strong bisimilarity of right-associated $1 \cdot ((a \cdot b)^* \cdot b)$), along with all reachability and non-bisimilarity invariants.
  - **Lemma 5 ($\mathcal{A}$-SCC extraction):** Choosing a $\preceq$-maximal SCC $C$ intersecting the finite nonempty set $R = \{t \in \mathrm{Reach}(p) \mid t \sim s_0 \lor t \sim s_1\}$ forces $C$ to contain both some $t_0 \sim s_0$ and some $t_1 \sim s_1$ (hence $|C| \ge 2$, non-trivial), and any $w \in C$ lies on $t_0 \to^* w \to^* t_0$, forcing its matched state $s$ in $\mathcal{A}$ to reach $s_0$, hence $s \in \{s_0, s_1\}$.
  - **Lemma 6 (Non-existence of $\mathcal{A}$-SCCs):** Minimal-$M(C)$ contradiction via Lemma 4:
    - Case (1) immediately contradicts $s_0 \not\downarrow, s_1 \not\downarrow$.
    - Case (2) ($C = C' \cdot q$): if some $u \in C'$ terminated, then $q \not\downarrow$, so no $w \cdot q \sim s_3$; hence $u_0 \cdot q \xrightarrow{e} r \sim s_3$ must arise via `seqcstepr` ($u_0 \downarrow, q \xrightarrow{e} r$); then for $u_1 \cdot q \sim s_1$, $u_1 \downarrow$ gives $u_1 \cdot q \xrightarrow{e} r \sim s_3 \not\sim s_4$, while $u_1 \not\downarrow$ gives $u_1 \xrightarrow{e} u_4$ with $u_4 \cdot q \sim s_4$, where $u_4 \downarrow$ leaks $e \notin \mathrm{ini}(s_4)$ and $u_4 \not\downarrow$ forces $u_4 \cdot q \xrightarrow{b} u_3' \cdot q \sim s_3$, contradicting $q \not\downarrow$. Hence no $u \in C'$ terminates, so $u_0 \cdot q \xrightarrow{e} u_3 \cdot q \sim s_3$ via `seqcstepl` forces $u_3 \downarrow, q \downarrow, q \not\to$; the unit law makes $C'$ an $\mathcal{A}$-SCC with $M(C') < M(C)$.
    - Case (3) ($C = C_1 \parallel C_2$): for $u_0 \parallel v_0 \sim s_0$ stepping $\xrightarrow{e} r \sim 1$, `merge1` forces $v_0 \downarrow, v_0 \not\to, C_2 = \{v_0\}$, making $C_1$ a smaller $\mathcal{A}$-SCC; `merge2` is symmetric; `comm` ($u_0 \xrightarrow{z_1} u', v_0 \xrightarrow{z_2} v', \gamma'(z_1, z_2) = e, u' \parallel v' \sim 1$) forces $u' \sim 1, v' \sim 1$, and `merge1` leaks $u_0 \parallel v_0 \xrightarrow{z_1} u' \parallel v_0$, restricting $z_1 \in \{a, b, e\}$: $z_1 \in \{b, e\}$ contradicts $u' \parallel v_0 \xrightarrow{z_2} u' \parallel v'$ since $s_2, s_3 \not\to$, while $z_1 = a$ gives $v_0 \sim u' \parallel v_0 \sim s_1$, so $v_0 \xrightarrow{e} v''$ leaks $u_0 \parallel v_0 \xrightarrow{e} u_0 \parallel v'' \sim s_3 \not\to$, contradicting `merge1` $u_0 \parallel v'' \xrightarrow{a} u' \parallel v''$. Works for **every** $(\mathrm{Act}', \gamma')$ with $\mathrm{Act}' \supseteq \{a,b,e\}$ (no handshaking assumption needed).
- **Section 4 (Part 2 — Positive $\mathrm{BPA}^*_{0,1}$ Witness $E_d$ for Section 4's $d$-Expression):**
  - Explicit hand verification confirms all 6 states of $\partial_{\{c\}}(p_0)$, all 8 reachable states $q_0, q_0', q_1, q_2, q_2', q_3, q_4, q_5$ of $E_d = ((D \cdot S) \cdot e) \cdot R \in \mathrm{BPA}^*_{0,1}$, and that the 8-pair relation $\mathcal{B}$ is an exact strong bisimulation.

No blocking defects were found.

## 4. Non-Blocking Cosmetic Nits

- **N1 (Title & page range of `arXiv:1011.6429v1`):** `TARGET.md` L8 and `PROOF.md` L3 cite the title as *Expressiveness of Process Algebras* and page range `pp. 1–17`, whereas `1011.6429v1.pdf` (EPTCS 41) is titled *Expressiveness modulo Bisimilarity of Regular Expressions with Parallel Composition (Extended Abstract)* and spans `pp. 1–15` (`15` pages).
- **N2 (Figure/section numbering in `PROOF.md` §5 & `verify.py`):** `PROOF.md` L203 and `verify.py` L12, L386 refer to `fig:PAszoprecACPszoexample` as "Figure 2" / "Section 3", whereas in `1011.6429v1.pdf` it is **Figure 5** in **Section 4** (p. 12).
- **N3 (Local symbol shadowing in Lemma 6 Case (3)):** `PROOF.md` L158 reuses $C_1$ locally for the first parallel-factor SCC $C = C_1 \parallel C_2$ (after defining $C_1 = \{p \in C \mid p \sim s_1\}$ at L127); unambiguous in context.

## 5. Computational & Clean-Room Verification

### 5.1 Target `verify.py` Execution

Executed `.venv/bin/python -B -W error -u targets/baeten-1011.6429-encap-omission/verify.py` (exit `0`):

```text
ALL_CHECKS_PASSED AST_NODES=3976 WB_STATES=6 FIG2_STATES=6 ED_STATES=8 SMALL_TERMS=3025 GAMMAS=6 OC_CHECKS=25210 PAR_CHECKS=9776 BISIM_CHECKS=548
```

### 5.2 Independent Clean-Room Re-Verification

An independent clean-room Python script verified:
- Explicit strong-bisimulation closure of the 8-pair relation $\mathcal{B}$ in `PROOF.md` §4 (`B_rel=8`).
- Strong bisimilarity of $\partial_{\{c\}}(p_0)$ with **all 5** Catalan sequential parenthesizations of $E_d = D \cdot S \cdot e \cdot R$ (`catalan_Ed=5`).
- Direct verification of Lemma 4's SCC decomposition across all `88` non-trivial SCCs reachable from $\mathrm{ACP}^-$ expressions of size $\le 4$ over $\{a, b\}$ with a non-handshaking associative, commutative $\gamma'$ (`lemma4_nontriv_sccs=88`).

## 6. Verdict Summary

**PASS** (`written proof, internally audited`) — Completely and rigorously settles the Conclusion conjecture of Baeten–Luttik–Muller–van Tilburg (`arXiv:1011.6429v1`, EPTCS 41, §6 p. 14) under both readings (proving $w_b$ inexpressible in $\mathrm{ACP}^-$ over arbitrary $(\mathrm{Act}', \gamma')$ and exhibiting the exact $\mathrm{BPA}^*_{0,1}$ witness $E_d$ for Section 4's $d$-expression), with `0` blocking defects (`N1–N3` cosmetic nits noted). Ready for Gate 3 novelty review (G2=`watch-2`).
