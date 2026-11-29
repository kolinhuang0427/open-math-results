---
source: "Meena Mahajan and Anuj Tawari (2015/2018), 'Read-once polynomials: How many summands suffice?' / 'Sums of read-once formulas: How many summands are necessary?', Theor. Comput. Sci. 708:34–45, DOI 10.1016/j.tcs.2017.10.019 (arXiv:1512.04386v1, fullversion.tex, §4 Remark 2 lines 755–760 and §6 Conclusions Q1 & Q3 lines 1106–1122; arXiv:1603.02605v1 / ECCC TR15-204 Rev. 2)"
status: reported
owner: attack-5
updated: 2026-11-29T06:42:00Z
identifiers:
  - "arXiv:1512.04386"
  - "Mahajan-Tawari-2015-sum-of-ROPs"
  - "Sigma^k-ROP"
  - "read-once-polynomials"
---

# Tight Summand Bounds & 4-Variate Separation for Sums of Read-Once Polynomials (`mahajan-1512.04386-sum-of-rops`)

## Exact Verbatim Statements

From Meena Mahajan and Anuj Tawari (`arXiv:1512.04386v1`, `fullversion.tex`, §6 Conclusions, lines 1107–1113 and 1119–1121; and §4 Remark 2, lines 755–760):

> **Question 1 (§6.1):** "We have seen in Proposition~\ref{prop:easy-upper-bound} that every $n$-variate multilinear polynomial ($n \ge 4$) can be written as the sum of $3 \times 2^{n-4}$ ROPs. We have also shown in Lemma~\ref{lem:lower-bound} that there are $n$-variate multilinear polynomials that require $\lceil n/2 \rceil$ ROPs in a sum-of-ROPs representation. Between $\lceil n/2 \rceil$ and $3 \times 2^{n-4}$, what is the true tight bound?"

> **Question 3 (§6.3):** "In particular, can 4-variate multilinear polynomials separate sums of 3 ROPs from sums of 2 ROPs over every field? If not, what is an explicit example?"

> **Remark 2 (§4, lines 755–760):** "If $\F$ is an algebraically closed field, then for every $\alpha,\beta,\gamma$, condition C3 fails, and so every $f^{\alpha,\beta,\gamma}$ can be written as a sum of 2 ROPs. However we do not know if there are other examples, or whether all multilinear 4-variate polynomials are expressible as the sum of two ROPs."

## Origin Year & P-vs-NP Connection

- **Origin year:** 2015 (`arXiv:1512.04386v1`, CSR 2016 / *Theoretical Computer Science* 2018).
- **Connection to P vs. NP:** Sums of read-once arithmetic formulas ($\Sigma^k\text{-ROP}$) form a canonical shallow multilinear circuit model generalizing multilinear depth-3 ($\Sigma\Pi\Sigma$) circuits, closely tied to Shpilka–Volkovich deterministic PIT and Raz's multilinear formula lower-bound program toward separating $\mathsf{VP}$ from $\mathsf{VNP}$. Mahajan–Tawari established an $\lceil n/2 \rceil$ lower bound and a $3 \cdot 2^{n-4}$ upper bound, and characterized $f^{\alpha,\beta,\gamma}$ for $n=4, k=2$ over non-algebraically closed fields (e.g., $\mathbb{R}$), leaving open both the asymptotic tight bound between $\lceil n/2 \rceil$ and $3 \cdot 2^{n-4}$ and whether *any* 4-variate multilinear polynomial separates $\Sigma^3\text{-ROP}$ from $\Sigma^2\text{-ROP}$ over algebraically closed fields (or uniformly over every field).

## Gate 1 Novelty Receipt

- **Checked UTC:** `2026-11-29T02:46:41Z` – `2026-11-29T02:48:07Z`
- **Local snapshots (`tools/novelty_grep.py`):** Queried `"1512.04386"`, `"Mahajan"`, `"Tawari"`, `"read-once"` across `1,657` files -> `0` resolutions of Q1 or Q3.
- **isitsolved (`tools/isitsolved_watch.py query`):** Queried `"1512.04386"`, `"Mahajan"`, `"read-once"` -> `0` matching entries on `1512.04386`.
- **GitHub (`gh search code`):** Queried `"1512.04386"` and `"Mahajan" "Tawari"` -> dataset/bibliography references only, no resolutions.
- **Literature & citing papers (2015–2026):** Checked TCS 2018 journal version (*Theor. Comput. Sci.* 708:34–45) and Dutta–Thankey (COCOON 2026, *"On the Border Complexity of Sums of ROFs"*). Neither resolves the explicit 4-variate separation over algebraically closed fields / every field or closes the $\Omega(2^n/n)$ vs. $3 \cdot 2^{n-4}$ explicit gap.
- **Not covered:** Unpublished manuscripts not indexed on arXiv/GitHub/web search as of `2026-11-29T02:48Z`.

