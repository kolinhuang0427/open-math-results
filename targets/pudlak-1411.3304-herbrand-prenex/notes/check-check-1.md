# Gate 1 Independent Verification Receipt (`check-1`)

- **Target:** [`targets/pudlak-1411.3304-herbrand-prenex/`](file:///Users/kolinhuang/Documents/open-math/targets/pudlak-1411.3304-herbrand-prenex/)
- **Primary source:** [`tools/.arxiv_cache/eprint/1411.3304/hcon.tex`](file:///Users/kolinhuang/Documents/open-math/tools/.arxiv_cache/eprint/1411.3304/hcon.tex) (*Arch. Math. Logic* 54(7–8), 769–783, 2015, `arXiv:1411.3304v1`)
- **Verified files:** [`TARGET.md`](file:///Users/kolinhuang/Documents/open-math/targets/pudlak-1411.3304-herbrand-prenex/TARGET.md), [`PROOF.md`](file:///Users/kolinhuang/Documents/open-math/targets/pudlak-1411.3304-herbrand-prenex/PROOF.md), [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/pudlak-1411.3304-herbrand-prenex/verify.py), [`notes/indep_check_check-1.py`](file:///Users/kolinhuang/Documents/open-math/targets/pudlak-1411.3304-herbrand-prenex/notes/indep_check_check-1.py)
- **Verdict:** **PASS**

---

## 1. Statement Faithfulness (`TARGET.md` and `PROOF.md` vs `hcon.tex`)

- **Problem statement:** `TARGET.md` quotes verbatim Pudlák's `\begin{problem}\label{problem1}` (`hcon.tex` L920–931) asking whether $\Phi \vdash \Psi$ for consistent prenex sentences implies $\mathrm{HCS}(\Psi) \le_p \mathrm{HCS}(\Phi)$, together with the §2 definition of $\mathrm{HCS}(\Phi)$ (`hcon.tex` L160–191).
- **Base logic & citations in `PROOF.md`:**
  - `hcon.tex` L141 confirms base logic is first-order logic without equality; `PROOF.md` (L15, `Lemma 3.1` L151–152) handles `=` as an explicitly axiomatized binary predicate in $\mathcal{L}$, and models $\mathcal{M}_b$ (`Lemma 3.2`) interpret `=` as true set-theoretic identity, so $\Phi \dashv\vdash \Psi$ holds both without and with built-in equality.
  - Citations in `PROOF.md` Step 1 and Step 4 (`L365, L414`) match `hcon.tex` `Proposition 4.1` (`L552–601`, including `L558–560` Skolemization equivalence and `L595–600` maximal non-$\mathcal{L}(\Phi)$ subterm replacement) and `L642–644` ($\Sigma_1$ sentences have finite $\mathrm{HCS}$).
- **Main results:**
  - `Theorem 1` + `Corollary 1.1` characterize `Problem 1` completely: an affirmative answer for all consistent prenex sentences (and even at $\Pi_1 \dashv\vdash \Pi_2$) is equivalent to $\mathrm{TFNP} = \mathrm{FP}$ (consistent with Pudlák's $\mathrm{P}=\mathrm{NP}$ remark at `hcon.tex` L249–252).
  - `Theorem 2` establishes the affirmative $\Sigma_2$ answer $\mathrm{HCS}(\Psi) \le_m^p \mathrm{HCS}(\Phi)$ for both tree- and DAG-encoded terms whenever $\Phi \vdash \Psi$ with $\Phi$ consistent prenex and $\Psi \in \Sigma_2$.

---

## 2. Line-by-Line Mathematical Audit (`PROOF.md`)

1. **`Lemma 2.1` (L55–83):** Linear-witness padding $R_{\mathrm{pad}}(w, y)$ ($|y| \le |w|$) preserves $\mathrm{TFNP}$ under $\le_m^p$, and local-neighborhood single-tape $d$-register deterministic TM $M$ ($\rho_k$ at cell $0$, $\psi_k$ at cell $j+1$) cleanly freezes after halting within $T_M(n) \le q(n)$ steps/cells.
2. **`Lemma 3.1` (L151–159):** $\Phi \vdash \Psi$ follows directly from `(B1)` $A(u) \to \mathrm{Step}(u, c_0(u))$, `(B2)` $\neg A(u) \to \mathrm{Step}(u, c_1(u))$, and $A(u) \lor \neg A(u)$; $\Psi \vdash \Phi$ holds because $y$ does not occur free in $\phi(x,r,u,v,s,t)$.
3. **`Lemma 3.2` (L161–222):** Checked all axioms `(1a)–(10)` on the single-sorted tagged domain $U = \mathrm{NUM} \sqcup \mathrm{STR} \sqcup \mathrm{NODE} \sqcup \mathrm{TAB}$ for arbitrary mixed-sort inputs in $\mathcal{M}_b$. In particular, for `(4c)/(5c)` if $j < |\sigma(x)|$, then $|\sigma(x)| > 0$ forces $x \in \mathrm{STR}$, while for non-$\mathrm{STR}$ $x$, $\sigma(x) = \varepsilon$ makes both $P(f_\beta(x), s)$ and $P(x, s)$ false when $s \neq (\mathrm{NUM}, 0) = \ell(x)$. At `(7b)`, $S(t) = (\mathrm{NUM}, \nu(t)+1)$ has index $\ge 1$, matching $\neg Q_5(z, 0, S(t))$. At `(9b)`, $\mathrm{Num}(s) \land \mathrm{Num}(t)$ fixes $s = (\mathrm{NUM}, i), t = (\mathrm{NUM}, j)$, so $\psi_k(z, s, t)$ correctly checks cell $(i+1, j+1)$ against $(i, j), (i, j+1), (i, j+2)$.
4. **`Lemma 3.3` & `Lemma 3.4` (L224–295):** Binary-Tree Halving Lemma forces $2^m \le |S|$ whenever $\alpha_m \in S$. In the 4-pass $\mathrm{HCS}_{\mathrm{DAG}}(\Phi)$ algorithm: Pass 1 is non-circular because $\mathrm{tag}(F(\cdot)) = \mathrm{TAB}$ and $(\nu,\sigma,\pi)$ of $F(\cdot)$ are independent of its `TAB` payload; Pass 3 tests exact $\tau_u^{\mathcal{M}_b} = \tau_r^{\mathcal{M}_b}$ when $m = |\sigma(\tau_x)| = 0$ (handled bottom-up even for distinct nested $F$-terms whose `TAB` values agree), and for $m \ge 1$ checks $\mathrm{tag}(\tau_u) = \mathrm{NODE}$ and $\pi(\tau_u) = \alpha_m \in S_{G'}$, bounding $2^{|w|} \le |S_{G'}| \le L'$ so exhaustive search over $y \in \{0,1\}^{\le |w|}$ runs in $\mathrm{poly}(L')$ time.
5. **`Lemma 3.5` (L297–348):** Verified every tuple slot $(x, r, u, v, s, t)$ across Groups 1–6: Group 3 supplies `(1a),(1b),(1e),(1f),(2a),(2b)` for Claim A (`0 <= i,j <= M_cone`); Group 4 supplies `(1b),(1c),(1d),(3a),(3b),(4a)-(5d)` at exact variable positions for Claim B (`0 <= l <= n`); Groups 1–2 & 5 supply `Step` and `(B3)-(B5)` for Claim C; Group 6 supplies `(6a)-(10)` over the $2T$ light cone (`0 <= i <= T`, `0 <= j <= M_cone = 2T`, noting `(7b)` at $j$ uses $t = \overline{j-1}$) for Claim D and contradiction with `(10)` on invalid/missing witnesses.
6. **`Theorem 2` (L361–429):** Step 2 sorts deduplicated Herbrand tuples $\bar{t}_1, \dots, \bar{t}_m$ by non-decreasing $|\bar{t}_r|$, forcing $r' < r$ whenever $h_a(\bar{t}_{r'})$ occurs in $\bar{t}_r$. Step 3's $\theta_{\vec{i}}$ terminates by structural recursion on term size with triangular dependence $\bar{t}_r^*(i_1,\dots,i_{r-1})$ and polynomial size $O(L^m)$ (trees) / $O(m L)$ (DAGs) for constant $m$. Step 4's $\rho$ is injective on atoms of $\mathcal{F}$, and the $m$-step walk either halts at some $\bar{\tau}^*$ satisfying $\bigwedge_{i=1}^n \psi(\bar{\tau}^*, \bar{\sigma}_i[\bar{\tau}^*/\bar{c}])$ or constructs $\vec{i}$ contradicting the tautology $(\star_{\vec{i}})$.

---

## 3. Independent From-Scratch Verification (`notes/indep_check_check-1.py`)

Before inspecting [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/pudlak-1411.3304-herbrand-prenex/verify.py), we wrote [`notes/indep_check_check-1.py`](file:///Users/kolinhuang/Documents/open-math/targets/pudlak-1411.3304-herbrand-prenex/notes/indep_check_check-1.py) purely from `PROOF.md` and `hcon.tex`, instantiating an independent `d=7` single-tape TM for `BOUND_01` (`R_pad(w, y)` asserting $y = 0^m$ at a $0 \to 1$ transition with $w_{-1}=0, w_n=1$, halting in $T = n+1$ steps), and testing:
1. **Suite 1 (`BOUND_01`):** Totality and TM correctness/freezing across `18,724` `(w, q3, q4)` runs for all $|w| \le 4$.
2. **Suite 2 (`Lemma 3.1` & $\rho_k, \psi_k$):** Exhaustive truth-table equivalence of $\rho_k$ (`16,384` states) and $\psi_k$ (`8,192` states) with the TM, plus propositional Herbrand tautology verification of $\Phi \dashv\vdash \Psi$.
3. **Suite 3 (`Lemma 3.4`):** 4-pass `HCS_DAG(Phi)` solver on `94` adversarial tuples (`245` DAG nodes) including depth-25 shared DAG with exponential unfolded tree size, mixed-sort terms (`S(Lambda)`, `f1(0)`, `x=S(Lambda)`), nested `F(...)` terms, and distinct syntactic `F`-terms evaluating to identical `TAB` payloads at $m = 0$.
4. **Suite 4 (`Lemma 3.5`):** Exact `F_w` construction for all $|w| \le 3$, confirming all `20` valid witnesses satisfy `F_w` in the Skolem model and pure Tseitin unit propagation refutes all `1,652` invalid `(q3, q4)` patterns.
5. **Suite 5 (`Theorem 2`):** Full $\Sigma_2$ many-one reduction on an explicit $m=3$ instance ($\Phi = \forall u\,(P_1(u) \to P_2(u)) \vdash \Psi = \exists y\,\forall x\,((P_1(y)\to P_1(x)) \land (P_2(y)\to P_2(x)))$, verified $m=2$ insufficient) with nested $\bar{c}$-terms across all `2,187` satisfying `HCS(Phi)` oracle responses.

Command run:
```bash
.venv/bin/python -u targets/pudlak-1411.3304-herbrand-prenex/notes/indep_check_check-1.py
```
Observed output (exit code `0`):
```text
[indep] Suite 1 PASS: BOUND_01 totality & TM verified on 18724 (w, q3, q4) runs
[indep] Suite 2 PASS: rho_k (16384 states), psi_k (8192 states), and Lemma 3.1 tautology verified
[indep] Suite 3 PASS: 4-pass HCS_DAG(Phi) satisfied 94 adversarial tuples (245 DAG nodes, depth-25 exp-tree DAG, nested/mixed-sort/m=0-TAB)
[indep] Suite 4 PASS: Lemma 3.5 F_w satisfied on 20 valid witnesses & unit-propagation refuted ALL 1652 invalid patterns (|w|<=3)
[indep] Suite 5 PASS: Theorem 2 Sigma_2 reduction (m=3, m=2 impossible, nested c) verified across all 2187 satisfying HCS(Phi) oracle responses (7 terms)
[indep] ALL CHECKS PASSED
```

---

## 4. Author `verify.py` Run and AST Zero-Float Audit

Executed `.venv/bin/python -u targets/pudlak-1411.3304-herbrand-prenex/verify.py` (exit code `0`):
```text
[Suite 1] PASS: DIVT totality & 1-tape TM M exactness verified on 160 (w, m) pairs.
[Suite 2] PASS: Phi (Pi_1) and Psi (Pi_2) syntax & Herbrand equivalence Phi <-> Psi verified.
[Suite 3] PASS: HCS_DAG(Phi) Halving solver verified on 4 adversarial DAGs (tree-4 firing_count=2, max_w=4, |S|=63; shared-DAG L'=55) + 2880 mixed-sort model tuples.
[Suite 4] PASS: R_DIVT <=_m^p HCS(Psi) verified on all 15 words w in {0,1}^{<=3}: 106 invalid witness patterns refuted by pure UP, 64 valid witnesses satisfied.
[Suite 5] PASS: Theorem 2 (Sigma_2) verified: m=2 exhaustive across 36 oracles (8 atoms) + non-monotone XOR m=2 exhaustive across 400 oracles (14 atoms); m=3 verified across all 1156 (Q, R1, R2) branches covering all 107584 satisfying oracles (20 atoms).
[Suite 6] PASS: AST zero-float audit clean (no floats, no float(), no '/').
PASS
```

AST check confirming zero `float`/`complex` constants, zero `ast.Div` (`/`) nodes, zero `float()` calls, and zero `random` imports in both scripts:
```text
AST targets/pudlak-1411.3304-herbrand-prenex/verify.py: lines=1542 floats=[] divs=[] float_calls=[] rand=[]
AST targets/pudlak-1411.3304-herbrand-prenex/notes/indep_check_check-1.py: lines=1433 floats=[] divs=[] float_calls=[] rand=[]
```
