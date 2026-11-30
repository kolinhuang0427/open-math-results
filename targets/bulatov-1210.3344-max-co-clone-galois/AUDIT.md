# Adversarial Blind Audit Report — `targets/bulatov-1210.3344-max-co-clone-galois/`

- **Auditor:** `audit-1` (blind audit per `#1254`)
- **Verdict:** **PASS**
- **Primary Source:** Andrei A. Bulatov & Amir Hedayaty, *"Galois correspondence for counting quantifiers"*, `arXiv:1210.3344v1` (`tools/.arxiv_cache/eprint/1210.3344/size-mon-journ.tex`, extended version of *ISMVL 2012*, published in *J. Multiple-Valued Logic & Soft Computing* **24**(5–6):405–424, 2015 — journal metadata verified via web/DBLP/Old City Publishing; full text audited directly from `size-mon-journ.tex`).
- **Audited Artifacts:**
  - `targets/bulatov-1210.3344-max-co-clone-galois/TARGET.md`
  - `targets/bulatov-1210.3344-max-co-clone-galois/PROOF.md`
  - `targets/bulatov-1210.3344-max-co-clone-galois/verify.py`
  - Primary source: `tools/.arxiv_cache/eprint/1210.3344/size-mon-journ.tex` (§1–§2 `L250–710`, §4 `L1040–1215`, `L1830–1915`, §5 `L2130–2393`).

---

## 1. Primary-Source & Definition Fidelity

Directly verified against `tools/.arxiv_cache/eprint/1210.3344/size-mon-journ.tex`:
- **Open-problem quotes (`PROOF.md` L9–13, `TARGET.md` L15–19):** Match Problem 1 (`\label{pro:max-implementation}`, `L616–621`) and Problem 2 (`\label{pro:max-quantification}`, `L653–658`) word-for-word.
- **Definitions (`PROOF.md` §2):**
  - Partial polymorphisms `pPol`, `Inv`, variable manipulations, conjunctions, and `=_D` match `size-mon-journ.tex` `L276–361`.
  - Max-implementations (`\exists_{\max}(\mathbf{y})`) and max-co-clones `\langle\Gamma\rangle_{\max}` match `L449–460, L527–538`; single-variable max-quantification (`\exists_{\max} y`) and max-existential co-clones `\langle\Gamma\rangle_{\max\text{-}\exists}` match `L638–651`.
  - Both empty-relation conventions (`\exists_{\max} y\, \emptyset = D^n` vs `\emptyset_n`) and both nullary ($n = 0$) and positive-arity ($n \ge 1$) function conventions are handled cleanly throughout.
- **Verbatim check of `lem:max-clones-implementations` (`L540–610`):** Quoted word-for-word in `PROOF.md` L250–251. Confirmed via grep across `size-mon-journ.tex` that §4 (`the:max-post`, `tab:max-post`) never cites `lem:max-clones-implementations`, so the refutation in Proposition 3(a) does not undermine Bulatov–Hedayaty's Boolean classification Theorem `the:max-post` used in Theorem 2.
- **Scope transparency:** Accurately claims (1) complete negative settlement of Problem 2 for every finite $|D| \ge 3$ (explicitly refraining from relying on the unproved Boolean remark at `L629–634`/`L2210–2213`), (2) complete positive settlement of Problem 1 on $D = \{0, 1\}$ (explicitly leaving $|D| \ge 3$ open), and (3) concrete structural obstructions on $|D| \ge 4$ and $|D| \ge 6$.

---

## 2. Step-by-Step Mathematical Audit

