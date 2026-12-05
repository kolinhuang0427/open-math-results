# Adversarial Blind Pro Audit: `finkel-0809.1812-regular-omega-power-sigma2`

- **Auditor:** `audit-27` (strictly blind Pro adversarial auditor; inspected ONLY `CHARTER.md`, `TARGET.md`, `PROOF.md`, `verify.py`, `tools/.arxiv_cache/eprint/0809.1812/omega-Powers-Dagstuhl-Proceedings.tex`, and `hal-05335660v1` PDF; did NOT inspect `notes/`).
- **Date (UTC):** `2026-12-05`
- **Pass 1 Verdict:** `FAIL` (4 localized proof/citation/docstring defects found while confirming both main theorems are true and machine-verified).
- **Pass 2 Final Verdict:** **PASS** *(All 4 Pass-1 defects cleanly resolved and re-verified line-by-line and mechanically; zero remaining gaps.)*

---

## Pass 2 Verification Summary (**PASS**)

All 4 blocking issues identified in Pass 1 were re-inspected directly on disk against the updated `PROOF.md`, `TARGET.md`, and `verify.py`:

1. **Defect 1 — RESOLVED (`PROOF.md` lines 210–219, Theorem 2 Step 3):**
   - The false "bijection" claim between reachable essential sets of $\widehat{D}_k$ and $D_k$ has been removed.
   - $\widehat{D}_k$ is now explicitly defined with `DEAD` kept as a $1$-state rejecting sink and every non-`DEAD` state $q \in Q(D_k)$ expanded into $\{q, q^{(0)}, q^{(1)}\}$, with explicit Muller acceptance condition $\widehat{E} \in \widehat{\mathcal{F}}_k \iff \pi(\widehat{E}) \in \mathcal{F}_{D_k}$ where $\pi(\widehat{E}) := \widehat{E} \cap Q(D_k)$.
   - Verified both directions of $(m_+(\widehat{D}_k), m_-(\widehat{D}_k)) = (m_+(D_k), m_-(D_k))$:
     - *Upper bound:* $\pi$ maps reachable essential sets of $\widehat{D}_k$ to reachable essential sets of $D_k$ preserving inclusion and acceptance; opposite acceptance of consecutive terms in any alternating chain forces strict inclusion $\pi(\widehat{E}_1) \subsetneq \cdots \subsetneq \pi(\widehat{E}_\ell)$.
     - *Lower bound:* The explicit right-inverse section $\{\mathrm{DEAD}\} \mapsto \{\mathrm{DEAD}\}$ and $E \mapsto \widehat{E}_{\max} := E \cup \{q^{(b)} : q \in E,\; \exists a \in \{0,1,2\},\; \theta(a)_1 = b,\; \delta_{D_k}(q,a) \in E\}$ lifts every internal edge of $E$ to a $2$-step path inside $\widehat{E}_{\max}$, preserving reachability, strong connectivity, strict inclusion, and acceptance ($\pi(\widehat{E}_{\max}) = E$).
   - **Check:** Completely airtight for all $k \ge 1$.

2. **Defect 2 — RESOLVED (`PROOF.md` lines 4, 6; `TARGET.md` lines 2, 13, 23):**
   - Primary-source citation to `arXiv:0809.1812v1` (`omega-Powers-Dagstuhl-Proceedings.tex`) now accurately cites **`§3 (line 446)`** and **`Theorem 3.3` / `\label{th2}`** (removing the erroneous `§4`, `Theorem 5.2`, and `STACS 2009`).
   - Follow-up citation to Finkel–Girardot–Lecomte accurately cites `hal-05335660v1` (28 Oct 2025; *Theoretical Computer Science* 1072:115838, 2026), §4 (p. 14).
   - Verbatim open-question quotes match both primary sources character-for-character.

3. **Defect 3 — RESOLVED (`PROOF.md` lines 100, 148, 199):**
   - Line 100 now correctly counts **five** SCCs of $D_{\mathrm{co}}$ and enumerates all three essential sets inside $\{4, 7, 8\}$: $\{7, 8\}$ (good) and $\{4, 7\}, \{4, 7, 8\}$ (bad), with unique maximal alternating chain $\{7, 8\} \subsetneq \{4, 7, 8\}$.
   - Line 148 cleanly cites `hal-05335660v1` Lemmas 15 and 17 as parallel ("as in ...") alongside the self-contained proof covering all $k \ge 1$.
   - Line 199 explicitly separates the $F_{M_0} \notin \mathcal{F}_k$ subcase in Phase 3 ($\ell - 1 = 1$, negative chain of length $\ell = 2$, vacuous at $k = 1$, $\le 2n$ for odd $k = 2n + 1 \ge 3$, $\le 2n + 2$ for even $k = 2n + 2 \ge 2$).

