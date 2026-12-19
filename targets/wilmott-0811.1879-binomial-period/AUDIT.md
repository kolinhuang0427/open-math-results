# Blind Adversarial Audit: `wilmott-0811.1879-binomial-period`

**Auditor:** `audit-2` (blind Pro adversarial audit)
**Date (UTC):** 2026-12-12
**Reviewed artifacts only:** Primary source `tools/.arxiv_cache/eprint/0811.1879/main.tex` (`arXiv:0811.1879v1`, §3 ll. 450–620), `TARGET.md`, `PROOF.md`, `notes/novelty-gate2.md`, `notes/check-1-report.md`, `notes/check-1-verify.py` (re-run → exit `0`, `PASS`), and `verify.py` (AST `FLOATS: []`, re-run → exit `0`, `PASS`).
**Verdict:** **`PASS`** (0 blocking defects, 0 minor defects)

---

## 1. Primary-Source Statement & Scope Fidelity: **PASS**

- **Verbatim match (`0811.1879/main.tex` ll. 535–541):** `TARGET.md` l. 15 matches Wilmott & Wild's conjecture word-for-word:
  > *"We conjecture that the cycle length of the integer sequence $(a_j)$ for $a_j = \sum_{i=0}^{j/p^m} \binom{j - (p^m - 1)i}{i} \bmod p^m$ is $p^{m-1}(p^{2m} - 1)$; see Table 1."*
- **Full settlement (`CHARTER.md` L15):** Completely proves the conjecture for **every** prime $p$ and **every** integer $m \ge 1$ uniformly (re-proving $m = 1$ and settling all $m \ge 2$). Transparently disclaims composite non-prime-power dimensions $d$ and circuit-minimization optimality beyond the direct $\gcd(p^m, p^{m-1}(p^{2m}-1)) = p^{m-1}$ corollary noted in `0811.1879`.

---

## 2. Line-by-Line Adversarial Verification of `PROOF.md`

