---
source: "Nicola Galesi, Pavel Pudlák, and Neil Thapen, The Space Complexity of Cutting Planes Refutations, CCC 2015, LIPIcs Vol. 33, pp. 433-447 (doi:10.4230/LIPIcs.CCC.2015.433; preliminary version ECCC TR14-138, 2014), Section 7, Problem 3 (p. 446)"
status: reported
owner: attack-6
updated: 2026-11-29T05:46:00Z
identifiers:
  - "LIPIcs.CCC.2015.433"
  - "ECCC TR14-138"
  - "Galesi-Pudlak-Thapen-2015-Problem-3"
  - "CP^2 space lower bound"
  - "CP_2 space lower bound"
---

# Target: `galesi-2015-cp2-space-lb`

## Exact Quoted Primary-Source Statement

From Nicola Galesi, Pavel Pudlák, and Neil Thapen, *"The Space Complexity of Cutting Planes Refutations"*, *30th Conference on Computational Complexity (CCC 2015)*, LIPIcs Vol. 33, pp. 433–447 (`10.4230/LIPIcs.CCC.2015.433`; preliminary version `ECCC TR14-138`, Oct. 2014):

- **Definition of $\mathrm{CP}^k$ (§1.3, p. 435):**
  > *"For $k \in \mathbb{N}$, we define $\mathrm{CP}^k$ as the restriction of cutting planes in which every inequality in a derivation must have coefficients with absolute value at most $k$."*
  *(Note: the published CCC 2015 text writes superscript $\mathrm{CP}^k$ / $\mathrm{CP}^2$, also written $\mathrm{CP}_k$ / $\mathrm{CP}_2$ in subsequent literature; constant terms $t \in \mathbb{Z}$ are unrestricted.)*

- **Baseline Theorems (§6, pp. 445–446):**
  > ***Theorem 6.5.** For $n \ge 2$, suppose that $\mathrm{CT}_n$ has a CP refutation in space $c$, in which no more than $b$ different coefficients appear in any inequality. Then $b^c \ge \sqrt{\log\log n}$.*
  > ***Theorem 6.6.** For any constant $k \in \mathbb{N}$, the complete tree contradiction $\mathrm{CT}_n$ requires inequality space $\Omega(\log\log\log n)$ to refute in $\mathrm{CP}^k$.*
  > ***Corollary 6.7.** There is a family of propositional CNFs $F$ in $n$ variables, with linear size and with linear sized resolution refutations, which require superconstant inequality space to refute in $\mathrm{CP}^k$ for any fixed $k \in \mathbb{N}$.* *(Yielding $\Omega(\log\log\log\log n)$ from Theorem 6.6 on $m = \log n$.)*

- **Open Problem 3 (§7, p. 446):**
  > *"Among the restricted systems of CP, the system $\mathrm{CP}^2$ stands out as already being strong enough to simulate resolution and to capture some of the counting available in CP, since it has efficient proofs of $\mathrm{PHP}_n$. It would be interesting to improve our results at least for this system. In particular:*
  > ***Problem 3.** Prove a better space lower bound for $\mathrm{CP}^2$."*

## Origin Year & `P vs NP` Connection

- **Origin:** 2014 / 2015 (`ECCC TR14-138` / *CCC 2015*).
- **`P vs NP` / Proof Complexity Link:** $\mathrm{CP}^2$ ($\mathrm{CP}_2$) sits strictly between Resolution and unrestricted Cutting Planes in both proof size and space (p-simulating Resolution and refuting $\mathrm{PHP}_n$ in poly-size and space 5), isolating how bounded-weight linear reasoning scales in memory on the `NP vs coNP` hierarchy.

## Resolution Summary (Candidate)

Double-exponentially improves Theorems 6.5, 6.6, and Corollary 6.7 of Galesi–Pudlák–Thapen (CCC 2015), settling **Problem 3** via a self-contained profile-multiset + sign-flip + Schläfli–Cover hyperplane-arrangement counting argument (holding even for **semantic** Cutting Planes):

