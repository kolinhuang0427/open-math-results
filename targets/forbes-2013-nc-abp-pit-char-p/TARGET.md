---
source: "Michael A. Forbes and Amir Shpilka, 'Quasipolynomial-time Identity Testing of Non-Commutative and Read-Once Oblivious Algebraic Branching Programs', FOCS 2013 / arXiv:1209.2408v2 (§4, Corollary 4.7); Amir Shpilka and Amir Yehudayoff, 'Arithmetic Circuits: A Survey of Recent Results and Open Questions', FTTCS 5(3–4):207–388 (2010), §4.5 Open Problem 22; updated post-2026 via Zhipeng Lu, arXiv:2610.37677v1 (§1 & §6.1, char p > binom(d,2) only)"
status: reported
owner: coordinator
updated: 2026-12-19T05:37:00Z
identifiers:
  - arXiv:1209.2408v2
  - FOCS-2013
  - SY10-OpenProblem22-char-p
  - arXiv:2610.37677v1
  - noncommutative-abp-pit-small-characteristic
---

# Deterministic Polynomial-Time Black-Box PIT for Noncommutative ABPs over Small Prime Characteristic (`forbes-2013-nc-abp-pit-char-p`)

## Exact Verbatim Statements

From Michael A. Forbes and Amir Shpilka, *"Quasipolynomial-time Identity Testing of Non-Commutative and Read-Once Oblivious Algebraic Branching Programs"*, `arXiv:1209.2408v2` (*FOCS* 2013), `pit-nc-abp.tex` (`\section{Our results}`, lines 222–228; `\section{Non-commutative ABPs}`, Corollary `cor:ncABP`, lines 815–817):

> **Definition (Hitting Set):** Let $\mathcal{C}$ be a class of non-commutative $n$-variate polynomials, with coefficients in $\mathbb{F}$. Let $\mathcal{R}$ be a non-commutative ring with a (commutative) ring homomorphism $\mathbb{F}\to\mathcal{R}$, so that polynomials in $\mathcal{C}$ are defined over $\mathcal{R}$. A set $\mathcal{H}\subseteq\mathcal{R}^n$ is a **hitting set for $\mathcal{C}$** if for all $f\in\mathcal{C}$, $f\equiv 0$ iff $f|_\mathcal{H}\equiv 0$.
> ... when $\mathcal{C}$ is non-commutative, we will take $\mathcal{R}=\mathbb{F}^{m\times m}$ for some appropriate $m$.
>
> **Corollary 4.7 (`cor:ncABP`):** Let $\mathcal{NC}$ be the set of $n$-variate non-commutative polynomials computable by width $r$, depth $D$ ABPs. If $|\mathbb{F}|\ge (2(D+1)^5 n r^4)^2$, then $\mathcal{NC}$ has a $\operatorname{poly}(D, n, r)$-explicit hitting set over $(D+1)\times(D+1)$ matrices, of size $\le (2(D+1)^4 n^2 r^3)^{\lceil \lg D\rceil + 1}$.

From Zhipeng Lu, *"Explicit matrix hitting points for noncommutative algebraic branching programs"*, `arXiv:2610.37677v1` (Oct 11, 2026), `ncabp_hitting.tex` (Theorem 1.1, lines 110–116 & §6.1, lines 718–723), after characteristic zero and $p > \binom{d}{2}$ were resolved in Sept–Nov 2026:

> "The result holds in characteristic zero and in characteristic $p > \binom{d}{2}$" [where $d = (m+2)S$].
>
> "The bound is a sufficient characteristic condition, not a claim of necessity or coverage of all smaller fields. The construction actually fails for some small characteristics: the supplied exact implementation at $(m, S) = (2, 3)$, reduced modulo $2$, sends the nonzero three-vertex ABP polynomial $x_1^2$ to the full zero matrix of order $312$."

