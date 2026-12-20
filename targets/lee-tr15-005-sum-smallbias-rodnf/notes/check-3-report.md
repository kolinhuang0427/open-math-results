# check-3 Verification Report — `targets/lee-tr15-005-sum-smallbias-rodnf/`

**Verdict: `PASS`**  
**Verifier:** `check-3` (`gemini-flash-next`, independent mechanical & statement verifier)  
**Date:** 2026-12-20  
**Target files inspected (unmodified):** `TARGET.md` (46 lines), `PROOF.md` (241 lines), `verify.py` (381 lines).

---

## 1. Exact Primary-Source & Statement Verification (`CHARTER.md` L15)

Downloaded `https://theoryofcomputing.org/articles/v013a016/v013a016.pdf` (*Theory of Computing* **13**(16):1–23, 2017, `doi:10.4086/toc.2017.v013a016`, 301 KB) to `scratch/lee_tr15/v013a016.pdf` and read pages 1–23 directly:

1. **Definition 1.1 (p. 2):** *"A distribution $D$ over $\{0,1\}^n$ is $\varepsilon$-biased if for every nonempty subset $I \subseteq [n]$, we have $|\mathbb{E}_{x\sim D}[(-1)^{\sum_{i\in I} x_i}]| \le \varepsilon$."* Matches `PROOF.md` L15 verbatim (no explicitness requirement in the definition or question).
2. **Exact question (§1.1, p. 3):**
   > *"For read-once DNFs no counterexample with large error is possible because Chari, Rohatgi, and Srinivasan [12], building on [15], show that (just one) $n^{-O(\log(1/\delta))}$-bias distribution fools any read-once DNF on $n$ variables with error $\delta$, cf. Section 5. The [12] result is rediscovered by De, Etesami, Trevisan, and Tulsiani [14], who also show that it is essentially tight by constructing a distribution which is $n^{-\Omega(\log(1/\delta)/\log\log(1/\delta))}$-biased yet does not $\delta$-fool a read-once DNF. In particular, fooling with polynomial error requires super-polynomial bias.*
   >
   > *It would be interesting to know whether the XOR of two copies overcomes this limitation, i. e., if it $\delta$-fools any read-once DNF on $n$ variables provided each copy has bias $\operatorname{poly}(\delta/n)$. If true, this would give a generator with seed length $O(\log(n/\delta))$, which is open."*
   Matches `TARGET.md` L15–17 and `PROOF.md` L12 verbatim.
3. **Quantifier & scope check (`CHARTER.md` L15):**
   - The question universally quantifies over ALL $\operatorname{poly}(\delta/n)$-biased probability distributions $D$ on $\{0,1\}^n$ (the implication *"if true, this would give a generator with seed length $O(\log(n/\delta))$"* uses this universal quantifier directly). Hence the probabilistic existence proof of $D$ (not claimed to be polynomial-time explicit/samplable) completely refutes the statement as posed, for every $C > 0$ and $c > 0$, both at $\delta = 1/n$ (and $\delta = n^{-1/6}$) and at fixed constant $\delta = 1/(d+1)!$, and even under the factor-of-2 alternative bias convention.
   - `f_n = OR_q(NOR_w)` is an exact read-once DNF with zero dummy variables for infinitely many $n = w 2^w$ (and padded with dummy variables appearing $0$ times for all $n \ge 1056 \cdot 2^{1056}$).
   - No synonym shifts, hidden assumptions, or domain weakenings found.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

- **§2 Construction & Eq. (1) (L37–53):** $D_\pi$ is uniform on $A_\pi$ (size $q^d$, injective since $d < q$ by $(\star)$ and each $\pi_i \in \mathrm{Sym}(\mathbb{F}_q)$); $\eta = \frac{1}{4w(d+1)!} \in (0, 1/2)$; $D = D_\pi \oplus N_{1-\eta}$ is a valid probability distribution on $\{0,1\}^n$ satisfying $\widehat{D}(S) = \widehat{D_\pi}(S)(1-\eta)^{|S|}$.
- **Lemma 1 (L60–87):**
  - Bijection invariance: since each $\pi_i$ is a bijection, $\pi_i(P(\alpha_i)) \oplus \pi_i(Q(\alpha_i)) = 0^w \iff (P-Q)(\alpha_i) = 0$, with $P - Q$ uniform over polynomials of degree $< d$.
  - Lagrange surjectivity gives $\Pr[\bigcap_{i\in I} E_i] = q^{-r}$ for $0 \le r \le d$, and degree counting gives $q^{-d}$ for $d+1 \le r \le q$.
  - Pascal telescoping $\sum_{r=d+1}^q (-1)^r \binom{q}{r} = (-1)^{d+1}\binom{q-1}{d}$ (with $\binom{q-1}{q}=0$) yields Eq. (2) exactly.
  - Subtracting $(1 - q^{-1})^q$ cancels $0 \le r \le d$, giving $(-1)^{d+1}\Delta_0 = \binom{q-1}{d}q^{-d} - \sum_{j=0}^{q-d-1}(-1)^j a_j$. Strict decrease $a_{j+1}/a_j = \frac{q-(d+1+j)}{(d+2+j)q} < \frac{1}{d+2+j} < 1$, pairing $(a_{2t+1}-a_{2t+2}) > 0$ (both even and odd $q-d-1 \ge 1$), $a_0 < \frac{1}{(d+1)!}$, and $\binom{q-1}{d}q^{-d} = \frac{1}{d!}\prod_{j=1}^d(1-j/q) \ge \frac{1}{d!}(1 - \frac{d(d+1)}{2q}) \ge \frac{3}{4d!}$ (for $q \ge 2d(d+1)$) yield Eq. (3) $(-1)^{d+1}\Delta_0 > \frac{3d-1}{4(d+1)!} \ge \frac{11}{4(d+1)!}$ for $d \ge 4$.
