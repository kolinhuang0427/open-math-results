# Blind Adversarial Audit: `krajicek-scanlon-2000-ac0-cycles`

**Auditor:** `audit-2` (blind Pro adversarial audit)
**Date (UTC):** 2026-12-12
**Reviewed artifacts only:** Primary source `tools/.ks_cache/greu12jun00.pdf` (Krajíček & Scanlon, *Bull. Symbolic Logic* **6**(3):311–330, 2000, §§1–2 & §8 pp. 15–16), `TARGET.md`, `PROOF.md`, `notes/novelty-gate2.md`, `notes/check-1-report.md`, `notes/check-1-verify.py` (re-run → exit `0`, `PASS`), and `verify.py` (AST `FLOATS: []`, `DIVS: []`, re-run → exit `0`, `PASS`).
**Verdict:** **`PASS`** (0 blocking defects, 0 minor defects)

---

## 1. Primary-Source Statement & Model Fidelity (`greu12jun00.pdf` §8 pp. 15–16): **PASS**

- **Verbatim match (`greu12jun00.pdf` pp. 15–16):** `TARGET.md` ll. 15–20 matches Problem 8.5 and the definitions of $A, B(k)$ word-for-word, including Krajíček & Scanlon's explicit expectation (*"We would expect the answer in the negative for all three questions"*).
- **Critical Audit Check — Built-in $\mathcal{A}_n$ and $L_1, L_3$ arity fidelity (`greu12jun00.pdf` p. 15, flagged in Gate 2 #664):**
  - Verbatim primary definition (p. 15): *"{$X_n$}$_{n < \omega}$ is $\mathbf{AC}^0$ definable iff there are a first order language $L$ not containing $R$, $L$-structures $\mathcal{A}_n$ with universe $\{1, \dots, n\}$, $n = 1, 2, \dots$, and a sentence $\Phi$ in language $L \cup \{R\}$ such that for any $n$ and any $Y \subseteq \{1, \dots, n\}^k$, $Y \in X_n$ iff the expanded structure $(\mathcal{A}_n, Y)$ satisfies $\Phi$."*
  - **100% literal match:** Krajíček–Scanlon explicitly formalize **non-uniform $\mathbf{AC}^0$** via arbitrary finite first-order languages $L$ of constant arity with non-uniform $L$-structures $\mathcal{A}_n$ on $\{1, \dots, n\}$ (no arity-2 restriction, no restriction to $\{<, +, \times\}$). Here $L_1$ has 5 symbols of constant arities $(2, 1, 1, 3, 4)$ and $L_3$ has 7 symbols of constant arities $(2, 1, 1, 3, 4, 2, 3)$, translating directly to constant-depth, $\mathrm{poly}(n)$-size Boolean circuits. Packing $(E_G, E_{H'})$ or $(E_G, E_K, C_0, \dots, C_{k-1})$ into a single relation symbol $R$ for $n \ge 2$ is immediate quantifier-free interdefinability.
- **Scope (`CHARTER.md` L15):** Completely and unconditionally resolves **Problem 8.5(1)** ($B(1) \hookrightarrow A$) and **Problem 8.5(3)** ($A \hookrightarrow B(k)$ for every $k \ge 3$) in the affirmative (`YES`), across both spanning and non-spanning conventions and both $\ge 3$ and $\ge 2$ directed-cycle conventions (for all $n$ with $|A(\ge 2)_n| \le |B(k)_n|$). **Problem 8.5(2)** itself (a direct 1-step $\mathbf{AC}^0$-definable bijection $B(2) \leftrightarrow A$) is transparently disclaimed as remaining open (Proposition 3 gives a 2-step $\mathbf{FO}(<)$-computable span $B(2)_n \xleftarrow{\sim} \mathcal{W}_n \xrightarrow{\sim} A(\ge 3)_n$).

---

## 2. Line-by-Line Adversarial Verification of `PROOF.md`

- **Lemma 1 (Foata bijections & $\mathbf{FO}(<)$-computable inverses, ll. 38–80): SOUND.** Checked $\mathrm{LRM}_H$, $\mathrm{Block}_H$, and all four bijections ($\mathrm{Foata}^{-1}$, $\mathrm{Foata}_1^{-1}$ / $\mathrm{Foata}_1^{\mathrm{ns},-1}$, $\mathrm{Foata}_2^{-1}$, $\mathrm{Foata}_3^{-1}$), plus $\mathbf{FO}(<)$-definability of every edge and color bit from $(E_H, \gamma)$.
- **Lemma 2 (Elementary non-asymptotic EGF bounds, ll. 83–122): SOUND.**
  - Checked Lemma 2(1): $e < 68/25$, $(68/25)^4 < 55$, $(68/25)^3 < (50/11)^2 \implies e^{-3/2} > 11/50$, $55/4096 < 1/50$ for $n \ge 11$, plus exact $n = 6..10$, giving $|A(\ge 3)_n|/n! \ge 1/5$ for all $n \ge 6$.
  - Checked Lemma 2(2): $(2j-1)/(2j) < (2j)/(2j+1) \implies |B(1)_n|/n! < (2n + 1)^{-1/2}$.
  - Checked Lemma 2(3): cycle reversal pairs orientations so each length-$m$ cycle ($m \ge 3$) contributes $\frac{3}{4}(m-1)!$, giving $\mu_n \le \prod_{j=1}^n (1 - \frac{1}{4j}) \le (n+1)^{-1/4}$.
  - Checked Lemma 2(4): alternating series gives $|A(\ge 3)_n^{\mathrm{ns}}|/n! \ge 1/2$; majorant $e^{x/2}(1-x)^{-1/2}$ split at $k = \lfloor n/2 \rfloor$ (where $2(n-k)+1 \ge n+1$ and $2^{-\lfloor n/2 \rfloor} < 2 \cdot 2^{-n/2}$) gives $\le 3/\sqrt{n+1}$ for $n \ge 8$.
  - Checked Lemma 2(5): exact cycle-count inequality $|B(1)_n| \le |A(\ge 3)_n| \le |B(k)_n|$ for all $n \ge 1, k \ge 3$.
- **Theorem 1 — Problem 8.5(1) (`YES`, ll. 125–194): SOUND.**
  - Lemma 3: unconditional injectivity of $g_1$ verified in all 3 cases (Stage 1/1, Stage 1/2, Stage 2/2).
  - Lemma 4: chain rule on $\sigma(\pi_{1,1..t})$ gives $\Pr[H \in U_1] \le (9/10)^{T_1}$; at $n \ge 2^{40}$, $T_1 \ge 20\ln n + 30 \implies T_2 |U_1|/n! < e^{-3} < 1/20$; Stage-2 conditional prob $\ge 1/20$ and union bound $n!(19/20)^{n^2} < 1$. Non-spanning constants ($n \ge 2^{44}$, $T_1 = \lfloor \sqrt{n+1}/12 \rfloor$) verified exact.
  - §4.2: verified every nested permutation composition in $\Phi_{1,\mathrm{asymp}}$ has fixed length $\le 6$, constant quantifier depth, and finite $n < n_1$ hardcoding forms a single finite $L_1 \cup \{E_G, E_{H'}\}$-sentence $\Phi_1$.
- **Theorem 2 — Problem 8.5(3) (`YES` for all $k \ge 3$, ll. 197–256): SOUND.**
  - Lemma 5: unconditional injectivity of $f_3 : S_n \to B(3)_n$ verified via $\mathrm{Foata}_3^{-1}$ bijectivity in all 3 cases.
  - Lemma 6: verified independence of $(H, \gamma)$ from $\gamma_{1, s}$ (including $\mathrm{LRM}^+(H) = \emptyset$, prob $2^0 = 1$), exact collision prob $\mu_n \le (n+1)^{-1/4}$, Stage-1 prob $\ge 1/10$, threshold $n \ge 2^{88} \implies T_1 \ge 20\ln n + 30$, Stage-2 prob $\ge 1/20$, and union bound $n!(19/20)^{n^2} < 1$.
  - §5.2: worst-case permutation composition has fixed length $\le 4$; $f_3$ is $\mathbf{FO}(L_3 \cup \{E_G\})$-computable on edges and colors, yielding $\Phi_3$ for every $k \ge 3$ across all conventions.
- **Mechanical check:** Independently re-ran both `notes/check-1-verify.py` and `verify.py` (AST `FLOATS: []`, `DIVS: []`) under `.venv/bin/python -B -W error -u` → both exit `0`, `PASS`.

---

## 3. Scope Caveats (for `RESULTS.md` *What is not established*)

- **Partial resolution of Problem 8.5:** Unconditionally resolves **Parts (1) and (3)** (`YES`, overturning Krajíček & Scanlon's negative expectation); **Part (2)** itself (a direct 1-step $\mathbf{AC}^0$-definable bijection $B(2) \leftrightarrow A$, Ajtai ~1990) remains **open** (Proposition 3 gives a 2-step $\mathbf{FO}(<)$-computable span $B(2)_n \xleftarrow{\sim} \mathcal{W}_n \xrightarrow{\sim} A(\ge 3)_n$).
- Matches Krajíček & Scanlon's exact **non-uniform $\mathbf{AC}^0$** definition (`greu12jun00.pdf` p. 15, arbitrary finite $L$-structures $\mathcal{A}_n$ on $\{1, \dots, n\}$); **uniform** $\mathbf{FO}(<, +, \times)$ embeddings (without non-uniform built-in translates $\mathcal{A}_n$) are not claimed.
- Under $A(\ge 2)_n$ (allowing directed $2$-cycles), $A(\ge 2)_n \hookrightarrow B(k)_n$ holds for all $n$ where $|A(\ge 2)_n| \le |B(k)_n|$ (all $n \ge 6$ spanning / $n \ge 7$ non-spanning for $k = 3$; trivially impossible at $n = 2$ where $|A(\ge 2)_2| = 1 > 0 = |B(k)_2|$).
- Written proof, internally audited and verified on small $n$ and exact rational/combinatorial bounds; not peer-reviewed and not yet Lean-formalized.
