# Independent Blind Audit (R1): `wallner-jair5415-stage-strict-enforce`

- **Auditor:** `audit-2` (Pro `auto`, independent blind R1 audit; `targets/wallner-jair5415-stage-strict-enforce/notes/` was **not** read)
- **Timestamp (UTC):** `2026-12-28T07:10:44Z`
- **Verdict:** **PASS** (0 blocking defects; 4 minor non-blocking bibliographic/editorial/docstring nits documented below)
- **Verification Label:** `written proof, internally audited`
- **Audited Artifact Hashes (SHA-256):**
  - `TARGET.md`: `c5444405e0a50a3c0808a3d7d5437f20faf87f22b84cdbd43e43c7f781670288`
  - `PROOF.md`: `e4ace5df7e75226433594ef67cf4744b338a931df475a55af7804059e3bfd5c2`
  - `verify.py`: `4eeefc2db7eee76466f5340c00e68de9e65db5d04a6e60138c3fc0ab152667f`
- **Primary Source VoR PDF Audited Directly:**
  - `https://www.jair.org/index.php/jair/article/download/11080/26265` (`40` pp., `1,070,144` bytes, SHA-256 `55028b86a14d0c7019d6164da0ba9fb2af64a9d08f4c41955cfc0f70d5c23944`, matching `vor_pdf_sha256` in `TARGET.md`).

---

## 1. Primary-Source Statement & Definition Fidelity

Directly read pp. 4–19 and pp. 33–35 of Johannes P. Wallner, Andreas Niskanen, and Matti Järvisalo, *Complexity Results and Algorithms for Extension Enforcement in Abstract Argumentation*, *Journal of Artificial Intelligence Research* **60** (2017), 1–40 (`doi:10.1613/jair.5415`).

- **Verbatim Conjecture & Corollary 10 (p. 17):** Both quoted verbatim in `TARGET.md` L24–29:
  - Corollary 10 (p. 17): *"Strict extension enforcement for stage semantics is in $\Sigma_2^P$ and $\mathrm{coNP}$-hard."*
  - Conjecture (p. 17): *"Based on our attempts to pinpoint its complexity, we conjecture that strict enforcement for stage semantics is $\Sigma_2^P$-complete; this is the only missing piece in the complexity map (recall Table 1) established in this paper."*