### A. Theorem 1 — Impossibility of Problem 2 (`pro:max-quantification`) for All $|D| \ge 3$ (`L46–138`)
- **Lemma 1.1 (`L61–66`):** **SOUND.** For any $f \in \mathcal{F}$, taking $\Gamma := \mathrm{Inv}(\{f\})$ forces $\mathrm{Inv}(\{f\}) = \langle\Gamma\rangle_{\max\text{-}\exists}$. *(Note: in combination with Lemma 1.3, the contradiction only requires singleton finite $\Gamma = \{R\}$, so Theorem 1 even rules out Galois correspondences restricted to finite sets $\Gamma$.)*
- **Lemma 1.2 (`L68–116`):** **SOUND.**
  - Part (1): Both total unary maps $g_0, g_2$ preserve $=_D, \mathrm{LE}_D, \{0\}, \{2\}, \{0, 1, 2\}$, hence every relation in $\mathcal{K} = \langle\Sigma\rangle_{\mathrm{plain}}$ (including $D^n$ and $\emptyset_n$).
  - Part (2): Exhaustively partitions all $\Sigma$-atoms mentioning $y$ across Case 0 ($\Phi = \emptyset_{n+1}$, valid under both conventions) and Subcases 1a (equality/constant atoms forcing $M_\Phi = 1$, with all substitution rewrites into $\Sigma$ verified), 1b (only tautological or $\{0, 1, 2\}$-domain atoms on $y$, yielding $\Psi = \Phi_0$), and 1c ($I_L \cup I_U \neq \emptyset$, including overlapping $I_L \cap I_U$ and one-sided $I_L = \emptyset$ or $I_U = \emptyset$). The key $M_\Phi \neq 2$ argument via $g_2$ (when $[L(\mathbf{a}), U(\mathbf{a})] = [0, 1]$) and $g_0$ (when $[L(\mathbf{a}), U(\mathbf{a})] = [1, 2]$) preserving $\Phi_{\mathrm{ex}} \in \mathcal{K}$ forces $M_\Phi \in \{1, 3\}$, and both $M_\Phi = 1$ ($\Psi = \Phi_{\mathrm{ex}}$) and $M_\Phi = 3$ ($\Psi = \Phi_{\mathrm{ex}} \land \bigwedge_{I_L}(x_i=0) \land \bigwedge_{I_U}(x_j=2)$) remain in $\mathcal{K}$.
  - Part (3): $\langle\{\mathrm{LE}_D\}\rangle_{\max\text{-}\exists} \subseteq \mathcal{K}$ and $g_0$ preserves $\mathcal{K}$ while violating $U = \{1, 2\}$, so $U \notin \langle\{\mathrm{LE}_D\}\rangle_{\max\text{-}\exists}$.
- **Lemma 1.3 (`L118–132`):** **SOUND.** Any partial function $f \in \mathrm{pPol}(\{\mathrm{LE}_D\})$ (arity $n \ge 0$, arbitrary $|D| \ge 3$) violating $U = \{1, 2\}$ satisfies $f(\mathbf{a}) = 0$ on some $\mathbf{a} \in \{1, 2\}^n \cap \mathrm{dom}(f)$ (since $(a_i, a_i) \in \mathrm{LE}_D \implies (f(\mathbf{a}), f(\mathbf{a})) \in \mathrm{LE}_D \implies f(\mathbf{a}) \in \{0, 1, 2\} \setminus \{1, 2\} = \{0\}$). Then for $R := (D \times \{0\}) \cup (\{1, 2\} \times \{0, 1\})$, any $(x_i, y_i) \in R$ with $\mathbf{x}, \mathbf{y} \in \mathrm{dom}(f)$ has $y_i \in \{0, 1\}$, so $(a_i, y_i) \in \mathrm{LE}_D$, forcing $(0, f(\mathbf{y})) = (f(\mathbf{a}), f(\mathbf{y})) \in \mathrm{LE}_D \implies f(\mathbf{y}) = 0 \implies (f(\mathbf{x}), f(\mathbf{y})) \in D \times \{0\} \subseteq R$. Meanwhile $\exists_{\max} y\, R(x, y) = U \notin \mathrm{Inv}(\{f\})$ (fiber size $2$ on $\{1, 2\}$, $1$ on $D \setminus \{1, 2\} \ni 0$).
- **Completion (`L134–138`):** Immediate contradiction from Lemmas 1.1–1.3.