1. **Theorem 1 ($\mathrm{CP}^k$ & $\mathrm{CP}^2$ Space / Coefficient Lower Bounds):** Every (even semantic) $\mathrm{CP}^k$ refutation of $\mathrm{CT}_n$ in inequality space $c \ge 2$ satisfies
   $$\binom{n + B - 1}{B - 1} \cdot (nk + 1)(2nk)^{c - 2} \ge 2^n, \qquad B = \frac{(2k + 1)^{c - 1} + 1}{2}.$$
   Uniformly for all $n \ge 2048$ (and all $n \ge 628$ by exact finite check), $(2k + 1)^{c - 1} > \frac{n}{2} + 1$, giving:
   - **$\mathrm{CP}^2$ on $\mathrm{CT}_n$:** $c > 1 + \log_5(n/2 + 1) = \Omega(\log n)$ (double-exponentially improving $\Omega(\log\log\log n)$; e.g. space 5 is already impossible for all $n \ge 1129$).
   - **$\mathrm{CP}^k$ on $\mathrm{CT}_n$:** $c > 1 + \frac{\log_2(n/2 + 1)}{\log_2(2k+1)} = \Omega(\log n / \log(2k+1))$.
   - **Constant space $c \ge 2$:** max coefficient $k = \Omega(n^{1/(c-1)})$ (improving $(\log\log n)^{1/(2c)}$ to polynomial in $n$).
   - **Linear-size CNFs (Corollary 1, sharpening Cor. 6.7):** $c = \Omega(\log\log N)$ for $\mathrm{CP}^2$ (and $\Omega(\log\log N / \log(2k+1))$ for $\mathrm{CP}^k$) on an $N$-variable linear-clause-count CNF with linear-size Resolution refutations (double-exponentially improving $\Omega(\log\log\log\log N)$).
2. **Theorem 2 (Arbitrary Real Coefficients, $\le b$ Distinct Values per Line — sharpening Thm 6.5):** Every (even semantic) space-$c$ refutation of $\mathrm{CT}_n$ with at most $b$ distinct real coefficients per inequality satisfies
   $$\binom{n + b^{c-1} - 1}{b^{c-1} - 1} \cdot \left(2 \binom{n + b}{b}^b\right)^{c - 1} \ge 2^n,$$
   forcing either $b^{c-1} > \frac{n}{4} + 1$ or $(c-1)(1 + b^2 \log_2(n+1)) > \frac{n}{16}$, hence $c = \Omega(\log_b n)$ for fixed $b \ge 2$, $b = \Omega(\sqrt{n/\log n})$ for $c \in \{2, 3\}$, and $b = \Omega(n^{1/(c-1)})$ for fixed $c \ge 4$.
3. **Explicitly Open Scope:** Problem 1 of `CCC 2015` (polynomial-in-formula-size coefficients $\mathrm{CP}^*$, parked in `targets/galesi-2015-cpstar-constant-space/`), Problem 2 (linear total space), and pushing $\mathrm{CP}^2$ space on poly-size CNFs from $\Omega(\log\log N)$ to $\mathrm{poly}(N)$ remain open.

## Gate 1 Novelty Receipt (`2026-11-29T05:11:16Z`)

- `tools/novelty_grep.py "TR14-138" "LIPIcs.CCC.2015.433" "Space Complexity of Cutting Planes" "CP_2" "CP^2" "Galesi"`: `0` proof-complexity matches across `1,754` snapshot files (`4` unrelated filename/paper hits).
- `tools/isitsolved_watch.py query "Cutting Planes" "CP_2" "Galesi" "TR14-138"`: `0` settlements or claims.
- **2015–2026 Citation Audit:** Inspected all `18` Semantic Scholar citers of `10.4230/LIPIcs.CCC.2015.433` (including Lauria–Thapen 2018 *IPL* 136:70–75 on semantic-to-syntactic size simulation, de Rezende–Nordström–Vinyals FOCS 2016, de Rezende–Meir–Nordström–Pitassi–Robere–Vinyals `2001.02144` / FOCS 2020, Buss–Nordström 2021, Dantchev–Galesi–Ghani–Martin `2102.07622` / LMCS 2024, Subramani–Wojciechowski 2023) plus web/arXiv/ECCC searches: none improves Theorems 6.5, 6.6, or Corollary 6.7 of Galesi–Pudlák–Thapen (2015) or settles Problem 3.

## Files

- [PROOF.md](file:///Users/kolinhuang/Documents/open-math/targets/galesi-2015-cp2-space-lb/PROOF.md) — complete self-contained proof of Lemmas 1–4, Theorem 1, Corollary 1, and Theorem 2.
- [verify.py](file:///Users/kolinhuang/Documents/open-math/targets/galesi-2015-cp2-space-lb/verify.py) — exact integer/rational verification script (zero floating point, prints `PASS`).
