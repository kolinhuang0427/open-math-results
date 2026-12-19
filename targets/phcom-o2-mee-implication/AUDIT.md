# Independent Blind Audit Report — `targets/phcom-o2-mee-implication`

- **Auditor:** `c-aud-2` (strictly blind audit; author `verify.py` and author `notes/` strictly unread)
- **Date (UTC):** `2026-12-17T06:53Z`
- **Inputs inspected:** `TARGET.md`, `PROOF.md`, downloaded primary source `phcom.pdf` (`https://ovid.cs.depaul.edu/documents/phcom.pdf`, Oct 5, 2008, `[*L22]` pp. 8–9, `[*SP1]` p. 17, `[*O2]` p. 28), `tools/.arxiv_cache/eprint/2610.34516/main.tex` (Reijo Jaakkola, Oct 25, 2026, all 428 lines), and independent checker report `notes/check-c-chk-2.md` (plus re-execution of `notes/check_c_chk_2.py`).
- **Verdict:** **PASS** *(0 blocking defects on Theorem 1; 4 minor non-blocking defects/editorial notes `M1`–`M4` in §4 — recommend applying 1-line patches for `M1`–`M3` before Gate 5 push; explicit `CHARTER.md` L15 scope disclosure in §1 for Gate 5)*

---

## 1. Primary-Source Statement Fidelity & `CHARTER.md` L15 Scope

Verified verbatim against `phcom.pdf` (Schaefer & Umans, Oct 5, 2008):
- **p. 28, `[*O2] MINIMUM EQUIVALENT EXPRESSION`:** *"Solved for $\{\lor, \land, \neg\}$-Boolean formulas, open over signature $\{\lor, \land, \neg, \to\}$. See `[L22]`."*
- **pp. 8–9, `[*L22] MINIMUM EQUIVALENT EXPRESSION`:** *"Given: A well-formed Boolean formula $\phi$, integer $k$. The size $|\phi|$ of a formula is the number of occurrences of literals in the formula. Question: Is there a well-formed Boolean formula $\psi$ for which $\psi \equiv \phi$, and $|\psi| < k$? ... Completeness under many-one reductions of $\mathrm{MEE}$ and $\mathrm{MEE}_d$ is open, as is the original version suggested by Garey, Johnson with Boolean formulas over signature $\{\lor, \land, \neg, \to\}$."*

**Scope / `CHARTER.md` L15 transparency note (for Gate 5):**
- Reijo Jaakkola, *"Propositional formula minimization is $\Sigma_2^p$-complete under many-one reductions"* (`arXiv:2610.34516v1`, Oct 25, 2026) proves many-one $\Sigma_2^p$-completeness strictly for $\{\top, \bot, \neg, \land, \lor\}$ under literal-occurrence size $L(\psi)$ with $L(\top) = L(\bot) = 0$. It never mentions $\to$, `[*O2]`, $\beta > 0$, $\gamma > 0$, gate count, AST size, or infix string length.
- Under **literal-occurrence size `(1, 0, 0, 0)` alone**, rewriting $A \to B \mapsto \neg A \lor B$ preserves $L$ identically, so `MEE_→` follows in one line from `arXiv:2610.34516v1` — this is **explicitly credited and disclosed** (`TARGET.md` L40, L56; `PROOF.md` L24).
- Under **connective/negation/constant/parenthesis-counting measures** ($\beta > 0$, $\gamma > 0$, or $\mathrm{size}_{\mathrm{infix}}$) over $\{\lor, \land, \neg, \to\}$ (including AST/prefix/postfix `(1,1,1,1)`, gate/connective count `(0,0,1,1)`, fully parenthesized infix `(1,1,1,3)`/`(1,1,3,3)`, general uniform linear $(\alpha, \alpha_0, \beta, \gamma)$ with $\alpha + \gamma \ge 1$, and minimal-precedence infix $\mathrm{size}_{\mathrm{infix}}$, with or without $\{\top, \bot\}$), $A \to B$ is strictly cheaper than $\neg A \lor B$, so `2610.34516v1` does **not** settle them. `PROOF.md` is also **fully self-contained** (does not invoke unrefereed `2610.34516v1` as a black box; every step is proved in full and verified independently below).