- **Lemma 1 (Period = multiplicative order in $R_q^\times$, ll. 19–32): SOUND.** Verified Pascal's-identity recurrence $a_{j+q} = a_{j+q-1} + a_j$ (including $q \mid j$ boundary term), unit property $X(X^{q-1} - X^{q-2}) = 1$, and impulse-response $c_j = a_{j+1} - a_j$ sequential coefficient extraction proving $X^d = 1$ in $R_q \iff d$ is a period of $(a_j \bmod q)$.
- **Lemma 2 (Root parameterization in $\mathbb{F}_{q^2}$, ll. 35–48): SOUND.** Verified separability ($f'(X) = X^{q-2}$ over $\mathbb{F}_p$, $f(0) = -1 \neq 0$), bijection $t \mapsto \alpha_t = 1 + t^{-1}$ from $\mu_{q+1}(\mathbb{F}_{q^2}) \setminus \{-1\}$ (size $q$, since $-1 \in \mu_{q+1}$ for all primes $p$) onto the $q$ roots of $f$, and $\alpha_t^{q^2 - 1} = t^{q+1} = 1 \implies X^{q^2 - 1} = 1$ in $R_p$.
- **Lemma 3 (Exact order $q^2 - 1$ in $R_p^\times$, ll. 51–65): SOUND.** Case 1 ($r \mid (q+1)$) ruled out via primitive $\zeta \in \mu_{q+1}$ ($\zeta \neq -1$ since $q + 1 \ge 3$); Case 2 ($r \mid (q-1)$, $r \ge 3$ odd) ruled out via $s_t = \alpha_t^{q+1} = t + t^{-1} + 2 \in \mathbb{F}_q^\times$ being at most $2$-to-$1$, giving $|S| \ge q/2 > (q-1)/3 \ge (q-1)/r = |H|$.
- **Lemma 4 (Closed-form $\bmod p^2$ identity & LTE lift, $m \ge 2$, ll. 68–92): SOUND.**
  - Part (1): standard $p$-power lifting gives $X^{p^{m-1}(q^2 - 1)} = 1$ in $R_q$.
  - Part (2): $t^{q+1} + t^q = (t + 1)^q = ((t^s + 1) + pu)^p = (t^s + 1)^p = t^q + 1 + p\, g(t)$ in $R_{p^2}$ (since $p^2 \mid \binom{p}{j} p^j$ for all $1 \le j \le p$); $G(T) = g(T) \bmod p \in \mathbb{F}_p[T]$ has $[T^s]G = 1 \neq 0$ and $\deg G \le q - s < q$, so it cannot vanish on all $q$ elements of $\mu_{q+1} \setminus \{-1\}$, forcing $g(t) \neq 0$ in $R_p$.
  - Part (3): verified $(1 + p^k h)^p \equiv 1 + p^{k+1} h \pmod{p^{k+2}}$ for odd $p$ ($k \ge 1$) and $p = 2$ ($k \ge 2$); verified the $p = 2, m \ge 3$ squaring step $(1 + 2 g(t) + 4 w)^2 \equiv 1 + 4(g(t) + g(t)^2) \pmod 8$ (independent of $w$) and nonvanishing of $t^s(1 + t^s)$ at primitive $\zeta \in \mu_{q+1}$ (since $q + 1 = 2^m + 1$ is odd $\implies (q+1) \nmid s$), proving $X^{p^{m-2}(q^2 - 1)} \neq 1$ in $R_q$.
- **Conclusion (ll. 95–100): SOUND.** Combines Lemmas 1–4 with $\gcd(p, q^2 - 1) = 1$ to establish $d_0 = p^{m-1}(p^{2m} - 1)$ for all $p$ and all $m \ge 1$.
- **Mechanical check:** Independently re-ran both `notes/check-1-verify.py` (19 cases) and `verify.py` (26 cases, AST `FLOATS: []`) under `.venv/bin/python -B -W error -u` → both exit `0`, `PASS`.

---

## 3. Scope Caveats (for `RESULTS.md` *What is not established*)

- Composite non-prime-power dimensions $d$ are not covered (matching Wilmott & Wild's prime-power conjecture $d = p^m$).
- Circuit-minimization optimality for generalized SWAP gates beyond the direct $\gcd(p^m, p^{m-1}(p^{2m}-1)) = p^{m-1}$ corollary noted in `0811.1879` §3 is not claimed.
- Written proof, internally audited and verified on 26 prime/prime-power cases; not peer-reviewed and not yet Lean-formalized (prime Lean 4 candidate!).

---

## 4. Lean 4 Statement-Fidelity & Trust-Hole Audit (`Lean #9`, `audit2b`)

- **Auditor:** `audit2b` (blind Pro Lean fidelity audit)
- **Date (UTC):** `2026-12-12T06:13:00Z`
- **File Audited:** `lean/OpenMath/Wilmott2008BinomialPeriod.lean` (`1,350` lines; imported in `lean/OpenMath.lean` line 6) + `notes/check-2-lean-report.md` (`#998`) + verbatim primary source `tools/.arxiv_cache/eprint/0811.1879/main.tex` ll. 535–541.
- **Verdict:** **`PASS` (`Lean-checked`)** — 0 trust holes, 0 statement-fidelity gaps, strictly standard axioms.
- **Statement-Fidelity Audit (against `0811.1879/main.tex` ll. 535–541):**
  - `wilmottSeq q j := ∑ i ∈ Finset.range (j / q + 1), Nat.choose (j - (q - 1) * i) i`: exact floor division `j / q` over `0 ≤ i ≤ ⌊j / q⌋`; for `q = p ^ m ≥ 2` and `i ≤ ⌊j / q⌋`, `(q - 1) * i ≤ q * i ≤ j` and `j - (q - 1) * i ≥ i ≥ 0`, so zero `Nat` subtraction truncation occurs anywhere.
  - `wilmott_exact_minimal_period {p m : ℕ} (hp : p.Prime) (hm : 1 ≤ m)` proves, for `q := p ^ m` and `T := p ^ (m - 1) * (p ^ (2 * m) - 1)` (zero `Nat` underflow since `m ≥ 1` and `p ^ (2 * m) ≥ 4`), all three clauses: (1) `0 < T`, (2) pure periodicity `∀ j, (wilmottSeq q (j + T) : ZMod q) = (wilmottSeq q j : ZMod q)`, and (3) minimality/divisibility `∀ d, (∀ j, (wilmottSeq q (j + d) : ZMod q) = (wilmottSeq q j : ZMod q)) → T ∣ d` (and since pure periodicity implies eventual periodicity equals pure periodicity, no smaller eventual cycle length exists). Independently verified via `lean --stdin` that `ZMod q` equality is equivalent to `wilmottSeq q (j + T) % q = wilmottSeq q j % q`.
- **Independent Build, Trust-Hole Scan & `#print axioms`:**
  - `rg` scan for `sorry|admit|axiom|native_decide|unsafe|implemented_by|extern|partial|opaque|bv_decide|sorryAx|set_option|macro|notation|elab|instance`: **`0` matches**.
  - `lake build OpenMath.Wilmott2008BinomialPeriod`: **exit `0`** (`6375` jobs; harmless deprecation/style lint warnings only).
  - `#print axioms` (`lake env lean --stdin`): strictly **`[propext, Classical.choice, Quot.sound]`** on `wilmott_exact_minimal_period`, `period_iff_dvd`, `charPoly_separable_and_dvd_mod_p`, `dvd_mod_p_implies_q2_sub_one_dvd`, and `exact_prime_part_mod_q`.

