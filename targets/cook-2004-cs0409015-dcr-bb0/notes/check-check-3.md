# Independent Check Report (`check-3`, Pass 2) — `targets/cook-2004-cs0409015-dcr-bb0/`

**Verdict:** **PASS**

---

## 1. Statement Faithfulness vs. Primary Source

Checked against the cached primary source `tools/.arxiv_cache/eprint/cs_0409015/neil.tex` (`cs/0409015v1`, Stephen Cook & Neil Thapen, *The strength of replacement in weak arithmetic*, LICS 2004 / *ACM TOCL* 7(4):749–764, Oct 2006, `doi:10.1145/1183278.1183283`):
- **Language & base theories (`neil.tex` L208–210, L327–387, L467–525, L543–559):** $L_{\mathrm{BA}} = \{0, 1, +, \cdot, <, |x|, (x)_i, [x]_i, x \# y\}$ (plus `\MSP`, `\bit`, `\rem` / $\mathrm{LSP}$), $\Sigma^b_0$, general $\Sigma^b_1$, strict $\Sigma^b_1$, $\mathrm{PV}$, $\mathrm{DCR}$, $C^0_2 = \Sigma^b_0\text{-LIND} + \mathrm{BB}(\Sigma^b_0)$, and $\mathrm{BB}(\Gamma, \beta)$ match `neil.tex` verbatim.
- **Open problem & axiom scheme `(1)` (`neil.tex` L561–584):** `TARGET.md` and `PROOF.md` §1 quote the strong $\Delta^b_1$ comprehension scheme
  $$\forall x\, (\phi(x) \leftrightarrow \neg\psi(x)) \implies \exists w\, \forall i < |a|\, (\phi(i) \leftrightarrow (w)_i = 1)$$
  for general $\phi, \psi \in \Sigma^b_1$ (with parameters) and the open separation remark (`neil.tex` L582–583) verbatim and accurately.
- **Prior results cited (`neil.tex` L596–624, L915–960, L1212–1336):** Lemma 1 ($\mathrm{BB}(\Sigma^b_0) \equiv \mathrm{BB}(\text{strict }\Sigma^b_1)$ over $\mathrm{BASIC}$), Theorem `the:roots`, Theorem `the:RSA`, and the Unique Replacement Corollary (L1292–1336) are accurately cited.
- **Scope & regime clarity:** `PROOF.md` cleanly distinguishes Theorem 1 (unconditional syntactic inclusion $C^0_2 \vdash \mathsf{str\text{-}\Delta^b_1\text{-CA}}$ and relativized $C^0_2(\alpha) \vdash \mathsf{str\text{-}\Delta^b_1\text{-CA}}(\alpha)$), Theorem 2 (unconditional relativized separation $\mathrm{PV}(\alpha) + \mathsf{str\text{-}\Delta^b_1\text{-CA}}(\alpha) \not\vdash \mathrm{BB}(\alpha, \beta)$ for all unbounded nondecreasing $\mathrm{PV}$-definable $\beta(x) \le |x|$), and Theorem 3 (unrelativized structural barriers + explicit unrelativized open scope in §4.3).

---

## 2. Line-by-Line Proof Audit (Including Pass-2 Repairs)

- **§2 (Theorem 1 — $C^0_2 \vdash \mathsf{str\text{-}\Delta^b_1\text{-CA}}$):**
  - *Lemma 1.1:* $\tilde{\phi}(x) \equiv (x < |a| \land \phi(x))$ and $\tilde{\psi}(x) \equiv (x \ge |a| \lor \psi(x))$ (with $s(x) + 1$ bound padding in the strict-$\Sigma^b_1$ variant so $z=0$ witnesses $x \ge |a|$ even when $s(x)=0$) establish $(1) \equiv (1')$ over $\mathrm{BASIC}$ cleanly.
  - *Lemma 1.2 & Theorem 1:* Carry-free multiplication bit-packing ($a_1 = 4a$, $a_2 = 2a$, $m' = m+2$, injectivity of $i m' + j(m'-1)$, $\Sigma^b_0\text{-LIND}$ on partial sums of $W_0 \cdot M$, and `LSP(MSP(W_0 * M, m'(m'-1)+1), m)` extraction) yields $\Sigma^b_0$-CA; strict-$\Sigma^b_1$ normal form and witness collection complete Theorem 1 and relativize verbatim to $\alpha$.

- **§3 (Theorem 2 — Unconditional Relativized Separation via $K(F_{\mathrm{samp}})$):**
  - *Lemma 2.1:* $\mathcal{B} = \mathrm{Alg}/\mathcal{I}$ over $\aleph_1$-saturated $M_0 \succ \mathbb{N}$ ($n \in M_0 \setminus \mathbb{N}$) has strictly positive countably additive probability measure $\mu$, ccc, and $\sigma$-completeness via saturation with rational upper bounds $q > s$, hence completeness.
  - *Lemma 2.2 & Propositions 2.3–2.4:* Sample-Zero bound $(r n^d + 2)^c \cdot 2^{-\lceil n/2 \rceil} \in \mathcal{I}$, $\mathrm{PV}(\alpha)$ validity (universal axioms, $\mathrm{OPEN}(\alpha)\text{-IND}$, $\Sigma^b_0(\alpha)\text{-LIND}$, $\mathrm{DCR}(\alpha)$), and $\neg\mathrm{BB}(\alpha, \beta)$ via row avoidance $I_W(\ell)$ ($\le M \cdot 2^{-n} = 2^{-\lceil n/2 \rceil} \in \mathcal{I}$) all hold rigorously.
  - *Lemma 2.5, Theorem 2.6 & Proposition 2.7:* Dropping the artificial $|S| \le n^2$ cap in $\Phi^{(r)}_\phi(S, \bar{c})$ keeps all recursive calls well-defined; monotonicity ($1 \le r \le r' \le n$), Markov stability (Fubini + $1/(2r)$ threshold), disjoint fresh-copy amplification explicitly gated on $\Lambda_\phi^{(r)}(T_0)$ (requiring $t(\bar{X}(\ell)) > 0$, outputting $0$ outside, and congruence for $U^{\star L} = U^{(t^*)} < t(\bar{X})$ on $F_{t^*}$), and $\mathrm{PA}$-overspill on $\forall j < |s|$ and $\mathrm{Gap}_r$ cleanly prove $\llbracket \mathsf{str\text{-}\Delta^b_1\text{-CA}}(\alpha) \rrbracket = 1$.

- **§4 (Theorem 3 & Pass-2 Repairs):**
  - *Proposition 3.1 & Corollary 3.2 (Pass-2 fixed):* Exact-$k$-to-$1$ replacement via sorted $k$-tuples and Unique Replacement gives the constant-multiplicity barrier (including RSA $k=1$, odd-semiprime Rabin squaring $k=4$ / half-interval $k=2$, parity in $V^0$ $k=1$). The invalid KPT factoring upgrade is removed and replaced by the exact KPT query obstruction: the student queries a complete sorted 4-tuple (or half-interval 2-tuple) of roots of $z_i \bmod N$, which a PPT challenger holding only one sampled root $x_i$ cannot answer without factoring $N$.
  - *Proposition 3.3 (Pass-2 fixed):* Stated over $\mathrm{PV} + \mathsf{str\text{-}\Delta^b_1\text{-CA}}$ for $\mathrm{PV}$ formulas using explicit $\mathbb{F}_2$-affine hashes $A y \oplus c \bmod 2$ (`EvalAff`, bit-length $O(|a||b|^2)$ / $O(|b|^2 + |a||b|)$) and power-of-two padding $b' = 2^{|b|}$, with an explicit remark clarifying $\Delta^b_1$-definability of $\mathbb{F}_2$-affine inner products over $T_{\mathrm{str}} = \mathrm{DCR} + \mathsf{str\text{-}\Delta^b_1\text{-CA}}$.
  - *§4.3–4.4:* Unrelativized OWF/`PV`-computability barrier and Harris/FKG $T$-DNF monotonization lemma hold cleanly.

---

## 3. Exact Arithmetic Verification (Post-Pass-2 Re-Run)

1. **Author's verifier (`targets/cook-2004-cs0409015-dcr-bb0/verify.py`):**
   Re-ran `.venv/bin/python targets/cook-2004-cs0409015-dcr-bb0/verify.py` after Pass-2 edits — exited `0` (`Suites 1–5` `PASS`, AST-clean / zero floats).
2. **Independent verifier (`targets/cook-2004-cs0409015-dcr-bb0/notes/indep_check_check-3.py`):**
   Written purely from primary-source definitions and `PROOF.md` using exact `int` and `fractions.Fraction` arithmetic (zero floats):
   - **Check 1 (Theorem 1):** Lemma 1.1 gating ($a \in \{0,\dots,16\}$) and Lemma 1.2 carry-free bit-packing (zero carries `(acc & summand) == 0`, exponent injectivity, exact extraction up to $|a|=32$).
   - **Check 2 (Theorem 2):** Exact `Fraction` bounds for Sample-Zero & $\neg\mathrm{BB}$ avoidance ($n \in \{4, 5, 6, 8\}$), exhaustive $4^6 = 4096$-world finite sample-space check of Sample-Zero and Disjoint Fresh-Copy Amplification ($\le (1 - 1/r)^L$), and finite Markov stability bound ($\le 2 r \varepsilon$).
   - **Check 3 (Theorem 3 & §4.4):** 4-to-1 Rabin sorted-root uniqueness (`y1 < y2 < y3 < y4`, `y1+y4 = y2+y3 = N`, confirming half-interval $y_1 < y_2 < N/2$) and 100% deterministic $\gcd(y_2 - y_1, N) \in \{p, q\}$ across 15 odd semiprimes, exact Valiant–Vazirani $\mathbb{F}_2$-affine hash isolation probability $\ge 1/8$ over $\mathbb{F}_2^3$, and exact Harris/FKG $T$-DNF monotonization bounds across 3 product-space instances.
   Re-ran `.venv/bin/python targets/cook-2004-cs0409015-dcr-bb0/notes/indep_check_check-3.py` — exited `0`, output `PASS`.

---

## 4. Gate 2 Status

Gate 2 novelty receipt already present: `targets/cook-2004-cs0409015-dcr-bb0/notes/novelty-gate2-watch-5.md` (`PASS`, `#536`).
