# Adversarial Audit Report: `targets/mishna-0802.2844-shuffle-closure-dfinite`

- **Auditor:** `audit-3` (blind Pro auditor, Pass 1 + Pass 2)
- **Target:** Marni Mishna and Mike Zabrocki, *Analytic Aspects of the Shuffle Product*, *Proceedings of STACS 2008*, *LIPIcs* **1**:561–572 (`doi:10.4230/LIPIcs.STACS.2008.1317`, `arXiv:0802.2844`, `hal-00255817`)
- **Primary Source Audited:** Compiled published *LIPIcs* STACS 2008 Version of Record PDF (`12 pp.`, `179,661` bytes, `https://drops.dagstuhl.de/storage/00lipics/lipics-vol001-stacs2008/LIPIcs.STACS.2008.1317/LIPIcs.STACS.2008.1317.pdf`; canonical DOI landing URL `https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.STACS.2008.1317`; legacy OPUS URL `http://drops.dagstuhl.de/opus/volltexte/2008/1317`; license `CC-BY-ND 3.0`, `http://creativecommons.org/licenses/by-nd/3.0/`, printed on pp. 561 and 572). Confirmed via web search that no separate expanded/journal VoR exists.
- **Files Audited:** `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py` (read-only; `notes/` and prior board traffic not inspected).
- **Verdict:** **`PASS` (Pass 2)** *(Pass 1 returned `NEEDS_FIX` solely for VoR-citation/metadata/internal-receipt hygiene; all 3 blocking items and all optional polish notes were cleanly patched and verified in Pass 2 below.)*

---

## 1. Primary-Source Statement, Definitions, and Quantifier Check

Verified against all 12 pages of the compiled *LIPIcs* STACS 2008 VoR PDF (`page_text` pp. 1–12 and high-resolution `page_image` of pp. 2, 5, 10, 11 = VoR pp. 562, 565, 570, 571):

1. **Verbatim Conjecture 3.3 (VoR §3.4, p. 571):**
   > **Conjecture 3.3.** The shuffle closure of a regular language has a D-finite generating function.
   Matches `TARGET.md` and `COUNTEREXAMPLE.md` verbatim.
2. **Shuffle product & disjoint-alphabet convention (VoR Intro p. 562; §2 p. 565; §2.2 Eq. (2.1)–(2.2) p. 566; §3.3 p. 570):**
   - Word shuffle (p. 562): $uw_1 \mathbin{\sqcup\!\!\!\sqcup} vw_2 = u(w_1 \mathbin{\sqcup\!\!\!\sqcup} vw_2) + v(uw_1 \mathbin{\sqcup\!\!\!\sqcup} w_2)$, $w \mathbin{\sqcup\!\!\!\sqcup} \varepsilon = w$, $\varepsilon \mathbin{\sqcup\!\!\!\sqcup} w = w$, where *"the union is disjoint, and we distinguish duplicated letters from the second word by a bar: $a \mathbin{\sqcup\!\!\!\sqcup} a = \{\bar{a}a, a\bar{a}\}$."*
   - Language shuffle (p. 565): $\mathcal{L}_1 \mathbin{\sqcup\!\!\!\sqcup} \mathcal{L}_2 = \bigcup_{w_1 \in \mathcal{L}_1, w_2 \in \mathcal{L}_2} (w_1 \mathbin{\sqcup\!\!\!\sqcup} w_2)$ over disjoint alphabets $\Sigma_1 \cap \Sigma_2 = \emptyset$ (adding a bar to copy $\Sigma_2$ if alphabets overlap), yielding $\hat{L}(z) = \hat{L}_1(z)\hat{L}_2(z)$ (Eq. (2.2), p. 566).
   - Properness / finiteness per length (p. 561, §3.3 p. 570): *"the number of words of a given length is finite if there is no derivation tree possible that is a shuffle and an $\epsilon$."*
3. **Shuffle closure & Eq. (3.6) (VoR §3.4, p. 571):**
   - Recursive formula: $\mathcal{L}^{\mathbin{\sqcup\!\!\!\sqcup} 1} = \mathcal{L} \mathbin{\sqcup\!\!\!\sqcup} \mathcal{L}$, $\mathcal{L}^{\mathbin{\sqcup\!\!\!\sqcup} n} = \mathcal{L}^{\mathbin{\sqcup\!\!\!\sqcup} n-1} \mathbin{\sqcup\!\!\!\sqcup} \mathcal{L}$, $\mathcal{L}^{\mathbin{\sqcup\!\!\!\sqcup}} = \bigcup_n \mathcal{L}^{\mathbin{\sqcup\!\!\!\sqcup} n}$ (literal start $n_0 = 2$).
   - Equivalent grammar & single-letter example: $A \to A \mathbin{\sqcup\!\!\!\sqcup} B \mid B$, $a^{\mathbin{\sqcup\!\!\!\sqcup}} = a \oplus \bar{a}a + a\bar{a} \oplus \cdots$ with OGF $\sum n! z^n$ ($n_0 = 1$).
   - Eq. (3.6): $\mathcal{L}_1 = \mathcal{L}^{\mathbin{\sqcup\!\!\!\sqcup}} \implies L_1(z) = \sum_n \mathcal{L} \cdot [(\hat{L}(z))^n]$ (lower bound unspecified in print).
