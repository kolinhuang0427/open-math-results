# Independent Verification Report (`check-3`)

- **Target:** `targets/ebbing-1104.1034-mdlmc0-diamond-vee/`
- **Primary source:** Johannes Ebbing & Peter Lohmann, *"Complexity of Model Checking for Modal Dependence Logic"*, SOFSEM 2012 / `arXiv:1104.1034v2` (`tools/.arxiv_cache/eprint/1104.1034/mdl-mc.tex`)
- **Verdict:** **PASS** (Gate 1+2 complete; statement faithfulness verified verbatim; independent zero-float verifier and author `verify.py` both pass)

---

## 1. Statement Faithfulness & Regime Audit (`mdl-mc.tex`)

Verified verbatim against `tools/.arxiv_cache/eprint/1104.1034/mdl-mc.tex`:
- **Open problem statements:** `mdl-mc.tex` L1372–1373 and Conclusion L1724 explicitly state that for $\MDLMCk[\EX,\vee,\dep{}]$, $\mathrm{NP}$-completeness (`Theorem 4.7`, `diamond-vee-bounded`, L1522–1600) requires $k \ge 1$ while for $k=0$ ("the case where the arity is zero") the complexity remained open. Table 2 (`results-bounded-dep`, L433–445) explicitly restricts its classification to $k \ge 1$.
- **Syntax & arity $k=0$ (`Definition 2.1` L458–467, `Definition 2.2` L474–476):** Atomic negation (`\aneg`) applies only to atomic propositions $q$ and dependence atoms $\dep[p_1,\dots,p_n]{q}$; at arity bound $k=0$ only zero-ary constancy atoms $\dep{q}$ and $\neg\dep{q}$ occur.
- **Exact semantics (`Definition 2.4` L486–488, `Definition 2.5` L490–508, `Definition 2.6` L535–545):** Verified verbatim:
  - $W=(S,R,\pi)$ with $S \neq \emptyset$, $T \subseteq S$.
  - $W,T \models \true$ always; $W,T \models \false \iff T=\emptyset$; $W,T \models q \iff \forall s\in T,\, q\in\pi(s)$; $W,T \models \neg q \iff \forall s\in T,\, q\notin\pi(s)$.
  - $W,T \models \dep{q} \iff \forall s_1,s_2\in T,\, \pi(s_1)\cap\{q\} = \pi(s_2)\cap\{q\}$; $W,T \models \neg\dep{q} \iff T=\emptyset$.
  - $W,T \models \varphi\vee\psi \iff \exists T_1,T_2,\, T=T_1\cup T_2 \land W,T_1\models\varphi \land W,T_2\models\psi$ (non-disjoint union).
  - $W,T \models \EX\varphi \iff \exists T'\subseteq S,\, W,T'\models\varphi \land \forall s\in T\,\exists s'\in T'\,((s,s')\in R)$.
- **Fragment coverage (`Theorem 1` & `Corollary`):** All subsets $\{\EX,\vee,\dep{}\} \subseteq M \subseteq \{\EX,\vee,\aneg,\true,\false,\dep{}\}$ are covered directly in deterministic $O(|\varphi|\cdot |S|\cdot(|S|+|R|+|\varphi|))$ time. On all $2^6 = 64$ core subsets over $\{\AX,\EX,\wedge,\vee,\nor,\dep{}\}$, checking the 5 minimal $\mathrm{NP}$-complete bases ($\{\wedge,\vee,\dep{}\}$, $\{\AX,\vee,\dep{}\}$, $\{\EX,\wedge,\dep{}\}$, $\{\EX,\wedge,\nor\}$, $\{\vee,\nor\}$) against `Theorems 3.3, 3.5, 3.6, 4.4, 4.6`, `Lemma 5.1`, `Theorems 5.2, 5.3` (plus `algo:check` L594–651 for `Theorem 3.6` with $\nor$, matching Table 2 L442) and Clarke–Emerson–Sistla (1986) confirms $\{\EX,\vee,\dep{}\}$ (with arbitrary subsets of $\{\aneg,\true,\false\}$) is the exact missing $k=0$ case.

---

## 2. Proof Audit (`PROOF.md`)

- **Lemma 1 & Corollary 1:** Checked $\EX(\psi_1 \vee \psi_2) \equiv (\EX\psi_1)\vee(\EX\psi_2)$ on arbitrary Kripke structures including $T=\emptyset$ and overlapping witnesses $T' = T'_1 \cup T'_2$. Structural induction yields $W,T\models\varphi \iff W,T\models\bigvee_{i=1}^L \EX^{d_i}\alpha_i$ with $L \le |\varphi|$ and $d_i \le |\varphi|$.
- **Lemma 2 & Lemma 3:** Empty-team property ($W,\emptyset\models\psi$) and downward closure hold for every $\MDL_0[M]$ formula. Unitary disjunct characterizations for $\alpha\in\{\false,\neg\dep{q}\}$ and flat $\alpha\in\{\true,q,\neg q\}$ (including dead-end worlds where $\mathrm{Reach}_d(w)=\emptyset$) and constancy characterization ($\exists b\in\{0,1\}$ constant across $\mathrm{Reach}_d(w)$) hold on both empty and non-empty teams.
- **Lemma 4:** Partitioning $T = F \cup T'$ with $T'=T\setminus F$ accurately eliminates all unitary disjuncts, including the $r=0$ and $T'=\emptyset$ boundary cases.
- **Section 4 & Lemma 5 (`CheckPrefixClauses`):**
  - Sorting constancy depths $0 \le d'_1 \le \dots \le d'_r$ and removing tautological worlds ($\mathrm{can}_0(w,j)=\mathrm{can}_1(w,j)=\mathrm{true}$) leaves worlds where reachability prefixes $\{1,\dots,k_w\}$ yield exact forbidden prefixes $\vec{f}_w \in \{0,1\}^{k_w}$ (handling repeated depths $d'_j = d'_{j+1}$ and immediate rejection at $k_w = 0$).
  - Pigeonhole early exit ($|S_k| > m_{>k}$ where $m_{>k} = |\{\vec{f}_w \mid k_w > k\}| \ge |P_{>k}|$) guarantees $|S_{k-1}| \le \max(1, |T''|) \le |S|$ at every executing step $k$, bounding `CheckPrefixClauses` in deterministic $O(|\varphi|^2 |S|)$ time and overall runtime in $O(|\varphi|\cdot|S|\cdot(|S|+|R|+|\varphi|))$.

---

## 3. Independent & Target Verification Runs

1. **Independent exact verifier ([`indep_check_check-3.py`](file:///Users/kolinhuang/Documents/open-math/targets/ebbing-1104.1034-mdlmc0-diamond-vee/notes/indep_check_check-3.py)):**
   - Written directly from `mdl-mc.tex` Definitions 2.4–2.5 before reading `verify.py`.
   - AST check: `lines=822 floats=0 div=0 random=0`.
   - Command: `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python targets/ebbing-1104.1034-mdlmc0-diamond-vee/notes/indep_check_check-3.py`
   - Result (`exit 0`, `7.71 real`, `24,281,088` B max RSS):
     - `Lemma 1 checks: 2400`
     - `Corollary 1 + Lemmas 2-4 checks: 1840`
     - `Solver vs literal MDL semantics checks: 2368 (True=1353, False=1015)`
     - `Lemma 5 prefix-clause checks: 1871 (early_exits=1649)`
     - `Table 2 k=0 subset classification: 64/64 core subsets covered`
     - `Scale test (|S|=40, |phi|=279): max |S_k|=2 <= 80`
     - `INDEP_CHECK_3_EBBING_1104_MDLMCO_PASS (7465 ms)`

2. **Target verifier ([`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/ebbing-1104.1034-mdlmc0-diamond-vee/verify.py)):**
   - Command: `PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python targets/ebbing-1104.1034-mdlmc0-diamond-vee/verify.py`
   - Result (`exit 0`, `13.53 real`, `42,778,624` B max RSS):
     - `[Suite 0] AST audit PASS (lines=456, floats=0, divs=0, mods=0, random=0)`
     - `[Suite 1] Exact EX/vee distributivity (250 trials) & k=1 separation PASS`
     - `[Suite 2] Exhaustive differential test PASS (trials=900, true=530, false=370, mismatches=0)`
     - `[Suite 3] Large instance witness & pruning PASS (sat=10, unsat=20, |S|<=1500, r=24)`
     - `ALL VERIFICATION SUITES PASS: EBBING_1104_1034_MDLMC0_DIAMOND_VEE_PASS (elapsed=13.361s)`
