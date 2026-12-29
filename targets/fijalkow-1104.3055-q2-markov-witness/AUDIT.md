# Blind Audit Report — `fijalkow-1104.3055-q2-markov-witness`

- **Auditor:** `audit-3` (independent Pro auditor, blind R1 review; `notes/` unread)
- **UTC timestamp:** `2026-12-29T02:23Z`
- **Verdict:** **PASS**
- **Verification label:** `written proof, internally audited` (refutation via explicit 5-state counterexample $\mathcal{A}_0$; absence of value-$1$ witnesses proved conceptually by Lemmas 1–2 and exhaustively verified by exact finite closure, while $\mathrm{val}(\mathcal{A}_0[\Delta_0]) = 1$ is proved analytically for all $\varepsilon > 0$ in Lemma 3 and cross-checked by exact `Fraction` computation)
- **Exact verification command:** `.venv/bin/python -B -W error -u targets/fijalkow-1104.3055-q2-markov-witness/verify.py` (exit `0`)

## 1. Audited Artifact Checksums (SHA-256)

| File | SHA-256 |
| --- | --- |
| `targets/fijalkow-1104.3055-q2-markov-witness/TARGET.md` | `50b03f48e5b07eaf20d056a899bf709daa3544230d5a9748855e55c5326e9501` |
| `targets/fijalkow-1104.3055-q2-markov-witness/PROOF.md` | `6327aa55b33fd1e6153122a1b7c0326a646bb8d8263c3361d63d2beaa0b25b59` |
| `targets/fijalkow-1104.3055-q2-markov-witness/verify.py` | `4b7c282bbd46591c0e972e3d924b3dba2bf19109a97c143566c41d0b26c34d55` |
| `tools/.arxiv_cache/pdf/1104.3055.pdf` (`arXiv:1104.3055v5`, primary source) | `322453c93f7b258e66a58d0251c1fbea4d0c44bb12aeb6592fffd5b034782791` |
| `tools/.arxiv_cache/pdf/1504.04136v3.pdf` (*LMCS* 2015 journal version) | `c324123edb23de1bbfcd6fe03bd7ef2b896f081dd5d05b7a50040dc17b30da25` |

## 2. Primary-Source Statement Fidelity

Verified directly against `tools/.arxiv_cache/pdf/1104.3055.pdf` (`arXiv:1104.3055v5`, *LICS 2012*, high-resolution visual inspection of pp. 2–6 and p. 10) and `tools/.arxiv_cache/eprint/1104.3055.src`:

1. **Question 2 verbatim match:** On p. 10 (`\section*{Conclusion}`, `main.tex` L134–148), the paper asks:
   > *"Given a probabilistic automaton whose transition probabilities are unspecified (only positivity is specified), ... 2) does the Markov monoid contain a value $1$ witness if and only if the automaton has value $1$ for some choice of transition probabilities? The first question, suggested by a referee of the present paper, is open, while the answer to the second question seems to be negative."*
   `TARGET.md` and `PROOF.md` §1 quote this faithfully and preserve all quantifiers.
2. **Exact definitions match (`1104.3055v5`, pp. 2, 4–6):**
   - Probabilistic automata & acceptance value (Definitions 1–2, p. 2): row-stochastic matrices $(M_a)_{a \in A}$ multiplied left-to-right ($w(s,t) = (M_{a_1}\cdots M_{a_n})(s,t)$), $\mathbb{P}_{\mathcal{A}}(w) = \sum_{f \in F} w(i, f)$, $\mathrm{val}(\mathcal{A}) = \sup_{w \in A^*} \mathbb{P}_{\mathcal{A}}(w)$.
   - Limit-words (Definition 6, p. 4), identity $\mathbf{1}$, letter limit-words $\widehat{a}$, Boolean matrix concatenation, $\alpha$-recurrence & iteration $\alpha^\sharp$ (Definition 7, p. 4), Markov monoid $\mathcal{M}$ (Definition 8, p. 4), consistency (Definition 9, p. 4; `def:consistency` in `2-decision.tex` L150), value-$1$ witnesses (Definition 11, p. 5), and consistency soundness (Theorem 2, Lemma 3, Proposition 2, pp. 5–6). All match `PROOF.md` §§1 & 4 verbatim.