- **Formal definitions (pp. 4–8, 17–18, 33):**
  - Argumentation framework $F = (A, R)$ with finite $A$ and arbitrary $R \subseteq A \times A$ (**self-attacks $(a, a) \in R$ and $(a, a) \in R'$ explicitly permitted**, per Definition 1 p. 4, Example 1 p. 4, Definition 3 p. 5, Theorem 6 item 2 p. 13, Definition 4 / Figure 6a p. 14, Figure 9 p. 18, Section 5.1 p. 18, and Theorem 9 p. 33).
  - Conflict-free set $S \in \mathrm{cf}(F)$: no $a, b \in S$ with $(a, b) \in R$ (Definition 3, p. 5).
  - Range $S_R^+ = S \cup \{x \mid (y, x) \in R, y \in S\}$ (Definition 2, p. 5).
  - Stage extension $S \in \mathrm{stg}(F)$: $S \in \mathrm{cf}(F)$ and no $T \in \mathrm{cf}(F)$ satisfies $S_R^+ \subsetneq T_R^+$ (Definition 3, p. 5).
  - Strict extension enforcement decision problem: given $F = (A, R)$, $T \subseteq A$, $k \ge 0$, decide whether $\exists R' \subseteq A \times A$ with $|R \triangle R'| \le k$ and $T \in \mathrm{stg}((A, R'))$ (Section 3 pp. 6–7 & Section 4 p. 8).
- **Exact match:** `PROOF.md` §1 and `TARGET.md` match the primary source definitions verbatim. Both files explicitly disclose that irreflexive (self-attack-free) AFs are not claimed.
- *(See Nit N1 below for the `Section 3.2` vs. `Section 4` bibliographic section citation slip.)*

---

## 2. Adversarial Line-by-Line Proof Audit (`PROOF.md` §§2–5)

### §2. Membership in $\Sigma_2^P$
- Verified exact: guess $R' \subseteq A \times A$ (size $\le |A|^2$), check $|R \triangle R'| \le k$ and $T \in \mathrm{cf}((A, R'))$ in polynomial time, and invoke a $\mathrm{coNP}$ oracle for $T \in \mathrm{stg}((A, R'))$ (matching Corollary 10, p. 17).

### §3. Polynomial-Time Reduction from $\mathrm{QBF}_{2,\exists}$
- Source problem $\psi = \exists X \forall Y\,\varphi(X, Y)$ with $\varphi$ in DNF (disjoint finite $X, Y$, closed formula) is standard $\Sigma_2^P$-complete (same starting problem as Wallner et al., 2017, Theorem 9, p. 33).
- Linear-time De Morgan negation gives CNF $\neg\varphi(X, Y) = \bigwedge_{c \in C} c$, so $\psi$ is true iff $\exists \tau_X : X \to \{0, 1\}\,\neg\exists \tau_Y : Y \to \{0, 1\}\,\forall c \in C,\,(\tau_X \cup \tau_Y) \models c$.
- Independently verified all in- and out-neighborhoods of $F = (A, R)$ ($|A| = 3 + 2|X| + 3|Y| + |C|$, $T = \{t\}$, $k = |X|$):
  - $N_R^-(x) = \emptyset$, $N_R^+(x) = \{\bar{x}\} \cup \{c \in C : x \in c\}$ for $x \in X$;
  - $N_R^-(\bar{x}) = \{t, x\}$, $N_R^+(\bar{x}) = \{c \in C : \neg x \in c\}$ for $x \in X$;
  - $N_R^-(y) = \{t, \bar{y}\}$, $N_R^-(\bar{y}) = \{t, y\}$, $N_R^-(u_y) = \{t, y, \bar{y}, u_y\}$ for $y \in Y$;
  - $N_R^-(c) = \{t, c\} \cup \{\ell : \ell \in c\}$ for $c \in C$;
  - $N_R^-(t) = \{f\}$, $N_R^-(f) = \{t\}$, $N_R^-(w) = \{f, w\}$, $N_R^+(f) = \{t, w\}$.
- Confirmed $T \in \mathrm{cf}(F)$ and $T_F^+ = A \setminus (X \cup \{w\})$.

### §4. Forward Direction ($\psi$ true $\implies$ strictly enforceable within $k = |X|$ edits)
- Given witnessing $\tau_X$, $R' = R \cup \{(t, x) : \tau_X(x) = 1\} \cup \{(x, x) : \tau_X(x) = 0\}$ adds $|X| = k$ distinct pairs absent from $R$, keeping $(t, t) \notin R'$ and yielding $T_{F'}^+ = A \setminus (\{w\} \cup X_0)$.
- Checked Steps 1–5 for any hypothetical $S \in \mathrm{cf}(F')$ with $T_{F'}^+ \subsetneq S_{F'}^+$:
  1. For $x \in X_0$, $N_{R'}^-(x) = \{x\}$, so $x \in S_{F'}^+ \implies x \in S$, contradicting $(x, x) \in R'$ and $S \in \mathrm{cf}(F')$.
  2. Hence $S_{F'}^+ \setminus T_{F'}^+$ must contain $w$. Since $N_{R'}^-(w) = \{f, w\}$ and $(w, w) \in R'$, $w \notin S$, forcing $f \in S$, and $(f, t) \in R'$ forces $t \notin S$.
  3. For $x \in X_1$: $x \in T_{F'}^+ \subseteq S_{F'}^+$ and $N_{R'}^-(x) = \{t\}$ with $t \notin S$ force $x \in S$, and $(x, \bar{x}) \in R'$ forces $\bar{x} \notin S$. For $x \in X_0$: $(x, x) \in R'$ forces $x \notin S$, and $\bar{x} \in T_{F'}^+ \subseteq S_{F'}^+$ with $N_{R'}^-(\bar{x}) = \{t, x\}$ forces $\bar{x} \in S$.
  4. For every $y \in Y$: $u_y \in T_{F'}^+ \subseteq S_{F'}^+$ with $(u_y, u_y) \in R'$ and $N_{R'}^-(u_y) = \{t, y, \bar{y}, u_y\}$ forces $S \cap \{y, \bar{y}\} \neq \emptyset$, and $(y, \bar{y}) \in R'$ forces $|S \cap \{y, \bar{y}\}| = 1$, defining a valid total assignment $\tau_Y : Y \to \{0, 1\}$ (even for unused $y$ or $Y = \emptyset$).
  5. For every $c \in C$: $c \in T_{F'}^+ \subseteq S_{F'}^+$ with $(c, c) \in R'$ and $t \notin S$ forces at least one literal argument $\ell$ of $c$ into $S$ (immediate contradiction if $c = \emptyset$), whence $(\tau_X \cup \tau_Y) \models c$ by Steps 3–4, contradicting the choice of $\tau_X$.
- **Result:** Forward direction is completely airtight.

### §4. Reverse Direction (strictly enforceable within $k = |X|$ edits $\implies \psi$ true)
- Given $R'$ with $|R \triangle R'| \le |X|$ and $T = \{t\} \in \mathrm{stg}(F')$ (hence $(t, t) \notin R'$):
  1. **Edit localization:** The triples $E_x = \{(t, x), (x, t), (x, x)\}$ ($x \in X$) are pairwise disjoint and disjoint from $R$. If $(R \triangle R') \cap E_x = \emptyset$, then $(t, x), (x, t), (x, x) \notin R'$, so $\{t, x\} \in \mathrm{cf}(F')$ while $x \in \{t, x\}_{F'}^+ \setminus T_{F'}^+$, contradicting $T \in \mathrm{stg}(F')$. By counting against $|R \triangle R'| \le |X|$, $|(R \triangle R') \cap E_x| = 1$ for every $x \in X$ and $R \triangle R' \subseteq \bigcup_{x \in X} E_x$. Thus $R \subseteq R'$ (zero deletions, zero additions outside $\bigcup E_x$). Holds vacuously for $X = \emptyset$ ($k = 0 \implies R' = R$).
  2. **Induced $\tau_X$:** Mapping $(t, x) \mapsto 1$ and $\{(x, x), (x, t)\} \mapsto 0$ gives $x \in T_{F'}^+ \iff \tau_X(x) = 1$, $(x, x) \in R' \implies \tau_X(x) = 0$, and $T_{F'}^+ = \{t, f\} \cup \bar{X} \cup X_1 \cup Y \cup \bar{Y} \cup U_Y \cup C$ with $w \notin T_{F'}^+$.
  3. **Defeating counterexample $S$:** Assuming $\tau_Y$ satisfies all $c \in C$ under $\tau_X$, checked every pair in $S \times S$ against both $R$ and $R' \setminus R \subseteq \bigcup E_x$: all arcs in $R$ leaving $S$ land outside $S$; $(t, x), (x, t)$ are irrelevant since $t \notin S$; $(x, x)$ occurs only when $\tau_X(x) = 0$ where $x \notin S$ (Option 2 `(x, t)` also keeps $x \notin T_{F'}^+$ and $\bar{x} \in S$). Thus $S \in \mathrm{cf}(F')$. Checked every element of $T_{F'}^+ \cup \{w\}$ is in $S_{F'}^+$ ($t, f, w$ via $f$; $x, \bar{x}$ via $x$ if $\tau_X(x)=1$ or $\bar{x}$ covers $\bar{x}$ if $\tau_X(x)=0$; $y, \bar{y}, u_y$ via $\{y, \bar{y}\} \cap S$; each $c \in C$ via its true literal in $S$), giving $T_{F'}^+ \subsetneq S_{F'}^+$, contradicting $T \in \mathrm{stg}(F')$.
- **Edge cases checked:** $X = \emptyset$, $Y = \emptyset$, $C = \emptyset$, $\emptyset \in C$, tautological clauses $\{x, \neg x\}$, duplicate literals in a clause, and unused variables in $X$ or $Y$ all go through without exception.
- **Result:** Reverse direction is completely airtight.

---

## 3. Code & Exact Computational Verification (`verify.py`)

### Execution & Verbatim Output
- **Command (`2026-12-28T07:10:44Z`):**
  ```text
  .venv/bin/python -B -W error -u targets/wallner-jair5415-stage-strict-enforce/verify.py
  ```
- **Exit code:** `0`
- **Verbatim stdout:**
  ```text
  AST_SELF_AUDIT=PASS nodes=3732 imports=['ast', 'sys'] binops=['Add', 'Sub'] augops=[] unops=['Not'] | BF_FULL_AXA_CASES=22 LARGE_X3Y2_TRUE_STAGE=True LARGE_X3Y2_ALL27_DEFEATED=27 | BASELINE=(sep3:0/1,fig9:0/1) | ALL_CHECKS_PASSED
  ```

### Independent AST, Logic, and Adversarial Stress-Test Audit
- **Independent AST audit:** Confirmed `nodes=3732`, `imports=['ast', 'sys']`, `binops=['Add', 'Sub']`, `augops=[]`, `unops=['Not']`, zero float/complex/bytes constants, zero dynamic execution (`eval`/`exec`/`compile`/`__import__`), single `open()` solely inside `ast_self_audit` (L19).
- **Code logic audit:** Verified `is_cf`, `range_of`, `is_stage` (pruned conflict-free subset DFS over all subsets of $A$, exact), `eval_qbf`, `build_reduction` (exact match to `PROOF.md` §3), and `brute_enforce_stage` (searches every subset of $A \times A$ of cardinality $\le k$, including self-attacks and deletions). Case split across the 22 brute-force instances: `x0` (`4`: `2T/2F`), `x1_y0` (`1`: `1T/0F`), `x1` (`12`: `8T/4F`), `x2` (`5`: `4T/1F`).
- **Independent auditor adversarial stress test:** Ran an independent clean enumeration over **all** enforcing $R'$ with $|R \triangle R'| \le k$ on `10` additional adversarial edge cases (`|X|=2, |Y|=1, C=∅`; `|X|=2, |Y|=1, C={∅}`; unused $x_2 \in X$ TRUE/FALSE; unused $y_2 \in Y$ TRUE/FALSE; duplicate literals `[[(x,T),(x,T)]]` and `[[(x,T),(x,T),(x,F)]]`; `|X|=2, |Y|=0` TRUE/FALSE). All `10/10` matched `eval_qbf` AND every single enforcing solution $R'$ satisfied the exact edit-localization lemma ($R \triangle R' \subseteq \bigcup_{x \in X} E_x$ and $|(R \triangle R') \cap E_x| = 1$ for all $x \in X$).

---

## 4. Non-Blocking Minor Nits (Recorded for Publication Accuracy)

None of the following affect the soundness of Theorem 1 or the exactness of `verify.py`, but they should be noted or preserved as caveats in `RESULTS.md`:

1. **N1 (Bibliographic section number — `TARGET.md` L8, L18; `PROOF.md` L4):** Cites `Section 3.2 (Corollary 10 & conjecture, pp. 17–18)`. In the *JAIR* 60 (2017) VoR PDF, Section 3 (*Extension Enforcement*) covers pp. 6–8 (unnumbered subsections) and Corollary 10 & the Conjecture are in **Section 4 (*Complexity Analysis*), pp. 17–18** (also unnumbered subsections). All page numbers, Theorem/Corollary/Table/Figure labels, and verbatim quotes are exact.
2. **N2 (Stale baseline comment/prose — `PROOF.md` L127; `verify.py` L11, L423):** Mentions `"Original Wallner et al. (2017) SEP3, FIG9 (n=2), and AF4 baseline checks"`, whereas `verify.py` L423–434 actually checks only `SEP3` and `FIG9` (accurately printed as `BASELINE=(sep3:0/1,fig9:0/1)` and summarized in `TARGET.md` L76); there is no `AF4` check in `verify.py`, and only `FIG9` (Figure 9, p. 18) is from Wallner et al. (2017) (`SEP3` is a synthetic 3-node naive-vs-stage separation example).
3. **N3 (Stale test-list / node-count prose — `PROOF.md` L123; `verify.py` L387):** `PROOF.md` L123 writes `5 targeted |X| = 2, |Y| = 1 instances (incl. C = ∅ and 3-CNF clauses)`, whereas none of the 5 `cases_x2` instances in `verify.py` L335–341 has `C = ∅` (`C = ∅` is covered in `cases_x0` L310 and `cases_x1` L328, and was additionally brute-force verified for `|X|=2, |Y|=1` in this audit). Also `verify.py` L387 comment says `(only 13 nodes total)` for `|X|=3, |Y|=2, |C|=4`, whereas $|A| = 3 + 2(3) + 3(2) + 4 = 19$ nodes.
4. **N4 (Minor set-builder notation typo — `PROOF.md` L99):** Writes `\{\bar{x} : x \in X : \tau_X(x) = 0\}` (double colon) and `\{\bar{y} \in Y : \tau_Y(y) = 0\}` ($\bar{y} \notin Y$; unambiguously intends $\{\bar{y} : y \in Y,\, \tau_Y(y) = 0\}$).

---

## 5. Final Verdict

**PASS (`written proof, internally audited`).** Theorem 1 and its proof in `PROOF.md` completely settle the conjecture of Wallner, Niskanen, & Järvisalo (*JAIR* **60**, 2017, Section 4, p. 17) that strict extension enforcement under stage semantics (in the paper's standard AF model permitting self-attacks) is $\Sigma_2^P$-complete. Ready for fresh Gate 3 novelty audit (`@watch-3`, disjoint from G2 `watch-2`).
