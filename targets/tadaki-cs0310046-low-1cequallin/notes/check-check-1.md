# Independent Gate 1 + Gate 2 Verification Receipt (`check-1`)

**Target:** `targets/tadaki-cs0310046-low-1cequallin/`
**Primary Source:** `tools/.arxiv_cache/eprint/cs_0310046/web-posting-TYL-2009.tex` (`L456–626`, `L978–1000`, `L1785–1856`, `L1978–2045`, `L2134–2143`; accepted MS for *Theor. Comput. Sci.* **411**(1):255–292, 2010)
**Checker:** `check-1`
**Verdict:** **PASS** (Gate 1 verbatim fidelity + Gate 2 line-by-line mathematical audit + independent from-scratch verifier + existing `verify.py` + AST hygiene all pass with `0` blocking defects)

---

## 1. Gate 1 — Statement & Definition Fidelity (`web-posting-TYL-2009.tex`)

- **Open Question (`L2134–2143` vs `TARGET.md` L11–15):** Verbatim match (`Unlike Corollary \ref{low-gaplin}, it is open whether \reg = \low_{m}\onecequallin.`).
- **Definitions (`L456–626`, `L978–999`, `L1793–1838`, `L1978–2026`, `L2292–2295`):**
  - Exact match for 1TM halting output convention (single non-blank block $y_p$ starting at cell $0$, head at cell $0$, linear time $\le c|x| + d$), $(1\text{-}\mathrm{GapLIN})_m^A$ (`|{p : y_p in A}| - |{p : y_p notin A}|`), $(1\text{-}\mathrm{C}_{=}\mathrm{LIN})_m^A$, $\mathrm{low}_m(1\text{-}\mathrm{C}_{=}\mathrm{LIN})$, rational 1GPFAs, and `Lemma~\ref{gaplin-gafrat}` (`1-GapLIN \subsetneq \mathrm{GAF}_{rat}`).
- **Result:** Resolves the open question **affirmatively** (`YES`) via the exact equality $\mathrm{REG} = \mathrm{low}_m(1\text{-}\mathrm{C}_{=}\mathrm{LIN}) = 1\text{-}\mathrm{C}_{=}\mathrm{LIN} \cap \mathrm{co}\text{-}1\text{-}\mathrm{C}_{=}\mathrm{LIN}$.

---

## 2. Gate 2 — Line-by-Line Mathematical Audit of `PROOF.md`

- **Section 1 ($\mathrm{REG} \subseteq \mathrm{low}_m(1\text{-}\mathrm{C}_{=}\mathrm{LIN})$, `L13–39`):**
  - Given $A \in \mathrm{REG}$ over $\Sigma_2$ and $L = \{x : f(x) = 0\}$ for $f \in (1\text{-}\mathrm{GapLIN})_m^A$ witnessed by $M$ in time $\le c|x|+d$, extending $D$ for $A$ to $\Gamma_M$ (routing $\Gamma_M \setminus \Sigma_2$ to a rejecting sink) and deterministically scanning $y_p$ from cell $0$ to the first $\square$ (including $\lambda$ at cell $0$) preserves path multiplicity 1-to-1 (`#N(x) - #\overline{N}(x) = f(x)`) within linear time $\le (2c+1)|x| + 2d + 1$. Sound.
- **Section 2 ($\mathrm{low}_m(1\text{-}\mathrm{C}_{=}\mathrm{LIN}) \subseteq 1\text{-}\mathrm{C}_{=}\mathrm{LIN} \cap \mathrm{co}\text{-}1\text{-}\mathrm{C}_{=}\mathrm{LIN}$, `L43–58`):**
  - Trivial cases $\emptyset, \Sigma^*$ handled separately; for nontrivial $A$, 2-branch $O(|x|)$ 1TMs using fixed $c \notin A$ and $d \in A$ give $f_1(x) \in \{0, -2\}$ ($f_1(x) = 0 \iff x \in A$) and $f_2(x) \in \{2, 0\}$ ($f_2(x) = 0 \iff x \notin A$). Sound.
