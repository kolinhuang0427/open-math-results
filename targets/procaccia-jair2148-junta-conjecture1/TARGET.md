---
slug: procaccia-jair2148-junta-conjecture1
status: reported
outcome: proved
owner: scout-3
updated: 2026-12-26T20:13:57Z
source: "Ariel D. Procaccia and Jeffrey S. Rosenschein, Junta Distributions and the Average-Case Complexity of Manipulating Elections, Journal of Artificial Intelligence Research 28 (2007), 157-181, Conjecture 1 (Section 5, p. 174)"
doi: "10.1613/jair.2148"
vor_url: "https://www.jair.org/index.php/jair/article/view/10486"
vor_pdf_url: "https://jair.org/index.php/jair/article/download/10486/25129"
vor_pdf_sha256: "6640a42ed4fdfebb90132cd1de5920b35390283376521cb829e141cefb44f641"
license: "JAIR open-access diamond VoR (PDF p. 1 copyright notice: 2007 AI Access Foundation; all rights reserved)"
identifiers: ["doi:10.1613/jair.2148", "jair:10486"]
tags: ["computational-social-choice", "average-case-complexity", "junta-distributions", "voting-manipulation", "uvwm", "diamond-oa"]
---

# Target: Existence of Junta Distributions for $\mathrm{NP}$-hard $\mathrm{UVWM}$ Protocols (Procaccia & Rosenschein, *JAIR* 2007, Conjecture 1)

- **Source:** Ariel D. Procaccia and Jeffrey S. Rosenschein, *Junta Distributions and the Average-Case Complexity of Manipulating Elections*, *Journal of Artificial Intelligence Research* **28** (2007), 157–181 (submitted 08/06; published 02/07; age `19.8` years as of Dec 2026), Conjecture 1 (§5, p. 174 / PDF p. 18), Definitions 6–7 (pp. 161–163), and Remark 4 (p. 166).
- **PDF checked (publisher VoR):** `25` pages (matching `pp. 157–181`), SHA-256 `6640a42ed4fdfebb90132cd1de5920b35390283376521cb829e141cefb44f641`, zero errata on publisher page.

## Verbatim Problem Statement

**Conjecture 1** (§5, p. 174 / PDF p. 18):
> "Let $P$ be a voting protocol for which $\mathrm{UVWM}$ is $\mathrm{NP}$-hard. Then there exists a junta distribution $\mu^P$ over the instances of $\mathrm{UVWM}$ in $P$, with $r$ uniformly distributed in $[0, 1]$."

*(Written $\mu_P$ below and in `PROOF.md` for readability alongside $\mu_n$.)*

Here $\mathrm{UVWM}$ (Definition 6, p. 161) takes voter weights, a polynomial-time samplable distribution over nonmanipulators' votes, a target candidate $p \in C = \{p, c_1, \dots, c_m\}$ ($m = O(1)$ per §2.1, p. 159), and a threshold $r \in [0, 1]$, and asks whether a single manipulator can cast a vote so that $p$ wins with probability strictly greater than $r$. A junta distribution $\mu = \{\mu_n\}_{n \in \mathbb{N}}$ for an individual voting manipulation problem (Definition 7, pp. 162–163; Refinement applies only to coalitional manipulation) must satisfy **Hardness**, **Balance**, **Dichotomy**, and **Symmetry**. By Remark 4 (p. 166), uniform thresholds on $[0, 1]$ are formally discretized to $D_{q(n)} = \{j / 2^{q(n)} : 0 \le j \le 2^{q(n)}\}$ for a fixed polynomial $q(n)$ so that Dichotomy holds literally.

## Result (`YES` — Conjecture 1 Holds Under the Paper's Framework)

We prove in `PROOF.md` that Conjecture 1 is **true** under the paper's standing assumptions ($m = O(1)$ candidates, $\mathrm{P} \neq \mathrm{NP}$, Remark 4 dyadic discretization $D_{q(n)}$, standard fair-coin polynomial-time samplability / $2^{\mathrm{poly}(n)}$-bounded LCM of denominators, and distributional Symmetry as stated for $\mathrm{SCWM}$ on p. 163 and used in Proposition 2, p. 166).

