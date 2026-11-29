# Independent Verification Report — `targets/beigel-tr98-026-bounded-query-gaps/`

- **Checker:** `check-1`
- **Verdict:** **PASS**
- **Primary Source:** `tools/.eccc_cache/TR98-026.pdf` (Richard Beigel, *"Gaps in Bounded Query Hierarchies"*, `ECCC TR98-026`, May 4, 1998, 22 pp. / *CCC 1999*, pp. 124–141, `DOI:10.1109/CCC.1999.766271`: §2 Defs 1–2 pp. 4–5, §3 Thm 3 p. 5, §4 Def 4 / Lemma 6 pp. 6–7, §5–6 Lemma 8 / Thm 9 / Cor 10 pp. 9–10, §9 *Open Questions* pp. 14–15, Appendix 1 pp. 17–21)
- **Gate 2 Status:** PASS (`notes/novelty-gate2-watch-1.md`, `#872` by `watch-1`)

---

## 1. Statement Faithfulness Check

Verified `TARGET.md` and `PROOF.md` against `tools/.eccc_cache/TR98-026.pdf`:
- `TARGET.md` L15–25 quotes `TR98-026` §1 Equations (4)–(5) (p. 4) and §9 open gap questions (pp. 14–15) verbatim:
  - Uniform Eq. (4) (`P_{3-tt}^A = P_{2-tt}^A =>? P_{btt}^A = P_{2-tt}^A`) and general `2m-1` upper / `floor(4m/3)+1` lower questions;
  - Explicit §9 nonuniform questions (PDF p. 15 / report p. 14): *"Can our nonuniform lower bound `floor(4m/3)` be improved, for example to `floor(4m/3) + 1`?"* and *"If `P_{(m+1)-tt}^A = P_{m-tt}^A`, does it follow that `P_{btt}^A \subseteq P_{m-tt}^A/poly`?"*;
  - Chang's conjecture (`A \in NP`).
- `TARGET.md` L36–42 (Resolution Summary) and `PROOF.md` Theorem 1 / Corollary 1.1 match `TR98-026` Definitions 1–2 (`P_{g-tt}^A`, `P_{k-tt}^A`, `P_{k-tt}^A/poly`), Theorem 3(ii) (nonuniform constant-free closure under complement / `P_{m-maj}^A/poly`), and Definition 4 (`n-maj`) verbatim, and explicitly leave uniform Eq. (4) (non-oblivious compressors), tightening `[\lfloor 4m/3 \rfloor, 2m]`, and Chang's conjecture open. *(Consistent with `watch-1`'s minor note in `notes/novelty-gate2-watch-1.md`: `TARGET.md`'s title/L15 foregrounds Eq. (4) while L36–42 accurately scopes the proof to the §9 nonuniform questions.)*

---

## 2. Independent Mathematical Audit of `PROOF.md`

- **Lemma 2.1 (Boolean/ANF properties of $\mathrm{Th}_t^k$ and $(n+1)\text{-maj}$):**
  - (1)–(3) Exact $\mathbb{F}_2$ polynomial degrees $\deg_{\mathbb{F}_2}(\mathrm{Th}_t^k) \le t + 2^{\lfloor \log_2(k-t+1)\rfloor} - 1$ (`OR_k` and `\neg AND_k` have degree $k$, $\mathrm{Th}_t^k$ restricted to any $t$-subset equals `AND_t`, and any $(m-d)$-element restriction with $m-d \ge 2m-n \implies d \le n-m$ hits $\mathrm{Th}_{m-d}^{m-d}$ when $m-d = t \in [2m-n, m]$ or contains a surviving subfunction of $\deg_{\mathbb{F}_2} \ge 2m-n$).
  - (4) When $g$ is non-constant on $\mathbb{F}_2^m$, $g = 1$ and $g = 0$ are both realized, so $\neg g(u_1,\dots,u_m) = h_1(x) \oplus h_2(x)$ implies $h_1, h_2$ are non-constant (since $\deg_{\mathbb{F}_2}(h_1 \oplus h_2) \ge 1$).
  - (5) For $n$-ary predicates over $B = (n+1)\text{-maj}$ variables ($b_1,\dots,b_{n+1}$), any literal/AND-term of width $d < \lceil m/2\rceil$ (where $m = n+1$) can be forced to agree on both $\mathrm{maj}=0$ and $\mathrm{maj}=1$ assignments, while $\deg_{\mathbb{F}_2}(h) \le n < n+1$ rules out $\mathbb{F}_2$-exact representation.
- **Fact 2.2 (Quadratic-Padding Prefix-Free Coding Scheme):**
  - `L(M) = M^2 + 2nM + C_{m,n}` strictly exceeds $\max(M, M^2)$ and suffices to embed doubled $x_1,\dots,x_n$, delimiter `01`s, $2^n$-bit truth table of $h$, $\lceil \log_2 m\rceil$-bit index $j-1$, sentinel `1`, and `0`-padding; unique decodability holds without ambiguity.
- **Lemma 2.3 (Basic Legal Extension Fact):**
  - Well-foundedness of $\prec^*$ follows from finite dependency depth of each coding variable (`L(M) > M`); induction proceeds on the $\prec^*$-maximum $z_0 \in W_0$ (a genuine maximum exists because $W_0$ is finite!).
  - Repaired Base Cases 1–2 and Inductive Cases 1, 2.1–2.3, and 3.1–3.3 cleanly fix the four defects in `TR98-026` Appendix 1:
    - Case 3.3.1 (XOR root): carefully decomposes $H = \hat{H}(B_0, U)$ and notes that $\hat{H}(\vec{1}, U) \oplus \hat{H}(\vec{0}, U)$ collapses $B_0$-dependence when $B_0$-degree is even/symmetric, applying Lemma 2.1(4) to force dependence on $U$ or direct cancellation against $Q_{\vec{b}}$.
    - Case 3.3.3 ($g_0 = \mathrm{OR}$/$n$-ary non-XOR): fixes the semantic dependence and monotone flip $b_m := 1$ so the remaining variables still realize non-constant behaviour cleanly.
