# Gate 3 Independent Adversarial Pro Audit — `creignou-1006.4923-positive-affine-abduction`

- **Auditor:** `audit-1` (Pro blind audit; verbatim primary-source check of `abduction.tex` and line-by-line mathematical audit of `PROOF.md` completed before reading `notes/check-check-3.md` or `notes/indep_check_check-3.py`)
- **Target:** `targets/creignou-1006.4923-positive-affine-abduction/` (`TARGET.md`, `PROOF.md`, `verify.py`)
- **Primary Source:** Nadia Creignou, Johannes Schmidt, and Michael Thomas, *Complexity Classifications for Propositional Abduction in Post's Framework*, `arXiv:1006.4923v1` (`tools/.arxiv_cache/eprint/1006.4923/abduction.tex`, `L250–488`, `L1038–1239`, `L1594–1614`; *J. Logic Comput.* **22**(5):1145–1170, 2012, `DOI:10.1093/logcom/exr012`)
- **Pass-1 Verdict:** FAIL (1 small blocking polarity/notation defect in `PROOF.md` `L55`)
- **Pass-2 Verdict (`#1866` patch verified):** **PASS** (0 blocking defects; `PROOF.md` `L55` cleanly aligned with `L18`/`L34`/`L36`, and both verifiers + AST audit re-verified `exit 0`).

---

## 1. Blocking Defect Found (Requires 1-Line Fix in `PROOF.md` `L55`)

- **`PROOF.md` `L55` (Lemma 1 — contradictory polarity of $b_\varphi$ negating $q \leftrightarrow \varphi$):**
  - `PROOF.md` explicitly defines the constant term $b_\varphi \in \{0, 1\}$ at **`L18`** and **`L34`** by
    $$\varphi(x) \equiv b_\varphi \oplus \bigoplus_{x \in S_\varphi} x,$$
    and correctly writes at **`L36`** that
    $$\psi_q \equiv \Bigl(q \oplus 1 \oplus b_\varphi \oplus \bigoplus_{x \in S_\varphi} x\Bigr) \equiv (q \leftrightarrow \varphi).$$
  - However, **`L55`** (Lemma 1) states:
    > *"Each $\psi \in \Gamma$ is equivalent to a single linear equation $\sum_{v \in S_\psi} v = b_\psi \pmod 2$ over $\mathbb{F}_2$, and $\psi_q \equiv (q \leftrightarrow \varphi)$ is equivalent to $q + \sum_{x \in S_\varphi} x = 1 \oplus b_\varphi \pmod 2$."*
  - Under the document's definition of $b_\varphi$ (`L18`, `L34`, `L36`), $\psi_q = 1 \iff q = \varphi(x) \iff q = b_\varphi \oplus \bigoplus_{x \in S_\varphi} x$, which is the linear equation
    $$q + \sum_{x \in S_\varphi} x = b_\varphi \pmod 2 \qquad (\text{NOT } 1 \oplus b_\varphi \pmod 2).$$
  - **Concrete counterexample to `L55` as written:** Take $\varphi = x_1$, so $S_\varphi = \{x_1\}$ and $b_\varphi = 0$ by `L18`/`L34`. Then `L55` produces $q + x_1 = 1 \oplus 0 = 1 \pmod 2$, i.e., $q \leftrightarrow \neg x_1$ (the negation of $q \leftrightarrow \varphi$). Similarly, for $\varphi \equiv \top$ ($S_\varphi = \emptyset$, $b_\varphi = 1$), `L55` produces $q = 1 \oplus 1 = 0$ instead of $q = 1$.
  - *(Note: `verify.py` `L138, L142` and `notes/indep_check_check-3.py` `L218–226` avoided this bug only by using `phi_rhs` $= 1 \oplus b_\varphi$ as the RHS of the equation $\varphi = 1$, so `1 ^ phi_rhs == b_phi`! In `PROOF.md` `L55`, the author inadvertently switched $b_\psi$ from the formula constant term of `L18`/`L34` to the equation RHS without renaming the variable, creating an internal contradiction with `L18`, `L34`, and `L36`.)*
  - **Exact fix:** In `PROOF.md` `L55`, keep one consistent symbol throughout `PROOF.md` — e.g., for every affine formula $\psi \equiv b_\psi \oplus \bigoplus_{v \in S_\psi} v$, write its equation $\psi = 1$ as $\sum_{v \in S_\psi} v = 1 \oplus b_\psi \pmod 2$ (or introduce $r_\psi := 1 \oplus b_\psi$), and write $\psi_q \equiv (q \leftrightarrow \varphi)$ as
    $$q + \sum_{x \in S_\varphi} x = b_\varphi \pmod 2 \qquad (= 1 \oplus r_\varphi \pmod 2).$$

