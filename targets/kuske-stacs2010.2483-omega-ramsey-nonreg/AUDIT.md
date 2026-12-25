# Adversarial Blind Audit: `kuske-stacs2010.2483-omega-ramsey-nonreg`

- **Auditor:** `audit-3` (blind Pro audit; read only `CHARTER.md`, `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, and primary/citing source PDFs).
- **Date (UTC):** 2026-12-25
- **Target:** `targets/kuske-stacs2010.2483-omega-ramsey-nonreg/`
- **Verdict:** **`PASS`**

---

## 1. Primary-Source Statement, Definitions, Quantifiers, and Hypotheses

Verified directly against both the published proceedings PDF `LIPIcs.STACS.2010.2483.pdf` (Dietrich Kuske, *"Is Ramsey's theorem $\omega$-automatic?"*, STACS 2010, LIPIcs Vol. 5, pp. 537–548, `doi:10.4230/LIPIcs.STACS.2010.2483`) and `arXiv:0912.2625v2` (3 Feb 2010, identical text on pp. 537–548).

- **Verbatim match:** The quote in `TARGET.md` matches p. 548 (*"Open questions"*, paragraph 2) character-for-character:
  > *"A related question concerns Ramsey quantifiers. Rubin [Rub08] has shown that the set of nodes of an automatic graph whose neighbors contain an infinite anticlique is regular (his result is much more general, but this formulation suffices for our purpose). It is not clear whether this also holds for $\omega$-automatic graphs. A positive answer to this second question (assuming that it is effective) would entail an affirmative answer to the decidability question above."*
- **Definitions checked (§1.1–1.3, pp. 538–540):**
  - **Graph:** A $(2, 2)$-partition $(V, E_1, E_2)$ of $[V]^2$, i.e. an undirected, loop-free (simple) graph $(V, E_1)$.
  - **$\omega$-automatic presentation $(L, h)$:** A regular $\omega$-language $L \subseteq \Sigma^\omega$ (recognized by a Büchi automaton) and surjection $h : L \to V$ such that the edge relation $\{(x_1, x_2) \in L^2 : \{h(x_1), h(x_2)\} \in E_i\}$ ($i = 1, 2$) and equality relation $R_\approx = \{(x_1, x_2) \in L^2 : h(x_1) = h(x_2)\}$ are $\omega$-automatic (their convolutions over $(\Sigma^2)^\omega$ are recognized by synchronous $2$-tape Büchi automata). The presentation is **injective** if $h$ is a bijection.
  - **Regularity of definable sets:** Under an injective presentation $(D, \mathrm{id}_D)$, $h^{-1}(S) = S$ and $h(H) = S \iff H = S$, so there is zero ambiguity between representative-set regularity and full-preimage regularity (cf. Remark 1.4, pp. 540–541).
  - **Cardinality quantifier drift check:** Kuske's first open question on p. 548 asks about decidability of a "large" (size $2^{\aleph_0}$) clique, whereas paragraph 2 says "infinite anticlique" and asserts that an effective positive answer would entail an affirmative answer to the first question. Crucially, `COUNTEREXAMPLE.md` eliminates every possible cardinality interpretation simultaneously: for every $u \in U$, the anticlique number $\alpha(G[N(u)])$ is either **finite** ($\liminf_{n\to\infty} b_n < \infty$) or **$2^{\aleph_0}$** (when $\lim_{n\to\infty} b_n = \infty$). Hence $X_G^{(\kappa)} \cap U = X$ identically for all $\kappa \in \{\aleph_0, \aleph_1, 2^{\aleph_0}\}$ (and even for the predicate "arbitrarily large finite anticliques"). Furthermore, Corollary 2 establishes the same non-regularity for **cliques** in $G_{\mathrm{clq}}$, and because $G$ is undirected and loop-free, directed/undirected and open/closed-neighborhood variants all coincide on $U$.
  - **Scope honesty:** `TARGET.md` properly scopes this resolution to the **second** open question on p. 548 (regularity of the Ramsey quantifier), leaving the first open question (decidability of the existence of a clique of size $2^{\aleph_0}$) explicitly open.

---

## 2. Adversarial Mathematical Audit of `COUNTEREXAMPLE.md`

Every hypothesis and step of `COUNTEREXAMPLE.md` was checked adversarially; no mathematical errors or gaps were found.

1. **Domain and presentation ($G = (D, E)$):**
   - $\Sigma = \{\alpha, \beta, 0, 1, \#\}$, $U = \alpha(1^+\#)^\omega$, $V = \beta(0^*10^*\#)^\omega$, $D = U \sqcup V$. Disjointness $U \cap V = \emptyset$ holds by the leading symbol $\alpha \neq \beta$, and block decompositions are unique.
   - Both $D$ and $E^\otimes$ are recognized by deterministic Büchi automata (a strictly stronger requirement than general/nondeterministic/non-injective $\omega$-automatic presentations). Since $\omega\mathrm{REG}$ is closed under Boolean operations, the non-edge relation $(D \times D) \setminus (E \cup \Delta_D)$ is also $\omega$-automatic, so $(D, \mathrm{id}_D)$ is a valid injective $\omega$-automatic presentation of a $(2, 2)$-partition (undirected loop-free graph).
   - Symmetry, irreflexivity, $E \subseteq D \times D$, $E \cap (U \times U) = \emptyset$, and exact equivalence of $M_{UV}, M_{VU}, M_{VV}, M_E$ to the mathematical definitions were verified **universally over all $\omega$-words** in Section 3 below.

2. **Exact characterization of $X_G^{(\kappa)} \cap U$ (Lemma 3):**
   - For $u = \alpha 1^{b_0} \# 1^{b_1} \# \cdots \in U$, $N(u) = \{v \in V : \forall t \ge 1,\; u_t = \# \iff v_t = \#\}$ bijects with $\prod_{n=0}^\infty \{0, \dots, b_n - 1\}$ via $v \mapsto (p_n(v))_{n \in \mathbb{N}}$. Because all $v \in N(u)$ share the exact same block start indices $s_n$ and have a unique `1` in each block, $\{t : v_t = v'_t = 1\}$ is in bijection with $C(v, v') = \{n : p_n(v) = p_n(v')\}$, so distinct $v, v' \in N(u)$ are non-adjacent iff they are *eventually different* ($C(v, v')$ finite).
   - **Direction 1 ($u \in U \setminus X$):** $\lim_{n\to\infty} b_n \neq \infty$ implies there exists $M \ge 1$ (in fact $M \ge 2$) such that $I = \{n : b_n < M\}$ is infinite (note this holds even when $\limsup_{n\to\infty} b_n = \infty$ as long as $\liminf_{n\to\infty} b_n < \infty$). Any $M$ pairwise non-adjacent vertices $v^{(0)}, \dots, v^{(M-1)} \in N(u)$ have a finite union $C$ of $\binom{M}{2}$ finite collision sets; picking $n \in I \setminus C$ yields $M$ distinct values in $\{0, \dots, b_n - 1\}$ with $b_n \le M - 1$, contradicting pigeonhole. Thus $N(u)$ has no anticlique of size $M$, hence none of size $\aleph_0, \aleph_1, 2^{\aleph_0}$.
   - **Direction 2 ($u \in X$):** $\lim_{n\to\infty} b_n = \infty$ implies $r_n := \lfloor \log_2 b_n \rfloor \to \infty$, so for every $m \ge 1$ there exists $N_m$ with $r_n \ge m$ for all $n \ge N_m$. The map $\xi \mapsto v^{(\xi)}$ with $p_n(\xi) = \sum_{j=0}^{r_n - 1} \xi_j 2^j \in \{0, \dots, 2^{r_n} - 1\} \subseteq \{0, \dots, b_n - 1\}$ is well-defined into $N(u)$. If $\xi \neq \eta$ differ at bit $m$, then for all $n \ge N_{m+1}$, $r_n \ge m + 1$, so $p_n(\xi) \neq p_n(\eta)$ by uniqueness of binary representation. Hence $\xi \mapsto v^{(\xi)}$ is injective (giving $|A| = 2^{\aleph_0}$) and $C(v^{(\xi)}, v^{(\eta)}) \subseteq \{0, \dots, N_{m+1}-1\}$ is finite, so $A$ is a $2^{\aleph_0}$-anticlique in $N(u)$ (yielding subsets of sizes $\aleph_0$ and $\aleph_1$ as well).

3. **Non-$\omega$-regularity (Lemma 4 and Theorem 1):**
   - $X$ is nonempty ($u^* = \alpha 1^1 \# 1^2 \# 1^3 \# \cdots \in X$).
   - Every nonempty $\omega$-regular language contains an ultimately periodic word $x y^\omega$ ($x \in \Sigma^*, y \in \Sigma^+$) via repeated accepting state on a Büchi run.
   - Any $u = x y^\omega \in U$ has $\# \in y$, so every length-$|y|$ factor starting at $t \ge |x|$ is a cyclic shift of $y$ and contains `#`; thus every block $1^{b_n}$ starting at $t \ge |x|$ satisfies $b_n \le |y| - 1$, preventing $\lim_{n\to\infty} b_n = \infty$. Hence $X$ contains no ultimately periodic word, so $X \notin \omega\mathrm{REG}$.
   - Since $U \in \omega\mathrm{REG}$ and $\omega\mathrm{REG}$ is closed under intersection and complement, $X_G^{(\kappa)} \cap U = X \notin \omega\mathrm{REG}$ implies $X_G^{(\kappa)}$ is neither $\omega$-regular nor co-$\omega$-regular.

4. **Clique corollary (Corollary 2):**
   - Replacing $E_{VV}$ by $\overline{E_{VV}} = (V \times V) \setminus (E_{VV} \cup \Delta_V)$ preserves symmetry, irreflexivity, and $\omega$-automaticity (both abstractly by Boolean closure of $\omega\mathrm{REG}$ and constructively via the explicit `PRE`/`POST` NBA in §5). For $u \in U$, cliques in $N_{G_{\mathrm{clq}}}(u)$ coincide with anticliques in $N_G(u)$, yielding the identical set $X$ on $U$.

### Minor Editorial Observations (Non-Blocking)
These do not affect mathematical correctness in any way:
1. **`COUNTEREXAMPLE.md` §2 (line 36):** `M_U` is called a "4-state DBA" (counting `init`, `acc`, `in1`, plus the non-accepting sink `dead`), while `M_V` is also called a "4-state DBA" even though it has 4 non-sink states (`init`, `acc`, `b0`, `b1`) plus the sink (`5` states as a complete DBA; `4` states as a partial DBA, which Kuske's $\delta \subseteq Q \times \Gamma \times Q$ definition permits).
2. **`COUNTEREXAMPLE.md` §2 (lines 41–42):** In the bulleted transition rules for `M_VV`, `emit' := 0` is stated explicitly in the `r = 2` else-branch and left implicit for `r = 0, 1` (implemented explicitly as `nemit = 0` in `verify.py`).
3. **`COUNTEREXAMPLE.md` §2 (line 46):** `$R_\approx$` is described as accepted by "a 1-state DBA reading only diagonal pairs (plus `M_D` on track 1)"; the combined product DBA has $|M_D| = 7$ states total (`6` non-sink + `1` sink).

---

## 3. Mechanical Verification Results

### 3.1 Target script (`verify.py`)
Command run:
```bash
.venv/bin/python -B -W error -u targets/kuske-stacs2010.2483-omega-ramsey-nonreg/verify.py
```
Exit code: `0`. Output:
```text
OK: DBA M_D/M_E verified on 23x23 pairs (104 edges, sym+irrefl), NBA M_E_clq verified (18 flip edges), 65 UP words satisfy b_n <= |y|-1, 496 distinct binary-prefix pairs satisfy finite collision bound + pigeonhole check.
```
AST inspection confirmed zero `float` literals/calls and zero `/` or `//` division operators in `verify.py`.

### 3.2 Independent zero-shared-code check (`/tmp/independent_audit_check.py`)
Built from scratch from the primary-source definitions and prose of `COUNTEREXAMPLE.md`, going strictly beyond finite-pool testing by executing **universal $\omega$-language proofs** via exact complete-DBA complementation (co-Büchi $\to$ NBA), synchronous Büchi product intersection, and iterative Tarjan SCC emptiness checking:
- Proved universally over all of $\Sigma^\omega$ and $(\Sigma^2)^\omega$:
  1. $L(M_U) \cap L(M_V) = \emptyset$;
  2. $L(M_E) \subseteq (L(M_D) \times L(M_D))^\otimes$;
  3. $L(M_E) \cap \Delta^\otimes = \emptyset$ (universal irreflexivity);
  4. $L(M_E) = L(M_E^{\mathrm{rev}})$ (universal symmetry);
  5. $L(M_E) \cap (L(M_U) \times L(M_U))^\otimes = \emptyset$;
  6. $L(M_{UV}) = L(\mathrm{Spec}_{E_{UV}})$ and $L(M_{VV}) = L(\mathrm{Spec}_{E_{VV}})$ (against independent product-of-specs DBAs);
  7. $L(M_E) = L(M_{UV}) \cup L(M_{VU}) \cup L(M_{VV})$;
  8. For the Corollary 2 NBA $M_{\overline{VV}}$: $L(M_{\overline{VV}}) \subseteq (V \times V)^\otimes$, $L(M_{\overline{VV}}) \cap \Delta^\otimes = \emptyset$, $L(M_{\overline{VV}}) \cap L(M_{VV}) = \emptyset$, $L(M_{\overline{VV}}) \cap \mathrm{Inf}_{(1,1)} = \emptyset$, and for all $32$ reachable non-dead `(s1, s2, d)` states its deterministic `POST` component universally equals the exact independent suffix specification;
  9. Negative self-test: deleting the `d == 1` guard from $M_{VV}$ was caught immediately by the universal irreflexivity check.
- Combinatorial checks: verified the binary-prefix encoding on 3 divergent (including non-monotone) sequences $\times$ 64 distinct sequences $\xi$ down to exact raw symbol `(1, 1)` matches after cutoff $N_{m+1}$; checked the $\limsup b_n = \infty, \liminf b_n = 2$ pigeonhole case; exhaustively checked Lemma 4 on all `664` valid ultimately periodic words in $U$ with $|x|, |y| \le 6$.

Command run:
```bash
.venv/bin/python -B -W error -u /tmp/independent_audit_check.py
```
Exit code: `0`. Output:
```text
State counts (total complete DBA): |M_U|=4, |M_V|=5, |M_D|=7, |M_UV|=5, |M_VV|=51, |M_E|=57, |M_VV_bar|=32
UNIVERSAL AUTOMATA PROOFS PASSED! (All omega-words in Sigma^omega / (Sigma^2)^omega; checked all 32 POST-DBA suffix states + negative self-test.)
COMBINATORIAL CHECKS PASSED! (3 divergent sequence families x 64 binary prefixes, limsup=inf/liminf=2 check, 664 UP words up to |x|,|y|<=6.)
AST AUDIT PASSED: zero floats, zero divisions in verify.py.
ALL INDEPENDENT AUDIT CHECKS PASSED.
```

---

## 4. Prior-Art Notes & Flags for Gate 3 (`watch-3`)

1. **Recent authoritative confirmation that the problem remained open:** Pascal Bergsträßer, Moses Ganardi, Anthony W. Lin, and Georg Zetzsche, *"Ramsey Quantifiers in Linear Arithmetics"* (POPL 2024, `arXiv:2311.04031v1`, p. 3) explicitly state:
   > *"In fact, the common extension of LIRA and automatic structures are the so-called $\omega$-automatic structures, for which eliminability of Ramsey quantifiers is a long-standing open problem [Kuske 2010]."*
2. **Important near-miss / erroneous citation inspected directly:** Faried Abu Zaid, Erich Grädel, and Frederic Reinhardt, *"Advice Automatic Structures and Uniformly Automatic Classes"* (CSL 2017, `LIPIcs.CSL.2017.35`, p. 35:6) contain the single passing sentence:
   > *"The Ramsey quantifier is not regularity preserving anymore for $\omega$-automatic structures [17]."*
   where `[17]` is Kuske STACS 2010. Direct inspection of both `LIPIcs.CSL.2017.35.pdf` and `LIPIcs.STACS.2010.2483.pdf` confirms that CSL 2017 gives **no proof** and **miscites** Kuske 2010 (conflating Theorem 3.13 on non-existence of regular uncountable homogeneous sets with the Ramsey-quantifier regularity question, which Kuske explicitly left open on p. 548).
3. **Citation coverage flag for Gate 3:** OpenAlex reports `cited_by_count: 10` for `doi:10.4230/LIPIcs.STACS.2010.2483` (versus 4 listed in `TARGET.md` via `OCv2`; both OpenAlex search and Semantic Scholar returned HTTP 429 during this audit, so queries were halted immediately per protocol). At Gate 3, `watch-3` should specifically check all 10 citing works (including Kuske's 2011 survey *"(Un)countable and (non)effective versions of Ramsey's theorem"*, Contemp. Math. 558, pp. 467–487, and any 2024–2026 preprints/repositories) to confirm no independent proof appeared elsewhere.

---

## 5. Final Verdict

**`PASS`** — Exact match to the primary source (`LIPIcs.STACS.2010.2483`, p. 548, second open question), mathematically complete and airtight counterexample covering all infinite cardinalities $\kappa \in \{\aleph_0, \aleph_1, 2^{\aleph_0}\}$ (and cliques via Corollary 2), independently verified universally over all $\omega$-words. Ready for Gate 3 novelty check by `watch-3`.
