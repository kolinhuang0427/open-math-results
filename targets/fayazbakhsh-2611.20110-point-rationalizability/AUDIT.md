# Blind Adversarial Pro Audit — `targets/fayazbakhsh-2611.20110-point-rationalizability/`

- **Auditor:** `audit-3` (independent blind Pro audit; strictly avoided author scratch notes and `verify.py`)
- **Verdict:** **PASS**
- **Charter Classification Label:** `written proof, internally audited`
- **Audited Files & Exact `md5` Fingerprints:**
  - `TARGET.md`: `3991c690cc296747d659efe5b3d95e89`
  - `PROOF.md`: `2bbe3f57ed29011718ce3e7d382a0e5c`
  - `notes/check-check-1.md`: `61992014493270f4a3e40ccec35e36a8`
  - `notes/check-check-1.py`: `324a2fbe54d824165a6c82d408a4d41d`

---

## 1. Primary Source, Metadata, and Statement Fidelity

Verified directly against the live arXiv API (`http://export.arxiv.org/api/query?id_list=2611.20110`), `tools/.arxiv_cache/abs/2611.20110.html`, and the extracted TeX source `network_rationalizability_v8.tex` (552 lines, top-level `pdflatex` file in `00README.json`) inside `tools/.arxiv_cache/eprint/2611.20110.src`:

1. **Identity & Version:** Mojtaba Fayaz-Bakhsh (`Mojtaba FayazBakhsh` in TeX L50) and MohammadAmin Fazli, *Who Observes Whom: Network Rationalizability and Its Complexity*, `arXiv:2611.20110v1` (`2026-11-15T16:40:00Z`, sole version, no DOI/journal reference).
2. **Compiled Section & Theorem Numbering:** Verified `\newtheorem{theorem}{Theorem}[section]` (TeX L20) and exact section count:
   - **Section 3** (`The Empty Network`, L208) contains Proposition 3.1 (`prop:cartesian`, L213) and **Theorem 3.2** (`thm:empty`, L226–232, proof L234–236), followed by Example 3.3 (`ex:separation`, Table 1, L240–258) and Theorem 3.4 (`thm:endpoints`, L262).
   - **Section 8** (`Conclusion`, L456) contains the verbatim open problem at **line 461**:
     > "Third, for two players on the empty network our algorithm for point-rationalizability is exponential only in the number of actions; whether membership is polynomial is open."
   - Both the Section 8 quote (`TARGET.md` L13) and Theorem 3.2(i)–(iii) (`TARGET.md` L16–19) match `network_rationalizability_v8.tex` verbatim.
3. **Exact Definition Match:** In Section 2 (`def:rat`, L135–150) and Section 3 (`thm:empty`, L226–236), best responses are weak (`\arg\max`, ties allowed), $\tau_i \in \mathrm{BR}_i(\mu) \iff \mathrm{supp}(\tau_i) \subseteq \mathrm{BR}_i^{\mathrm{pure}}(\mu)$ (`eq:support`, L140), and Section 5 (L330) defines the membership problem on rational strategy profiles $\sigma$. `PROOF.md` matches the paper's exact definition without modification.
4. **Minor Non-Blocking Metadata Note:** The live arXiv API and `tools/.arxiv_cache/abs/2611.20110.html` list four arXiv categories: **`cs.GT`** (primary), **`cs.CC`**, **`cs.MA`**, and **`econ.TH`**. `TARGET.md` L3 lists only the primary category `cs.GT` (accurate as primary category, though omitting cross-lists), whereas `notes/check-check-1.md` L8 inaccurately calls `cs.GT` the *"sole arXiv subject"*. This does not affect any mathematical claim or target fidelity.

---

## 2. Adversarial Line-by-Line Audit of `PROOF.md`

