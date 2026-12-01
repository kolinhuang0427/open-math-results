# Gate 1+2 Independent Check Report (`check-3`) — `targets/bauland-0805.0498-ltl-fx-pspace/`

- **Target:** `targets/bauland-0805.0498-ltl-fx-pspace/`
- **Primary Source:** Michael Bauland, Martin Mundhenk, Thomas Schneider, Henning Schnoor, Ilka Schnoor, and Heribert Vollmer, *The Tractability of Model-Checking for LTL: The Good, the Bad, and the Ugly Fragments*, `arXiv:0805.0498v1` (`tools/.arxiv_cache/eprint/0805.0498/ltl_modelchecking.tex`, `L112–113`, Table `tab:overview` `L159–170`, `L260–367`, `L464–472`, `L1906–1921`; VoR *ACM TOCL* **12**(2), 2011).
- **Verdict:** **PASS**

---

## 1. Statement Faithfulness (`ltl_modelchecking.tex` vs `TARGET.md` & `PROOF.md`)

Verified verbatim against `tools/.arxiv_cache/eprint/0805.0498/ltl_modelchecking.tex`:
- **Model & Semantics (`L260–312`):** Finite Kripke structures $K = (W, R, \eta)$ with $R$ total (`L266–270`), existential path problem $\mathrm{MC}(T, B)$ (`L310–311`: exists path $p$ with $p_0 = a$ and $(p, K), 0 \models \varphi$), exact temporal operator semantics for $\F, \G, \X, \U, \S$ (`L288–298`), and `lemma:const` ($\mathrm{MC}(T, B \cup \{0, 1\}) \equiv_m^{\log} \mathrm{MC}(T, B)$, `L353–367`).
- **Open Problems (`L112–113`, `L167–169`, `L464–472`, `L1906–1921`):**
  1. Direct `PSPACE` upper bound for all finite sets $B$ of Boolean functions (`L464–472`: *"it is open whether for all finite sets $B$ of Boolean functions, $\mathrm{MC}(\{\F, \X\}, B) \in \mathrm{PSPACE}$"*).
  2. Exact complexity of the blank `\cL` cells in `tab:overview` (`L167–169`) for `{\F, \X}`, `{\G, \X}`, `{\F, \G, \X}`. Matches `TARGET.md` (`L11–28`) and `PROOF.md` (`L5–9`) verbatim.

---

## 2. Adversarial Proof Audit (`PROOF.md` `L1–156`)

- **Theorem 1 ($\mathrm{MC}(T, B) \in \mathrm{PSPACE}$ for every finite $B$ and $T \subseteq \{\F, \G, \X, \U, \S\}$, `L13–56`):**
  - **(V0)–(V3) & Claim 1 (`L19–48`):** Local propositional consistency `(V1)` evaluates each fixed connective $g \in B$ directly on the Hintikka bit-vector $v_t \in \{0,1\}^m$ ($m \le |\varphi|$) in $O(1)$ space without Boolean basis expansion; `(V0)` and `(V2)` match the exact semantics of $\S$ (`L297–298`: at $t=0$, $\psi_1 \S \psi_2 \equiv \psi_2$; at $t \to t+1$, $\psi_2(t+1) \lor (\psi_1(t+1) \land (\psi_1 \S \psi_2)(t))$) and $\X, \F, \G, \U$; `(V3)` rules out infinitely deferred eventualities.
  - **Claim 2 & `NPSPACE = PSPACE` (`L50–55`):** Any infinite valid Hintikka sequence yields a periodic lasso with prefix $P \le |W|2^m$ and loop $1 \le C \le (m+1)|W|2^m$ witnessing every active eventuality of $(q_P, v_P)$ in $[P, P+C-1]$, checkable on the fly in $O(\log |W| + |\varphi|)$ space. Savitch's Theorem yields $\mathrm{PSPACE}$.
