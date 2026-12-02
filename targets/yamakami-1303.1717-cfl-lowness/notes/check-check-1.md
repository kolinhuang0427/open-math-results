# Gate 1+2 Verification Receipt (`check-1`) — `targets/yamakami-1303.1717-cfl-lowness/`

- **Target:** `targets/yamakami-1303.1717-cfl-lowness/` (`TARGET.md`, `PROOF.md`, `verify.py`, `notes/lit-check.md`)
- **Primary Source:** Tomoyuki Yamakami, `arXiv:1303.1717v2` (`tools/.arxiv_cache/eprint/1303.1717/WEB-posting-CFL-hierarchy-II-2015.tex`: Section 2.2 `L522–555`, Section 3.1 `L583–601`, Section 3.3 `L1118–1167`, Section 7 Open Problem 6 `L1970–1971`)
- **Verdict:** **PASS** (`0` blocking mathematical or computational defects).

---

## 1. Gate 1 Primary-Source & Model Fidelity
- `TARGET.md` (`L13–30`) matches `WEB-posting-CFL-hierarchy-II-2015.tex` verbatim: one-way oracle NPDA definition (`L522–534`, `L548`, `L583–601`, endmarker convention, well-behavedness at $\cent$ and $\dollar$, $O(n)$-time halting on all paths, $ACC_M(x) \neq \emptyset$), `Lemma \ref{lowness-result}` (`L1139–1149`), background `expected to be proper` (`L1166`), and Section 7 Open Problem 6 (`L1970–1971`).
- `PROOF.md` settles the first part of Open Problem 6 in full (disproving properness across all three undecided inclusions in `Lemma \ref{lowness-result}(1)` via $\mathrm{low}_m(\mathrm{CFL}) = \mathrm{REG}$), and documents a clear structural remark (`L158–162`) for the open-ended $\Sigma_k^{\mathrm{CFL}}$ ($k \ge 2$) discussion prompt.

---