4. **D-finite definition & cited theorems (VoR p. 562 fn. 1; §1.1 p. 563; §2.2 Prop. 2.1 pp. 566–567):**
   - D-finite (holonomic) = satisfies a non-trivial linear ODE with polynomial coefficients over $\mathbb{C}[z]$.
   - Hadamard product closure (Lipshitz [19], cited §1.1 p. 563 & §2.2 pp. 566–567) and Singer's reciprocal criterion [23] ($1/f$ D-finite $\iff f = \exp(g)h$ with $g, h$ algebraic, cited §1.1 p. 563).
5. **Hypotheses & quantifier match:**
   - $L = a^+ = \{a^k : k \ge 1\}$ is a 1-letter, $\varepsilon$-free, star-free regular language.
   - Because $\varepsilon \notin L$, there is no shuffle with $\varepsilon$, so $L^{\mathbin{\sqcup\!\!\!\sqcup}}$ is proper (every word of length $m$ uses at most $m$ tagged alphabet copies $\{a_1, \dots, a_m\}$).
   - Moreover, because every word in the $n$-fold shuffle $L_1 \mathbin{\sqcup\!\!\!\sqcup} \cdots \mathbin{\sqcup\!\!\!\sqcup} L_n$ over pairwise disjoint copies $\Sigma_i = \{a_i\}$ contains each $a_1, \dots, a_n$ at least once and no $a_{j}$ ($j > n$), the layers $L^{\mathbin{\sqcup\!\!\!\sqcup} n}$ are pairwise disjoint even as plain sets, and every word has a unique interleaving decomposition (verified constructively at word level in our independent check below).
   - All three lower-index conventions $n_0 \in \{0, 1, 2\}$ (plus the unordered multiset/set-partition variant) are simultaneously refuted.
   - `TARGET.md` `## Non-Claims` properly scopes out the finite-alphabet set-theoretic (duplicate-collapsing) shuffle closure, which is not Mishna–Zabrocki's definition (under which even $a^{\mathbin{\sqcup\!\!\!\sqcup}}$ would collapse to $a^+$ rather than $\sum n! z^n$).

---

## 2. Adversarial Mathematical Audit of `COUNTEREXAMPLE.md`

Every section and step was checked line-by-line for hidden hypotheses, sign errors, index off-by-ones, and degenerate cases:

- **Section 1 (Generating function & Fubini numbers, L15–37): SOUND.**
  - $L(z) = \frac{z}{1-z}$, $\hat{L}(z) = e^z - 1$, $[z^0]\hat{L}(z) = 0 \implies [z^m](\hat{L}(z))^n = 0$ for $m < n$, so $\mathcal{L}$ commutes coefficientwise with $\sum_{n \ge n_0}$, giving $\hat{L}_1(z) = \frac{(e^z - 1)^{n_0}}{2 - e^z} = \frac{1}{2 - e^z} - R_{n_0}(z)$ with $R_0 = 0$, $R_1 = 1$, $R_2 = e^z$. All algebraic identities and $[z^m]L_1(z)$ formulas ($F_m$ for $n_0 = 0$; $0$ at $m=0$ and $F_m$ for $m \ge 1$ when $n_0 = 1$; $0$ at $m=0$ and $F_m - 1$ for $m \ge 1$ when $n_0 = 2$) check out exactly.
  - Convergence remark (L36): $F_m/m! = \sum_{k=1}^m \frac{1}{k!} \frac{F_{m-k}}{(m-k)!} \le 2^m \sum_{k=1}^m \frac{1}{k! 2^k} \le 2^m \sum_{k=1}^m 2^{-k} < 2^m$ is exact by induction from $F_0/0! = 1 \le 2^0$.