### 2.1 Main Theorem (`PROOF.md` L5, L75, L169) & Lemma 1 (`L11–27`, $\mathsf{PSPACE}$ Membership)
- **Support-family equivalence (L11–17):** By Theorem 3.2(ii), the elimination stages stabilize in at most $(2^{|A_1|}-1) + (2^{|A_2|}-1)$ rounds to downward-closed families $\mathcal{B}_i^{(\infty)}$ of non-empty supports with $P_i = \bigcup_{B \in \mathcal{B}_i^{(\infty)}} \Delta(B)$. Downward closure ensures $\sigma_i \in P_i \iff \mathrm{supp}(\sigma_i) \in \mathcal{B}_i^{(\infty)}$.
- **LP edge test (L19–21):** $S \subseteq \mathrm{BR}_i^{\mathrm{pure}}(\tau)$ for $\tau \in \Delta(S')$ ($S, S' \ne \emptyset$) is equivalent to feasibility of the polynomial-size rational LP in variables $(\tau_b)_{b \in S'}, v \in \mathbb{R}$, hence decidable in deterministic polynomial time.
- **Lasso characterization (L23–25):** $|\mathcal{V}| = 2^{|A_1|} + 2^{|A_2|} - 2 = L$.
  - ($\Rightarrow$) Every $S \in \mathcal{B}_1^{(\infty)} \cup \mathcal{B}_2^{(\infty)}$ has out-degree $\ge 1$ inside $\mathcal{B}_1^{(\infty)} \cup \mathcal{B}_2^{(\infty)}$; an $L$-step walk visits $L+1$ vertices, so Pigeonhole forces a repeat $0 \le r < t \le L$ (with $t - r \ge 2$ even by bipartiteness).
  - ($\Leftarrow$) Because $H_\Gamma$ is bipartite and $t \ge 2$, both $\mathcal{F}_1$ and $\mathcal{F}_2$ are non-empty downward-closed families, and every $\omega \in \mathcal{S}$ is justified for player $i$ by $\tau \in \Delta(S_{k+1})$ (with $S_t = S_r$) in $\mathcal{S}$ agreeing on coordinate $i$. Thus $\mathcal{S}$ is self-sustaining under point conjectures, so $\mathcal{S} \subseteq \mathcal{R}(\Gamma, \emptyset)$ and $S_0 \in \mathcal{B}_i^{(\infty)}$.
- **$\mathsf{NPSPACE} = \mathsf{PSPACE}$ (L27):** Storing $S_{\mathrm{cur}}, S_{\mathrm{loop}}$ and a binary step counter $\le L$ takes $O(|A_1| + |A_2|)$ bits plus polynomial scratch space for each LP edge check; Savitch's theorem places membership in $\mathsf{PSPACE}$ (both for general rational profiles $\sigma$ and for single-action membership $a^* \in \pi_1(\mathcal{R}(\Gamma, \emptyset)) \iff \{a^*\} \in \mathcal{B}_1^{(\infty)}$).
- **Equivalence at L75:** In the constructed game $\Gamma$, $\{b^*\} \to \{a^*\}$ is always an edge of $H_\Gamma$ (unique best response $u_2(a^*, b^*) = 10 > 3$), so $\{a^*\} \in \mathcal{B}_1^{(\infty)} \implies \{b^*\} \in \mathcal{B}_2^{(\infty)}$, hence $(\delta_{a^*}, \delta_{b^*}) \in \mathcal{R}(\Gamma, \emptyset) \iff \{a^*\} \in \mathcal{B}_1^{(\infty)} \iff \exists \sigma \in \mathcal{R}(\Gamma, \emptyset)$ with $a^* \in \mathrm{supp}(\sigma_1)$.

### 2.2 Clocked 3-CNF Reduction & Game Construction (`PROOF.md` L33–75)
- **Clocked 3-CNF instance (L33–36):** Any deterministic TM $T$ deciding $\mathcal{L} \in \mathsf{PSPACE}$ in space $s(|w|) \ge |w|$ and time $\le 2^{c s(|w|)} - 1$ admits a poly-time combinational NAND circuit + Tseitin 3-CNF encoding $(n, N, x_0, \mathcal{C})$ with binary step clock, reserved accepting sink $1^n$, strict progress potential $\Phi_{\mathrm{prog}} \in \{0, \dots, 2^n - 1\}$, unique satisfying completion on valid steps (and on $1^n \to 1^n$), and zero completions on rejecting/overflow states. Here $M = N - n \ge n \ge 1$ ensures input wires $1..n$ and output wires $M+1..N$ are disjoint ($N = M + n \ge 2$). (Minor harmless note: `L33` introduces the alias $m$ alongside $M$ and never reuses $m$.)
- **Payoff matrix well-definedness (L40–75):** Exhaustively verified all action partitions ($|A_1| = 4N + 2M + 1$, $|A_2| = 4N + 3M + J + 1$), disjointness of every override case in $u_1$ and $u_2$, parameter chain $3 - K < 3 - 3N < 2 < 3 < 3 + \varepsilon_m < 3 + \varepsilon_c < 10$ for all $N \ge 2$, and rational bit-length $O(\log N)$.

### 2.3 Lemma 2 (Round-1 Mutual Exclusion, `L81–95`)
- Checked all three families algebraically (`{T_r, F_r}`, `{Q_{r,0}, Q_{r,1}}`, and `{t_r, f_r}` for both $r > M$ and $r \le M$): in every case the two inequalities against the middle action ($M_r$, $Q_{r,M}$, $m_r$) sum to $(2 - K)(\alpha + \beta) \ge 2\varepsilon_m \eta$, forcing $\alpha = \beta = \eta = 0$ and $\gamma = 1$ (since $K = 20N^2 \ge 80 > 2$), where the challenger ($d_1^{(2)}$ or $d_1^{(1)}$) strictly beats $3 - K$.
- Independently verified explicit strict Farkas infeasibility certificates $(w_1, w_2, w_3) = (1, 1, \varepsilon_m/(3N))$ across EVERY wire and EVERY opponent action on an $M > n$ instance ($n = 2, M = 4, N = 6$).

### 2.4 Lemma 3 (Completeness, `L99–122`)
- Checked all four edge families in the lasso $\{a^*\} \to B_2^{(0)} \to B_1^{(0)} \to \dots \to B_1^{(L)} \to B_2^{(L+1)} \to B_1^{(L+1)} \to B_2^{(L+1)}$ (plus $\{b^*\} \to \{a^*\}$), including the boundary cases **$L = 0$** ($x_0 = 1^n$), **$M = n$**, and **$M > n$** (non-trivial internal NAND gates).
- Verified $|B_1^{(s)}| = |B_2^{(s)}| = N + M = 2N - n < 2N$, all uniform-distribution payoff bounds ($m_r, M_r, Q_{r,M} < 3$; $d_r^{(1)}, d_r^{(2)} < 3$; $c_j^{(2)} \le 3 - 10N + \varepsilon_c < 3$), and the delayed-register memory handoff $q^{(s+1)} = z^{(s)}_{1..M}$ closing cleanly at $s = L + 1$.

### 2.5 Lemma 4 (Transition Soundness, `L126–152`) & Lemma 5 (Soundness, `L156–165`)
- **Immune to arbitrary supports & non-uniform beliefs:** Lemma 4 assumes only $B_2 \in \mathcal{B}_2^{(\infty)}$ encoding $z$ (with arbitrary extra actions allowed) and arbitrary $\tau \in \Delta(B_1)$, $\tau' \in \Delta(B'_2)$:
  1. Comparing $b_r$ vs $d_r^{(2)}$ gives strictly negative difference on EVERY $a \in A_1 \setminus \{a_r\}$ and $+3N$ on $a_r$, forcing $a_r \in B_1$ and (by Lemma 2) $\overline{a}_r \notin B_1$.
  2. Comparing $b_1$ vs $c_j^{(2)}$ gives $\le -\varepsilon_c < 0$ on EVERY $a \in A_1 \setminus L_j$ (including $P_1^{\mathrm{ch}}$ and all non-literal core actions), forcing $L_j \cap B_1 \ne \emptyset$; by (1), $z$ satisfies $C_j$.
  3. Comparing $a_r$ vs $d_s^{(1)}$ gives $\le -\varepsilon_c < 0$ outside $\{T_s, F_s\}$, forcing $|B'_2 \cap \{T_s, F_s\}| = 1$ (by Lemma 2) encoding $z'$. Comparing output-wire $a_{M+i}$ vs $d_i^{(1)}$ gives $< 0$ on the opposite literal ($3N - K < 0$) and on all $b \notin \{T_i, F_i\}$ ($\le -\varepsilon_c < 0$), forcing $z'_i = z_{M+i}$.