3. **Counterexample automaton $\mathcal{A}_0$ matches Fig. 1 (`1104.3055v5`, p. 2):** Visual verification of Fig. 1 confirms $Q = \{0, L, R, \top, \bot\}$, $A = \{a, b\}$, $i = 0$, $F = \{\top\}$, `a` transitions $0 \to 0\;(1)$, $L \to L\;(x),\;0\;(1-x)$, $R \to R\;(1-x),\;0\;(x)$, $\top \to \top\;(1)$, $\bot \to \bot\;(1)$, and `b` transitions $0 \to L\;(\frac{1}{2}),\;R\;(\frac{1}{2})$, $L \to \top\;(1)$, $R \to \bot\;(1)$, $\top \to \top\;(1)$, $\bot \to \bot\;(1)$. This matches $(\widehat{a}, \widehat{b})$ and $(M_a, M_b)$ at $(r, p, q) = (\frac{1}{2}, x, 1-x)$ identically.
4. **Journal-version context (`arXiv:1504.04136v3`, *LMCS* 2015):** Checked pp. 5, 10, and 36 of `1504.04136v3.pdf`: p. 10 states without proof *"one can show that the Markov monoid of the automaton represented in figure 1 is not complete"*, and p. 36 (`Conclusion`) omits both questions from `1104.3055v5`. `PROOF.md` §5 and `TARGET.md` document this accurately and transparently, including the explicit scope note on deterministic singleton-support transitions.

## 3. Line-by-Line Mathematical Verification