- **Section 2, Lemma 1 (OGF $\implies$ EGF D-finiteness transfer, L42–65): SOUND.**
  - For $m \ge S$ and $s \le S$, $u = m - s + j \ge j$, so $[z^m](z^s f^{(j)}(z)) = \big(\prod_{i=1}^j (m - s + i)\big) a_{m + j - s}$ holds without boundary loss (including $j = 0$, empty product $= 1$).
  - Non-vanishing of $Q_{t^*}(m)$: for fixed $t^* = j - s$, $j$ uniquely determines $s = j - t^*$, so the maximum $j^*$ with $c_{j^*, j^* - t^*} \neq 0$ produces a unique highest-degree term $c_{j^*, s^*} m^{j^*} \neq 0$.
  - Scaling by $(m + t)! / (m - S)! = \prod_{i=1}^{t+S}(m - S + i)$ is valid for all $m \ge S$ and $t \ge -S$, preserving $\widetilde{Q}_{t^*} \not\equiv 0$ in the integral domain $\mathbb{C}[m]$.
  - Falling-factorial expansion $R_\ell(v) = \sum_{k=0}^K \alpha_{\ell, k}(v + \ell)_k$: exponents $r - \ell + k$ are non-negative ($\ell \le r$) and pairwise distinct across $\ell \in \{0, \dots, r\}$ for fixed $k^*$, ensuring $q_{k^*}(z) \not\equiv 0$.
  - *(Audit observation: because $R_\ell(v) = Q_{\ell-S}(v+S)\prod_{i=1}^\ell(v+i) = Q_{\ell-S}(v+S)(v+\ell)_\ell$ is automatically divisible by $(v+\ell)_\ell$, every $\alpha_{\ell,k}$ with $k < \ell$ actually vanishes, so $P(z) \equiv 0$ automatically! Still, the proof's general handling of $P(z)$—including the explicit `or M = 1 if P \equiv 0` branch on L65 and Leibniz top-coefficient preservation $\tilde{q}_{k^*+M} = q_{k^*} \not\equiv 0$—is completely valid for both $P \equiv 0$ and general $P \not\equiv 0$.)*

- **Section 2, Lemma 2 (Non-D-finiteness of $\hat{L}_1$, L68–92): SOUND.**
  - Checked all three cases $n_0 \in \{0, 1, 2\}$ including the degenerate $d = 0$ case:
    - $n_0 = 0$: $\tilde{p}_j = p_j$, $d' = d$, $\tilde{p}_d = p_d \not\equiv 0$.
    - $n_0 = 1$: $\sum p_j g^{(j)} = p_0$, applying $D^M$ ($M = \deg(p_0)+1$ or $0$ if $p_0 \equiv 0$) yields $\tilde{p}_{d+M} = p_d \not\equiv 0$.
    - $n_0 = 2$: $\sum p_j g^{(j)} = q(z) e^z$ ($q = \sum p_j$), applying $(D - 1)^M$ kills $q(z)e^z$ via $(D-1)(f e^z) = f' e^z$ and preserves leading coefficient $\tilde{p}_{d+M} = p_d \not\equiv 0$.
  - Analytic continuation to the connected open set $U = \mathbb{C} \setminus \{z_k : k \in \mathbb{Z}\}$ ($z_k = \ln 2 + 2\pi i k$) from the open disk $|z| < \ln 2$ via the identity theorem is rigorous.
  - Laurent expansion near $z_k$: $2 - e^z = -2(z - z_k)(1 + \phi(z))$ with $\phi(z) = \sum_{m=1}^\infty \frac{(z - z_k)^m}{(m+1)!}$, $g(z) = -\frac{1}{2}(z-z_k)^{-1} + h(z)$ with exact sign $h(z) = \frac{\phi(z)}{2(z-z_k)(1+\phi(z))}$ holomorphic at $z_k$, and $g^{(j)}(z) = \frac{(-1)^{j+1} j!}{2}(z-z_k)^{-(j+1)} + h^{(j)}(z)$. Choosing $z_k$ not a root of $p_d \not\equiv 0$ and multiplying by $(z - z_k)^{d'+1}$ yields $\frac{(-1)^{d'+1} d'!}{2} p_d(z_k) = 0$, contradiction.

- **Section 3 (Bonus remark: unordered Bell-number variant, L96–103): SOUND.**
  - Exact check of $\tilde{R}_{n_0}(z)$: $n_0 = 0 \implies 0$, $n_0 = 1 \implies 1$, $n_0 = 2 \implies 1 + (e^z - 1) = e^z$, matching $B_m$ ($n_0 = 0$), $0$ at $m=0$ and $B_m$ for $m \ge 1$ ($n_0 = 1$), and $0$ at $m=0$ and $B_m - 1$ for $m \ge 1$ ($n_0 = 2$).
  - Eliminating $\tilde{R}_{n_0}$ reduces to $G(z) = e^{e^z}$; Touchard induction $G^{(j)}(z) = T_j(e^z)e^{e^z}$ with $T_{j+1}(u) = u(T'_j(u) + T_j(u))$ monic of degree $j$ is exact; dividing by $e^{e^z} \neq 0$ gives $\sum_{j=0}^{d'} \tilde{p}_j(z) T_j(e^z) = 0$ with $e^{d'z}$ coefficient $\tilde{p}_{d'}(z) \not\equiv 0$ (immediate contradiction if $d' = 0$; transcendence of $e^z$ over $\mathbb{C}(z)$ if $d' \ge 1$).
  - Transcendence proof via minimal $R \ge 1$, $c_0 \not\equiv 0$, and $D^{\deg(c_0)+1}$ kills $c_0$ while mapping $c_r e^{rz} \mapsto c_r^* e^{rz}$ with $\deg(c_r^*) = \deg(c_r)$ and $\operatorname{lc}(c_r^*) = r^{\deg(c_0)+1}\operatorname{lc}(c_r) \neq 0$ (contradicting minimality for $R \ge 2$ and giving $c_1^*(z) \equiv 0$ for $R = 1$).

---

## 3. Verifier Execution, External AST Audit, and Independent Verification

### 3.1 Target Verifier (`verify.py`) — Verbatim Output

Command:
```bash
.venv/bin/python -B -W error -u targets/mishna-0802.2844-shuffle-closure-dfinite/verify.py
```
Exit code: `0`. Verbatim stdout:
```text
SHUFFLE_AND_FUBINI_OK M=20 F6=4683 B6=203
LEMMA1_POLES_TOUCHARD_OK
AST_CLEAN_OK
ALL_CHECKS_PASSED
```

### 3.2 External AST Audit & Independent Zero-Shared-Code Audit (`/tmp/independent_mishna_audit.py`)

Wrote and ran an independent clean-room script `/tmp/independent_mishna_audit.py` checking:
1. Strict external AST audit of `verify.py`: zero `float`/`complex` literals, zero `ast.Div`/`ast.FloorDiv`, zero banned names/imports; `math` is used strictly for exact integer `math.comb` and `math.factorial`.
2. Automated VoR-citation & hygiene scan on `TARGET.md` and `COUNTEREXAMPLE.md`.
3. **Literal recursive word-level shuffle** implementing VoR p. 562's $uw_1 \mathbin{\sqcup\!\!\!\sqcup} vw_2 = u(w_1 \mathbin{\sqcup\!\!\!\sqcup} vw_2) + v(uw_1 \mathbin{\sqcup\!\!\!\sqcup} w_2)$ directly on word tuples over disjoint alphabets $\{a_1\}^+, \{a_2\}^+, \dots$ up to length $5$ (verifying zero duplicate words inside each layer $L^{\mathbin{\sqcup\!\!\!\sqcup} n}$, pairwise disjointness across layers, exact counts `[1, 3, 13, 75, 541]` for $n_0 = 1$ and `[0, 2, 12, 74, 540]` for $n_0 = 2$, plus VoR p. 571's $a^{\mathbin{\sqcup\!\!\!\sqcup}}$ and the finite language $\{a, aa\}^{\mathbin{\sqcup\!\!\!\sqcup}}$).
4. **Full constructive end-to-end Lemma 1 ODE pipeline** over exact `Fraction` polynomials (`p_j -> Q_t -> tilde_Q_t -> R_l -> alpha_{l,k} -> q_k, P -> D^M tilde_q`) across 5 diverse D-finite series (`sum m! z^m`, `1/(1-2z)`, central binomials, Catalan numbers, and a perturbed order-4 ODE).
5. **Exact rational Laurent series** of $g(z_k + w) = \frac{1}{2(1 - e^w)}$ through $g^{(8)}$, confirming $h(w) = \frac{\phi(w)}{2w(1+\phi(w))}$ is holomorphic at $w = 0$ and the leading pole term is $\frac{(-1)^{j+1} j!}{2} w^{-(j+1)}$, plus symbolic check of $(D - 1)^M$ on a general order-2 operator with $n_0 = 2$.
6. **Exact Bell-number series** for $n_0 \in \{0, 1, 2\}$ through $m = 15$ and exact operator $D^{\deg(c_0)+1}$ verification on both $R = 1$ and $R = 4$.

