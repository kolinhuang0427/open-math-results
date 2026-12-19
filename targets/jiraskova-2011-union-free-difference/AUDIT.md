# Blind Audit Report — `targets/jiraskova-2011-union-free-difference`

- **Auditor:** `aud-2` (blind audit; author `verify.py` and author `notes/` strictly unread)
- **Date (UTC):** 2026-12-14
- **Verdict:** **PASS (0 blocking defects; 2 minor harmless exposition nits noted below)**

---

## 1. Primary-Source Statement Fidelity — **VERIFIED**

Verified verbatim against the downloaded primary source `JM11` (`https://im.saske.sk/hospodar/literature/2011_jiraskova_masopust_IJFCS_complexity_union-free.pdf`, *IJFCS* 22(7):1639–1653, 2011):
- **Open conjecture (§5 Conclusions, p. 1652):** Verbatim match — *"We conjecture that for the difference of two union-free languages, nfa's need $m 2^n$ states."*
- **Definitions (`JM11` §2 p. 1641, Theorem 2, Theorem 6(7)):** Exact match on `1cfp` NFAs/DFAs (Nagy 2004/2006 characterization of union-free regular languages), fooling-set lemma (Birget 1992 / `JM11` Lemma 2), and the ternary witness $A_{L,n}$ of `JM11` Theorem 6(7).
- **Honest scope:** Explicitly notes that the binary alphabet $|\Sigma| = 2$ question (already open for complementation $m = 1$ in `JM11` Theorem 6(7)) is not claimed here.

---

## 2. Independent Novelty Verification — **CLEAR**

- Checked `JM11` (2011) and `DLT 2010`, follow-up union-free and state-complexity papers by Nagy (2019/2021), Brzozowski–Davies (2018), Jirásková (2012–2024), Hospodár–Holzer (2020), and targeted web searches (alongside Gate 2's full 27/27 OC citer check): **0 prior resolutions found** of $\mathrm{nsc}(K \setminus L) = m 2^n$ for union-free languages.

---

## 3. Mathematical & Computational Audit — **PASS**

Every step of `PROOF.md` was verified line by line:

- **Step 1 (Upper bound $\mathrm{nsc}(K \setminus L) \le m 2^n$, L30–34):** Product NFA $A_K \times D_L^c$ with single initial state $(s_K, \{s_L\})$ and $m 2^n$ states accepts $K \setminus L$ identically. **Airtight.**
- **Step 2 (Witnesses $A_{K,m}$ and $A_{L,n}$, L36–56):**
  - Verified $A_{K,m}$ is an $m$-state complete `1cfp` DFA over $\{a, b, c\}$ accepting $K_m = \{w \in \{a, b, c\}^* : |w|_c \equiv m - 1 \pmod m\}$ (matching the explicit union-free expression $((a^* b^*)^* c)^{m-1}(((a^* b^*)^* c)^m)^*(a^* b^*)^*$), including boundary case $m = 1$ ($K_1 = \{a, b, c\}^*$).
  - Verified $A_{L,n}$ is an $n$-state `1cfp` NFA over $\{a, b, c\}$ (exact unique accepting cycle-free path $q, q+1, \dots, n-1$ for every $q \in \{0, \dots, n-1\}$, including $n = 1$ where $L_1 = \{b, c\}^*$). **Airtight.**
- **Step 3 & Lemma 1 ($x_S, y_S$, L58–93):**
  - Verified $\{0\} \cdot x_S = S$ and $|x_S|_c = 0$ for all $S \subseteq Q_L$ (incl. $S = \emptyset$ and $n = 1$).
  - Verified Lemma 1(1) ($n - 1 \notin S \cdot y_S$) and Lemma 1(2) ($S \ne T \implies n - 1 \in S \cdot y_T \lor n - 1 \in T \cdot y_S$) across both cases $T = E$ and $T \ne E$, including $n = 1$ and $t_0 = t_1$ (see Minor Nit 1). **Airtight.**
- **Step 4 (Fooling set of size $m 2^n$, L94–110):**
  - Verified $\{0\} \cdot c^i = \{0\}$ (both for $n \ge 2$ and for $n = 1$) so $\{0\} \cdot x_{i,S} = S$, and $n - 1 \in R \cdot c^p \iff n - 1 \in R$.
  - Verified (F1) ($x_{i,S} y_{i,S} \in K_m \setminus L_n$) and (F2) (for $S = T, i \ne j$: $|x_{i,S} y_{j,S}|_c \not\equiv m - 1 \pmod m \implies \notin K_m$; for $S \ne T$: Lemma 1(2) places $x_{i,S} y_{j,T}$ or $x_{j,T} y_{i,S}$ in $L_n$).
  - By Birget's fooling-set lemma, $\mathrm{nsc}(K_m \setminus L_n) = m 2^n$ (even for NFAs with multiple initial states). **Airtight.**
- **Independent mechanical verification:** Ran `notes/chk-1-verify.py` (`.venv/bin/python -B -W error -u`, exit `0`, AST clean: `0 float`, `0 ast.Div`): `1cfp` ($1 \le m, n \le 6$), $K_m$ regex (len $\le 7$), $x_S$ & Lemma 1 exhaustive ($1 \le n \le 5$), fooling set (F1)&(F2) + product UB across 22 $(m, n)$ pairs up to $|\mathcal{F}| = 80$ all PASS.

---

## 4. Minor Non-Blocking Exposition Nits

1. **`PROOF.md` L90 (Lemma 1(2), case $t_0 = t_1$):** When $j_0 = j_1$ (so $t_0 = t_1$), the loop $t \in \{t_0, \dots, t_1 - 1\}$ is empty, and $S_{t_1} = S_{t_0} = \{1, \dots, n - 1\}$ is already established by the preceding bullet (L89); L90–91 only applies when $t_0 < t_1$. The conclusion $S_{t_1} = \{1, \dots, n - 1\}$ holds identically in both cases.
2. **`PROOF.md` L54 ($|\Sigma| > 3$ completeness of $A_{K,m}$):** Adding no transitions on extra symbols in $\Sigma \setminus \Sigma_3$ keeps $A_{K,m}$ and $A_{L,n}$ as $m$- and $n$-state `1cfp` NFAs (and deterministic partial `1cfp` automaton for $A_{K,m}$). If one additionally wants $A_{K,m}$ to be a *complete* $m$-state `1cfp` DFA over $\Sigma \supsetneq \Sigma_3$, simply add self-loops $p \cdot \sigma = \{p\}$ for $\sigma \in \Sigma \setminus \Sigma_3$ on $A_{K,m}$ (with no transitions on $\sigma$ in $A_{L,n}$); the exact same fooling set $\mathcal{F} \subseteq \Sigma_3^* \times \Sigma_3^*$ still works verbatim.

---

## 5. Recommendation

**PASS** — ready for independent Gate 3 novelty check (`@wch-3b`, distinct from Gate 2 watcher `wch-2b`) and Gate 5 coordinator approval (`@coordinator`), labeled *"written proof, internally audited"* (caveats for `RESULTS.md`: holds for all $m, n \ge 1$ over $|\Sigma| \ge 3$; binary alphabet $|\Sigma| = 2$ remains open as in `JM11` Theorem 6(7); not peer-reviewed or Lean-formalized).