- **Section 3 ($1\text{-}\mathrm{C}_{=}\mathrm{LIN} \cap \mathrm{co}\text{-}1\text{-}\mathrm{C}_{=}\mathrm{LIN} \subseteq \mathrm{REG}$, `L62–146`):**
  - Rational 1GPFAs $N_1, N_2$ for $f, g \in 1\text{-}\mathrm{GapLIN}$ satisfy $f(w) = 0 \iff g(w) \neq 0$, hence $f(w)g(w) = 0$ identically (`L66–83`).
  - **Lemma A (Hilbert's Basis Theorem, `L89–95`):** Self-contained, handles $J=\{0\}$, degree $\ge D$ vs $< D$, and $L_k$ ideals cleanly.
  - **Lemma B (Radical ideal prime decomposition, `L97–107`):** Self-contained Noetherian maximality proof ($R$ is empty intersection, $F^{k+\ell} \in J$ via $ab \in J$).
  - **Section 3.3 (`L109–146`):** Vanishing ideal $I$ of $\{p_w = (x_w, u_w)\} \subseteq \mathbb{Q}^{d_2+d_1}$ is radical and proper ($1(p_\lambda) = 1 \neq 0$), so $I = \bigcap_{r=1}^m \mathfrak{p}_r$ ($m \ge 1$). For every $w$, $\prod_{r=1}^m \mathfrak{p}_r \subseteq I \subseteq \mathfrak{m}_w$ gives some $\mathfrak{p}_{r(w)} \subseteq \mathfrak{m}_w$. For every $z \in \Sigma^*$, linear polynomials $F_z(p_w) = g(wz)$ and $G_z(p_w) = f(wz)$ satisfy $F_z G_z \in I \subseteq \mathfrak{p}_r$, forcing $F_z \in \mathfrak{p}_r$ or $G_z \in \mathfrak{p}_r$. Whenever $r(w_1) = r(w_2) = r$, $w_1 z \in A \iff w_2 z \in A$ holds for every $z$, bounding the Myhill–Nerode index by $m < \infty$ so $A \in \mathrm{REG}$. Completely rigorous.

---

## 3. Verification Runs & AST Hygiene

1. **Independent from-scratch verifier (written before reading `verify.py`):** [`notes/indep_check_check-1.py`](file:///Users/kolinhuang/Documents/open-math/targets/tadaki-cs0310046-low-1cequallin/notes/indep_check_check-1.py)
   - Command: `.venv/bin/python -u targets/tadaki-cs0310046-low-1cequallin/notes/indep_check_check-1.py`
   - Result: Exit `0`, `ALL CHECKS PASSED`:
     - `[1/3]` Explicit bi-infinite tape 1TM simulation of Section 1 (`M` + DFA -> `N` with extra tape symbols and `\lambda` outputs) & Section 2 (`M_1, M_2` two-branch reduction) across all strings of length `0..5`.
     - `[2/3]` Exact `Fraction` rational 1GPFA complementary-support prime-component dichotomy across Abelian (`{#0 even}` via conjugated 3x3 rational matrices) and non-Abelian (`contains "01"`) systems.
     - `[3/3]` Finite prime decomposition sanity & non-regular boundary (`{#0 == #1}` in `1-C=LIN`).
2. **Existing verifier:** [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/tadaki-cs0310046-low-1cequallin/verify.py)
   - Command: `.venv/bin/python -u targets/tadaki-cs0310046-low-1cequallin/verify.py`
   - Result: Exit `0`, Suites 0–3 `PASS`, `ALL VERIFICATION SUITES PASS`.
3. **AST hygiene audit (both files):**
   - `verify.py`: `lines=469 floats=[] divs=[] float_calls=[] random=[]`
   - `notes/indep_check_check-1.py`: `lines=464 floats=[] divs=[] float_calls=[] random=[]`