4. **Defect 4 — RESOLVED (`verify.py` lines 15–19 + Pass-2 execution & AST re-check):**
   - Docstring item 3 now accurately states that `(m_+, m_-) = (2, 1)` is computed by the exact recursive Rabin-SCC algorithm and that exhaustive $2^{|C|} - 1$ subset enumeration is run over all reachable SCCs of the synchronous product `DRA(L_0^omega) x D_co` (32 states, 37 essential sets).
   - Re-ran `.venv/bin/python -W error -u targets/finkel-0809.1812-regular-omega-power-sigma2/verify.py` $\to$ `EXIT=0`, all 7 checks pass (`ALL VERIFICATIONS PASSED FOR FINKEL-0809.1812 REGULAR OMEGA-POWER THEOREMS`).
   - Re-ran independent AST audit on the updated `verify.py`: pure stdlib imports `['ast', 'collections', 'pathlib', 'random']`, `0` float literals, `0` `float()` calls, `0` `ast.Div` (`/` or `/=`).

---

## Complete Mathematical & Computational Audit Record

### 1. Primary-Source Match
- **`arXiv:0809.1812v1`** (`tools/.arxiv_cache/eprint/0809.1812/omega-Powers-Dagstuhl-Proceedings.tex`, Olivier Finkel & Dominique Lecomte, 10 Sep 2008, Dagstuhl Seminar 08341):
  - §2 (ll. 210–211, 238–350): $\omega$-power $V^\omega$, Cantor topology, Borel classes $\mathbf{\Sigma}^0_2$, $\mathbf{\Pi}^0_2$, Wadge reducibility and completeness. Exact match.
  - §3 (ll. 440–446): `Theorem 3.3` (`\label{th2}`) constructs a context-free language $A \subseteq 2^{<\omega}$ with $A^\omega \in \mathbf{\Sigma}^0_2 \setminus \mathbf{\Pi}^0_2$, immediately followed at line 446 by: *"The question is still open to know whether there exists a regular language $L$ such that $L^\omega$ is $\mathbf{\Sigma}^0_2$-complete."* Exact verbatim match.
- **`hal-05335660v1`** (Olivier Finkel, Johan Girardot & Dominique Lecomte, 28 Oct 2025; *Theoretical Computer Science* 1072:115838, March 2026):
  - Definition 6 (p. 6), Definition 10–11 (pp. 8–9), Theorem 13 (p. 9, Wagner–Barua): $L(A) \in C^1_m$ ($m_- = m, m_+ < m$) $\iff$ $D_{m-1}(\mathbf{\Pi}^0_2)$-complete; $L(A) \in D^1_m$ ($m_+ = m, m_- < m$) $\iff$ $D^-_{m-1}(\mathbf{\Pi}^0_2)$-complete ($m \ge 2$). Verified independently from first principles: zero off-by-one errors!
    - $k = 2n + 1$: $(m_+, m_-) = (2n + 2, 2n + 1) \in D^1_{2n+2} \iff D^-_{2n+1}(\mathbf{\Pi}^0_2)$-complete (at $n = 0$: $(2, 1) \iff \mathbf{\Sigma}^0_2$-complete).
    - $k = 2n + 2$: $(m_+, m_-) = (2n + 2, 2n + 3) \in C^1_{2n+3} \iff D_{2n+2}(\mathbf{\Pi}^0_2)$-complete.
  - Theorems 14 & 16 (pp. 10–14) over $\{0, 1\}$ construct $D_{2n+1}(\mathbf{\Pi}^0_2)$-complete and $D^-_{2n+2}(\mathbf{\Pi}^0_2)$-complete regular $\omega$-powers; §4 (p. 14) explicitly states as open whether there exist (regular) $\omega$-powers that are $D_{2n+2}(\mathbf{\Pi}^0_2)$-complete and $D^-_{2n+1}(\mathbf{\Pi}^0_2)$-complete. Exact verbatim match.

### 2. Theorem 1 Adversarial Audit ($L_0 = \{00, 10\} \cup 1\{0, 1\}^* 1$)
- **Proof audit:** Every step (Leading-$0$ Parity Lemma, exact closed-form bidirectional proof with all 4 subcases for $1\beta$, closure identity $\overline{(10(00)^*)^\omega} = (10(00)^*)^\omega \cup (10(00)^*)^* 1 0^\omega$, countable union of closed sets giving $L_0^\omega \in \mathbf{\Sigma}^0_2$, 9-state $D_{\mathrm{co}}$, and Lipschitz continuous Wadge reduction $f(b) = 11 \cdot \phi(b)$ with $\phi(0)=00, \phi(1)=01$ satisfying $f^{-1}(L_0^\omega) = \mathrm{Fin}$) checked line-by-line across all edge cases ($0^\omega$, $1^\omega$, finitely many $1$'s, alternating/arbitrary infinite $1$'s). Zero gaps.
- **Independent machine verification (in-memory Python, zero Safra reliance):**
  - Independent 8-state DFA for $L_0$ verified against set definition on all 2,047 binary strings of length $\le 10$.
  - Exact inclusion $L_0^\omega \subseteq L(D_{\mathrm{co}})$ proved via 25-state product with the deterministic Büchi complement of $D_{\mathrm{co}}$ (`0` bad SCCs).
  - **Exact bidirectional equality** $L_0^\omega = L(D_{\mathrm{co}})$ across all $2^{\aleph_0}$ infinite binary words proved via the exact 62-element Büchi–Ramsey transition monoid (`17` idempotents, `14 × 17 = 238` $(s, e)$ pairs, `0` disagreements).
  - Direct enumeration of all essential sets of $D_{\mathrm{co}}$ from `PROOF.md`'s transition table: 9 states, 5 SCCs (`[0,1]`, `[2,3]`, `[4,7,8]`, `[5]`, `[6]`), 7 essential sets, exact $(m_+, m_-) = (2, 1)$.