- **Lemma 2 (L89–105):** $x \oplus y = z \oplus e$ with $z \perp e$, each bit of $e$ i.i.d. $\mathrm{Bernoulli}(\eta')$ with $\eta' = \eta - \eta^2/2 < \eta = \kappa/w$, so $\Pr[e_i \neq 0^w] < \kappa$. Since $d \ge 1$, $z_i$ is uniform on $\{0,1\}^w$ and independent of $e_i$. Union bounds over $i \in [q]$ give $\Pr[E_1] < \kappa$ and $\Pr[E_2] < \kappa$ (no independence across blocks $i$ required!), so $|\mathbb{E}_{D\oplus D}[f_n] - \mathbb{E}_{D_\pi\oplus D_\pi}[f_n]| < 2\kappa$, yielding Eq. (5) $> \frac{9}{4(d+1)!} > \frac{2}{(d+1)!}$.
- **§4 Ranges 1 & 3 (L109–125):** $(\star)$ implies $2r_0 \le q^{1/4}$, hence $r_0 < q$ and $q \ge 2d(d+1)$. Range 1 ($1 \le r \le d$): Lagrange $d$-wise uniformity + bijectivity gives $\widehat{D_\pi}(S) = \widehat{D}(S) = 0$. Range 3 ($r > r_0$): $|S| \ge r > r_0 \implies \eta |S| > dw \implies |\widehat{D}(S)| \le e^{-dw} < 2^{-dw} = q^{-d} < q^{-d/4}$.
- **Lemma 3 (L130–135):** Exact for $q = 2$ ($\frac{1}{2} = \frac{1}{2}$) and even $q \ge 4$ ($2 < \binom{q}{q/2}$, rest bounded by $\binom{q}{q/2}$).
- **Lemma 4 (L137–154):** Independence across $i \in R$ and $u \in \mathbb{F}_q$ collapses each factor to $\mathbf{1}[\forall u,\, m_i(u) \text{ even}] \in \{0,1\}$. Dropping $i \in R \setminus R_0$ ($|R_0| = d \le r$) only increases terms; Lagrange bijection $\mathrm{RS}(q,d) \xrightarrow{\sim} \mathbb{F}_q^{R_0}$ factors the sum into $N(2p,q)^d$. Matching argument yields $N(2p,q) \le (2p-1)!!\,q^p \le (2p)^p q^p$, proving Eq. (8).
- **Range 2 & Proof of Theorem 1 (L156–181):** For any fixed $S$ with $r(S) = r \in [d+1, r_0]$, each $h_i(u) = (-1)^{\langle S_i, \pi_i(u) \rangle}$ is independent and uniform over balanced functions (exact $((q/2)!)^2$ preimages per balanced function). Product event $B_R$ preserves independence across $i \in R$ with $\Pr[B_R] = (\binom{q}{q/2}2^{-q})^r \ge q^{-r}$ by Lemma 3. Markov at $p = r$ and threshold $q^{-d/4}$ gives $\Pr[|\widehat{D_\pi}(S)| \ge q^{-d/4}] \le q^r (2r/q)^{rd} q^{rd/2} = (q(2r)^d / q^{d/2})^r$. Multiplying by $\binom{q}{r}(q-1)^r < q^{2r}$ and using $2r \le 2r_0 \le q^{1/4}$ and $d \ge 16$ ($3 - d/4 \le -1$) gives union bound $\le \sum_{r=d+1}^{r_0} q^{-r} < 2q^{-(d+1)} < 1$. Hence $\exists \pi$ satisfying all three ranges simultaneously.
- **§5 Claim & Corollary 2 (L185–231):**
  - Claim ($2^{36}w^{48} < 2^w$ for $w \ge 1056$): base $2^{564} < 2^{1056}$; Bernoulli step $(1 - 1/(w+1))^{48} \ge (w-47)/(w+1) > 1/2$ holds for all $w > 95$.
  - Part 1 ($n \ge 1056\cdot 2^{1056}$, $\delta \in [n^{-1/6}, 1/17!]$): $w 2^w \le n < 4w 2^w < 2^{2w}$, $n^{1/6} > 2^{176} > 2^{49} > 17!$, unique $d \ge 16$ with $1/(d+2)! < \delta \le 1/(d+1)!$, $2^d < (d+1)! < 2^{w/3} < 2^w \implies d < w$, $(4w)^{1/6} < w$, $(\star)$ holds, dummy padding preserves read-once DNF and bias $\le 2^{-wd/4} < n^{-d/8}$, $(d+2)^{d+2} > (d+2)! > 2^M$ with $M > 48$ implies $d+2 > M/\log_2 M$ and $d \ge \frac{8}{9}(d+2)$, yielding $\mathrm{bias}(D_n) < n^{-\frac{1}{9}\frac{\log_2(1/\delta)}{\log_2\log_2(1/\delta)}}$ and error $> 2\delta > \delta$.
  - Part 2 ($\delta = n^{-1/6}$ for all $n \ge 1056\cdot 2^{1056}$, and closed-form $L = \lfloor \log_2 w\rfloor + 1$, $d = \lfloor w/(6L)\rfloor$ for $n = w2^w, w \ge 1056$): every inequality checked exact (including $w/(6L) \ge 16$ for $L=11$ and $2^{L-1}/(6L) \ge 256/9 > 28$ for $L \ge 12$, $(d+1)! \le (d+1)^d < 2^{Ld} \le 2^{w/6}$, $d \ge 5w/(32L)$).
  - Part 3 (all $C > 0, c > 0$): both $\delta = 1/n$ (via Part 2) and constant $\delta = 1/(d+1)!$ with $d = \max(16, \lceil 4C\rceil + 5)$ satisfy $\mathrm{bias}(D_n) < \frac{c}{2}(\delta/n)^C$ and error $> \delta$ for all sufficiently large $n$ (and zero dummy variables for infinitely many $n = w 2^w$).

**Defects found:** **0 blocking, 0 minor.** Every inequality, exponent, sign, and quantifier checks out cleanly. *(Informational note only: $D$ is non-explicit — proved probabilistically — which fully refutes the universal statement over all $\varepsilon$-biased distributions in `v013a016.pdf` §1.1 p. 3.)*

---

## 3. Verification Runs (Raw Outputs)

### A. Author `verify.py` + External AST Scan
Command: `.venv/bin/python -B -W error -u targets/lee-tr15-005-sum-smallbias-rodnf/verify.py` (exit `0`)
```text
[Suite 1 PASS] Exact RS(q,d) Lagrange bijection, telescoping identity, & Eq. (2) (21 checks)
[Suite 2 PASS] Exact Lemma 1 lower bound (-1)^(d+1) Delta_0 > (3d-1)/(4(d+1)!) (24 checks)
[Suite 3 PASS] Exact Lemma 2 bijection invariance & noise bound |diff| < 2*kappa (16 checks)
[Suite 4 PASS] Exact Lemma 4 Rademacher 2p-th moment & balanced conditioning (13 checks)
[Suite 5 PASS] Exact Lemma 3, Claim, & Corollary 2 integer thresholds (1502 checks)
ALL 5 SUITES PASSED (1576 exact checks, zero floats).
```
External AST scan (`Div`, `Pow`, `float`, `complex`): `EXT_AST_BAD= []`.

### B. Independent Clean-Room Verifier (`check3_lee_verify.py`)
Script: `/Users/kolin/.gemini/antigravity/brain/e3ade34c-fde4-4fce-b86e-889f0bdd1685/scratch/check3_lee_verify.py` (clean-room, zero floats, alternative $\mathbb{F}_{2^w}$ irreducible polynomials `x^3+x^2+1` and `x^4+x^3+1`, full 256-state exact probability table for $D = D_\pi \oplus N_{1-\eta}$, and exhaustive `(4!)^3 = 13,824` permutation-triple check of balanced conditioning).  
Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/e3ade34c-fde4-4fce-b86e-889f0bdd1685/scratch/check3_lee_verify.py` (exit `0`)
```text
[PASS] Self-AST: 0 Div/Pow/float/complex nodes.
[PASS] Lemma 1: 11 RS code checks (alt irred polys, d=1..4) + 51 exact Delta_0/series checks.
[PASS] Full 256-state D = D_pi + N_{1-eta} (w=2,d=2): Eq (1) on 255/255 chars, Range 1=66 zeros, p_e1<kappa, p_e2<kappa, |e_noisy-e_clean|<2*kappa.
[PASS] Lemma 3 (56 checks), exact Sym(F_4)^3 -> balanced bijection (mult=64 on 216/216 triples), Lemma 4 moments (q=4,d=2,p=1..3 & d=3,p=1), and 9 N(2p,q) checks.
[PASS] Theorem 1 & Corollary 2: 449 w values (1056..10000), 286 Part 1 (n,d) pairs, 6 Part 3 (C, c=1/1000) schedules.
ALL INDEPENDENT CHECKS PASSED!
```