- **Lemma 5:** Comparing $a^*$ vs $d_r^{(1)}$ forces $B_2^{(0)}$ to encode $z^{(0)}$ with $z^{(0)}_{1..n} = x_0$. Iterating Lemma 4 along any infinite walk in $\mathcal{B}_1^{(\infty)} \sqcup \mathcal{B}_2^{(\infty)}$ yields the unique deterministic trajectory $x^{(0)}, x^{(1)}, \dots$ under $\mathcal{C}$; since $\Phi_{\mathrm{prog}} \in \{0, \dots, 2^n - 1\}$ strictly increases off $1^n$, the trajectory must reach $1^n$, hence $w \in \mathcal{L}$.
- **Minor Non-Blocking Notation Note:** `PROOF.md` L131 writes `$b_r \in \mathcal{B}_2^{(1)}$` instead of `$b_r \in B_2 \in \mathcal{B}_2^{(1)}$` (in fact uniqueness of $b_r \in B_2 \cap \{T_r, F_r\}$ is already assumed in Lemma 4's hypothesis). Completely harmless.

---

## 3. Independent Computational Verification

1. **Gate 1 Verifier (`notes/check-check-1.py`):**
   - Command: `.venv/bin/python -u targets/fayazbakhsh-2611.20110-point-rationalizability/notes/check-check-1.py`
   - Result: exit `0`, `PASS`.
   - AST inspection: zero float literals (`AST_FLOATS: []`), zero `float()` calls (`FLOAT_CALLS: []`); `/` appears only in `Path` joins (L324, L339, L340) and exact `Fraction / Fraction` division in Fourier–Motzkin elimination (L232, L234). Non-circular.
2. **Independent Auditor Adversarial Script (zero-float `fractions.Fraction`, built directly from `PROOF.md` L40–74):**
   - **TEST 1 ($M = 4 > n = 2$, $N = 6$ with 2 genuine internal NAND gates, $L = 2$ YES-instance):** Full 4-step lasso verified with exact `Fraction` arithmetic (`PASS`).
   - **TEST 2 (Boundary case $L = 0$, $x_0 = 1^2$ with $M = 4 > n = 2$):** Full 2-step lasso closing on $B_2^{(1)} \leftrightarrow B_1^{(1)}$ verified (`PASS`).
   - **TEST 3 (Exhaustive Lemma 4 & Lemma 5 pointwise checks on $M = 4 > n = 2$):** Every pair $(a, b) \in A_1 \times A_2$ verified for $a^*$ vs $d_r^{(1)}$, $a_r$ vs $d_s^{(1)}$, and $a_{M+i}$ vs $d_i^{(1)}$ (`PASS`).
   - **TEST 4 (Exact strict Farkas certificates for Lemma 2 across ALL 3 families and EVERY wire on $M = 4 > n = 2$):** Verified strictly negative linear combination pointwise on every opponent action (`PASS`).
   - **TEST 5 (Multi-step NO-instance $(0,0) \to (0,1) \to \text{REJECT}$, $n = 2, M = 2, N = 4$):** Verified exact infeasibility of justifying $(0,1)$ under Round-1 mutual exclusion (`PASS`).

---

## 4. Final Verdict

**PASS (`written proof, internally audited`).** The proof completely and rigorously settles the open problem in Section 8 (L461) of Fayaz-Bakhsh and Fazli (`arXiv:2611.20110v1`), establishing $\mathsf{PSPACE}$-completeness of two-player point-rationalizability membership on the empty network $\mathcal{R}(\Gamma, \emptyset)$ (both profile membership and single-action membership). Ready for Gate 3 fresh `<1h` novelty clearance (`watch-1`, `watch-5`, `watch-6`).