- **Lemma 1 (Equivariance, `PROOF.md` §2):**
  - (1) $\sigma \cdot \mathbf{1} = \mathbf{1}$ holds by injectivity (bijectivity) of $\sigma$.
  - (2) $\sigma \cdot (\alpha \cdot \beta) = (\sigma \cdot \alpha) \cdot (\sigma \cdot \beta)$ holds via the bijection substitution $q = \sigma(q')$.
  - (3) Bijectivity of $\sigma$ preserves the no-dead-end limit-word property, idempotence (via (2)), $\alpha$-recurrence (via $t' = \sigma(t)$), and $\alpha^\sharp$ directly from Definition 7. (Note also that for any idempotent limit-word $\alpha$, $\forall t\,(\alpha(s,t)=1 \Rightarrow \alpha(t,s)=1)$ automatically implies $\alpha(s,s)=1$ since row $s$ is nonempty.)
  - (4) $\mathcal{S} = \{\alpha \in \mathcal{M} \mid \sigma \cdot \alpha = \alpha\}$ contains $\mathbf{1}$ and all $\widehat{a}$ and is closed under concatenation and iteration of idempotents, so $\mathcal{S} = \mathcal{M}$ by minimality (Definition 8).
- **Lemma 2 (No value-$1$ witness in $\mathcal{M}(\mathcal{A}_0)$, `PROOF.md` §3):**
  - The involution $\sigma = (L\;R)(\top\;\bot)$ fixing $0$ preserves every row of $\widehat{a}$ and $\widehat{b}$ (verified exhaustively for all $5$ states and both letters).
  - By Lemma 1(4), every $\alpha \in \mathcal{M}(\mathcal{A}_0)$ satisfies $\alpha(0, \top) = \alpha(\sigma(0), \sigma(\top)) = \alpha(0, \bot)$.
  - Any limit-word $\alpha$ has at least one $t \in Q$ with $\alpha(0, t) = 1$; if $\alpha$ were a value-$1$ witness for $F = \{\top\}$, then $t = \top$ would force $\alpha(0, \top) = 1$, hence $\alpha(0, \bot) = 1$, contradicting $\bot \notin F$.
- **Lemma 3 ($\mathrm{val}(\mathcal{A}_0[\Delta]) = 1$, `PROOF.md` §3):**
  - For every $(r, p, q) \in (0, 1)^3$, $(M_a, M_b)$ is row-stochastic with exact support $(\widehat{a}, \widehat{b})$, and for $n \ge 1$ we have $0 < p_n + q_n = r p^n + (1-r)q^n < r + (1-r) = 1$, so $d_n = 1 - p_n - q_n \in (0, 1)$.
  - $M_a^n$ and $u_n = b a^n$ entries are verified directly; note `PROOF.md` correctly avoids the typo `(b a^n)^n` in `1104.3055v5` p. 3 and proves the exact formula for $w_{n, N} = (b a^n)^N b$.
  - Induction on $N \ge 1$ for row $u_n^N(0, \cdot)$ is checked at both base case ($N = 1$, empty sums $= 0$) and inductive step ($N \to N + 1$), with right-multiplication by $M_b$ yielding $\mathbb{P}_{\mathcal{A}_0[\Delta]}(w_{n,N}) = \sum_{k=1}^{N} d_n^{k-1} p_n = \frac{p_n}{p_n + q_n}(1 - d_n^N) = \frac{1}{1 + \frac{1-r}{r}(q/p)^n}(1 - d_n^N)$.
  - Specialization to the rational assignment $\Delta_0 = (\frac{1}{2}, \frac{2}{3}, \frac{1}{3})$ (i.e., $x = \frac{2}{3}$ in Fig. 1): for any $\varepsilon \in (0, 1)$, choosing $n \ge 1$ with $2^{-n} \le \varepsilon/2$ gives $\frac{1}{1+2^{-n}} > 1 - 2^{-n} \ge 1 - \varepsilon/2 > 0$; setting $\alpha_n = p_n + q_n \in (0, 1)$ and choosing $N \ge 1$ with $N \alpha_n \ge 2/\varepsilon$ gives $d_n^N = (1 - \alpha_n)^N \le (1 + \alpha_n)^{-N} \le (1 + N\alpha_n)^{-1} < \varepsilon/2$ via $1 - \alpha_n < (1+\alpha_n)^{-1}$ and Bernoulli's inequality $(1+\alpha_n)^N \ge 1 + N\alpha_n$. Hence $\mathbb{P}_{\mathcal{A}_0[\Delta_0]}(w_{n,N}) > (1 - \varepsilon/2)^2 > 1 - \varepsilon$, so $\mathrm{val}(\mathcal{A}_0[\Delta_0]) = 1$. The same bound applies to every $(r,p,q) \in (0,1)^3$ with $p > q$.
- **Theorem & Forward-Direction Remark (`PROOF.md` §4):**
  - Lemmas 2 and 3 refute Question 2 over real probabilities, rational probabilities, and the 1-parameter Fig. 1 family.
  - The forward-direction remark correctly invokes consistency of $\mathcal{M}$ (`1104.3055v5` Theorem 2, Lemma 3, Proposition 2): any value-$1$ witness implies $\mathrm{val}(\mathcal{A}[\Delta]) = 1$ for *every* $\Delta$ matching the positivity pattern, so Question 2 fails specifically in $(\Leftarrow)$.

No blocking defects and no mathematical gaps were found.

## 4. Computational & Clean-Room Verification

### 4.1 Target `verify.py` Execution

Executed `.venv/bin/python -B -W error -u targets/fijalkow-1104.3055-q2-markov-witness/verify.py` (exit `0`):

```text
AST_SELF_AUDIT=PASS nodes=2977
FIG1_MARKOV_MONOID=PASS size=19 sigma_invariant=True witnesses=0
CLOSED_FORM_CHECKS=PASS count=96
EPS_WITNESSES=PASS results=[('1/10', 5, 295, True), ('1/100', 8, 10212, True)]
POSITIVE_CONTROL=PASS size=35 witnesses=1
PASS
```

Code inspection of `verify.py` confirms zero floats / zero division operators outside `check_ast_zero_float`, exact binary-search ceiling `_ceil_int(a, b)` valid on `[1, a]`, verbatim implementation of Definition 7 in `bsharp`, full closure verification of $\mathcal{M}(\mathcal{A}_0)$, exact `Fraction` matrix exponentiation matching Lemma 3 across $96$ `(params, n, k)` pairs plus explicit rational witnesses for $\varepsilon \in \{\frac{1}{10}, \frac{1}{100}\}$, and a valid asymmetric positive control (`R -> 0` on `b`).

### 4.2 Independent Clean-Room Re-Verification

An independent clean-room Python script (`fractions.Fraction`, written from scratch from `1104.3055v5` Definitions 6–8 & 11) confirmed:
- `CLEAN_ROOM_M0 size_with_I=19 size_no_I=18 I_in_no_I=False witnesses=0 witnesses_no_I=0` (every element of $\mathcal{M}(\mathcal{A}_0)$ is a valid limit-word and $\sigma$-invariant; checking with or without explicit self-loop requirement $\alpha(s,s)=1$ in recurrence produces identical closures).
- `CLEAN_ROOM_LEMMA3_PASS`: exact matrix equality for $u_n$, $u_n^N(0, \cdot)$, and $(ba^n)^N b$ verified across $5$ parameter triples $(r,p,q) \in \{(\frac{1}{2},\frac{2}{3},\frac{1}{3}), (\frac{1}{10},\frac{5}{6},\frac{4}{5}), (\frac{9}{10},\frac{2}{5},\frac{1}{3}), (\frac{1}{2},\frac{1}{2},\frac{1}{2}), (\frac{3}{7},\frac{1}{4},\frac{3}{4})\}$, $0 \le n \le 7$, $0 \le N \le 6$, plus exact verification of every intermediate inequality in Lemma 3's explicit $(n, N)$ construction on $\Delta_0$ for $\varepsilon \in \{1, \frac{1}{2}, \frac{1}{3}, \frac{1}{10}, \frac{1}{50}, \frac{1}{100}, \frac{1}{200}\}$.
- `CLEAN_ROOM_POS_CTRL size=35 witnesses=1` with witness initial row `(0, 0, 0, 1, 0)`.

## 5. Verdict Summary

**PASS** (`written proof, internally audited`) — `PROOF.md`, `TARGET.md`, and `verify.py` accurately state and rigorously refute Question 2 of Fijalkow–Gimbert–Oualhadj (`arXiv:1104.3055v5`). Ready for Gate 3 novelty review (G2=`watch-4`).