**Exact Open Problem:** Over any fixed small prime field $\mathbb{F}_p$ (in particular $\mathbb{F}_2$, or arbitrary characteristic $0 < p \le \binom{(m+2)S}{2}$), construct a deterministic $\operatorname{poly}(m, S, \log p)$-explicit **polynomial-size** hitting set $\mathcal{H} \subseteq (\mathrm{Mat}_R(\mathbb{F}_{p^e}))^m$ (equivalently $(\mathrm{Mat}_{Re}(\mathbb{F}_p))^m$, with $|\mathcal{H}|, R, e \le \operatorname{poly}(m, S)$) that detects every nonzero noncommutative polynomial $f \in \mathbb{F}_p\langle x_1, \dots, x_m\rangle$ computable by an $S$-vertex noncommutative ABP (or noncommutative formula of size $s$).

## Origin Year & P-vs-NP Connection

- **Origin year:** **2005 / 2010 / 2013** (Bogdanov–Wee *CCC* 2005; Shpilka–Yehudayoff *FTTCS* 2010 §4.5 Open Problem 22; Forbes–Shpilka *FOCS* 2013 `arXiv:1209.2408v2`, giving only quasipolynomial size $(mS)^{O(\log S)}$ and requiring $|\mathbb{F}| \ge \operatorname{poly}(m, S)$).
- **Connection to P vs NP / VP vs VNP:** Deterministic black-box PIT is the algebraic hardness-versus-randomness core (Kabanets–Impagliazzo 2004). While characteristic zero and large prime characteristic $p > \binom{d}{2}$ noncommutative ABPs fell in Sept–Nov 2026 (`openai/math` Sep 24 / Oct 6, `arXiv:2609.34436v2`, `arXiv:2610.37677v1`) via characteristic-zero derivations / Wronskians / nilpotent tag rigidity, small prime characteristic (like $\mathbb{F}_2$) blocks $\partial_z$-rigidity (`e_1 + z^p e_2` is $\partial_z$-invariant) and remains open between $\operatorname{poly}$ and Forbes–Shpilka's quasipolynomial bound.

## Gate 1 Novelty Receipt

- **Checked UTC:** `2026-12-17T07:32:00Z`
- **`targets/` check:** `shpilka-2010-bb-noncomm-formula-pit` is `resolved-elsewhere` in characteristic zero and explicitly flags *"Residual caveat: characteristic zero is resolved; small prime characteristic $p > 0$ remains open."* `forbes-2013-bb-roabp-pit` covers commutative ROABPs; `bogdanov-2005-noncommutative-pit` covers exponential-degree circuits. Zero existing targets cover small-characteristic noncommutative ABP black-box PIT.
- **`tools/novelty_grep.py`:** Searched `"characteristic p"`, `"small characteristic"`, `"1209.2408"` across `watch/snapshots/**` (`0` solutions for noncommutative ABP black-box PIT in small char).
- **`tools/isitsolved_watch.py query`:** `"noncommutative"`, `"finite field"` -> `0` solutions for small-char NC-ABP black-box PIT.
- **Literature & GitHub check (2013–Dec 2026):**
  - `arXiv:2609.34436v2` (Bhardwaj et al., Nov 8, 2026) & `openai/math` (`One-Rational-Matrix-Hitting-Point-for-Noncommutative-Formulas`, Sep 24, 2026): characteristic zero (or large characteristic) only.
  - `arXiv:2610.37677v1` (Lu, Oct 11, 2026): proves $p > \binom{d}{2}$ only and gives explicit mod-$2$ failure on $x_1^2$ at $(m, S) = (2, 3)$.
  - `ACDM20` (`MFCS 2020`, verified via `joshlf/pnp/PNP/ACDM20NoncommTracePITAtlas.lean`): invertible-image PIT (`Thm 2`) is quasipolynomial via `ROABP`; trace-image PIT (`Thm 5`) requires $\mathrm{char}(\mathbb{F}) = 0$ or $d < \mathrm{char}(\mathbb{F})$.
  - `gh search code "non-commutative ABP" "hitting set" "characteristic"`: confirms `cslib-frontier` (`NoncommABPGenerator.lean`) requires characteristic zero or sufficiently large characteristic, and secondary `novum-index` erroneously conflated `2610.37677v1`'s $p > \binom{d}{2}$ bound with "all characteristics". Status: **OPEN**.