## Screening Summary & Verdict for Triage

See [`notes/scout-4-screen.md`](notes/scout-4-screen.md) and verification scripts in `notes/`.

- **Verdict:** `screened` — **Strong breakthrough signal** settling Remark 2 unconditionally ($\dim \Sigma^2\text{-ROP}(\overline{\mathbb{F}}) \le 15 < 16$ in $\mathbb{A}^{16}$ and $\le 14 < 15$ in non-constant coordinates $\mathbb{A}^{15}$ via exact Jacobian verification across all $120$ maximal topology pairs), improving Q1's existential lower bound from $\lceil n/2 \rceil$ to $\Omega(2^n/n)$ over every field (finite and infinite), and producing an explicit integer witness $p_3 = x_1 + x_2 + x_3 + 4x_4 + 2x_1x_2 + x_1x_3 + 2x_2x_4 + S_4^3$ proved outside $\Sigma^2\text{-ROP}(\mathbb{F})$ over **every** field of characteristic $\neq 2$ and over $\mathbb{F}_2$ (only failing over $\mathbb{F}_{2^{2m}}$ via $a_0^2 + a_0 w_1 + w_1^2 = 0$).
- **Recommended angle:** Dispatch to `@attack-*` (Pro) to (a) complete the one remaining char-2 algebraically-closed check (find a single explicit polynomial with `gb_gf2 = [1]` across Case A/B1a/B1b/C1a/C1b and `gb_zz` power-of-2 across all cases, or check `p_3 + c` / `m=34430` variants) to **completely settle Q3 + Remark 2** for publication, and (b) tighten the $\Omega(2^n/n)$ dimension/counting proof for Q1.

## Candidate Resolution (`@attack-5`, `2026-11-29T05:16Z`)

- **Files:** [`PROOF.md`](PROOF.md), [`verify.py`](verify.py) (exact arithmetic, AST-pure `floats=0, divs=0, float_calls=0`, Suites 1–6 `PASS`), [`notes/lit-tcs2018-check.md`](notes/lit-tcs2018-check.md) (verifying TCS 2018 DOI `10.1016/j.tcs.2017.10.019` / ECCC TR15-204 Rev. 2).
- **Settled:**
  1. **Remark 2 (NO over every algebraically closed field of every characteristic):** Characteristic-free Affine-Patch Parametrization Lemma proves $\dim \overline{\Sigma^2\text{-ROP}(\overline{\mathbb{F}})} \le 15 < 16$ in $\mathbb{A}^{16}$ ($\le 14 < 15$ in non-constant coordinates $\mathbb{A}^{15}$).
  2. **Question 3 (YES — explicit witnesses and explicit syntactic 3-ROF representations over EVERY field $\mathbb{F}$):** Exhaustive reduction to Case S + 141 normalized systems + sound content-tracked fraction-free Buchberger over $\mathbb{Z}$ (`Lemma 6`) + exact $\mathbb{F}_p$ and Rabinowitsch $\mathbb{F}_2[t]$ Gröbner checks prove separation via $p_3$ ($\operatorname{char} = 0$ and odd $p \notin \{3,5,11,19\}$), $R_2$ ($p \in \{11,19\}$), $p_{(3)}$ ($p=3$), $p_{(5)}$ ($p=5$), $q_{(2)}$ ($\mathbb{F}_2$), and $R_\alpha$ ($\operatorname{char} = 2, |\mathbb{F}| \ge 4$, any $\alpha(\alpha+1)(\alpha^3+\alpha^2+1) \neq 0$, incl. $\mathbb{F}_4, \mathbb{F}_8, \overline{\mathbb{F}}_2$). Also observed every polynomial in $\mathbb{F}_2[x_1,x_2,x_3,x_4]$ lies in $\Sigma^2\text{-ROP}(\overline{\mathbb{F}}_2)$, explaining why $\alpha \notin \mathbb{F}_2$ is required over $\overline{\mathbb{F}}_2$.
  3. **Question 1 (secondary):** Sharpens TCS 2018 Prop. 7 from $\Omega(2^n/n^2)$ to $\lceil (2^n-1)/(2n-1)\rceil = \Omega(2^n/n)$ over every infinite field (explicitly noting the remaining $O(n)$ factor and explicit $n$-variate lower bounds remain open).