- **Theorem 2 (`PSPACE`-completeness of `{\F,\X}`, `{\G,\X}`, `{\F,\G,\X}` across all five affine clones $\cL_2 \subseteq [B] \subseteq \cL$, `L59–156`):**
  - **Step 1 (`L65–69`, Lemma 1):** Any finite $B$ with $\cL_2 \subseteq [B] \subseteq \cL$ has some $g \in B$ with $\ge 2$ essential variables; substituting `0` into non-selected/dummy positions yields single-occurrence $B'$-formulas $\mathrm{xor}_{B'}(x, y)$ and $\mathrm{not}_{B'}(z)$ over $B' = B \cup \{0, 1\}$.
  - **Step 2 (`L71–150`, $\mathrm{PSPACE}$-hardness of $\mathrm{MC}(\{\F, \X\}, \{\oplus\})$):**
    - Total Kripke structure $K(M, x)$ (`L77–104`): deterministic $2B+2$ prefix markers (`t = 0 .. 2B+1`), $N$-step zero buffer (`buf_0 .. buf_{N-1}`), $N$-step initial configuration (`init_0 .. init_{N-1}`), $N$-cell sliding-window `CELL` blocks (`L, C, R, mode, s`) with $s$ tracking $q_{\mathrm{acc}}$ across $j = 0 \dots N-1$, and self-looping `acc_sink` / `rej_sink`. *(Even if some element of $\mathrm{CellVal}$ encodes to $0^B$, `enc` injectivity preserves `init -> CELL_1` and `RUN -> RUN`, while `HALT` only transitions into `acc_sink`/`rej_sink` with `in_bits = 0^B`.)*
    - Key Buffer Property (`L126–127`): for $0 \le t < t_{\mathrm{start}} = 2B+2+N$, $p_t \in \mathrm{pref} \cup \mathrm{buf}$ (`out = 0^B`) and $p_{t+N} \in \mathrm{pref} \cup \mathrm{buf} \cup \mathrm{init}$ (`in = 0^B`), forcing $\alpha_r(t) = 0$ and $\mathrm{acc\_done}(t) = 0$ prior to $t_{\mathrm{start}}$.
    - Claims 3–4 (`L131–144`): exact $\oplus$-isolator profiles $G_r(t) = (1 \oplus V_r)\mathbf{1}_{t \le t_r}$, $E_r(t) = V_r\mathbf{1}_{t \le t'_r}$, $G_{\mathrm{acc}}(t) = (1 \oplus V_{\mathrm{acc}})\mathbf{1}_{t \le t_{\mathrm{acc}}}$ collapse $\Phi_{M, x}(0) = 1 \iff V_0 = \dots = V_{B-1} = 0 \land V_{\mathrm{acc}} = 1$. Soundness & completeness (`L146–150`) follow from determinism of $M$ and totality/size $O(p(|x|))$ of $K(M, x)$, with `O(log N)` construction space and $O(N)$ formula size.
  - **Step 3 (`L152–156`):** Lemma 1 + `lemma:const` lift $\mathrm{MC}(\{\F, \X\}, \{\oplus\}) \le_m^{\log} \mathrm{MC}(\{\F, \X\}, B)$ and dualize $\F\psi \equiv \mathrm{not}_{B'}(\G(\mathrm{not}_{B'}(\psi)))$ for $\mathrm{MC}(\{\G, \X\}, B)$ with single-occurrence linear formula size.

---

## 3. Executed Checks (Zero-Float / Zero-Div Arithmetic)

1. Author's verifier:
   - Command: `/usr/bin/time -l .venv/bin/python -u targets/bauland-0805.0498-ltl-fx-pspace/verify.py`
   - Output: `PASS` (`Suites 0–3`: AST `lines=1091, floats=[], divs=[]`; Lemma 1 on 5 clones; LBA palindrome reduction; exact product-graph soundness on full `K(M, x)`; Hintikka `PSPACE` solver on `{F,G,X,U,S}`), Exit `0`, `16.75s` real, max RSS `35,831,808` bytes (~34.2 MB).
2. Independent verifier (`notes/indep_check_check-3.py`, written from `ltl_modelchecking.tex` without reading `verify.py`):
   - Command: `/usr/bin/time -l .venv/bin/python -u targets/bauland-0805.0498-ltl-fx-pspace/notes/indep_check_check-3.py`
   - Output:
     - `[Suite 0] AST audit PASS (floats=[], divs=[], imports=['import ast', 'from collections import deque', 'from itertools import product', 'from pathlib import Path'])`
     - `[Suite 1] Lemma 1 single-occurrence xor/not compiler across {L2, L0, L1, L3, L_dummy4} PASS`
     - `[Suite 2] Theorem 2 full K(M, x) totality, {F,X,xor} & lifted {G,X,L3} sound+complete PASS`
     - `[Suite 3] Independent Theorem 1 Hintikka-lasso solver on {F, G, X, U, S} & {maj3, xnor2} PASS`
     - `ALL INDEP_CHECK_3 SUITES PASS`
   - Exit `0`, `2.52s` real, max RSS `32,735,232` bytes (~31.2 MB).