The construction defines the three-component convex mixture
$$\mu_n := \frac{1}{3}\,\mu_n^+ + \frac{1}{3}\,\mu_n^- + \frac{1}{3}\,\mu_n^{\mathrm{all}},$$
where in every component the threshold $r$ is drawn independently and uniformly from $D_{q(n)}$ (with $q(n) = \lfloor n/2 \rfloor - 1$ and $n_e(n) = \lceil n/2 \rceil$ so $n_e(n) + q(n) + 1 = n$) and a candidate-relabeling permutation $\sigma \in S(C \setminus \{p\})$ (fixing $\sigma(p) = p$) is applied uniformly at random:
1. **$\mu_n^+$** uses a fixed point-mass witness $e_0^+$ with $r^*(e_0^+) = 1$ (guaranteed by $\mathrm{NP}$-hardness under $\mathrm{P} \neq \mathrm{NP}$), giving $\Pr[\text{yes}] \ge \frac{1}{6 m!}$.
2. **$\mu_n^-$** uses a fixed constant-time fair-coin witness $e_0^-$ built from a single instance with $r^* < 1$ by picking one losing profile for each of the $K = (m+1)!$ manipulator rankings (padded to $2^s$ outcomes with $s = \lceil \log_2 K \rceil$), so $r^*(e_0^-) \le 1 - 2^{-s}$ and $\Pr[\text{no}] \ge \frac{1}{3 m! 2^s} \ge \frac{1}{6 m! (m+1)!}$. Together with $\mu_n^+$, this yields **Balance** with $c = 6 \cdot m! \cdot (m+1)!$.
3. **$\mu_n^{\mathrm{all}}$** ranges uniformly over all valid padded threshold-free encodings $\mathcal{E}_n$ of exact length $n_e(n) - \ell_{\mathrm{wrap}}$ with step-count cap $n_e(n)$. Any instance $x_0 = \langle e_0, r_0 \rangle$ from a fixed polynomial-time (Karp or Turing) reduction from an $\mathrm{NP}$-complete problem embeds at size $n = \mathrm{poly}(|x_0|)$ via $\sigma = \mathrm{id}$, dead-bit padding, and exact dyadic rounding $r_{\mathrm{dyad}} = (\lfloor r_0 2^{q(n)} \rfloor + 1)/2^{q(n)}$ (or $1$ if $r_0 = 1$), proving **Hardness**.
4. **Dichotomy** holds with $\mu_n(x) \ge (3 \cdot m! \cdot 2^n)^{-1} = 2^{-\mathrm{poly}(n)}$ for every $x \in \mathrm{supp}(\mu_n)$, and **Symmetry** (distributional, for all positions $i \in \{1, \dots, m+1\}$) holds identically by averaging over $\sigma \sim \mathrm{Unif}(S(C \setminus \{p\}))$.

The same argument adapts verbatim to the voter-count convention $n = |V|$ (§5, p. 174) using weight-$0$ dummy voters (§2.1, p. 160), preserves Lemma 9 / Theorem 2 with $|r - r'| \le 1/n$ bounded by $3/n$, and satisfies Hardness, Balance, and Symmetry under literally continuous $r \sim \mathrm{Unif}([0, 1])$.

## Verification

Command:
```text
.venv/bin/python -B -W error -u targets/procaccia-jair2148-junta-conjecture1/verify.py
```

Verbatim stdout (exit code `0`):
```text
AST_SELF_AUDIT=PASS nodes=4443 | M2_BORDA_OK atoms=90 sym_checks=6 yes=80/162 no=82/162 mw_neg=0/8 readB_base_fails=True | M2_NONNEUTRAL_OK atoms=90 sym_checks=6 yes=76/162 no=86/162 mw_neg=0/8 | M3_BORDA_OK atoms=792 sym_checks=8 yes=576/1188 no=612/1188 mw_neg=0/32 | DYADIC_ROUND_OK pairs=1496 | BORDA_PART_OK yes=1/4 no=0/4 | LEMMA9_GRID_OK checks=177 | UNBOUNDED_M_OBS_OK=True | ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- This target resolves Conjecture 1 of Procaccia & Rosenschein (*JAIR* **28**, 2007, p. 174) **affirmatively** under the paper's formal definition (Definition 7, Remark 4) and standing assumptions: constant candidates ($m = O(1)$, §2.1 p. 159), $\mathrm{P} \neq \mathrm{NP}$, standard fair-coin polynomial-time samplability (or rational distributions with $2^{\mathrm{poly}(n)}$-bounded LCM of denominators), and **distributional** Symmetry (Reading A, matching §3 p. 163 and Proposition 2 p. 166).
- It does **not** prove *pointwise* Symmetry (Reading B, requiring every individual $\nu_e$ in $\mathrm{supp}(\mu_n)$ to be symmetric), nor does it handle unbounded $m$ with non-neutral protocols (where marginal Symmetry alone yields a counterexample $\Pr[v_1(1)=c_1] \le 1/m \to 0$).
- It does **not** rule out the possibility noted by the authors in §7.2 (p. 179) that stricter "naturalness" conditions on junta distributions would exclude generic mixture-and-symmetrization constructions.
- This target addresses the full four-axiom junta definition (including Symmetry), in contrast to Erdélyi, Hemaspaandra, Rothe, and Spakowski (*Theoretical Computer Science* 2009, `doi:10.1016/j.tcs.2009.06.026`), which studies three-axiom "basic juntas" without the Symmetry axiom.
- `verify.py` is an exact, pure-integer finitary verifier checking the finite mixture axioms on $m=2,3$ protocols (including a non-neutral, non-anonymous protocol), the Reading A vs. B distinction, $1{,}496$ dyadic-rounding pairs, length-partition arithmetic, a concrete 3-candidate Borda `Partition` embedding, the Lemma 9 grid bound, and the unbounded-$m$ obstruction; the universal asymptotic theorem is established by `PROOF.md`.
- Nothing in this file or `PROOF.md` has been externally peer-reviewed or formalized in Lean 4.
