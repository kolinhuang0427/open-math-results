# Blind Adversarial Pro Audit (`audit-1`) — `cohen-0910.1028-wka-simulation-complete`

- **Auditor:** `audit-1` (Pro, strictly blind — read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-1-report.md`, `notes/novelty-gate2-watch-4.md`, and primary/citing `.src` files `tools/.arxiv_cache/eprint/scan_0910.1028/wka.tex` and `tools/.arxiv_cache/eprint/2301.11301.src`; did NOT read `notes/{scout-5-screen,triage-brief,lit-report-watch-2}.md`)
- **Target:** `targets/cohen-0910.1028-wka-simulation-complete/`
- **Primary Sources Checked Verbatim:**
  - Ernie Cohen, *"Weak Kleene Algebra is Sound and (Possibly) Complete for Simulation"*, `arXiv:0910.1028v1` (`cs.LO`, 2009-10-06, **17.2 yrs**): `tools/.arxiv_cache/eprint/scan_0910.1028/wka.tex` L1–736 (especially abstract/intro L81–102, operational simulation semantics L124–146, all 13 WKA axioms L149–166, monodic tree semantics & Takai–Furusawa completeness conjecture `\ref{mtCompleteness}` L266–295, reduction L297–354, bibliography L427–430).
  - Citing spot-check (`#1245`): Kappé–Schmid–Silva (2023), `tools/.arxiv_cache/eprint/2301.11301.src` (`main.tex` L1653 explicitly cites Cohen's reduction to monodic trees *"whose completeness was conjectured by Takai and Furusawa"*).
- **Verdict:** **`PASS`** — Complete, self-contained, airtight refutation (`FALSE`) of both Cohen's (2009) WKA completeness problem for regular expressions modulo simulation equivalence and Takai–Furusawa's (2006) completeness conjecture for monodic regular tree languages (even strengthened to `WKA + {x·0 = 0}`). Zero mathematical, quantifier, edge-case, model-fidelity, or verification errors found; two minor non-blocking promotion-time polish items noted in §4.

---

## 1. Exact Statement & `CHARTER.md` L15 Compliance

- **Full settlement:** Refutes the exact open completeness problem in `wka.tex` L81–102, L288–295, and L341–354 with explicit expressions $e := a^* \cdot c$, $f := (c + a \cdot (c + a))^*$, $E := e + f$, $F := f$ over $\Sigma = \{a, c\}$.
- **Exact axiom & model fidelity:** All 13 WKA axioms in `PROOF.md` L18–31 match `wka.tex` L152–166 verbatim (with $x \le y$ abbreviating $x + y = y$). The countermodel $\mathcal{M}_G$ is a genuine total algebra $(\mathcal{M}_G, \oplus, \odot, \circledast, 0_{\mathcal{M}}, 1_{\mathcal{M}})$, so standard universal equational/Horn logic soundness applies automatically. That $\mathcal{M}_G$ additionally satisfies right-zero $x \odot 0_{\mathcal{M}} = 0_{\mathcal{M}}$ (and even right-unfolding $1_{\mathcal{M}} \oplus x^\circledast \odot (x \oplus 1_{\mathcal{M}}) = x^\circledast$) strictly strengthens the incompleteness result.
- **No weakening of validity side:** Both $E =_{\mathrm{sim}} F$ (in Cohen's **unpruned** operational simulation semantics, `wka.tex` L124–139, fixing the benign `wka.tex` L128 typo `Tr(y, b)` $\to$ `Tr(y, a)`) and $I(E) = I(F)$ (for **every** monodic tree interpretation $I$, `wka.tex` L269–287, including empty languages, ground terms, and non-linear trees) are proved unconditionally without right-zero.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

Every lemma, quantifier, induction measure, coinductive relation, and edge case was checked line by line:

1. **Structural Remark (L62–65):** Checked every claim independently. Every finite join-semilattice with $0$ is a finite lattice (meets are finite joins of lower bounds) and directed-continuous; in any finite WKA, $(1+x)^n$ stabilizes to $(1+x)^N = x^*$ via right-distributivity + `LInduc`; the induction $(1+a)^n \cdot c \le f \land (1+a)^n \cdot c \le (c+a) \cdot f$ holds in every WKA using only Axioms 1–11; and in any WKA with binary meets, $m := f \sqcap (c+a)\cdot f$ satisfies $c \le m$ and $a \cdot m \le m$, forcing $a^* \cdot c \le m \le f$ by `LInduc`. Completely sound.
2. **Lemma 2.1 (L70–90):** Recomputed $\checkmark$ and $\mathrm{Tr}$ from scratch for all 6 expressions $a^*\cdot c$, $(1\cdot a^*)\cdot c$, $1$, $f$, $1\cdot f$, $(1\cdot(c+a))\cdot f$. Verified all 5 pairs of $R$ satisfy the simulation clause, and $\{(E, F)\} \cup R \cup \mathrm{id}$ and $\{(F, E)\} \cup \mathrm{id}$ establish $E =_{\mathrm{sim}} F$. All 6 expressions are live, so $R$ is also a live simulation (used at L306).
3. **Lemma 2.2 (L92–110):** Verified monodic tree substitution associativity $(T_1(T_2))(T_3) = T_1(T_2(T_3))$ across all edge cases (empty $T_2$ or $T_3$, ground terms $m = 0$, non-linear terms $m \ge 2$). Verified $I(g)(I(f)) \subseteq I(f)$ handles ground terms cleanly via $K = \max(\{0\} \cup \{k_1, \dots, k_m\})$, verified the base and inductive steps for $S_n \subseteq I(f) \cap I(c+a)(I(f))$, and verified left-distributivity over arbitrary unions gives $I(a^*\cdot c) = \bigcup_{n \ge 0} S_n \subseteq I(f)$.
4. **Section 3 — $\mathcal{R}_0$ (Lemmas 3.1–3.2, L114–179):**
   - Lemma 3.1(1)–(3): Checked language decomposition (including $x^*$ factorization into nonempty $u_i \in L(x)\setminus\{\varepsilon\}$), structural $\mathrm{Tr}_0$ equations ($L(y)=\emptyset$ vs $L(y)\neq\emptyset$), and finite $\mathrm{Der}_0$ closure bounds.
   - Lemma 3.2(1)–(3): Checked $x \le_{\mathrm{sim}}^0 y \implies L(x) \subseteq L(y)$, $[e] = [0] \iff L(e) = \emptyset$, monotonicity of $+, \cdot, *$, equivalence of $\le_{\mathrm{sim}}^0$ with the $+$-order, and all 13 axioms + $x \cdot 0 = 0$.
   - Scrutinized `LInduc` ($R_L$, L165–170): pre-/post-composition closure with $\le_{\mathrm{sim}}^0$ reduces verification to generators $(y^*\cdot x, x)$ and $(u\cdot(y^*\cdot x), u\cdot x)$; checked dead-$u$ ($L(u) = \emptyset$) and dead-$x$ ($L(x) = \emptyset$) edge cases — airtight.
   - Scrutinized `RInduc` ($R_R$, L171–178): checked dead-$w$ ($L(w)=\emptyset$), dead-$y$ ($L(y)=\emptyset$), $s \cdot (y+1) \in \mathrm{Tr}_0(w \cdot (y+1), b)$, $s \le_{\mathrm{sim}}^0 s\cdot(y+1) \le_{\mathrm{sim}}^0 s'$, finite pigeonhole cycle $s_i = s_j$ (both $j = i+1$ and $j > i+1$), and lifting along $w \le_{\mathrm{sim}}^0 v$ — airtight.
5. **Section 4 — Key Lemmas A & B and Proposition 4.3 (L182–250):**
   - **Lemma 4.1 (Key Lemma A, L189–214):** Well-founded lexicographic induction on $\mu(r) = (|r|, |r_1|)$ covers all 7 constructors for $r$ and all 7 left-factor constructors for $r_1 \cdot r_2$. Checked $(u+v)\cdot r_2$ ($|u \cdot r_2| < |r|$), $(u\cdot v)\cdot r_2$ (preserves $|r|$ and exact set of star subexpressions while strictly decreasing $|r_1|$), and $y^*\cdot r_2$ Subcase (ii): $L(y^*\cdot r_2) \subseteq L((u\cdot y^*)\cdot r_2)$ yields $d(r_2) \ge d(u) + d(r_2) \implies d(u) = 0 \implies \checkmark_0 u \implies 1 \le_{\mathrm{sim}}^0 u$ (via $\{(1, u)\}$) $\implies y^* \le_{\mathrm{sim}}^0 u \cdot y^* \in \mathrm{Tr}_0(y^*, a) \implies a\cdot y^* \le_{\mathrm{sim}}^0 y^* \implies a^* \le_{\mathrm{sim}}^0 y^*$, contradiction. Airtight.
   - **Lemma 4.2 (Key Lemma B, L215–231):** Structural induction on $r$ covers all constructors; in $r_1 \cdot r_2$, $L(r_1) = \emptyset \lor L(r_2) = \emptyset$ gives $\mathrm{Der}_0(r) = \{r\}$ and $\neg\checkmark_0 r$ by Lemma 3.1(1)–(2); for $L(r_1), L(r_2) \neq \emptyset$ and for $y^*$, verified the coinductive live simulation $R = \{(z, p_k) : z \le_{\mathrm{sim}}^0 a^*, k \ge 0\}$ (every $z' \in \mathrm{Tr}_0(z, b)$ forces $b = a$ and $z' \le_{\mathrm{sim}}^0 1 \cdot a^* =_{\mathrm{sim}}^0 a^*$, matched by $p_{k+1}$). Airtight.
   - **Proposition 4.3 (L233–250):** Verified (1) $[0], [1], [a], [c], [f] \in G$ and $[a^*] \notin G$; (2) $+, \cdot$ closure; (3) `LInduc` closure via Lemma 4.1; (4) `RInduc` closure via Lemma 4.2 (including $k = 0$ when $\varepsilon \in L(x_0)$). Airtight.
6. **Section 5 — Countermodel $\mathcal{M}_G$ and Theorem 1.1 (L253–310):**
   - Verified carrier well-definedness ($[0] \in G$), closure under $\oplus, \odot, \circledast$, induced order, and Boolean second-coordinate identities for Axioms 1–10 and right-zero.
   - Verified Axiom 11 on both $r = [0]$ (forcing $\beta = 0$ and $r^* = [0^*] = [1] \in G \implies \gamma = 0$) and $r \neq [0]$ ($\ell(r) = 1 \implies \beta \lor \gamma = \gamma$).
   - Verified Axioms 12 (`LInduc`) and 13 (`RInduc`) across all branches ($\gamma = 1$; $\gamma = 0, x = [0]$; $\gamma = 0, x \neq [0]$, which forces $x \in G, \ell(x) = 1, \beta = 0, y \in G$, hence $y^* \in G$ by Prop 4.3(3)–(4)).
   - Verified homomorphic evaluation: $\llbracket a^* \rrbracket = ([a^*], 1)$, $\llbracket e \rrbracket = ([a^* \cdot c], 1)$, $\llbracket f \rrbracket = ([f], 0)$, $\llbracket E \rrbracket = ([f], 1) \neq ([f], 0) = \llbracket F \rrbracket$.

---

## 3. Verification & Clean-Room Adversarial Stress Testing

1. **Author `verify.py` (1,183 lines):**
   - External AST audit: `IMPORTS: ['collections:deque']`, `SUSPICIOUS: []` (zero floats, zero randomness, zero external I/O).
   - Execution: `.venv/bin/python -B -W error -u targets/cohen-0910.1028-wka-simulation-complete/verify.py` → **exit `0`** (`ALL VERIFICATION CHECKS PASSED (EXACT ZERO-FLOAT).`).
2. **Independent clean-room zero-float adversarial stress test (`audit-1`, exit `0`):**
   - Independently verified the 5-pair witness $R$ (unpruned & live) and $E =_{\mathrm{sim}} F$, $E =_{\mathrm{sim}}^0 F$.
   - Verified Lemma 2.2 on 6 extreme monodic tree interpretations: both empty, $a$ ground / $c$ empty, $a$ empty / $c$ ground, unary+ground (`n=0..4`, `|L_5|=848`), binary non-linear+ground (`n=0..1`, `|L_2|=1371`), and ternary non-linear+ground (`|L_1|=10`).
   - Exhaustively enumerated **all `852` regular expressions over `{a, c}` of AST size $\le 5$ plus `20` adversarial expressions (`872` total)** — including dead-$a^*$ traps (`a*·0`, `(a*·0)*`), parity traps (`(1+a)·(aa)*`, `(aa+aaa)*`, `(c+a)·f`, `(c+a)·f + f`), and `(a*·c)*` (confirming Certificate C cleanly handles `[(a*·c)*] ∉ G`): verified Key Lemma A on all **`619`** live $a^*$-star-free expressions and Key Lemma B on all **`768`** $a^*$-star-free expressions with **0 counterexamples**.
   - Verified Prop 4.3(3)–(4) across all `30 × 30` $G$-pairs (`139` `LInduc` / `144` `RInduc` hits), verified all 13 WKA axioms + right-zero + right-unfolding `1 + x*·(x+1) = x*` on `26` diverse $\mathcal{M}_G$ elements (`176` `LInduc` / `189` `RInduc` hits, `1,728` triples), and verified homomorphic evaluation & separation $\llbracket E \rrbracket = ([f], 1) \neq ([f], 0) = \llbracket F \rrbracket$.

---

## 4. Minor Non-Blocking Promotion-Time Polish Items

None of these affect mathematical validity; recommended as quick edits on promotion:
1. **Biblio DOI correction (`TARGET.md` L5 and `PROOF.md` L6):** Both files cite `doi:10.1007/11828563_1` for Takai–Furusawa (2006) *"Monodic Tree Kleene Algebra"*. As caught by Gate 2 (`watch-4`, `notes/novelty-gate2-watch-4.md` L4), `doi:10.1007/11828563_1` is Cohen (2006) *"Weak Kleene Algebra and Computation Trees"*, whereas Takai–Furusawa (2006) is **`doi:10.1007/11828563_27`**. Update both lines to `doi:10.1007/11828563_27` on promotion.
2. **Stale comment in `verify.py` L554:** Comment reads `up to S_2 (56 trees)` whereas actual runtime count printed at L570 is `52 trees` (previously noted by `check-1`).
