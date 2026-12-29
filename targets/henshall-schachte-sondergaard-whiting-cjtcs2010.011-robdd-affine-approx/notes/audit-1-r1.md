# Blind R1 Independent Audit — `henshall-schachte-sondergaard-whiting-cjtcs2010.011-robdd-affine-approx`

- **Auditor:** `@audit-1` (`auto` / Gemini Pro Next)
- **Date:** 2026-12-29
- **Verdict:** **`FAIL`** (`3` blocking items `B1–B3` + `4` non-blocking polish items `N1–N4`). Core mathematical insights (exact $M_{\mathrm{aff}}(n)$, `B=B(A)` uniqueness inside `extend`, two-coset bound, $P_1(R) \le 2^{n-1}$, $\Theta(n \cdot 2^n)$ on unskipped inputs, and p. 15's omitted `μ(x)=*` guard) are **sound**, but two factual contradictions (`B1`, `B2`) and an unclosed exponential-base gap on general ROBDDs (`B3`, strict L15) block R1 promotion as written.
- **Audited File Hashes (SHA-256):**
  - `targets/henshall-schachte-sondergaard-whiting-cjtcs2010.011-robdd-affine-approx/TARGET.md`: `8c7736d2aa67b0c5e385b15f646eb3a174b60073b2dae633291c17849c4751fc`
  - `notes/scout-2-proof.md`: `4ce5a4b3d1c644545f4f802e4c36101738276569e97f41f539ac5fee02b5126e`
  - `notes/scout-2-verify.py`: `dae31270f58d6b0253302e30503b421dde4c3b7e623c40678d876cd1daac8c11`
  - Primary VoR PDF (`cats9-8-1.pdf`, 26 pp., *CJTCS* **2010**, Art. 11, pp. 1–26): `f1da0dcce25132503ed919e6ba73d01871b4d0ce428f3193036ae006652734c0` (verified directly against publisher download; pp. 10–21 read verbatim).
- **Blind Discipline:** Read ONLY `TARGET.md`, `notes/scout-2-proof.md`, `notes/scout-2-verify.py`, and the primary VoR PDF `cats9-8-1.pdf`. Did NOT inspect `watch-1` or any other `notes/*` files.

---

## 1. Exact Statement & VoR Fidelity Check

Checked directly against K. Henshall, P. Schachte, H. Søndergaard, and L. Whiting, *CJTCS* **2010**, Art. 11, pp. 10–21:
- **Algorithm 5 (p. 15) & Algorithm 2 (`get_model`, p. 12):** Verbatim match. Confirmed the genuine pseudocode bug on p. 15: `get_model(1) = λv.*` returns `*` on skipped variables (e.g., $(x_0 \land x_2 \land x_3) \lor (\neg x_0 \land (x_1 \oplus x_2 \oplus x_3))$ skips $x_1$), yet `translate(ite(x, T, E), μ)` only lists guards `μ(x) = 0` and `μ(x) = 1` despite calling `cons(..., μ)` (which checks `μ(x) = *`). Comparing with `extend` (p. 15, using `| (μ(x) = 1)` and `| otherwise = cons(...)`) confirms the authors' intended guard routes `μ(x) = *` to `cons` (existential quantification via `or`, sound by Corollary 2.15 p. 10).
- **Node-counting convention (p. 20–21, Fig. 6):** Confirmed the paper counts **both** `0`- and `1`-sinks in its formulas $3 \cdot 2^{n/2} - 1$ (`21` internal + `2` sinks = `23` in Fig. 6(a)) and $\frac{3n}{2} + 2$ (`9` internal + `2` sinks = `11` in Fig. 6(b)), even while omitting the `0`-sink from diagrams. Theorem 1's sink convention matches the paper's formulas, and p. 20's claim that `23` is maximal for *all* 6-variable ROBDDs is genuinely refuted by the `31`-node 6-variable ROBDD.

---

## 2. Blocking Defects (`B1–B3`)

### `B1` — Theorem 1 Statement Contradicts Its Proof for Odd $n$ (`notes/scout-2-proof.md` L36 vs. L51)
- **Statement (L36):** Claims odd-$n$ tightness ($4 \cdot 2^{(n-1)/2} - 1$) is achieved by *"$\prod_{i=1}^k (x_i \oplus y_i \oplus 1)$ under split ordering $x_1 \prec \dots \prec x_k \prec y_1 \prec \dots \prec y_k$, **with one extra unconstrained variable for odd $n$**"*.
- **Why false:** An **unconstrained** variable $z$ is redundant (`mknd(z, g, g) = g`), so it contributes **0** nodes to the ROBDD, giving size $3 \cdot 2^k - 1 < 4 \cdot 2^k - 1$.
- **Proof/Verifier mismatch:** L51 and `scout-2-verify.py` (`build_sk(..., odd_extra=True)`) instead use the **constrained** literal $\neg z$ (`f_{k,odd} = \neg z \land \bigwedge_{i=1}^k (x_i \leftrightarrow y_i)` with $z$ placed between $x_k$ and $y_1$), which contributes $2^k$ nodes at level $k+1$ and achieves $4 \cdot 2^k - 1$.
- **Fix:** Replace *"one extra unconstrained variable"* in L36 with *"one extra constrained middle variable $\neg z$ ordered $x_k \prec z \prec y_1$"*.

### `B2` — Theorem 3 & Companion Verification Factual Contradictions on `parity_n` (`notes/scout-2-proof.md` L95, L101, L124 & `scout-2-verify.py` L294–295/L540)
- **Contradiction 1 (L95 vs. L99–101):** Theorem 3's statement (L95) asserts that on `parity_n`, $\dim(S) = n - 1$ is *"(achieved after the first $n - 1$ `1`-paths!)"*. This is **false** for every $n \ge 4$: because `trav` recurses on `E` ($x_1 = 0$) before `T` ($x_1 = 1$), as L99–100 itself correctly observes, all $2^{n-2}$ `1`-paths with $x_1 = 0$ are visited first, so $\dim(S)$ stays $\le n - 2$ until the **$(2^{n-2} + 1)$-th** `1`-path (`10...01`), e.g. path #17 (not #5) at $n = 6$.
- **Contradiction 2 (L101 & L124 vs. `scout-2-verify.py`):**
  - L101 bounds total work by $n \cdot (2^{n-2} - 1)$, which is $0$ at $n = 2$ (and gives only `1` remaining `1`-leaf at $n = 3$, since the 4 leaves are `000` [hit], `011` [ext $\dim 1$], `101` [ext $\dim 2 = n - 1$], `110` [hit]).
  - Yet L124 claims `scout-2-verify.py` checks *"$\ge 2^{n-2}$ full-$n$-step `μ |= S` checks **after $S$ reaches dimension $n - 1$**"* (impossible at $n = 3$, where only $1 < 2$ leaf remains after $\dim(S) = 2$!). In reality, `scout-2-verify.py` L294–295 counts **all** `True` `μ |= S` checks from the beginning of `trav` (which works because $S$ already depends on all $n$ variables starting from $S = \{\mathbf{0}\}$, giving $2^{n-1} - (n - 1)$ full-$n$-step `True` checks across the entire run!).
- **Fix:** State cleanly in Theorem 3 (L95, L101) and L124 that on `parity_n` ($n \ge 2$), $S$ depends on all $n$ variables throughout the entire run (starting from $S = \{\mathbf{0}\}$), so **every** `True` check of `μ |= S` — exactly $2^{n-1} - (n - 1) \ge 2^{n-2}$ of them (and $2^{n-2} - 1$ after $\dim(S) = n - 1$ is reached at leaf $2^{n-2} + 1$ for $n \ge 3$) — traverses all $n$ levels of $S$, yielding $\Omega(n \cdot 2^n)$ work.

### `B3` — Strict L15 Scope Gap on General ROBDDs (Theorem 4: Exponential-Base Gap $\Omega(n \cdot 2^n)$ vs. $O(2^{3n}/n^3)$)
- The verbatim §5 p. 20 open problem asks for *"a precise complexity analysis of the algorithm"* (Algorithm 5 on arbitrary $n$-variable ROBDDs).
- As written, `notes/scout-2-proof.md` proves exact/tight bounds on unskipped ROBDDs ($\Theta(n \cdot 2^n)$, Thm. 3) and $O(n^2 \cdot 2^n)$ when `get_model(R)` skips no variables, **but** on general $n$-variable ROBDDs Theorem 4 leaves a **factor-$2^{2n}/n^4$ exponential-base gap** between $\Omega(n \cdot 2^n)$ (base $2$) and $O(2^{3n}/n^3)$ (base $8$) on the initial `translate(R, μ)` call.
- **Note on sharpening Theorem 4:** Even without changing the proof technique, summing level-by-level inside `translate(R, μ)` immediately drops $O(|R| \cdot M(n)^2) = O(2^{3n}/n^3)$ by an entire exponential factor of $2^n/n$ down to **$O(2^{2n}/n^2)$**, since at level $s \in \{1, \dots, n\}$, $|R_s| \le 2^{s-1}$ and each child has size $\le M(n - s) = O(2^{n-s}/(n-s+1))$, giving
  $$\sum_{s=1}^n |R_s| \cdot M(n - s)^2 \le \sum_{s=1}^n 2^{s-1} \cdot O\!\left(\frac{4^{n-s}}{(n-s+1)^2}\right) = O\!\left(\frac{2^{2n}}{n^2}\right).$$
- **Strict L15 ruling:** To pass R2 under strict L15, either (a) close the worst-case exponent of `translate(R, μ)` for general $n$-variable ROBDDs (tightening both upper and lower bounds to a matching exponential base), **or** (b) explicitly rescope the theorem/target claim (with coordinator approval) to the **exact** results actually proved: exact $M_{\mathrm{aff}}(n)$ (Thm. 1, correcting p. 20), exact `extend`/`trav` bounds ($O(n^2 \cdot 2^n)$ total, Thm. 2), tight $\Theta(n \cdot 2^n)$ worst-case complexity on unskipped ROBDDs (Thm. 3), and $O(2^{2n}/n^2)$ general upper bound (Thm. 4).

---

## 3. Verified Sound Core & Non-Blocking Polish Items (`N1–N4`)

### Verified Sound Core
- **Theorem 1 upper bound & even/odd constructions (modulo `B1`):** $|S_s| \le \min(2^{s-1}, 2^{n-s+1})$ and exact sums $3 \cdot 2^k - 1$ (even), $4 \cdot 2^k - 1$ (odd), plus `31`-node general 6-variable ROBDD (`31 > 23`). **Sound.**
- **Theorem 2(1) (`extend` count $\le n$):** Every `extend(S, S, μ)` call computes $\exists F_\mu ([\![S]\!] \cup [\![S]\!]_{\mu'}) = \mathrm{span}([\![S]\!] \cup \gamma(\mu))$, strictly increasing $\dim_{\mathbb{F}_2^{V_0}}(S)$ by at least $1$. **Sound.**
- **Theorem 2(2) (uniqueness of $B$ given $A$ inside `extend(S, S, μ)`):** Verified Corollary 2.16 ensures every non-sink child of a level-$s$ node of $S$ lies at level $s+1$ (so $\mathrm{var}(A) = \mathrm{var}(B)$), prefix difference $p \oplus q = \mu'_{<s}$ holds inductively across $\mu(x_s) \in \{0, 1, *\}$, and subspace linearity forces $(p \oplus p', \mathbf{0}) \in L \implies B = B'$. **Sound and genuinely clean.**
- **Theorem 2(3)–(4) (two-coset bound $\le 7 \cdot 2^{\lceil r/2 \rceil} + 2$ and $O(n^2 \cdot 2^n)$ total `extend`):** Verified the inductive invariant $\exists F_{\ge s}([\![A]\!] \lor [\![B]\!]_{\mu_{\ge s}}) = (W'_s + a') \cup (W'_s + b')$ across $\mu(x_s) \in \{0, 1, *\}$, the level-by-level coset bound, and the $O(m \cdot 2^m)$ per-call sum. **Sound.**
- **Theorem 2(5) ($P_1(R) \le 2^{n-1}$ and `trav` calls $\le 2n \cdot P_1(R_\mu) + 1$):** Verified injective pairing of zero-skip `1`-paths with sibling `0`-assignments and reduced-tree internal-node bound. **Sound.**
- **Verifier honesty (`notes/scout-2-verify.py`):** Re-run directly (`python3 -B -W error -u targets/henshall-schachte-sondergaard-whiting-cjtcs2010.011-robdd-affine-approx/notes/scout-2-verify.py`, exit `0`):
  ```text
  HSSW_CJTCS2010_VERIFY PASS | nodes=4753 imports=['ast', 'sys'] | thm1=8 thm2=30 thm3_and_corr=13
  ```
  Pure integer, zero floats/div/mod/pow/bitwise, genuinely executes Algorithm 5 with dynamic uniqueness assertions and brute-force affine-hull cross-checks.

### Non-Blocking Polish Items (`N1–N4`)
- **`N1` (`notes/scout-2-proof.md` L64 & L72):** In Theorem 2(1), note explicitly that $\dim_{\mathbb{F}_2^{V_0}}(\mathrm{aff}(R_\mu)) = \dim(\mathrm{aff}(R)) - (n - |V_0|) \le \dim(\mathrm{aff}(R)) \le n$. In Theorem 2(2), note $S \neq 0, 1$ (guaranteed since $\mu \not\models S \implies S \neq 1$, so $|S| - 2 \ge 0$).
- **`N2` (`notes/scout-2-proof.md` L79–81):** In Theorem 2(3), make explicit why the suffix offset $\Delta''$ is independent of $u$: fixing one $(\Delta_{\mathrm{pre}}, w_0) \in W'$ gives $y_1(u) \oplus y_2(u) \in W'' + (\Delta_{\mathrm{suf}} \oplus w_0)$, so $\Delta'' := \Delta_{\mathrm{suf}} \oplus w_0$ is independent of $u$. (Incidentally, `only first` and `only second` share the same coset family of $W''$, sharpening $3 \cdot 2^{r'-j}$ to $2 \cdot 2^{r'-j}$.)
- **`N3` (`notes/scout-2-proof.md` L29, L86, L88):** State explicitly in the Word RAM model (L29) that `trav` updates $\mu$ in place ($O(1)$ per step with backtracking) so total `trav` time is $O(n \cdot P_1(R_\mu))$ (whereas copying an $n$-element array per internal node as in `scout-2-verify.py` L309–312 costs $O(n^2 \cdot P_1(R_\mu))$ on sparse ROBDDs). Also in L86, the final `translate(S, μ)` actually runs in $O(|S|) = O(2^{n/2})$ (no `or` calls), since variables with $\mu(v) = *$ were already quantified out of $R_\mu$ and hence do not appear in $S$.
- **`N4` (`notes/scout-2-verify.py` L277 & L344):** At L277, `r_rem = m_vars - va` subtracts global variable index `va` from `m_vars = len(bdd_vars(s))` (stricter than the true remaining count `len([v for v in bdd_vars(s) if v >= va])`, so harmless, but better fixed); at L344, the comment says `33 nodes` while the assertion at L363 checks `31` nodes.