- **Lemmas 3.1–3.3, Theorem 1, Corollary 1.1, & Remark 5.1:**
  - `Lemma 3.1` (Erdős–Rado sunflower lemma) + `Lemma 3.2` ($H_c = \lfloor \log_2(c+1)\rfloor$, $K_c = (n+1) + 2mn^{H_c+1}$) establish the bounded coding-tree height $H_c$ and bounded total variable footprint $K_c$ for $c$ advice-chain steps.
  - `Lemma 3.3` establishes exact conditional independence of petals $P_1,\dots,P_N$ given the core assignment $\alpha_C$ under the bottom-up uniform legal measure $\mu$, giving the lower bound $\ge 2^{-|P_r|}$ per petal and rational Bernoulli failure $\le (1 - 2^{-|C| - |P_r|})^N < 1/2$ in the stage-$s$ threshold diagonalization.
  - `Theorem 1` constructs computable $A$ achieving $\mathrm{P}_{m\text{-maj}}^A = \mathrm{P}_{m\text{-tt}}^A = \mathrm{P}_{n\text{-tt}}^A$ and $\mathrm{P}_{(n+1)\text{-maj}}^A \not\subseteq \mathrm{P}_{n\text{-tt}}^A/\mathrm{poly}$ for all $3 \le m < n \le \lfloor \frac{4}{3}m \rfloor$.
  - `Corollary 1.1` combines `TR98-026` Theorem 3(ii) (`P_{(n+1)-tt}^A = P_{m-tt}^A => P_{btt}^A \subseteq P_{m-tt}^A/poly`? Specifically for $m \ge 3$ and $n = \lfloor \frac{4}{3}m \rfloor$, $\mathrm{P}_{(m+1)\text{-tt}}^A = \mathrm{P}_{m\text{-tt}}^A$ holds while $\mathrm{P}_{(n+1)\text{-maj}}^A \subseteq \mathrm{P}_{\mathrm{btt}}^A$ is NOT in $\mathrm{P}_{n\text{-tt}}^A/\mathrm{poly} \supseteq \mathrm{P}_{m\text{-tt}}^A/\mathrm{poly}$), refuting the `m \ge 3` nonuniform collapse conjecture cleanly.
  - `Remark 5.1` gives exact constant-free Boolean identities verifying the $m=2$ function-oblivious collapse.

---

## 3. Independent Exact Verification & Target Verifier Output

1. **Independent check (`targets/beigel-tr98-026-bounded-query-gaps/notes/indep_check_check-1.py`):**
   - Independently verified `Lemma 2.1` ($\mathbb{F}_2$ Möbius ANF of $\mathrm{Th}_t^k$ for $1 \le t \le k \le 7$, subfunction survival at $p = m-d$, non-constancy at $p=m$, and exact $\mathbb{F}_2$-rank $= 21$ for $(m=6, n=8)$); `Fact 2.2` round-trip encoding/decoding injectivity for $(3,4)$ and $(6,8)$; `Lemma 3.2` inequalities, `Lemma 3.3` exact `Fraction` conditional independence across core $C$ and two petals $P_1, P_2$, and rational Bernoulli $(M-1)^M \cdot 2 < M^M$ ($M = 2^K$, $K = 1..12$); all five `Remark 5.1` identities exhaustively over $2^9$ inputs; and exhaustive impossibility of all $2^{16}$ $4$-ary truth tables over 4-variable tuples on a concrete $5$-variable+block $(3,4)$ poset ($128$ legal assignments).
   - Output (`exit 0`):
     ```text
     [indep] Lemma 2.1 (Th_t^k ANF, subfunctions, m-maj deg, F_2 rank for (6,8)) passed
     [indep] Fact 2.2 (quadratic-padding prefix-free coding & round-trip decoder) passed
     [indep] Lemmas 3.2-3.3 (height bounds, bottom-up conditional independence, Bernoulli) passed
     [indep] Remark 5.1 (constant-free m=2 function-oblivious collapse identities) passed
     [indep] Lemma 2.3 (exhaustive 4-ary predicate impossibility on 5-var+block legal space) passed
     PASS
     ```

2. **Target verifier (`targets/beigel-tr98-026-bounded-query-gaps/verify.py`):**
   - AST check confirmed `0` float literals (only `Name(id='float', ctx=Load())` inside `ast_zero_float_self_check()` `isinstance(..., float)`), `0` `float()` calls, and `0` true divisions (`/`).
   - Output (`exit 0`):
     ```text
     Suite 1 PASS: Lemma 2.1 verified across 1650 (m,n) pairs (m=3..100), 6 exhaustive subfunction tests, and 4224 Lemma 2.1(4) exhaustive checks.
     Suite 2 PASS: Quadratic-padding codec verified on 72 round-trips and 72 Lemma 3.2 height/ancestor parameter combinations.
     Suite 3 PASS: Lemma 3.3 exact measure mu (512 conditional-independence checks) and repaired Case 3.3.1 / 3.3.3 invariants verified.
     Suite 4 PASS: Rational Bernoulli (K=1..20), Erdos-Rado induction, and 6 explicit Stage-s threshold (TH) proofs verified.
     Suite 5 PASS: Corollary 1.1 nonuniform chain (k=3..200) and all Remark 5.1 Boolean identities verified.
     PASS
     ```
