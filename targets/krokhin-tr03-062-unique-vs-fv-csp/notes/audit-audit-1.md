# Independent Adversarial Gate 3 Audit — `krokhin-tr03-062-unique-vs-fv-csp`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next)
- **Target:** `targets/krokhin-tr03-062-unique-vs-fv-csp/`
- **Primary Source:** Andrei Krokhin & Peter Jonsson, *"Recognizing Frozen Variables in Constraint Satisfaction Problems"*, ECCC Report `TR03-062` (2003, 28 pp.; journal version: *Theoretical Computer Science* **329**(1–3):93–113, 2004, `doi:10.1016/j.tcs.2004.08.006`), §7 (*Conclusion*), p. 23, para. 3.
- **Verdict:** **PASS** (`0` blocking mathematical, primary-source, or verification defects).

---

## 1. Primary-Source & Open-Status Verification

- **Verbatim Primary-Source Audit (`TR03-062.pdf`, 28 pp., `319,269` bytes):**
  Live fetches to `eccc.weizmann.ac.il` returned TCP connection resets (`curl (56)`), so I directly rendered pages `5, 18, 20, 21, 23` of the locally cached `/tmp/eccc_odd/TR03-062.pdf` via macOS `PDFKit` (the 2003 PDF uses legacy Type-3/PK font encodings that garble text extractors) and visually verified every cited statement verbatim:
  - **Page 5 (`Definition 2.1`, `Definition 2.2`, `Example 2.3`):** `I = (V, D, C)` allows arbitrary finite variable scopes (including repeated variables); tractability means `CSP(\Gamma')` $\in$ **PTIME** for every finite $\Gamma' \subseteq \Gamma$; standing assumption explicitly stated verbatim: *"Throughout this paper we assume that **NP** $\neq$ **coNP** (and consequently **PTIME** $\neq$ **NP**)."* `Example 2.3` defines $N = \{(1,0,0),(0,1,0),(0,0,1)\}$ (`1-IN-3-SAT`) and $N' = \{0,1\}^3 \setminus \{(0,0,0),(1,1,1)\}$ (`NOT-ALL-EQUAL-SAT`), both **NP**-complete.
  - **Page 18 (`Theorem 5.3`):** *"Suppose that $\Gamma \subseteq R_D$ satisfies the conditions of Lemma 5.1, and $A, \epsilon,$ and $A_1$ can be chosen so that $A_1$ is one-element. Then $\mathrm{FV\text{-}CSP}(\Gamma)$ is **DP**-complete."*
  - **Page 20 (`Corollary 5.5`, `Proposition 5.6`, `Example 5.7`):** `Corollary 5.5` gives an independent second confirmation for Counterexample 2: *"Let $|D| \le 3$, $\Gamma \subseteq R_D$ and $\{d\} \in \langle \Gamma \rangle$ for all $d \in D$. Then $\mathrm{FV\text{-}CSP}(\Gamma)$ is either tractable or **DP**-complete."* Note also `Example 5.7` takes $D = \{0,1,\dots,k\}$ with $k \ge 3$ ($|D| \ge 4$) so both fibers of $f$ have size $> 1$ (giving **NP**-complete), whereas on $|D|=3$ the fiber $f^{-1}(1)=\{2\}$ is a singleton, placing $\Gamma_2$ under `Theorem 5.3` / `Corollary 5.5` (**DP**-complete).
  - **Page 21 (`Proposition 5.8`, `Example 5.9`):** Explicitly gives $D = \{0,1,2\}$ and $\Gamma_1 = \{N', \{2\}\}$, concluding $\mathrm{FV\text{-}CSP}(\{N', \{2\}\})$ is **NP**-complete.
  - **Page 23 (`Section 7 Conclusion`, para. 3 — Target Open Question):** Verified verbatim:
    > *"An interesting direction of future research would also be to find out to what extent our results on the frozen variable problem can be applied to the UNIQUE CSP problem which is the problem of recognizing CSP instances with a unique solution. Is it true that tractable cases of the two problems are the same? Obviously, every tractable case of the frozen variable problem gives rise to a tractable case of UNIQUE CSP, and implication in the other direction is also true for $|D| = 2$, as mentioned in Section 6."*