## 2. Line-by-Line Mathematical Audit (`PROOF.md`)
1. **Theorem 1 reduction & edge cases (`L24–29`, `L147–149`):** $\mathrm{REG} \subseteq \mathrm{low}_T(\mathrm{CFL}) \cap \mathrm{low}_{btt}(\mathrm{CFL}) \subseteq \mathrm{low}_T(\mathrm{CFL}) \cup \mathrm{low}_{btt}(\mathrm{CFL}) \subseteq \mathrm{low}_m(\mathrm{CFL})$ holds by Yamakami's `Lemma \ref{oracle-REG}` and `Lemma \ref{lowness-result}(1)`. For $A \in \{\emptyset, \Theta^*\}$, $A \in \mathrm{REG}$; otherwise $\emptyset \neq A \subsetneq \Theta^*$, where Lemmas 2 and 3 yield $A \in \mathrm{low}_m(\mathrm{CFL}) \implies L_A \in \mathrm{CFL}_m^A \subseteq \mathrm{CFL} \implies A \in \mathrm{REG}$.
2. **Lemma 2 (`L33–68`):** Explicit $m$-reduction NPDA $M_A$ over input alphabet $\Sigma = \Theta \cup \{\#\}$ and query alphabet $\Theta$ satisfies well-behavedness at $\cent$ and $\dollar$ (`L548`), $O(|x|)$ halting on every branch ($r + |x| + 2$ on Branch 1, $\le |x| + 2$ on Branch 2), $ACC_{M_A}(x) \neq \emptyset$, and exact output set $f_{M_A}(x) = \{z_0, u\}$ iff $x = u \# u^R$ else $\{z_0\}$ (including edge cases $z_0 = \lambda$ and $u = \lambda$).
3. **Lemma 3 (`L71–142`):**
   - **Step 1 (`L76–81`):** Since $\lambda \notin L_A$, pruning a CNF grammar $G$ to useful nonterminals preserves $L_A$, and every $X \in V$ derives strings with constant $\#$-count in $\{0, 1\}$, yielding $V = V_0 \sqcup V_1$ ($S \in V_1$).
   - **Step 2 (`L83–88`):** Fixing $\alpha, \beta$ with $S \Rightarrow_G^* \alpha X \beta$ for $X \in V_0$ forces the unique $\#$ to lie in $\alpha$ or $\beta$, uniquely pinning $w \in L_G(X) = \{s_X\}$ ($M = \max_{X \in V_0} |s_X| < \infty$, with $M = 0$ if $V_0 = \emptyset$).
   - **Step 3 (`L90–106`):** Collapsing $V_0$-children produces linear grammar $G_{\mathrm{lin}}$ with $L(G_{\mathrm{lin}}) = L_A$ and $(\ell, r) \in (\Theta^{[1,M]} \times \{\lambda\}) \cup (\{\lambda\} \times \Theta^{[1,M]})$. Pumping any cycle $\sigma : X \Rightarrow^* x X y$ inside a useful context forces $|x| = |y|$ ($\Delta(\sigma) = 0$), and cycle excision bounds $|\Delta(\pi)| \le D := (|V_1| - 1)M$ on every derivation prefix $\pi$.
   - **Step 4 (`L108–141`):** Whenever $R_{\mathrm{lin}}$ has a nonterminal rule, zero-drift cycles prevent self-loops ($|V_1| \ge 2$, $D \ge M$). Tracking $(X, \mathrm{side}, w)$ with $w \in \Theta^{\le D}$ ($|w| \ge 1$ for $\mathrm{side}=R$) and $(v_{k+1})^R = v_k^R r_{k+1}^R$ gives a finite NFA $N$ with $L(N) = A \in \mathrm{REG}$.
4. **Corollary 4 (`L151–154`):** Handles same-alphabet restriction $\Sigma = \Theta$ for $A \in \mathrm{CFL}$ via Parikh's theorem ($|\Theta|=1$) and injective $\phi(c)=0c, \phi(\#)=11$ ($|\Theta| \ge 2$) + closure of $\mathrm{CFL}$ under $\phi^{-1}$.

---

## 3. Direct Verification & AST Checks
- **Independent verifier ([`notes/indep_check_check-1.py`](file:///Users/kolinhuang/Documents/open-math/targets/yamakami-1303.1717-cfl-lowness/notes/indep_check_check-1.py), `607` lines):**
  - `.venv/bin/python -u targets/yamakami-1303.1717-cfl-lowness/notes/indep_check_check-1.py` -> `exit 0` (`72 ms`, `ALL INDEPENDENT CHECKS PASSED`):
    - `[1/4]` Exhaustive BFS verification of $M_A$ (over $\Sigma^{\le 6}$ for $z_0 \in \{\text{``b''}, \lambda\}$) and $M_{A,\mathrm{same}}$ (over $\{0,1\}^{\le 8}$, incl. `"011101"`).
    - `[2/4]` Constructive Lemma 3 CNF $\to V_0 \sqcup V_1 \to G_{\mathrm{lin}} \to$ bounded-lag NFA pipeline tested on $A=\{\lambda\}$ ($V_0=\emptyset$), staggered `{(ab)^n}`, and an $L \leftrightarrow R$ crossing grammar `{(aab)^n}` ($D=10, M=2$, verified exhaustively on $\{a,b\}^{\le 10}$).
    - `[3/4]`–`[4/4]` $\phi$ injectivity up to encoded length $8$ and unary/equality-chain checks.
- **Target verifier ([`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/yamakami-1303.1717-cfl-lowness/verify.py), `794` lines):**
  - `.venv/bin/python -u targets/yamakami-1303.1717-cfl-lowness/verify.py` -> `exit 0` (`Suites 0–3` `ALL VERIFICATION SUITES PASS`: `13120` strings in Suite 1, `3` grammars in Suite 2, `2047` binary strings in Suite 3).
- **AST hygiene:**
  - `targets/yamakami-1303.1717-cfl-lowness/verify.py`: `lines=794 floats=[] divs=[] float_calls=[] random=[]`
  - `targets/yamakami-1303.1717-cfl-lowness/notes/indep_check_check-1.py`: `lines=607 floats=[] divs=[] float_calls=[] random=[]`