### 3. Theorem 2 Adversarial Audit ($W_k$ and Binary $\widehat{W}_k = \theta(W_k)$ for all $k \ge 1$)
- **Proof audit:** Verified Lemma 2.1 (algebraic closure and parity-controlled $\{0, 1\}$-tail factorization for all $k \ge 1$), Lemma 2.2 (all 3 cases: zero $2$'s, finitely many $\ge 1$ copies of $2$ including $t = 1$ vs $t \ge 2$ and empty blocks, and infinitely many $2$'s including partial-block Type II splits), Lemma 2.3 (complete deterministic Muller automaton $D_k$, $L(D_k) = W_k^\omega$, upper bounds across all phases $0$–$4$ including $k = 1$ and $F_{M_0} \notin \mathcal{F}_k$, and lower-bound chain $E_1 \subsetneq \cdots \subsetneq E_{k+1}$ reachable via $2 \cdot 2 \cdot 1^{k-1} 0$), and Step 3 (fixed-length 2-bit code $\theta$, absence of unaligned decodings, $\widehat{D}_k$, and surjection/section invariant preservation). Zero gaps.
- **Independent machine verification (in-memory Python):**
  - Independent complete DFA and NBA built directly from the definition of $W_k$, verified against brute-force finite-word membership on all 3,280 ternary words of length $\le 7$ for $k = 1, 2, 3, 4, 5$.
  - **Exact inclusion** $W_k^\omega \subseteq L(D_k)$ across all $3^{\aleph_0}$ infinite words proved via structural SCC emptiness on $\mathrm{NBA}(W_k^\omega) \times D_k$ for $k = 1$ (30 states), $k = 2$ (72), $k = 3$ (155), $k = 4$ (263), $k = 5$ (422): `0` counterexamples.
  - **Exact bidirectional equality** $W_1^\omega = L(D_1)$ proved via 522-element Büchi–Ramsey transition monoid (`173` idempotents, `2,595` pairs, `0` disagreements), and **exact reverse inclusion** $L(D_k) \subseteq L(\mathrm{DRA}(W_k^\omega))$ proved via exact Rabin-pruning emptiness on $\mathrm{DRA}(W_k^\omega) \times D_k$ for $k = 1, 2, 3$: `0` counterexamples.
  - Exhaustive periodic agreement $W_k^\omega = L(D_k)$ across all 4,800 ternary words ($|\text{pref}| \le 3$, $1 \le |\text{per}| \le 4$) for $k = 1, 2, 3, 4$: `0` mismatches.
  - Exhaustive binary unaligned agreement $\widehat{W}_k^\omega = L(\widehat{D}_k)$ across all 930 binary words ($|\text{pref}| \le 4$, $1 \le |\text{per}| \le 4$, including odd-length shifts and `11`) for $k = 1, 2, 3$: `0` mismatches.
  - Independent exact Muller-SCC Wagner invariant computation on $D_k$ built directly from `PROOF.md`'s 1-indexed definition: exact $(m_+, m_-) = (k+1, k)$ for odd $k$ and $(k, k+1)$ for even $k$ verified for all $k = 1, \dots, 8$.

### 4. `verify.py` Code, Algorithm & AST Audit
- Audited `safra_determinize_rabin()`, `wagner_invariants_rabin()`, `build_L0_nba()`, `build_Wk_nba()`, `build_binary_coded_nba()`, `build_explicit_dma_Dk()`, and `rhs_formula_accepts_periodic()` line-by-line: all exact and bug-free. Verified `build_Wk_nba(k)` finitary NFA matches $W_k$ on all 1,092 non-empty ternary words of length $\le 6$ for $k = 1, 2, 3, 4$.
- Verified all docstrings and print messages match executable code verbatim.
- Pure Python stdlib (`ast`, `collections`, `pathlib`, `random`), zero float literals, zero `float()`, zero `ast.Div` (`/`), `EXIT=0` under `.venv/bin/python -W error -u`.

---

## Final Verdict

**PASS** — Both Theorem 1 (settling Finkel–Lecomte `arXiv:0809.1812v1` §3 line 446 affirmatively with $L_0 = \{00, 10\} \cup 1\{0, 1\}^* 1$) and Theorem 2 (settling all remaining open finite Hausdorff–Kuratowski levels $D^-_{2n+1}(\mathbf{\Pi}^0_2)$ and $D_{2n+2}(\mathbf{\Pi}^0_2)$ of Finkel–Girardot–Lecomte `hal-05335660v1` / *TCS* 2026 §4 over $\{0, 1\}$) are completely proved, properly cited, and independently machine-verified. Ready for Gate 3 novelty check and coordinator sign-off.