- **Prior-Art & Novelty Receipts:** Reviewed [`notes/watch-4-prior-art.md`](file:///Users/kolinhuang/Documents/open-math/targets/krokhin-tr03-062-unique-vs-fv-csp/notes/watch-4-prior-art.md) and [`notes/novelty-gate2-watch-6.md`](file:///Users/kolinhuang/Documents/open-math/targets/krokhin-tr03-062-unique-vs-fv-csp/notes/novelty-gate2-watch-6.md). No prior resolution exists in the 2003–2026 CSP / `UNIQUE CSP` / `FV-CSP` literature. The *TCS* 2004 VoR (`doi:10.1016/j.tcs.2004.08.006`) is paywalled/bot-gated (Elsevier `403`/`406`, Durham DRO `403`, LiU DiVA Anubis PoW) and properly disclosed.

---

## 2. Blind Adversarial Proof Audit (`COUNTEREXAMPLE.md`)

All proof steps in [`COUNTEREXAMPLE.md`](file:///Users/kolinhuang/Documents/open-math/targets/krokhin-tr03-062-unique-vs-fv-csp/COUNTEREXAMPLE.md) were audited from scratch prior to consulting [`notes/check-check-2.md`](file:///Users/kolinhuang/Documents/open-math/targets/krokhin-tr03-062-unique-vs-fv-csp/notes/check-check-2.md).

### Counterexample 1: $\Gamma_1 = \{N', \{2\}\}$ over $D = \{0, 1, 2\}$ (`L14–36`)
- **Lemma 1.1 (`FV-CSP(\Gamma_1)` is **NP**-complete):**
  - **NP-hardness:** Given a positive `NAE-3-SAT` instance $I = (V, \{0,1\}, \mathcal{C})$, construct $I' = (V \cup \{z\}, D, \mathcal{C} \cup \{((z), \{2\})\})$ with fresh $z \notin V$ and $V' = \{z\}$. Since $N' \subseteq \{0,1\}^3$, any solution of $I$ extends via $z \mapsto 2$ to a solution of $I'$, and any solution of $I'$ restricts (remapping any unconstrained $v \in V$ from $2 \to 0$) to a solution of $I$. Every solution of $I'$ satisfies $\psi(z) = 2$, so $z$ is frozen in $I'$ iff $I'$ is satisfiable iff $I$ is satisfiable.
  - **NP-membership:** $\sigma = (1, 0, 2) \in \operatorname{Pol}_1(\Gamma_1 \cup \{=_D\})$. In any satisfiable instance $I$, if a $=_D$-component $K$ carries no $\{2\}$-constraint, then any solution $\varphi$ either maps $K$ into $\{0,1\}$ (whence $\sigma \circ \varphi$ differs on $K$) or maps $K$ to $2$ (which forces $K$ to occur in no $N'$-constraint since $(2,\cdot,\cdot) \notin N'$, so reassigning $K \mapsto 0$ yields another solution). Thus $V'$ is frozen iff $I$ is satisfiable and every $v \in V'$ lies in a $=_D$-component hitting $\{2\}$. Matches `TR03-062` `Proposition 5.8` / `Example 5.9`. **Airtight.**
- **Theorem 1.2 (`UNIQUE CSP(\Gamma_1)` $\in O(|V|+|\mathcal{C}|)$):**
  - $(\Rightarrow)$ If $\varphi$ is the unique solution, then $\sigma \circ \varphi = \varphi$ forces $\varphi(v) = 2$ for all $v \in V$. Since $(2,2,2) \notin N'$, $\mathcal{C}$ contains no $N'$-constraints. If any $=_D$-component $K$ lacked a $\{2\}$-constraint, setting $K \mapsto 0$ and all other components $\mapsto 2$ yields a second solution, contradiction.
  - $(\Leftarrow)$ Conversely, zero $N'$-constraints plus at least one $\{2\}$-constraint per $=_D$-component uniquely forces $\varphi \equiv 2$ (including vacuously when $V = \emptyset$, and cleanly handling repeated variables and $=_D$).
  - Under the standing assumption **PTIME** $\neq$ **NP**, Counterexample 1 alone refutes `TR03-062` §7 Q2 over $|D| = 3$. **Airtight.**

### Counterexample 2: $\Gamma_2 = \{\varrho, \{0\}, \{1\}, \{2\}\}$ over $D = \{0, 1, 2\}$ (`L40–70`)
Here $f(0) = f(1) = 0$, $f(2) = 1$, $N = \{(1,0,0), (0,1,0), (0,0,1)\}$, and $\varrho = f^{-1}(N)$ ($|\varrho| = 12$). Clearly $\operatorname{Pol}_1(\Gamma_2) = \{\mathrm{id}_D\}$ (all singletons present).
- **Lemma 2.1 (`FV-CSP(\Gamma_2)` is **DP**-complete, hence **NP**-hard & **coNP**-hard):**
  - Verified exact pp-definition $\epsilon(a,b) \iff \exists u, v\, (\varrho(a,u,v) \land \varrho(b,u,v))$, giving the equivalence relation $\epsilon = \{\{2\}, \{0,1\}\}$ on $A = D \in \langle\Gamma_2\rangle$ ($D = \{x : \exists u,v\,\varrho(x,u,v)\}$), with singleton class $A_1 = \{2\}$ and $\varrho_\epsilon = \varrho \in \Gamma_2$. Every hypothesis of `TR03-062` `Theorem 5.3` (and independently `Corollary 5.5`) is satisfied, establishing **DP**-completeness.
  - Independently verified that $\operatorname{Pol}(\{N, \{0\}, \{1\}\})$ consists only of projections ($\operatorname{Pol}_2$ has `2` operations, $\operatorname{Pol}_3$ has `3` operations), direct **NP**-hardness from `1-IN-3-SAT`, and the non-unary frozen witness $((x_0),\{0\}), ((x_1),\{1\}), ((x_0,x_1,x_2),\varrho)$ freezing $x_2 \mapsto 2$. **Airtight.**
- **Theorem 2.2 (`UNIQUE CSP(\Gamma_2)` $\in O(|V|+|\mathcal{C}|)$):**
  - Let $\mathcal{K}$ be the $=_D$-components (singletons without $=_D$) and $S_K = \{d \in D : \exists v \in K,\; ((v), \{d\}) \in \mathcal{C}\}$. Define $\varphi^*(v) = d$ if $S_K = \{d\}$, and $\varphi^*(v) = 2$ if $S_K = \emptyset$.
  - Claim: $I$ has a unique solution iff (1) $|S_K| \le 1$ for all $K$; (2) $\varphi^*$ satisfies every $\varrho$-constraint; and (3) every component $K$ with $S_K = \emptyset$ occurs in at least one $\varrho$-constraint.
  - $(\Rightarrow)$ Condition (1) is necessary for satisfiability. If a unique solution $\varphi$ had $\varphi(K) \in \{0,1\}$ for some $K$ with $S_K = \emptyset$, swapping $\varphi(K)$ between $0$ and $1$ preserves $f \circ \varphi$ on every variable (hence preserves every $\varrho$-constraint), preserves $=_D$, and violates no unary constraint (since $S_K = \emptyset$), yielding a distinct second solution — contradiction. Hence $\varphi = \varphi^*$, giving (2). If some $K$ with $S_K = \emptyset$ occurred in no $\varrho$-constraint, setting $K \mapsto 0$ yields a second solution, giving (3).
  - $(\Leftarrow)$ By (1)–(2), $\varphi^*$ is a solution. Let $\psi$ be any solution; clearly $\psi = \varphi^*$ on all components with $|S_K| = 1$. For any $K$ with $S_K = \emptyset$, by (3) some constraint $((x,y,z), \varrho)$ contains a variable in $K$; WLOG $x \in K$. Since $\varphi^*$ satisfies $((x,y,z), \varrho)$ and $\varphi^*(x) = 2$ (so $f(\varphi^*(x)) = 1$), we must have $f(\varphi^*(y)) = f(\varphi^*(z)) = 0$, hence $\varphi^*(y), \varphi^*(z) \in \{0, 1\}$. By construction of $\varphi^*$, both $y$ and $z$ must lie in pinned components ($S_{K(y)}, S_{K(z)} \subseteq \{0,1\}$ with size $1$; note in particular neither $y$ nor $z$ can lie in $K$, cleanly covering repeated-variable scopes!). Therefore $\psi(y) = \varphi^*(y) \in \{0,1\}$ and $\psi(z) = \varphi^*(z) \in \{0,1\}$, so $f(\psi(y)) = f(\psi(z)) = 0$, forcing $f(\psi(x)) = 1$ and thus $\psi(x) = 2 = \varphi^*(x)$. Hence $\psi = \varphi^*$.
  - Handles $V = \emptyset$, repeated variables, and $=_D$, and runs in $O(|V|+|\mathcal{C}|)$ via union-find/BFS. **Airtight.**

---

## 3. Direct Verification & AST Audit

All scripts were executed directly with `.venv/bin/python -u -B` and externally AST-audited:

| Script | Lines | Asserts | Exit | AST (`Div` / `FloorDiv` / `float` / `random`) | Key Output |
|---|---:|---:|---:|---|---|
| [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/krokhin-tr03-062-unique-vs-fv-csp/verify.py) | 316 | 19 | `0` | `[]` / `[]` / `[]` / `[]` | Suites 1–4 `PASS`: `26,355` $\Gamma_1$ instances, `2,277` $\Gamma_2$ instances (`4` non-trivial ternary unique), `729` formula pairs |
| [`notes/indep_check_check-2.py`](file:///Users/kolinhuang/Documents/open-math/targets/krokhin-tr03-062-unique-vs-fv-csp/notes/indep_check_check-2.py) | 253 | 18 | `0` | `[]` / `[]` / `[]` / `[]` | `[1/3]`–`[3/3]` `ALL INDEPENDENT CHECKS PASSED` (`400` $\Gamma_1$, `600` $\Gamma_2$, `Theorem 5.3` $\epsilon$ & witness) |

**Additional adversarial checks executed independently (`exit 0`):**
- Exhaustive brute-force vs. `Theorem 2.2` across all `1,152` $n=2$ $\Gamma_2$ instances combining every subset of the $6$ possible unary constraints, every possible repeated/non-repeated ternary scope over $\{0,1\}^3$ (or none), and with/without `=_D`: **PASS**.
- Exhaustive clone check on $(N, \{0\}, \{1\})$: confirmed $|\operatorname{Pol}_2| = 2$ (projections only), $|\operatorname{Pol}_3| = 3$ (projections only), and exact pp-definition $\epsilon = \{(0,0),(0,1),(1,0),(1,1),(2,2)\}$: **PASS**.

---

## 4. Non-Blocking Nits & Publication Disclosures

1. **Metadata hygiene note (`notes/novelty-gate2-watch-6.md` `L20, L23`):** `L9` was already updated to `Theorem 5.3` (`DP`-complete), leaving only minor pre-patch residual wording at `L20` (`"Ex 5.9/Ex 5.7 separation"`) and `L23` (`301` vs. current `316` lines of `verify.py`). Use [`TARGET.md`](file:///Users/kolinhuang/Documents/open-math/targets/krokhin-tr03-062-unique-vs-fv-csp/TARGET.md), [`COUNTEREXAMPLE.md`](file:///Users/kolinhuang/Documents/open-math/targets/krokhin-tr03-062-unique-vs-fv-csp/COUNTEREXAMPLE.md), and [`notes/watch-4-prior-art.md`](file:///Users/kolinhuang/Documents/open-math/targets/krokhin-tr03-062-unique-vs-fv-csp/notes/watch-4-prior-art.md) for `RESULTS.md`.
2. **Minor wording nit (`COUNTEREXAMPLE.md` `L21`):** The phrase *"every solution $\psi$ of $I'$ restricts on $V$ to a solution of $I$"* implicitly assumes every $v \in V$ appears in at least one $N'$-constraint (if an isolated variable $v \in V$ takes value $2$ under $\psi$, remap $v \mapsto 0$ when restricting to $\{0,1\}$). Does not affect correctness.
3. **Mandatory disclosures for `RESULTS.md`:**
   - Explicitly state the standing complexity-theoretic hypothesis **PTIME** $\neq$ **NP** (adopted throughout `TR03-062` §2 p. 5, where **NP** $\neq$ **coNP** $\implies$ **PTIME** $\neq$ **NP**).
   - Carry the standard non-peer-review label.
   - Disclose that the journal Version of Record (*Theoretical Computer Science* **329**(1–3):93–113, 2004, `doi:10.1016/j.tcs.2004.08.006`) is paywalled/bot-gated and that verbatim verification was conducted against the open-access 28-page `ECCC TR03-062` report.