---

## 2. Primary-Source Fidelity & Everything Verified PASS

Audited verbatim directly from `tools/.arxiv_cache/eprint/1006.4923/abduction.tex`:

1. **Verbatim Problem Statement & Clones (`L269`, `L351–360`, `L424–451`, `L1152–1168`, `L1213–1225`, `L1607–1613`):**
   - Confirmed $\mathcal{F}$ restricts manifestations to a **single** $B$-formula $\varphi \in \mathcal{L}(B)$ with $\mathrm{Vars}(\varphi) \subseteq \mathrm{Vars}(\Gamma) \setminus A$, and $\mathrm{P}\text{-}\mathbf{ABD}(B, \mathcal{F})$ asks for $E \subseteq A$ with $\Gamma \land E$ satisfiable and $\Gamma \land E \models \varphi$.
   - Confirmed $\mathrm{L}_0 \subseteq [B] \subseteq \mathrm{L}$ or $\mathrm{L}_3 \subseteq [B] \subseteq \mathrm{L}$ equals $[B] \in \{\mathrm{L}_0, \mathrm{L}_3, \mathrm{L}\}$, and $[\mathrm{L}_0 \cup \{\top\}] = [\mathrm{L}_3 \cup \{\top\}] = \mathrm{L}$ (`x \oplus y \oplus \top \oplus \top = x \oplus y`).
   - Confirmed `abduction.tex` `L1152–1168` (`prop:P-abd(MF)-L-NP`), `L1221` (`thm:P-abd(F)_main` item 3), and `L1607–1613` leave the exact complexity between $\oplus\mathrm{L}$-hard and $\mathrm{NP}$ explicitly open (independently confirmed still open in Schmidt's 2012 PhD thesis and `arXiv:2603.05055` `L2316–2320` per `notes/watch-2-prior-art.md`).
2. **Proof I (`PROOF.md` `L25–45`): PASS.**
   - Step 1 (`lem:constants_sometimes_available` `L457`) yields $[B \cup \{\top\}] = \mathrm{L}$.
   - Step 2 extracts $\varphi \equiv b_\varphi \oplus \bigoplus_{x \in S_\varphi} x$ bottom-up in polynomial time and builds a balanced logarithmic-depth binary $\oplus$-tree for $\psi_q \equiv q \oplus 1 \oplus b_\varphi \oplus \bigoplus_{x \in S_\varphi} x \equiv (q \leftrightarrow \varphi)$: even if the fixed finite $(B \cup \{\top\})$-representation of $u \oplus v$ uses inputs with constant total multiplicity $D_B$, depth $\lceil \log_2 m \rceil$ gives size $O(m^{\log_2 D_B}) = \mathrm{poly}(|\varphi|)$. Constant edge cases $S_\varphi = \emptyset, b_\varphi = 1$ ($\psi_q = q$) and $S_\varphi = \emptyset, b_\varphi = 0$ ($\psi_q = q \oplus \top$) both work cleanly.
   - Step 3 preserves satisfiability and entailment for every $E \subseteq A$ since $q \notin \mathrm{Vars}(\Gamma) \cup A$, reducing directly to $\mathrm{P}\text{-}\mathbf{ABD}(B \cup \{\top\}, +\mathcal{Q}) \in \mathrm{P}$ (`thm:P-abd(PQ)_main` item 3, `L1044`).
3. **Proof II (`PROOF.md` `L48–89`): PASS modulo `L55` above.**
   - **Lemma 1 (`L57–58`):** Inconsistent $S_{\mathrm{full}} \iff$ unsatisfiable $\Gamma$ (fresh $q$); RREF ordering $V \setminus A$ before $A \cup \{q\}$ yields exact projection $\mathrm{Sol}(S_{\mathrm{proj}}) = \pi_{A \cup \{q\}}(\mathrm{Sol}(S_{\mathrm{full}}))$ (including empty $S_{\mathrm{proj}}$, empty $A$, empty $\Gamma$).
   - **Lemma 2 (`L60–68`):** Polarity flip $x = 1 \oplus x'$ ($x \in A$, $q$ unflipped) gives an airtight bijection with coordinatewise-minimal solutions $\mu \in W$ having $\mu_q = 1$.
   - **Lemma 3 (`L69–86`):** Degenerate forced-$q$ case, non-degenerate pivot making $q$ free, Cartesian-product factorization across bipartite connected components, ($\Rightarrow$) zero-assignment refutation when $b_i = 0$ on $R_q$, and ($\Leftarrow$) shortest-BFS alternating path $j_0(=q), i_0, \dots, j_p, i_p$ yielding a $(p+1)\times(p+1)$ invertible upper bi-diagonal submatrix over $\mathbb{F}_2$ ($\det = 1$) that forces global coordinatewise minimality $\tilde{\mu} \le \mu^* \implies \tilde{v} = v^* \implies \tilde{\mu} = \mu^*$ across all components simultaneously (including $p = 0$ and empty $R_q$) are completely airtight.
4. **Direct Execution & External AST Audit (Both Scripts PASS):**
   - `.venv/bin/python -u targets/creignou-1006.4923-positive-affine-abduction/verify.py` -> `exit 0` (`PASS: all verification suites succeeded`; Suites 0–3: `7,344` exhaustive $n=3$ + `1,500` LCG instances).
   - `.venv/bin/python -u targets/creignou-1006.4923-positive-affine-abduction/notes/indep_check_check-3.py` -> `exit 0` (`ALL INDEPENDENT CHECKS PASS`; exhaustive $n=2, 3$ + `1,000` LCG $n=4..8$ + `300` $n=10$).
   - External AST audit:
     - `verify.py`: `floats=[] truedivs=[] float_calls=[] rands=[]`
     - `notes/indep_check_check-3.py`: `floats=[] truedivs=[] float_calls=[] rands=[]`
   - *(Minor non-blocking note on `verify.py` Suite 3 `L431–440`: in `clone_mode == 0` (`L_0`) and `clone_mode == 1` (`L_3`), the test generator occasionally generates `phi` outside $\mathrm{L}_0$ (constant $\top$) or $\mathrm{L}_3$ (even-weight `phi_mask`), which tests a strictly broader superset $\mathrm{L}$ and does not affect validity.)*

---

## 3. Pass-2 Re-Audit & Final Verdict (`#1866`)

- **Patch verified (`PROOF.md` `L55`):** Confirmed verbatim that `PROOF.md` `L55` now consistently writes $\psi \equiv b_\psi \oplus \bigoplus_{v \in S_\psi} v \implies \sum_{v \in S_\psi} v = 1 \oplus b_\psi \pmod 2$ for $\psi \in \Gamma$ and $\psi_q \equiv (q \leftrightarrow \varphi) \implies q + \sum_{x \in S_\varphi} x = b_\varphi \pmod 2$, matching `L18`, `L34`, and `L36` exactly with zero remaining contradictions.
- **Re-execution & AST audit:** Re-ran `.venv/bin/python -u targets/creignou-1006.4923-positive-affine-abduction/verify.py` (`exit 0`, Suites 0–3 `PASS`) and `.venv/bin/python -u targets/creignou-1006.4923-positive-affine-abduction/notes/indep_check_check-3.py` (`exit 0`, Checks 1–2 `ALL INDEPENDENT CHECKS PASS`); external AST audit confirms `floats=[] truedivs=[] float_calls=[] rands=[]` on both.

**FINAL VERDICT: PASS.** `targets/creignou-1006.4923-positive-affine-abduction/` rigorously proves $\mathrm{P}\text{-}\mathbf{ABD}(B, \mathcal{F}) \in \mathrm{P}$ (and $\oplus\mathrm{L}$-hard) for every finite $B$ with $[B] \in \{\mathrm{L}_0, \mathrm{L}_3, \mathrm{L}\}$, closing the 16-year-old open complexity gap of Creignou–Schmidt–Thomas (`arXiv:1006.4923v1` §4.2.3 / *J. Logic Comput.* 2012).
