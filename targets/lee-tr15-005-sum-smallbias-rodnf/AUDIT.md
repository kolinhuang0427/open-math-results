# Blind Adversarial Pro Audit — `targets/lee-tr15-005-sum-smallbias-rodnf/`

- **Verdict:** **`PASS`** (0 blocking defects, 0 minor defects in `PROOF.md` or `TARGET.md`)
- **Auditor:** `audit-2` (`auto` / Gemini Pro Next, blind adversarial Pro audit; read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-3-report.md`, `notes/novelty-gate2-watch-4.md`, and primary source `v013a016.pdf` — zero author/scout/triage scratch notes read)
- **Date (UTC):** `2026-12-20`
- **Primary Source Verified Directly:** Chin Ho Lee and Emanuele Viola, *"Some Limitations of the Sum of Small-Bias Distributions"*, *Theory of Computing*, Vol. 13 (16), 2017, pp. 1–23 (`doi:10.4086/toc.2017.v013a016`; preliminary version `ECCC TR15-005`, 2015/2016), fetched to scratch (`v013a016.pdf`, 308,592 bytes) and inspected directly on pp. 1–23 (Definition 1.1 on p. 2, Section 1.1 on p. 3, Section 1.2 on pp. 5–7, Section 5 on p. 19).
- **Result Settled:** **`FALSE` (`NO`)** — unconditionally disproved for every universal constant $C > 0$ and $c > 0$, matching the single-copy De–Etesami–Trevisan–Tulsiani (2010) barrier $n^{-\Omega(\log(1/\delta)/\log\log(1/\delta))}$ even for $D \oplus D$.

---

## 1. Exact Statement, Definitions, and Quantifier Match (`CHARTER.md` L15)

Verified directly against `v013a016.pdf` (pp. 2, 3, 19):

1. **Verbatim quote match:** `TARGET.md` L15–17 and `PROOF.md` L12 reproduce Section 1.1, p. 3 of `v013a016.pdf` verbatim:
   > *"It would be interesting to know whether the XOR of two copies overcomes this limitation, i. e., if it $\delta$-fools any read-once DNF on $n$ variables provided each copy has bias $\operatorname{poly}(\delta/n)$. If true, this would give a generator with seed length $O(\log(n/\delta))$, which is open."*
2. **Exact definition of $\varepsilon$-biased distribution (`v013a016.pdf` p. 2, Definition 1.1):**
   $|\mathbb{E}_{x \sim D}[(-1)^{\sum_{i \in I} x_i}]| \le \varepsilon$ for all nonempty $I \subseteq [n]$, for any probability distribution $D : \{0, 1\}^n \to [0, 1]$ with $\sum_x D(x) = 1$. Matches `PROOF.md` L14–16 verbatim, and Corollary 2 Part 3 (`PROOF.md` L33, L227–230) achieves $\mathrm{bias}(D_n) < \frac{c}{2}(\delta/n)^C$, covering the factor-of-$2$ alternative convention as well.
3. **Quantifier & non-explicitness check:** Lee–Viola's question universally quantifies over **all** $\operatorname{poly}(\delta/n)$-biased distributions $D$ on $\{0, 1\}^n$ (as evidenced both by the phrasing *"provided each copy has bias $\operatorname{poly}(\delta/n)$"* and by the immediate deduction *"If true, this would give a generator with seed length $O(\log(n/\delta))$,"* which plugs an arbitrary explicit small-bias generator into the universal claim; cf. Question 1.2 on p. 2 and DETT [14] on p. 3). Thus the probabilistic existence of a counterexample distribution $D$ refutes the exact problem as stated.
4. **Read-once DNF convention (`v013a016.pdf` p. 19, §5):** Standard disjunction of conjunctions of literals on disjoint variable sets (no monotonicity restriction anywhere in Lee–Viola). `PROOF.md` uses $f_n = \mathrm{OR}_q(\mathrm{NOR}_w) = \bigvee_{i=1}^q \bigwedge_{j=1}^w \neg z_{i,j}$, where every variable appears **exactly once** for infinitely many $n = w 2^w$ ($w \ge 1056$) and **at most once** (with dummy-variable padding $D_n = D \times U_{n-qw}$) for every integer $n \ge 1056 \cdot 2^{1056}$.
5. **Consistency check against known theorems:**
   - Consistent with CRS00 / DETT10 (`v013a016.pdf` Claim 5.1): $\mathrm{bias}(D \oplus D) = \mathrm{bias}(D)^2 = n^{-\Theta(\log(1/\delta)/\log\log(1/\delta))}$ remains strictly weaker than the $n^{-O(\log(1/\delta))}$ upper bound.
   - Consistent with Saks–Zuckerman / BDVY13 (width-2 ROBPs): $\mathrm{OR}_q(\mathrm{NOR}_w)$ requires width $\ge 3$ (by Myhill–Nerode, 3 distinct residual functions after reading a partial block when $q, w \ge 2$).
   - Consistent with Derksen–Ivanov–Lee–Viola (`CCC 2024`, `arXiv:2405.13143`): $D = D_\pi \oplus N_{1-\eta}$ is non-symmetric (both Reed–Solomon evaluations and coordinatewise random bijections $\pi_i$ break permutation symmetry).

---

## 2. Adversarial Line-by-Line Audit of `PROOF.md`

Every section, lemma, equation, sign, independence claim, and edge case was attacked line by line:

- **§2 Construction & Eq. (1) (L37–53):**
  - Hypothesis $(\star)$ ($8d(d+1)! w^2 \le 2^{w/4}$ with $w \ge 4, d \ge 16$) forces $d < q = 2^w$, so evaluation on $\mathbb{F}_q$ is injective on polynomials of degree $< d$, and each $\pi_i \in \mathrm{Sym}(\mathbb{F}_q)$ preserves injectivity; hence $|A_\pi| = q^d$ and $D_\pi$ is uniform on $A_\pi$.
  - $\kappa = \frac{1}{4(d+1)!}$, $\eta = \kappa/w \in (0, 1/2)$, so $\eta/2 \in (0, 1/4)$ defines a valid product noise distribution $N_{1-\eta}$ with $\mathbb{E}[(-1)^{e_j}] = (1 - \eta/2) - \eta/2 = 1 - \eta$, giving exact convolution identity $\widehat{D}(S) = \widehat{D_\pi}(S)(1 - \eta)^{|S|}$ (Eq. 1).
- **§3 Lemma 1 (L60–88):**
  - **Bijection invariance (L67):** Even though nonlinear $\pi_i$ destroys linear code structure on nonzero outputs, the zero-block predicate $\pi_i(P(\alpha_i)) \oplus \pi_i(Q(\alpha_i)) = 0^w \iff \pi_i(P(\alpha_i)) = \pi_i(Q(\alpha_i)) \iff (P - Q)(\alpha_i) = 0$ is exact for every $\pi \in \mathrm{Sym}(\mathbb{F}_q)^q$, and $R := P - Q$ is uniform over $\mathbb{F}_q[t]_{<d}$.
  - **Inclusion–exclusion & Pascal telescoping (L68–76):** Lagrange surjectivity gives $\Pr[\bigcap_{i \in I} E_i] = q^{-r}$ for $0 \le r \le d$; degree bound gives $q^{-d}$ (only $R \equiv 0$) for $d+1 \le r \le q$; Pascal identity telescopes $\sum_{r=d+1}^q (-1)^r \binom{q}{r} = (-1)^{d+1} \binom{q-1}{d}$ (with $\binom{q-1}{q} = 0$), establishing Eq. (2) identically.
  - **Alternating series & product lower bound (L78–87):** Subtracting $(1 - q^{-1})^q$ cancels $0 \le r \le d$; $a_{j+1}/a_j = \frac{q-(d+1+j)}{(d+2+j)q} < \frac{1}{d+2+j} < 1$ holds strictly for $0 \le j \le q-d-2$; pairing $(a_{2t+1} - a_{2t+2}) > 0$ works for both parities of $q - d - 1 \ge 1$ (since $q \ge 2d(d+1) \implies q-d-1 \ge 35$), yielding $\sum_{j=0}^{q-d-1} (-1)^j a_j < a_0 < \frac{1}{(d+1)!}$. The Weierstrass product inequality $\prod_{j=1}^d (1 - x_j) \ge 1 - \sum_{j=1}^d x_j$ holds unconditionally for all $x_j \in [0, 1]$ by induction, giving $\binom{q-1}{d} q^{-d} \ge \frac{3}{4 d!}$ for $q \ge 2d(d+1)$, hence $(-1)^{d+1} \Delta_0 > \frac{3d-1}{4(d+1)!} \ge \frac{11}{4(d+1)!}$ for $d \ge 4$ (Eq. 3). **Airtight.**
- **§3 Lemma 2 (L89–106):**
  - Independent XOR writes $x \oplus y = z \oplus e$ with $z \perp e$, each bit of $e$ i.i.d. $\mathrm{Bernoulli}(\eta')$ with $\eta' = 2(\eta/2)(1-\eta/2) = \eta - \eta^2/2 < \eta = \kappa/w$, giving $\Pr[e_i \neq 0^w] \le w \eta' < \kappa$.
  - Marginal $z_i = x'_i \oplus y'_i$ is uniform on $\{0, 1\}^w$ for every $d \ge 1$ (shifting $P$ by constants) and independent of $e_i$.
  - Events $E_1 \subseteq \bigcup_{i=1}^q \{z_i = 0^w \land e_i \neq 0^w\}$ and $E_2 \subseteq \bigcup_{i=1}^q \{z_i = e_i \land e_i \neq 0^w\}$ use union bounds across $i \in [q]$ (requiring NO cross-block independence!), yielding $\Pr[E_1] < \kappa$, $\Pr[E_2] < \kappa$, and $|\mathbb{E}_{D\oplus D}[f_n] - \mathbb{E}_{D_\pi\oplus D_\pi}[f_n]| < 2\kappa$ (Eq. 4). Triangle inequality with Eq. (3) gives Eq. (5) $> \frac{9}{4(d+1)!} > \frac{2}{(d+1)!}$. **Airtight.**
- **§4 Ranges 1 & 3, Lemmas 3–4, and Proof of Theorem 1 (L109–182):**
  - $(\star)$ says $2r_0 \le q^{1/4}$, implying $r_0 < q$ and $q \ge (2r_0)^4 > 2d(d+1)$, and Ranges 1 ($1 \le r \le d$), 2 ($d+1 \le r \le r_0$), 3 ($r > r_0$) partition all nonempty $S \subseteq [n]$.
  - **Range 1 (L117–118):** Extending $R(S)$ to $|R_0| = d$ gives uniform projection on $\mathbb{F}_q^{R(S)}$, preserved by bijections $\pi_i$, so $\widehat{D_\pi}(S) = \widehat{D}(S) = 0$. **Airtight.**
  - **Range 3 (L120–125):** $|S| \ge r(S) > r_0 \implies \eta |S| > dw \implies |\widehat{D}(S)| \le (1-\eta)^{|S|} \le e^{-\eta |S|} < e^{-dw} < 2^{-dw} = q^{-d} < q^{-d/4}$ (Eq. 6). **Airtight.**
  - **Lemma 3 (L130–136):** Exact equality at $q = 2$; for even $q \ge 4$, $\binom{q}{0} + \binom{q}{q} = 2 < \binom{q}{q/2}$ and $\binom{q}{j} \le \binom{q}{q/2}$ give $2^q < q \binom{q}{q/2}$ (Eq. 7). **Airtight.**
  - **Lemma 4 (L137–155):** Expanding $X_R(\tilde{h})^{2p}$ and taking expectation over independent $(\tilde{h}_i(u))_{i \in R, u \in \mathbb{F}_q}$ gives exact indicator $\mathbf{1}[\forall u, m_i(u) \text{ even}] \in \{0, 1\}$ per $i \in R$. Dropping $i \in R \setminus R_0$ ($|R_0| = d \le r$) is valid because every dropped factor lies in $\{0, 1\}$. Lagrange bijection $\mathrm{RS}(q, d) \xrightarrow{\sim} \mathbb{F}_q^{R_0}$ factors the $2p$-tuple sum into $N(2p, q)^d$. Every even-multiplicity tuple in $\mathbb{F}_q^{2p}$ admits at least one compatible perfect matching on $[2p]$ (by pairing occurrences of each value $v$); there are $(2p-1)!!$ perfect matchings and $q^p$ value assignments per matching, so $N(2p, q) \le (2p-1)!! \, q^p \le (2p)^p q^p$, proving Eq. (8). **Airtight.**
  - **Conditioning & union bound (L156–181):** For fixed $S$ with $R(S) = R$, $|R| = r \in [d+1, r_0]$, each $S_i \neq 0^w$ takes $0$ and $1$ on $q/2$ elements each, so every balanced $h_i : \mathbb{F}_q \to \{-1, +1\}$ has exact fiber size $((q/2)!)^2$ in $\mathrm{Sym}(\mathbb{F}_q)$; independence of $(\pi_i)_{i \in R}$ implies $(h_i)_{i \in R}$ has the exact joint distribution of $(\tilde{h}_i)_{i \in R} \mid B_R$, with $\Pr[B_R] = (\binom{q}{q/2} 2^{-q})^r \ge q^{-r}$. Markov at $p = r$ and threshold $q^{-d/4}$ gives $\Pr_\pi[|\widehat{D_\pi}(S)| \ge q^{-d/4}] \le (q (2r)^d / q^{d/2})^r$. Multiplying by $\binom{q}{r}(q-1)^r < q^{2r}$ (union bound over $S$, requiring NO cross-character independence), using $2r \le 2r_0 \le q^{1/4}$ and $d \ge 16$ ($3 - d/4 \le -1$), yields total failure probability $\le \sum_{r=d+1}^{r_0} q^{-r} < \frac{q^{-(d+1)}}{1 - q^{-1}} \le 2 q^{-(d+1)} < 1$. Hence a deterministic $\pi$ works for all Range 2 characters simultaneously, and combining Ranges 1–3 with Eq. (1) and Lemma 2 finishes Theorem 1. **Airtight.**
- **§5 Claim & Corollary 2 (L185–231):**
  - **Claim (L188–193):** $2^{36} \cdot 1056^{48} < 2^{564} < 2^{1056}$; Bernoulli $(1 - \frac{1}{w+1})^{48} \ge \frac{w-47}{w+1} > \frac{1}{2}$ holds for all $w > 95$, completing induction for all $w \ge 1056$. **Airtight.**
  - **Part 1 (L194–214):** Exact checks on $w 2^w \le n < 4 w 2^w < 2^{2w}$, $n^{1/6} > 2^{176} > 2^{49} > 17! > 2^{48}$, unique $d \ge 16$ with $\frac{1}{(d+2)!} < \delta \le \frac{1}{(d+1)!}$, $2^d < (d+1)! < 2^{w/3} < 2^w \implies d < w$, $(4w)^{1/6} < w$, verification of $(\star)$, dummy-bit padding $D_n = D \times U_{n-qw}$ (including $n = qw$ with zero dummy bits), $2^{-wd/4} < n^{-d/8}$, case split $d + 2 > M / \log_2 M$ (with $M > 48 > 2$), and $d \ge \frac{8}{9}(d+2)$ (exact at $d = 16$). **Airtight.**
  - **Part 2 (L215–224):** $\delta = n^{-1/6}$ in Part 1 yields $\log_2(\frac{1}{6}\log_2 n) < \log_2\log_2 n$ and exponent $\frac{1}{54} \frac{\log_2 n}{\log_2\log_2 n}$; explicit $L = \lfloor \log_2 w \rfloor + 1, d = \lfloor w/(6L) \rfloor$ verified across both $1056 \le w \le 2047$ ($L = 11, d \ge 16$) and $w \ge 2048$ ($L \ge 12$, monotonic $2^{L-1}/(6L) \ge 256/9 > 28$), with $(d+1)! \le (d+1)^d < 2^{Ld} \le 2^{w/6}$, $(\star)$, and $d \ge \frac{15}{16} \frac{w}{6L} = \frac{5w}{32L}$. **Airtight.**
  - **Part 3 (L225–231):** Both polynomial error $\delta = 1/n$ (or $n^{-1/6}$) via Part 2 and constant error $\delta = \frac{1}{(d+1)!}$ with $d = \max(16, \lceil 4C \rceil + 5)$ rigorously achieve $\mathrm{bias}(D_n) < \frac{c}{2}(\delta/n)^C$ and error $> \delta$ for every fixed $C > 0, c > 0$ and all sufficiently large $n$ (and zero dummy bits for infinitely many $n = w 2^w$). **Airtight.**

---

## 3. Verification Runs (Raw Outputs)

### A. Author `verify.py` & External AST Audit
Command: `.venv/bin/python -B -W error -u targets/lee-tr15-005-sum-smallbias-rodnf/verify.py` (exit `0`):
```text
[Suite 1 PASS] Exact RS(q,d) Lagrange bijection, telescoping identity, & Eq. (2) (21 checks)
[Suite 2 PASS] Exact Lemma 1 lower bound (-1)^(d+1) Delta_0 > (3d-1)/(4(d+1)!) (24 checks)
[Suite 3 PASS] Exact Lemma 2 bijection invariance & noise bound |diff| < 2*kappa (16 checks)
[Suite 4 PASS] Exact Lemma 4 Rademacher 2p-th moment & balanced conditioning (13 checks)
[Suite 5 PASS] Exact Lemma 3, Claim, & Corollary 2 integer thresholds (1502 checks)
ALL 5 SUITES PASSED (1576 exact checks, zero floats).
```
External AST audit (`ast.Div`, `ast.Pow`, `float`/`complex` constants & names, `pow` calls):
```text
BAD: []
POW_CALLS: [(35, 'pow(a, e)')]
```
Inspected `verify.py` L32–35: `int_pow(a, e)` asserts `isinstance(a, int) and isinstance(e, int) and e >= 0` before calling `pow(a, e)` — strictly exact non-negative integer exponentiation, zero floats. *(Harmless comment typo noted only for completeness: `verify.py` L248 says `q in {2,4,8}` while L249 iterates `q in (2, 4)`; `PROOF.md` L240 accurately reports `q \in {2, 4}`.)*

### B. Independent Clean-Room Zero-Float Adversarial Verifier
Script: `/Users/kolin/.gemini/antigravity/brain/d34eb06a-aa28-4481-97dc-4f15e53bf7fc/scratch/audit_lee_tr15.py` (zero floats, zero `ast.Div`, zero `ast.Pow`, zero `pow()`).
Covers:
1. Self-AST zero-float/zero-`Div`/zero-`Pow`/zero-`pow` check.
2. Independent $\mathbb{F}_{2^w}$ construction using **distinct** irreducible polynomials ($x^3 + x^2 + 1$, $x^4 + x^3 + 1$) with full field-axiom verification, RS code Eq. (2) (including boundary $d = 1$ and $d = q$), and Lemma 1 monotonicity/pairing (both parities of $q - d - 1$)/Weierstrass/Eq. (3) checks at tight $q = 2d(d+1), 2d(d+1)+1$.
3. Full $2^8 = 256$-state exact `Fraction` construction of $D = D_\pi \oplus N_{1-\eta}$ and $D \oplus D$ for $(w, d) = (2, 2)$ across 5 non-identity bijection tuples (including a derangement tuple): verifies Eq. (1) on all 256 characters via direct Walsh–Hadamard transform, all 66 Range-1 exact zeros, $P_{D \oplus D} = P_z * P_e$, bijection invariance, and exact joint-space ($65{,}536$-pair) $\Pr[E_1] < \kappa$, $\Pr[E_2] < \kappa$, $|\mathbb{E}_{D \oplus D}[f_8] - \mathbb{E}_{D_\pi \oplus D_\pi}[f_8]| \le \Pr[E_1] + \Pr[E_2] < 2\kappa$.
4. Exhaustive $(4!)^3 = 13{,}824$ pushforward $\mathrm{Sym}(\mathbb{F}_4)^3 \to \text{balanced}^3$ confirming exact multiplicity $64$ on all $216$ balanced triples and exact match with $X_R(\tilde{h}) \mid B_R$, Markov + conditioning across all 16 thresholds and $p = 1..4$, plus Lemma 4 at $(q, d, r) = (4, 3, 4)$ (all $65{,}536$ Rademacher tables) and exact DP for $N(2p, q) \le (2p-1)!! \, q^p$ over $q \in \{2, 4, 8, 16\}, p \in \{1..5\}$.
5. Exact integer verification of the Claim ($w = 1056..4200, 5000, 10000$), Theorem 1 Range 2 boundary at $(w, d) = (1056, 16)$, Corollary 2 Part 2 across both $L = 11 \to 12$ ($w = 2048$) and $L = 12 \to 13$ ($w = 4096$) transitions, Corollary 2 Part 1 across 488 $(n, d)$ pairs (at both zero-dummy $w 2^w$ and max-dummy $(w+1)2^{w+1}-1$), and Part 3 across 6 extreme $(C, c)$ cases up to $(C = 25, c = 10^{-6})$.

Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/d34eb06a-aa28-4481-97dc-4f15e53bf7fc/scratch/audit_lee_tr15.py` (exit `0`):
```text
[PASS 1/6] Self-AST check: 0 Div/Pow/float/complex/pow nodes.
[PASS 2/6] Lemma 1 & alt-field GF(2^w) axioms, Eq (2)-(3) (51 checks).
[PASS 3/6] Full 256-state D = D_pi + N_{1-eta} & D + D (5 perm tuples, all 256 chars, Pr[E1], Pr[E2]).
[PASS 4/6] Lemma 3 (66), exact Sym(F4)^3 pushforward (13824 triples), Lemma 4 (p=1..4 & d=3,r=4), N(2p,q) (20).
[PASS 5/6] Claim, Theorem 1 Range 2 boundary, & Corollary 2 Parts 1-2 (488 Part-1 pairs).
[PASS 6/6] Corollary 2 Part 3 fixed-d refutation (6 extreme (C, c) cases).
ALL 6 INDEPENDENT CLEAN-ROOM AUDIT SUITES PASSED (ZERO FLOATS).
```

---

## 4. Non-Claims & Promotion Notes

- **Explicit non-claims:**
  - The counterexample distribution $D$ is proved to exist probabilistically (not claimed to be polynomial-time explicit or efficiently samplable); this fully refutes the universal statement over all $\varepsilon$-biased distributions in Lee–Viola §1.1 p. 3.
  - Does not claim a counterexample for $k \ge 3$ independent copies of $D$, nor for strictly *monotone* read-once DNFs (uses standard read-once DNF $\mathrm{OR}_q(\mathrm{NOR}_w)$ with negated literals).
  - Status is **written proof, internally audited** (not peer-reviewed, not Lean 4 formalized).
- **Promotion bookkeeping:** `TARGET.md` currently still carries `status: screened` and `owner: scout-6` (update to `status: reported` and record `prover: attack-2` on sign-off); add `W2189422096` to `watch/quota.txt` per Gate 2 (`#1766`) and Gate 3 (`#1773`).