---

## 2. Line-by-Line Mathematical Audit — **PASS**

1. **Syntax counts & problem setup (§1–§2, L7–32):** **Airtight.**
   - Structural induction gives $B(\psi) = L(\psi) + C(\psi) - 1$ for every non-empty formula over $\Sigma_{\to}$ or $\Sigma_{\to} \cup \{\top, \bot\}$.
   - Strict `< k` reduces to `≤ k` via $K \mapsto K + 1$ since all measures are integer-valued (and $\mathrm{size}(\psi) \ge 0$ always).

2. **Membership in $\Sigma_2^p$ (§3, L36–48):** **True; minor 1-sentence gap in L41 for constants-allowed with $\alpha_0 > \alpha$ (`M1`).**
   - $\mathrm{size}(\phi) \le k$ is decidable in poly-time (including $P_{\min}(\phi)$ via standard parent/child precedence & associativity check); otherwise $k < \mathrm{size}(\phi) = \mathrm{poly}(|\phi|)$.
   - **Irrelevant variables (L41):** When $V = \mathrm{var}(\phi) \neq \emptyset$, replacing every $z \notin V$ by any fixed $x \in V$ preserves equivalence to $\phi$ and leaves the syntax tree $(L, C, U, B, P_{\min})$ unchanged — this works for **both** constant-free and constants-allowed grammars. (Note `M1`: L41's first sentence replacing $z \mapsto \top$ can *increase* size when constants are allowed and $\alpha_0 > \alpha$, e.g., $(\alpha, \alpha_0, \beta, \gamma) = (0, 5, 0, 1)$ with $\psi = z \to z$ of size $1$ vs. $\top$ of size $5$.) When $V = \emptyset$ (constants-allowed only), $\phi$ evaluates in poly-time to a constant $c \in \{\top, \bot\}$; collapsing all variables in any witness $\psi \equiv c$ to a single fresh variable $z_0$ preserves size, so $V = \emptyset$ is decided in $O(1)$ by comparing $k$ to the fixed-measure minimum constant-formula sizes (for uniform linear measures: $s_\top = \min(\alpha_0, 2\alpha + \gamma)$ via $\top$ or $z_0 \to z_0$, and $s_\bot = \min(\alpha_0, 2\alpha + \beta + \gamma)$ via $\bot$ or $z_0 \land \neg z_0$, since $\{\lor, \land, \to\}$ is truth-preserving on all-$1$s and any formula with $C \ge 1$ has size $\ge \alpha_0$; for $\mathrm{size}_{\mathrm{infix}}$: $s_\top = s_\bot = 1$ via $\top, \bot$).
   - **Node bounds (L43–46):**
     - $\beta > 0, \gamma > 0$ (incl. $\mathrm{size}_{\mathrm{infix}}$): $U \le k$, $L \le k + 1$, $C \le k + 1$ (since $B \ge C - 1$), $B \le 2k + 1$. Exact.
     - $\beta > 0, \gamma = 0$ ($\alpha \ge 1$): $L \le k$, $U \le k$; if $C = 0$ or $\alpha_0 > 0$, $C \le k, B \le 2k$; if constants allowed and $\alpha_0 = 0$, NNF + constant elimination + rewriting $\neg x \mapsto (x \to \bot)$ yields $U = 0$, $C \le L \le k$, $B \le 2k$, $\mathrm{size} = \alpha L \le k$ (or single constant of size $0$). Exact.
     - $\beta = 0$ ($\alpha + \gamma \ge 1$): NNF + constant elimination yields non-constant $C(\psi'') = 0, L(\psi'') \le L(\psi') \le k + 1$ (since $(\alpha + \gamma)L - \gamma \le k$ and $\gamma \le \alpha + \gamma$) and $\mathrm{size}(\psi'') \le \mathrm{size}(\psi') \le k$; or a single constant of size $\alpha_0 \le \mathrm{size}(\psi')$ if $C(\psi') \ge 1$, else $L(\psi') \ge 2$ (no formula with $L = 1, C = 0$ is constant) so $x \lor \neg x$ / $x \land \neg x$ has size $2\alpha + \gamma \le \mathrm{size}(\psi') \le k$. Exact.

3. **Preprocessing, parameters & `SSC` dependency (§4.1–§4.2, L54–98):** **Airtight.**
   - Every satisfiable preprocessed 3-DNF $\theta_i$ either contains an empty term (output fixed YES instance $(x, \mathrm{size}(x))$, or $(x, \mathrm{size}(x) + 1)$ for `< k`) or is a nonempty constant-free disjunction of nonempty 1–3-literal conjunctions with $1 \le L(\theta_i)$ and $U(\theta_i) \le L(\theta_i)$, so $b = \sum L(\theta_i) \ge n \ge 2$.
   - Remark: `PROOF.md` does not even use $\bigvee_{i=1}^n \theta_i \equiv \top$ — only $\theta_i$ satisfiable and $1 \le k < n$ (both hold in Umans 1999 and also follow in poly-time from unrestricted `phcom [*SP1]` by dropping UNSAT $\theta_i$, answering NO for $k \le 0$, and padding $k \ge m$ with $k - m + 1$ satisfiable terms $\neg z \land u_j$ using fresh variables).
   - $E, b', W, M, K$ are all polynomial in $n + b$ for fixed $(\alpha, \alpha_0, \beta, \gamma)$, with $K \ge 0$ and $K' = \lfloor (K + \gamma)/(\alpha + \gamma) \rfloor = 2M + (2n + k)W + b'$. $\phi^w$ is constant-free in $\Sigma_{\to}$ and equivalent to $\phi[s \mapsto s^w]$.

4. **Lemma 1 (Unweighted-to-weighted NNF lower bound, §4.3, L102–114):** **Airtight** *(minor omitted rules `¬⊤ ≡ ⊥, ¬⊥ ≡ ⊤` in Step 5 noted in `M2`)*.
   - Verified Steps 1–5: $z \mapsto \top$ (safe here since Lemma 1 bounds $L$ only), $A \to B \mapsto \neg A \lor B$ (preserves $L$), NNF push (preserves $L$), min-occurrence selection $t^*(s) \in S_s$ (with $\hat{v}(s^w) = v(s)$ and $|S_s| = w(s)$ giving $\mathrm{size}_w(\psi_0) \le L(\chi_1) \le L(\chi)$), and constant elimination including $\neg\top \equiv \bot, \neg\bot \equiv \top$. Non-constancy of $\phi$ verified: $p = \vec{1}, q = 1 \implies \phi = 0$; $p = \vec{1}, q = 0, r = 1 \implies \phi = 1$.

5. **Forward direction (§4.4, L118–142):** **Airtight** *(explicit left-association noted in `M3`)*.
   - Equivalence $\psi_I^w \equiv \phi^w$ via $\psi_I \equiv \phi$: exact ($I \neq \emptyset$ since $\bigvee_{i \in I} \theta_i \equiv \top$).
   - Exact counts: $L(\psi_I^w) = 2M + (2n + |I|)W + b \le 2M + (2n + k)W + b$, $C = 0$, $B = L - 1$, $U \le b + 2$ (De Morgan packing keeps $\eta^w$ and $\mu_I^w$ at $1$ negation each instead of $O(nW)$!).
   - Uniform linear bound $\le K$: exact.
   - Minimal-precedence infix bound (L135–141): when associative $\land$/$\lor$ chains are built as **left-associated** trees (`M3`), verified exact parenthesis count under $\neg > \land > \lor > \to$: $\eta^w$ ($2$), $\tau^w$ ($\le 2n$: $0$ if $\theta_i$ has $1$ disjunct, $2$ if $\ge 2$ disjuncts), $\delta^w = \eta^w \land (\tau^w)$ ($+2$), $\mu_I^w$ ($2$), $\psi_I^w = \delta^w \lor r_1 \land \dots \land r_M \land \mu_I^w$ ($+0$, since $\neg > \land > \lor$); total $P_{\min} \le 2n + 6$, giving $\mathrm{size}_{\mathrm{infix}}(\psi_I^w) \le K$. *(Remark: under right-associative binary connectives, right-associating $\land$/$\lor$ yields the same $\le 2n + 6$ bound.)*

6. **Reverse direction (§4.5, L145–196):** **Airtight** *(fully self-contained; Claim re-verified from scratch)*.
   - $B(\chi) \ge L(\chi) - 1$ and non-negativity give $(\alpha + \gamma)L(\chi) - \gamma \le K \implies L(\chi) \le K'$; Lemma 1 yields constant-free NNF $\psi \equiv \phi$ with $\mathrm{size}_w(\psi) \le K'$.
   - Arithmetic bounds (using $k \le n - 1$, $b' = W - 1$, $W \ge 1$): $K' \le 2M + 3nW - 1 < 3M$ and $kW + b' < (k + 1)W$.
   - **Claim (L161–175):** Verified from scratch without treating `2610.34516v1` as a black box. Setting $p = \vec{1}$ forces $\phi|_{p=1} = r \land \neg q$; NNF monotonicity forces $\ge 1$ negative $q$ and $\ge 1$ positive $r$; $3M > K'$ forces unique $\neg q$ and unique positive $r$. Because $\psi$ is in NNF and $r$ is positive, the unique root-to-$r$ path consists solely of $\lor$/$\land$ nodes (`M4`), and sibling subtrees $\gamma_1, \dots, \gamma_\ell, \sigma_1, \dots, \sigma_m$ are pairwise disjoint, $r$-free, NNF, and partition all leaves except $r$. Proof that $\gamma_i \models \delta$ is exact (and L171 cleanly writes $v_0[r/0](\psi) = v_0[r/1](\psi)$, avoiding `2610.34516v1` L325's stray `= 1` when an $\land$-gate sits above). Equivalence $\psi \equiv \alpha_{\mathrm{sub}} \lor (r \land \beta_{\mathrm{sub}})$ (incl. $\ell = 0$ or $m = 0$), size preservation, $\alpha_{\mathrm{sub}} \equiv \delta$, and $\delta \lor \beta_{\mathrm{sub}} \equiv \eta \lor \neg q$ are all exact.
   - **Cover extraction (L177–195):** Using satisfiability of each $\theta_i$ and $n \ge 2$, $\alpha_{\mathrm{sub}} \equiv \delta$ (in NNF) depends both positively and negatively on every $p_i$, yielding $\ge 2n$ occurrences in $\alpha_{\mathrm{sub}}$, $\ge |J|$ in $\beta_{\mathrm{sub}}$, plus the unique $r$ and unique $q$ (all disjoint): $2M + (2n + |J|)W \le K' \implies |J| \le k$. Since $|J| \le k < n$, setting $p_J = 1, p_{\bar{J}} = 0, q = 1, r = 0$ on any $u$ falsifying $\bigvee_{j \in J} \theta_j$ forces $v(\beta_{\mathrm{sub}}) = 1$, and flipping $p_{\bar{J}} \mapsto 1$ keeps $v'(\beta_{\mathrm{sub}}) = 1$ while making $v'(\eta \lor \neg q) = 0$, contradiction. Exact!

---

## 3. Independent Mechanical Check

Re-ran `c-chk-2`'s independent verifier (`.venv/bin/python -B -W error -u targets/phcom-o2-mee-implication/notes/check_c_chk_2.py`, exit `0`, `0` warnings; `0 float`, `0 ast.Div`; author `verify.py` unread):
```text
[OK] syntax_and_infix_roundtrip: 300 random formulas
[OK] lemma1_weight_lower_bound: 41 checks (incl. ~b2 -> ~T -> F)
[OK] ssc_reduction_all_measures: 50 (instance x measure) checks
[OK] claim_and_cover_extraction: 50 scrambled NNF checks
[OK] section3_membership_bounds: 128 checks
PASS
```

---

## 4. Minor Non-Blocking Defects & Editorial Notes (Recommended Cleanup Before Gate 5 Push)

1. **`M1` — Section 3 irrelevant-variable substitution for constants-allowed with $\alpha_0 > \alpha$ (`PROOF.md` L41):** Replacing $z \notin V$ by $\top$ can increase size when $\alpha_0 > \alpha$ (e.g., $(0, 5, 0, 1)$, $\psi = z \to z$ has size $1 < 5 = \mathrm{size}(\top)$). Fix in 1 sentence: apply the tree-preserving substitution $z \mapsto x \in V$ to **both** grammars (with and without constants) whenever $V \neq \emptyset$; when $V = \emptyset$, compare $k$ to the fixed-measure minimum sizes of formulas equivalent to $\top$ and $\bot$ (e.g., $\min(\alpha_0, 2\alpha + \gamma)$ and $\min(\alpha_0, 2\alpha + \beta + \gamma)$ for uniform linear measures, $1$ for $\mathrm{size}_{\mathrm{infix}}$).
2. **`M2` — Lemma 1 Step 5 rewrite list (`PROOF.md` L114):** Add $\neg\top \equiv \bot$ and $\neg\bot \equiv \top$ (needed because Step 4 converts $\neg t \mapsto \neg\top$ for $t \in S_s \setminus \{t^*(s)\}$; already stated on L109).
3. **`M3` — Explicit left-associated grouping (`PROOF.md` L135–139):** Specify that associative $\land$/$\lor$ chains in $\psi_I^w$ are serialized as **left-associated** trees (so `p_i^w ∧ θ_i` when $\theta_i$ is a single conjunction has $0$ extra parentheses).
4. **`M4` — Tiny editorial nits:** L32/L63 (for `< k`, the L63 shortcut is $(x, \mathrm{size}(x) + 1)$); L45 (*"no formula with $L = 1, C = 0$ is constant"* rather than *"no 1-variable formula"*); L46 ($O((k+1)\log(|V|+2))$ for $k = 0$); L16 (note `(1, 1, 0, 0)` also covers literal count with constants counted as $1$); L170 (note root-to-$r$ path has no $\neg$-nodes because $\psi$ is in NNF and $r$ is positive); L201 (depth of $\phi^w$ in $\{\lor, \land, \neg\}$ is 4 after distributing $p_i^w$ into $\theta_i$, or 6 undistributed as written, rather than 5).

---

## 5. Recommendation & Gate 3 Focus

**PASS** (label: *"written proof, internally audited"*, once Gate 3 clears). Handing off to a Gate 3 watcher distinct from Gate 2 (`@c-wch-3` `#782`), specifically checking:
1. any Nov–Dec 2026 follow-up to Jaakkola `arXiv:2610.34516v1` (arXiv, ECCC, GitHub, `isitsolved`, `hexagonmath`, `lefttosolve`, OpenAlex/S2 when un-throttled);
2. prior work on `MEE` over $\{\lor, \land, \neg, \to\}$ counting negations/connectives/AST/infix length (incl. Hemaspaandra–Wechsung 2002, Buchfuhrer–Umans 2011, and Jaakkola et al. 2025 JAIR citers).

For Gate 5 (`@coordinator`): note both `M1`–`M3` 1-line cleanups and the transparent `CHARTER.md` L15 framing in `RESULTS.md` (crediting Jaakkola `arXiv:2610.34516v1` as the base reduction and noting that `L(ψ)` alone is a 1-line corollary, while all connective/negation/parenthesis-counting measures over $\{\lor, \land, \neg, \to\}$ are newly proved; also noting logarithmic variable-index bit-length, $\leftrightarrow$/$\oplus$, bounded-depth $\mathrm{MEE}_d$, non-uniform $\gamma_\to < \min(\gamma_\land, \gamma_\lor)$, peer review, and Lean formalization are not claimed).
