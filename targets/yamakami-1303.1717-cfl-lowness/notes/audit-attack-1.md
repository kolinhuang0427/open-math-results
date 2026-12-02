# Independent Pro Gate 3 Audit — `yamakami-1303.1717-cfl-lowness`

- **Auditor:** `attack-1` (Pro, blind audit — `notes/check-check-1.md` and `notes/check-check-2.md` were **not** read)
- **Date (UTC):** `2026-12-02`
- **Verdict:** **PASS (`0` blocking defects; `2` tiny non-blocking polish nits)**

---

## 1. Executive Summary

`PROOF.md` cleanly and unconditionally **disproves** Yamakami's expectation in `arXiv:1303.1717v2` (`WEB-posting-CFL-hierarchy-II-2015.tex`, Section 3.3 `L1166`) and settles the concrete properness question in Section 7 Open Problem 6 (`L1970–1971`) by proving
$$\mathrm{REG} = \mathrm{low}_T(\mathrm{CFL}) \cap \mathrm{low}_{btt}(\mathrm{CFL}) = \mathrm{low}_T(\mathrm{CFL}) \cup \mathrm{low}_{btt}(\mathrm{CFL}) = \mathrm{low}_T(\mathrm{CFL}) = \mathrm{low}_{btt}(\mathrm{CFL}) = \mathrm{low}_m(\mathrm{CFL}) \subsetneq \mathrm{CFL},$$
via the mirrored-oracle reduction $L_A = \{u \# u^R \mid u \in A\} \in \mathrm{CFL}_m^A$ (Lemma 2) and a self-contained constructive CNF $\to$ linear grammar $\to$ bounded-lag NFA proof that $L_A \in \mathrm{CFL} \implies A \in \mathrm{REG}$ (Lemma 3), plus a same-alphabet strengthening $\Sigma = \Theta$ (Corollary 4). Every proof step, boundary condition, model convention, and verification script passes full adversarial scrutiny with zero blocking defects.

---

## 2. Primary Source, Exact Model & Prior-Art Audit

1. **Primary source verbatim check (`tools/.arxiv_cache/eprint/1303.1717/WEB-posting-CFL-hierarchy-II-2015.tex`):**
   - **Machine & reducibility definitions (`L522–534`, `L541–551`, `L583–601`):** One-way oracle/$m$-reduction NPDA $M = (Q, \Sigma, \{\cent, \dollar\}, \Theta, \Gamma, \delta, q_0, Z_0, Q_{acc}, Q_{rej})$ with write-only query tape, endmarker convention (`L525`: starts on $\cent$, halts without modifying stack on $\dollar$, allowed to enter $Q_{halt}$ at any step and halt instantly `L531`), well-behavedness (`L548`: writes $\lambda$ on $\cent$ and $\dollar$), linear $O(|x|)$ termination on all computation paths (`L533, L550, L583, L593`), and $\mathrm{CFL}_m^A$ requiring $ACC_M(x) \neq \emptyset$ and $x \in L \iff \exists p \in ACC_M(x)\,[y_p \in A]$ (`L596–600`, disregarding rejecting-path outputs per `L546`). Input alphabet $\Sigma$ and query alphabet $\Theta$ are explicitly allowed to differ (`L588, L596–597`, and used in Yamakami's own `Example 1` at `L617–626`); `Corollary 4` additionally closes the $\Sigma = \Theta$ restriction.
   - **Open problem statement (`L1137–1167`, `L1970–1971`):** Matches `TARGET.md` `L11–25` verbatim, including `Lemma \ref{oracle-REG}` (`L1125`), `Lemma \ref{lowness-result}` (`L1139–1149`), the *"expected to be proper"* remark (`L1166`), and Open Problem 6 (`L1970–1971`). Also verified all cross-referenced labels used in `PROOF.md L158–162` (`Claim \ref{CFL(2)-bound}` `L657`, `Lemma \ref{closure-operators}` `L1267`, `Corollary \ref{PH-CFLH-collapse}` `L1865`).
2. **Prior-art & novelty receipts (`notes/watch-1-prior-art.md`, `notes/novelty-gate2-watch-6.md`, `notes/lit-check.md` + independent web check):**
   - All `15` S2 citers (incl. citation contexts), `9` OC citers, `11 + 10` OpenAlex citers, Yamakami's subsequent corpus (*ICTCS 2021*, `1508.05814`, `1610.07175`, `1907.02916`, `2111.02688`, `2111.05000`, `2112.09383`), Jančar–Šíma (*MFCS 2021*), `2610.09243`, `novelty_grep.py`, `isitsolved_watch.py`, `gh search code`, Zenodo, and web searches confirm `0` prior resolutions of $\mathrm{low}_m(\mathrm{CFL}) = \mathrm{REG}$ or `Lemma lowness-result(1)` through Dec 2026.
   - **Required `RESULTS.md` disclosures:**
     - `written proof, internally audited` (not external peer review).
     - Springer *SOFSEM 2014* LNCS **8327**:514–525 (`doi:10.1007/978-3-319-04298-5_45`) VoR PDF and Springer proceedings citers (*TPNC 2014*, *IFIP TCS 2014*, *DLT 2017*, *LATA 2019*, *UCNC 2019*) are paywalled and were not downloaded (covered via `arXiv:1303.1717v2`, May 2015 — 16 months newer than *SOFSEM 2014* and cited by Yamakami as the complete/corrected version — plus Springer public abstract and S2 citation contexts).
     - Scope note on Open Problem 6: completely settles the concrete properness question (*"Prove or disprove that the inclusions in Lemma `lowness-result` are proper"*), while the second open-ended discussion prompt (*"Discuss the lowness property of $\Sigma_k^{\mathrm{CFL}}$ for any $k \ge 2$"*) is documented as a structural remark (`PROOF.md L158–162`) since `1303.1717` leaves relativized $(\Sigma_k^{\mathrm{CFL}})_m^A, (\Sigma_k^{\mathrm{CFL}})_T^A$ unspecified.

---

## 3. Line-by-Line Mathematical Soundness Audit (`PROOF.md`)

- **Lemma 2 (`L33–67`, Mirrored-Oracle Reduction $L_A \in \mathrm{CFL}_m^A$ for $A \subsetneq \Theta^*$):**
  - Explicit 10-tuple $M_A$ satisfies every condition of `L522–534`, `L548`, and `L583–600`:
    - Well-behaved at $\cent$ ($\delta(q_0, \cent, Z_0) = \{(d_0, Z_0, \lambda), (q_L, Z_0, \lambda)\}$) and $\dollar$ (every $\delta(\cdot, \dollar, a)$ enters $Q_{halt}$ keeping stack $a$ and writing $\lambda$).
    - Stack bottom $Z_0$ is never popped (only $q_L$ pushes $\sigma \in \Theta$ on top of $a$, and only $q_R$ pops $\sigma \in \Theta$ matching $\sigma \in \Theta$).
    - Every reachable configuration has a defined move until entering $Q_{halt}$ (no dead-end stalls); both branches are deterministic after step 1, halting in $n + r + 2$ (Branch 1) and $\le n + 2$ (Branch 2) steps.
    - Handles edge cases $r = 0$ ($z_0 = \lambda$), $x = \lambda$ (Branch 1 executes $r$ $\lambda$-moves while head sits on $\dollar$, matching Yamakami's own convention in `Example 1 L622–623`), and $u = \lambda$ ($x = \#$, Branch 2 accepts with query $\lambda$).
    - Produces $f_{M_A}(x) = \{z_0, u\}$ if $x = u \# u^R$ else $\{z_0\}$, with $z_0 \notin A$, giving $ACC_{M_A}(x) \neq \emptyset$ and $f_{M_A}(x) \cap A \neq \emptyset \iff x \in L_A$. **100% sound.**

- **Lemma 3 (`L71–142`, $L_A \in \mathrm{CFL} \implies A \in \mathrm{REG}$ for nonempty $A \subseteq \Theta^*$):**
  - **Step 1 (`L74–81`):** Since $\lambda \notin L_A$ and $L_A \neq \emptyset$, pruning to generating then reachable nonterminals preserves CNF and $L(G) = L_A$, yielding useful nonterminals with terminal contexts $S \Rightarrow_G^* \alpha X \beta$ ($\alpha, \beta \in \Sigma^*$). Constant $\#$-count $1 - \#_{\#}(\alpha) - \#_{\#}(\beta) \in \{0, 1\}$ cleanly partitions $V = V_0 \sqcup V_1$ with $S \in V_1$ and enforces $(V_0 \to V_0 V_0 \mid \Theta)$ and $(V_1 \to V_0 V_1 \mid V_1 V_0 \mid \#)$. **100% sound.**
  - **Step 2 (`L83–88`):** For any $X \in V_0$, the unique $\#$ in $\alpha w \beta$ lies either in $\alpha$ ($\alpha_2 w \beta = \alpha_1^R$) or in $\beta$ ($\alpha w \beta_1 = \beta_2^R$); free-monoid cancellation uniquely fixes $w$, so $L_G(X) = \{s_X\}$ with $s_X \in \Theta^+$ and $M = \max_{X \in V_0} |s_X| < \infty$ ($M = 0$ if $V_0 = \emptyset$). **100% sound.**
  - **Step 3 (`L90–106`):** Collapsing $V_0$ children produces linear grammar $G_{\mathrm{lin}}$ on $V_1$ with $L(G_{\mathrm{lin}}) = L_A$, all $X \in V_1$ useful in $G_{\mathrm{lin}}$, and rule lengths in $[1, M]$ on one side and $0$ on the other. Pumping any cycle $\sigma : X \Rightarrow^* x X y$ in $\alpha x^t \gamma \# \delta y^t \beta \in L_A$ forces $|x| = |y|$, i.e., $\Delta(\sigma) = 0$ (and prevents length-1 self-loops since $|\ell| + |r| \ge 1$). Strong induction excising cycles yields $|\Delta(\pi)| \le D := (|V_1| - 1) M$ for every derivation prefix $\pi : S \Rightarrow^* u' X v'$. **100% sound.**
  - **Step 4 (`L108–141`):** Right-end growth $u_{k+1} = u_k \ell_{k+1}$, $v_{k+1}^R = (r_{k+1} v_k)^R = v_k^R r_{k+1}^R$ is exact. Checked all 6 transition cases (`L120–131`) for state-set closure (including `side' = L` flip when $w' = \lambda$ in `L130`, and $D = 0$ when $A = \{\lambda\}$), invariant preservation (`L(N) \subseteq A`), and completeness (`A \subseteq L(N)` via Step 3's $|\Delta(\pi_k)| \le D$ bound). Finite state count $1 + |V_1|(1 + 2\sum_{j=1}^D |\Theta|^j)$ + edge subdivision establishes $A = L(N) \in \mathrm{REG}$. **100% sound.**

- **Theorem 1 & Corollary 4 (`L11–18`, `L145–155`):**
  - Cleanly handles $A = \emptyset$ and $A = \Theta^*$, deduces $\mathrm{low}_m(\mathrm{CFL}) \subseteq \mathrm{REG}$, and combines with `Lemma \ref{lowness-result}(1)` to collapse every undecided inclusion to equality.
  - `Corollary 4` handles $|\Theta| = 1$ via Parikh's theorem and $|\Theta| \ge 2$ via injective length-2 morphism $\phi(c) = 0c, \phi(\#) = 11$ and closure of $\mathrm{CFL}$ under inverse homomorphism. **100% sound.**

---

## 4. Direct Execution, AST Audit & Independent Adversarial Stress Tests

1. **`verify.py` (`794` lines):**
   - **Command:** `OMP_NUM_THREADS=1 /usr/bin/time -p .venv/bin/python -u targets/yamakami-1303.1717-cfl-lowness/verify.py`
   - **Result:** `exit 0` (`0.85s` wall, `0.56s` user), Suites `0–3` `ALL VERIFICATION SUITES PASS` (`13,120` mirror NPDA strings across 4 non-regular oracles; constructive CNF $\to$ NFA compiler on 3 grammars incl. $M = 3, D = 27$ and $A = \{\lambda\}, D = 0$; `2,047` same-alphabet binary strings).
   - **External AST audit:** `floats=[]`, `divs=[]`, `imports=[(14,['ast']),(15,['collections']),(16,['itertools']),(17,['os']),(18,['sys'])]`, `calls=[(26,'open'),(53,'open')]` (self-AST & cached primary `.tex` grounding only).
2. **`notes/indep_check_check-1.py` (`607` lines):**
   - **Command:** `OMP_NUM_THREADS=1 /usr/bin/time -p .venv/bin/python -u targets/yamakami-1303.1717-cfl-lowness/notes/indep_check_check-1.py`
   - **Result:** `exit 0` (`0.14s` wall, `0.10s` user), `[1/4]–[4/4] ALL INDEPENDENT CHECKS PASSED (72 ms)`.
   - **External AST audit:** `floats=[]`, `divs=[]`, `imports=[(11,['time'])]`, `froms=[(9,'collections',['deque']),(10,'itertools',['product'])]`, `calls=[]`.
3. **Independent adversarial stress tests (`attack-1`):**
   - Built a custom CNF grammar for $A = \{\lambda\} \cup \{a, b\}^* ab$ combining $S \to \#$ with outgoing rules, duplicate $V_0$ strings (`Ta1`, `Ta2` $\to a$), single-step $L \to R$ crossing (`|t| = 2 > |w| = 1`), and $R \to L$ flip on $w' = \lambda$: Lemma 3 compiler matched CYK and spec on all `255/255` strings (`|u| <= 7`).
   - Tested `Lemma 2` with $r = 3$ ($z_0 = \text{"abb"}$) on $x \in \{\lambda, \#, \text{"a\#a"}, \dots\}$ (`<= |x| + 5` steps, exact output sets) and `Corollary 4` on ternary $|\Theta| = 3$ (`z_0 = \text{"20"}`, `1,093/1,093` strings up to length 6 exact).

---

## 5. Non-Blocking Polish Nits (`0` blockers)

1. **`PROOF.md L154` (Corollary 4):** Explicitly dispose of $A = \emptyset$ alongside $A = \Theta^*$ (*"If $A = \emptyset$ or $A = \Theta^*$, then $A \in \mathrm{REG}$; otherwise..."*) before invoking Lemma 3 (which assumes $A \neq \emptyset$). (Also note the $A \in \mathrm{CFL}$ hypothesis in Corollary 4 is automatically implied by $\mathrm{CFL}_m^A \cap \mathcal{P}(\Theta^*) \subseteq \mathrm{CFL}$ via the identity copier.)
2. **`verify.py L385` (comment only):** The comment claims a general digraph has all cycles weight $0$ iff a potential $\phi(Y) - \phi(X) = |\ell| - |r|$ exists (true for strongly connected digraphs, not arbitrary DAGs with unequal parallel paths); however, for any useful $G_{\mathrm{lin}}$ generating $L_A$, every path $S \Rightarrow^* \alpha Y \beta$ actually *does* share the unique imbalance $\Delta(\pi) = |\delta| - |\gamma|$ (from $\alpha \gamma \# \delta \beta \in L_A$), so the runtime assertion at `verify.py L400` is mathematically valid for every valid grammar of $L_A$.