Command:
```bash
/Users/kolin/Documents/open-math/.venv/bin/python -B -W error -u /tmp/independent_mishna_audit.py
```
Exit code: `0`. Verbatim stdout:
```text
VERIFY_AST_VIOLS: []
VERIFY_MATH_ATTRS: ['comb', 'factorial']
--- HYGIENE SCAN: TARGET.md ---
  TARGET.md:L4 [gate_board_receipt]: 'scout-4'  |  owner: scout-4
  TARGET.md:L14 [raw_tex]: 'Mishna.tex'  |  - **Paper:** Marni Mishna and Mike Zabrocki, *Analytic Aspects of the Shuffle Product*, *Proceedings
  TARGET.md:L16 [raw_tex]: 'Mishna.tex'  |  ## Verbatim Conjecture (`Mishna.tex`, §3.4, L774–776; VoR p. 571)
  TARGET.md:L16 [line_ref]: 'L774–776'  |  ## Verbatim Conjecture (`Mishna.tex`, §3.4, L774–776; VoR p. 571)
  TARGET.md:L20 [raw_tex]: 'Mishna.tex'  |  *(In §2 and §3.4, `Mishna.tex` L349–357 & L716–760, the shuffle product $L_1 \mathbin{\sqcup\!\!\!\s
  TARGET.md:L20 [line_ref]: 'L349–357'  |  *(In §2 and §3.4, `Mishna.tex` L349–357 & L716–760, the shuffle product $L_1 \mathbin{\sqcup\!\!\!\s
  TARGET.md:L20 [line_ref]: 'L716–760'  |  *(In §2 and §3.4, `Mishna.tex` L349–357 & L716–760, the shuffle product $L_1 \mathbin{\sqcup\!\!\!\s
  TARGET.md:L43 [line_ref]: 'L352–357'  |  - Does **not** address the *finite-alphabet, duplicate-free (set-theoretic)* shuffle closure (where 
  TARGET.md:L43 [line_ref]: 'L702'  |  - Does **not** address the *finite-alphabet, duplicate-free (set-theoretic)* shuffle closure (where 
  TARGET.md:L47 [line_ref]: 'L32'  |  - **Gate 1 (`check-1`, `#1007`):** **PASS** ([notes/check-check-1.md](notes/check-check-1.md)); 3 ti
  TARGET.md:L47 [line_ref]: 'L73'  |  - **Gate 1 (`check-1`, `#1007`):** **PASS** ([notes/check-check-1.md](notes/check-check-1.md)); 3 ti
  TARGET.md:L47 [line_ref]: 'L231'  |  - **Gate 1 (`check-1`, `#1007`):** **PASS** ([notes/check-check-1.md](notes/check-check-1.md)); 3 ti
  TARGET.md:L47 [line_ref]: 'L233'  |  - **Gate 1 (`check-1`, `#1007`):** **PASS** ([notes/check-check-1.md](notes/check-check-1.md)); 3 ti
  TARGET.md:L47 [line_ref]: 'L96'  |  - **Gate 1 (`check-1`, `#1007`):** **PASS** ([notes/check-check-1.md](notes/check-check-1.md)); 3 ti
  TARGET.md:L47 [gate_board_receipt]: 'Gate 1'  |  - **Gate 1 (`check-1`, `#1007`):** **PASS** ([notes/check-check-1.md](notes/check-check-1.md)); 3 ti
  TARGET.md:L47 [gate_board_receipt]: 'check-1'  |  - **Gate 1 (`check-1`, `#1007`):** **PASS** ([notes/check-check-1.md](notes/check-check-1.md)); 3 ti
  TARGET.md:L47 [gate_board_receipt]: '#1007'  |  - **Gate 1 (`check-1`, `#1007`):** **PASS** ([notes/check-check-1.md](notes/check-check-1.md)); 3 ti
  TARGET.md:L47 [gate_board_receipt]: 'notes/check-'  |  - **Gate 1 (`check-1`, `#1007`):** **PASS** ([notes/check-check-1.md](notes/check-check-1.md)); 3 ti
  TARGET.md:L47 [gate_board_receipt]: 'check-1'  |  - **Gate 1 (`check-1`, `#1007`):** **PASS** ([notes/check-check-1.md](notes/check-check-1.md)); 3 ti
  TARGET.md:L47 [gate_board_receipt]: 'notes/check-'  |  - **Gate 1 (`check-1`, `#1007`):** **PASS** ([notes/check-check-1.md](notes/check-check-1.md)); 3 ti
  TARGET.md:L47 [gate_board_receipt]: 'check-1'  |  - **Gate 1 (`check-1`, `#1007`):** **PASS** ([notes/check-check-1.md](notes/check-check-1.md)); 3 ti
  TARGET.md:L48 [gate_board_receipt]: 'Gate 2'  |  - **Gate 2 (`watch-1`, `#1008`):** **PASS** ([notes/novelty-gate2-watch-1.md](notes/novelty-gate2-wa
  TARGET.md:L48 [gate_board_receipt]: 'watch-1'  |  - **Gate 2 (`watch-1`, `#1008`):** **PASS** ([notes/novelty-gate2-watch-1.md](notes/novelty-gate2-wa
  TARGET.md:L48 [gate_board_receipt]: '#1008'  |  - **Gate 2 (`watch-1`, `#1008`):** **PASS** ([notes/novelty-gate2-watch-1.md](notes/novelty-gate2-wa
  TARGET.md:L48 [gate_board_receipt]: 'notes/novelty-'  |  - **Gate 2 (`watch-1`, `#1008`):** **PASS** ([notes/novelty-gate2-watch-1.md](notes/novelty-gate2-wa
  TARGET.md:L48 [gate_board_receipt]: 'watch-1'  |  - **Gate 2 (`watch-1`, `#1008`):** **PASS** ([notes/novelty-gate2-watch-1.md](notes/novelty-gate2-wa
  TARGET.md:L48 [gate_board_receipt]: 'notes/novelty-'  |  - **Gate 2 (`watch-1`, `#1008`):** **PASS** ([notes/novelty-gate2-watch-1.md](notes/novelty-gate2-wa
  TARGET.md:L48 [gate_board_receipt]: 'watch-1'  |  - **Gate 2 (`watch-1`, `#1008`):** **PASS** ([notes/novelty-gate2-watch-1.md](notes/novelty-gate2-wa
  TARGET.md:L48 [gate_board_receipt]: 'G3 residual'  |  - **Gate 2 (`watch-1`, `#1008`):** **PASS** ([notes/novelty-gate2-watch-1.md](notes/novelty-gate2-wa
  TOTAL_HITS(TARGET.md) = 29
--- HYGIENE SCAN: COUNTEREXAMPLE.md ---
  COUNTEREXAMPLE.md:L3 [raw_tex]: 'Mishna.tex'  |  **Conjecture 3.3 (`Mishna.tex`, §3.4, L774–776; *STACS 2008*, *LIPIcs* 1:571).**
  COUNTEREXAMPLE.md:L3 [line_ref]: 'L774–776'  |  **Conjecture 3.3 (`Mishna.tex`, §3.4, L774–776; *STACS 2008*, *LIPIcs* 1:571).**
  COUNTEREXAMPLE.md:L6 [raw_tex]: 'Mishna.tex'  |  Recall the definitions in Mishna and Zabrocki (2008), `Mishna.tex`:
  COUNTEREXAMPLE.md:L7 [line_ref]: 'L349–357'  |  - **Disjoint-union shuffle product (§2, L349–357; §3.3, L702):** $L_1 \mathbin{\sqcup\!\!\!\sqcup} L
  COUNTEREXAMPLE.md:L7 [line_ref]: 'L702'  |  - **Disjoint-union shuffle product (§2, L349–357; §3.3, L702):** $L_1 \mathbin{\sqcup\!\!\!\sqcup} L
  COUNTEREXAMPLE.md:L8 [line_ref]: 'L716–760'  |  - **Shuffle closure (§3.4, L716–760):** Formed by taking the disjoint union over iterated shuffles $
  COUNTEREXAMPLE.md:L10 [raw_tex]: 'Mishna.tex'  |  where $\mathcal{L}[\sum_{m \ge 0} b_m z^m] = \sum_{m \ge 0} m! b_m z^m$ is the Laplace operator. *(I
  COUNTEREXAMPLE.md:L10 [line_ref]: 'L717'  |  where $\mathcal{L}[\sum_{m \ge 0} b_m z^m] = \sum_{m \ge 0} m! b_m z^m$ is the Laplace operator. *(I
  COUNTEREXAMPLE.md:L10 [line_ref]: 'L721'  |  where $\mathcal{L}[\sum_{m \ge 0} b_m z^m] = \sum_{m \ge 0} m! b_m z^m$ is the Laplace operator. *(I
  COUNTEREXAMPLE.md:L10 [line_ref]: 'L731'  |  where $\mathcal{L}[\sum_{m \ge 0} b_m z^m] = \sum_{m \ge 0} m! b_m z^m$ is the Laplace operator. *(I
  COUNTEREXAMPLE.md:L10 [line_ref]: 'L759'  |  where $\mathcal{L}[\sum_{m \ge 0} b_m z^m] = \sum_{m \ge 0} m! b_m z^m$ is the Laplace operator. *(I
  COUNTEREXAMPLE.md:L19 [line_ref]: 'L703–705'  |  Then $L$ is a 1-letter, $\varepsilon$-free (hence satisfying the well-definedness condition of §3.3,
  COUNTEREXAMPLE.md:L44 [raw_tex]: 'Mishna.tex'  |  *Proof.* *(This also follows directly from $\hat{f} = f \times e^z$ and closure of D-finite series u
  COUNTEREXAMPLE.md:L44 [line_ref]: 'L234'  |  *Proof.* *(This also follows directly from $\hat{f} = f \times e^z$ and closure of D-finite series u
  COUNTEREXAMPLE.md:L91 [raw_tex]: 'Mishna.tex'  |  *(Remark: This also agrees with Singer's theorem [1986], cited by Mishna–Zabrocki on `Mishna.tex` L2
  COUNTEREXAMPLE.md:L91 [line_ref]: 'L233'  |  *(Remark: This also agrees with Singer's theorem [1986], cited by Mishna–Zabrocki on `Mishna.tex` L2
  TOTAL_HITS(COUNTEREXAMPLE.md) = 16
TARGET_FRONTMATTER_HAS_STATUS_CANDIDATE: True
TARGET_FRONTMATTER_HAS_VOR_URL: False
TARGET_FRONTMATTER_HAS_LICENSE: False
TEST1_LITERAL_SHUFFLE_OK max_len=5 n1=[1, 3, 13, 75, 541] n2=[0, 2, 12, 74, 540]
TEST2_LEMMA1_PIPELINE:
  LEMMA1_CASE_OK factorial_series: (d=2, S=2) -> (k*=4, degP=-1, M=1, out_ord=5)
  LEMMA1_CASE_OK geom_2z: (d=1, S=1) -> (k*=3, degP=-1, M=1, out_ord=4)
  LEMMA1_CASE_OK central_binom: (d=1, S=1) -> (k*=3, degP=-1, M=1, out_ord=4)
  LEMMA1_CASE_OK catalan: (d=2, S=2) -> (k*=5, degP=-1, M=1, out_ord=6)
  LEMMA1_CASE_OK perturbed_with_nonzero_P: (d=4, S=1) -> (k*=9, degP=-1, M=1, out_ord=10)
TEST3_LAURENT_AND_D_MINUS_1_OK max_deriv=8 d=2 M=4
TEST4_BELL_TOUCHARD_TRANSCENDENCE_OK B9=21147 B15=1382958545
INDEPENDENT_AUDIT_ALL_OK
```

LaTeX macro scan also verified **zero** undefined custom paper macros in both `TARGET.md` and `COUNTEREXAMPLE.md`.

---

## 4. Required Fixes (`NEEDS_FIX`)

No mathematical or verifier errors were found. Fix the following **3 VoR-citation & metadata hygiene items** (preserving bare `status: candidate` and `owner: scout-4` in `TARGET.md` frontmatter, and leaving `AUDIT.md` untouched):

1. **`TARGET.md` YAML frontmatter (L1–10):**
   - Add `vor_url: "https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.STACS.2008.1317"`
   - Add `license: "CC-BY-ND 3.0"`
   - **Preserve** bare `status: candidate` (L3) and `owner: scout-4` (L4).

2. **`TARGET.md` raw `.tex`, arXiv line numbers, and internal Gate/board receipts (L14, L16, L20, L43, L46–48):**
   - **L14:** Remove `; \`Mishna.tex\`` from the Paper bullet (include the published VoR URL `https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.STACS.2008.1317`).
   - **L16:** Replace ``## Verbatim Conjecture (`Mishna.tex`, §3.4, L774–776; VoR p. 571)`` with `## Verbatim Conjecture (*STACS 2008* VoR, §3.4, p. 571)`.
   - **L20:** Replace ``In §2 and §3.4, `Mishna.tex` L349–357 & L716–760`` with `In Introduction (p. 562), §2 (p. 565), §3.3 (p. 570), and §3.4 (p. 571)`.
   - **L43:** Replace `(§2, L352–357; §3.3, L702)` with `(Introduction, p. 562; §2, p. 565; §3.3, p. 570; §3.4, p. 571)`.
   - **L46–48 (`## Verification Receipts`):** Remove this internal swarm/gate-log section (`Gate 1`, `check-1`, `#1007`, `notes/check-check-1.md`, `L32`/`L73`/`L231 -> L233`/`L96`, `Gate 2`, `watch-1`, `#1008`, `notes/novelty-gate2-watch-1.md`, `G3 residual`).

3. **`COUNTEREXAMPLE.md` raw `Mishna.tex` and arXiv source line numbers (16 hits across L3, L6, L7, L8, L10, L19, L44, L91):**
   - **L3:** Replace ``(`Mishna.tex`, §3.4, L774–776; *STACS 2008*, *LIPIcs* 1:571)`` with `(*STACS 2008*, *LIPIcs* 1:571, §3.4)`.
   - **L6:** Replace ``Recall the definitions in Mishna and Zabrocki (2008), `Mishna.tex`:`` with `Recall the definitions in Mishna and Zabrocki (2008) (*STACS 2008*, *LIPIcs* 1:561–572):`.
   - **L7:** Replace `(§2, L349–357; §3.3, L702)` with `(Introduction, p. 562; §2, p. 565; §2.2, Eq. (2.2), p. 566; §3.3, p. 570)`.
   - **L8:** Replace `(§3.4, L716–760)` with `(§3.4, p. 571)`.
   - **L10:** Replace the `Mishna.tex` / `L717` / `L721` / `L731` / `L759` references with published VoR citations to **§3.4, p. 571** (recursive $\mathcal{L}^{\mathbin{\sqcup\!\!\!\sqcup} 1} = \mathcal{L} \mathbin{\sqcup\!\!\!\sqcup} \mathcal{L}$ corresponding to $n_0 = 2$; grammar $A \to A \mathbin{\sqcup\!\!\!\sqcup} B \mid B$, single-letter example $a^{\mathbin{\sqcup\!\!\!\sqcup}} = a \oplus \overline{a}a + a\overline{a} \oplus \cdots$, and Eq. (3.6) $\sum_n \mathcal{L} \cdot [(\hat{L}(z))^n]$ corresponding to $n_0 = 1$).
   - **L19:** Replace `(hence satisfying the well-definedness condition of §3.3, L703–705)` with `(hence satisfying the properness / $\varepsilon$-free well-definedness condition of §3.3, p. 570)`.
   - **L44:** Replace ``cited in `Mishna.tex` L234`` with `cited in §1.1, p. 563 and §2.2, Proposition 2.1, pp. 566–567 [19]`.
   - **L91:** Replace ``cited by Mishna–Zabrocki on `Mishna.tex` L233`` with `cited by Mishna–Zabrocki in §1.1, p. 563 [23]`.

### Non-Blocking Optional Polish (Not Required for `PASS`)
- `COUNTEREXAMPLE.md` L74: explicitly note `$M = 0$` for $n_0 = 0$ so L80 (`Write $d' := d + M$`) reads uniformly across all three cases.
- `COUNTEREXAMPLE.md` L101–102: note the trivial edge cases $d' = 0$ (immediate $\tilde{p}_0(z) = 0$) and $R = 1$ (dividing $c_1^*(z) e^z = 0$ by $e^z$ directly contradicts $c_1^* \not\equiv 0$).
- `verify.py` L29, L97, L149–150: unused `permutations` import and `factM` variable may be removed if touching `verify.py` (not required).

---

## 5. Pass-2 Re-Audit (`PASS`)

Re-read `TARGET.md` (46 lines) and `COUNTEREXAMPLE.md` (103 lines) in full and re-ran both `verify.py` and `/tmp/independent_mishna_audit.py`:

1. **`TARGET.md` YAML frontmatter & prose:**
   - Bare `status: candidate` (L3) and `owner: scout-4` (L4) preserved.
   - `vor_url: "https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.STACS.2008.1317"` (L6) and `license: "CC-BY-ND 3.0"` (L7) added.
   - All `Mishna.tex`, `L...` line numbers, and `## Verification Receipts` removed (**0** prose hygiene hits).
2. **`COUNTEREXAMPLE.md`:**
   - All 16 `Mishna.tex` / `L...` line numbers replaced with exact published *STACS 2008* (*LIPIcs* **1**:561–572) VoR section/page/reference citations (**0** hygiene hits).
   - Optional clarity notes (`M = 0` on L74, `d' = 0` on L101, `R = 1` on L102) cleanly incorporated without altering any proof logic.
3. **Pass-2 Verbatim Verification Output:**
   ```text
   SHUFFLE_AND_FUBINI_OK M=20 F6=4683 B6=203
   LEMMA1_POLES_TOUCHARD_OK
   AST_CLEAN_OK
   ALL_CHECKS_PASSED
   VERIFY_AST_VIOLS: []
   VERIFY_MATH_ATTRS: ['comb', 'factorial']
   --- HYGIENE SCAN: TARGET.md ---
     TARGET.md:L4 [gate_board_receipt]: 'scout-4'  |  owner: scout-4
     TOTAL_HITS(TARGET.md) = 1
   --- HYGIENE SCAN: COUNTEREXAMPLE.md ---
     TOTAL_HITS(COUNTEREXAMPLE.md) = 0
   TARGET_FRONTMATTER_HAS_STATUS_CANDIDATE: True
   TARGET_FRONTMATTER_HAS_VOR_URL: True
   TARGET_FRONTMATTER_HAS_LICENSE: True
   TEST1_LITERAL_SHUFFLE_OK max_len=5 n1=[1, 3, 13, 75, 541] n2=[0, 2, 12, 74, 540]
   TEST2_LEMMA1_PIPELINE:
     LEMMA1_CASE_OK factorial_series: (d=2, S=2) -> (k*=4, degP=-1, M=1, out_ord=5)
     LEMMA1_CASE_OK geom_2z: (d=1, S=1) -> (k*=3, degP=-1, M=1, out_ord=4)
     LEMMA1_CASE_OK central_binom: (d=1, S=1) -> (k*=3, degP=-1, M=1, out_ord=4)
     LEMMA1_CASE_OK catalan: (d=2, S=2) -> (k*=5, degP=-1, M=1, out_ord=6)
     LEMMA1_CASE_OK perturbed_with_nonzero_P: (d=4, S=1) -> (k*=9, degP=-1, M=1, out_ord=10)
   TEST3_LAURENT_AND_D_MINUS_1_OK max_deriv=8 d=2 M=4
   TEST4_BELL_TOUCHARD_TRANSCENDENCE_OK B9=21147 B15=1382958545
   INDEPENDENT_AUDIT_ALL_OK
   ```

**Final Verdict:** **`PASS`** — ready for Gate 3 novelty audit.