### B. Theorem 2 — Positive Solution to Problem 1 (`pro:max-implementation`) on $D = \{0, 1\}$ (`L141–243`)
- **Step 1 (Explicit generating sets $G_\Lambda \subseteq \mathcal{F}_2$ for all 22 families of Table `tab:max-post`, `L161–225`):** **SOUND.**
  - Verified all 22 rows match `size-mon-journ.tex` Table `tab:max-post` (`L1161–1182`, with chain index $k \ge 2$ confirmed at `L1834, L1953`).
  - Checked every algebraic generation identity line-by-line: $BF$, $R_0$, $R_1$, $R_2$ (odd-length ANF), $M_2$ ($4$-ary $(x \land y) \lor (z \land w)$), $D_1$ (self-dual idempotent reduction via $\mathrm{maj}$ and $d_1$ at $x_1 = 0$, including $n = 1$), $D$, $L_0, L_1, L_2, L_3, L$ (both generators of $G_{IL}$ lie in $\mathcal{F}_2$ via $IL_0, IL_1$), $N_2, I_2$, $S_0, S_{02}$, and the infinite chains $S_0^k, S_{02}^k$ (pigeonhole check of $\mathrm{OR}^k$-preservation + induction on $m = |h^{-1}(0) \setminus \{\mathbf{0}\}|$ using $\mathrm{th}_2^{k+1}$ for all $k \ge 2$) plus exact Boolean duals $S_1, S_1^k, S_{12}, S_{12}^k$.
- **Step 2 (Both Galois equations for all $\Gamma$ and all $C \subseteq \mathcal{F}_2$, `L226–235`):** **SOUND.**
  - $\langle\Gamma\rangle_{\max} = \mathrm{Inv}(\mathcal{F}_2 \cap \mathrm{pPol}(\Gamma))$ holds in both inclusions using $\mathrm{Inv}(\{f\})$ being a max-co-clone ($\subseteq$) and $G_\Lambda \subseteq \mathcal{F}_2 \cap \mathrm{pPol}(\Gamma)$ for $\Lambda = \langle\Gamma\rangle_{\max}$ ($\supseteq$).
  - $[C] = \mathcal{F}_2 \cap \langle C \rangle_{\mathrm{clone}} = \mathcal{F}_2 \cap \mathrm{pPol}\,\mathrm{Inv}(C)$ holds for every $C \subseteq \mathcal{F}_2$ (including $C = \emptyset$, where $\langle\emptyset\rangle_{\mathrm{clone}} = I_2$). Checked nullary edge case: neither $0$-ary constant $c_0$ nor $c_1$ belongs to $\mathcal{F}_2$ (both preserve $\mathrm{IMP}$ while violating $\delta_1$ or $\delta_0 \in IM_2 = \langle\{\mathrm{IMP}\}\rangle_{\max}$, and both fail conditions (i)–(iii) of Part (1)), so $\mathcal{F}_2 \subseteq \mathrm{Op}_{\ge 1}(\{0, 1\})$ and Geiger's theorem applies cleanly without nullary/empty-relation discrepancy.
- **Step 3 (Intrinsic characterization of $\mathcal{F}_2$, `L236–243`):** **SOUND.** Checked against every row of Post's lattice (`tab:plain-post`, `L1104–1149`): the sole non-monotone Post clone absent from `tab:max-post` is $N$, which is not $1$-generated (single functions in $N$ generate only $I_0, I_1, I_2$, or $N_2$); among monotone clones, only $I_2$ (projections) and $M_2$ appear in `tab:max-post`, and the maximal subclones of $M_2$ are exactly $S_{00}^2 = M_2 \cap \mathrm{Pol}(\mathrm{OR}^2)$, $S_{10}^2 = M_2 \cap \mathrm{Pol}(\mathrm{NAND}^2)$, and $D_2 = M_2 \cap \mathrm{Pol}(\mathrm{NEQ})$.

### C. Proposition 3 — Counterexample to `lem:max-clones-implementations` & Non-Regular Max-Co-Clone (`L246–295`)
- **Proposition 3(a) (`L248–276`):** **SOUND.**
  - Verified the 4-step max-existential derivation $\{1, 2, 3\} \in \langle\{Q\}\rangle_{\max\text{-}\exists} \subseteq \langle\{Q\}\rangle_{\max}$ on $D = \{0, 1, 2, 3\}$.
  - Verified the graph-component proof that no single-block max-implementation over $\{Q, =_D\}$ outputs $\{1, 2, 3\}$: equality contraction preserves exact extension counts; non-$C_x$ components contribute a positive constant $K \ge 1$ via all-$0$; Case 1 ($C_x = \{v_x\}$) gives $c(0)=c(1)=c(2)=c(3)=1$; Case 2 (outgoing edge $(v_x, w)$) injects $c(1)$ into $c(2)$ and misses $\psi^* = (2; 3,\dots,3)$ since $(1, 3) \notin Q$; Case 3 (incoming edge $(w, v_x)$) symmetrically gives $c(2) \ge c(3) + 1$.
  - Diagnosis of the error at `size-mon-journ.tex` `L600–609` (omitted suboptimal-extension sum $\sum_{\mathbf{b}\text{ subopt}} N'(\mathbf{a}, \mathbf{b})^c$ breaking ties in $R$) verified directly against `L600–609`.
- **Proposition 3(b) (`L277–294`):** **SOUND.**
  - Verified $\mathcal{M}_B = \langle\{=_D, B, \{1, 2\}, \{4, 5\}\}\rangle_{\mathrm{plain}} \subseteq \langle\{B\}\rangle_{\max}$ via $\exists_{\max} y\, B = \{1, 2\}$ and $\exists_{\max} x\, B = \{4, 5\}$.
  - Verified closure of $\mathcal{M}_B$ under arbitrary multi-variable $\exists_{\max}(\mathbf{y})$ via connected-component factorization after $=_D$-contraction (bipartite $L_t \sqcup R_t$, Type 0 factor $1$ vs simultaneous Type 1 factor $2^{k_t} \ge 2$ on all mixed components).
  - Verified partial unary polymorphism $u : D \setminus \{3\} \to D$ ($u(0) = 3$, identity elsewhere) preserves $\{=_D, B, \{1, 2\}, \{4, 5\}\}$ while violating $\exists y\, B(x, y) = \{0, 1, 2\}$.

---

## 3. Independent Computational Verification

- Directly executed `.venv/bin/python -u targets/bulatov-1210.3344-max-co-clone-galois/verify.py`: exited `0`, printed `PASS`.
- Independent AST audit of `verify.py`: `floats: []`, `float_calls: []`, `divs: []` (strictly exact integer/set arithmetic; pure stdlib imports `itertools.product`, `random`, `sys`).
- Executed an independent from-scratch adversarial Python script testing Proposition 3(a) (exact derivation & edge/self-loop invariants on $Q$), Proposition 3(b) (400 randomized 1-free + 2-aux multi-variable max-implementations confirming exact membership in unary $\mathcal{M}_B$ and preservation by $u$), and Theorem 2's $4$-ary $M_2$ generator against intrinsic condition (iii): **ALL PASSED**.

---

## 4. Non-Blocking Editorial Notes

1. **`PROOF.md` L292 (Proposition 3(b)):** In summarizing the condition on $\mathbf{a}$ maximizing $N_\Phi(\mathbf{a})$ after $=_D$-contraction, intra-class free equalities $x_i = x_j$ between two free variables belonging to the same contracted equivalence class of a mixed component $C_t$ are implicit (these are $=_D$-atoms already in $\mathcal{M}_B$, so $\exists_{\max}(\mathbf{y})\,\Phi \in \mathcal{M}_B$ holds identically).
2. **`PROOF.md` L148–157 & L31 (nullary convention):** As verified in §2.B above, neither $0$-ary constant $c_0$ nor $c_1$ belongs to $\mathcal{F}_2$, so Theorem 2 holds identically whether $\mathrm{Op}(\{0, 1\})$ ranges over arities $n \ge 1$ (standard Post/Geiger convention) or $n \ge 0$.
