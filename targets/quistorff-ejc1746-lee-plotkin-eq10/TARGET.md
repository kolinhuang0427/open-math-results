---
status: reported
outcome: proved
owner: scout-2
source: "Jörn Quistorff, Some remarks on the Plotkin bound, The Electronic Journal of Combinatorics 10 (2003), #N6, pp. 1–8"
doi: "10.37236/1746"
identifiers:
  - "doi:10.37236/1746"
vor_url: "https://www.combinatorics.org/ojs/index.php/eljc/article/view/v10i1n6"
license: "Diamond OA (author-retained copyright, E-JC; zero paywalled journal extension)"
updated: "2026-12-26T00:10:23Z"
---

# Quistorff (2003) — Exact Formula for the Lee-Metric Plotkin Function (Equality in Eq. (10))

## Source and Publication Metadata

- **Paper:** Jörn Quistorff, *"Some remarks on the Plotkin bound"*, *The Electronic Journal of Combinatorics* **10** (2003), `#N6`, pp. 1–8.
- **DOI:** `10.37236/1746`
- **VoR URL:** `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v10i1n6` (PDF: `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v10i1n6/pdf`, 8 pp.)
- **Dates (VoR PDF p. 1 verbatim):** `Submitted: Nov 24, 2001; Accepted: Jun 17, 2003; Published: Jun 27, 2003`.
- **Dates (OJS metadata):** `citation_date: 2003/06/27`, `DC.Date.created: 2003-06-27` (with `DC.Date.issued: 2003-01-06` placeholder and `DC.Date.dateSubmitted: 2012-01-17` OJS migration stamp).
- **License:** Diamond OA (*E-JC* author-retained copyright; pre-March 31, 2018 publication release agreement granting *E-JC* an irrevocable royalty-free publication/distribution/archiving license; zero paywalled journal extension).

## Exact Target Statement

For $K = \mathbb{Z}/q\mathbb{Z}$ (elements represented by $\{0, \dots, q-1\} \subseteq \mathbb{Z}$) with the Lee metric $d_L(x, y) = \min\{|x - y|, q - |x - y|\}$ (eq. (3), p. 2), and $u \in \mathbb{N} \setminus \{1\}$ with $J := \{0, \dots, u-1\}$, the paper defines (eq. (1), p. 1; Section 3, p. 3):

$$P_q^L(u) := \max \left\{ \sum_{\{j,k\} \subseteq J} d_L(v^{(j)}, v^{(k)}) \;\middle|\; (v^{(0)}, \dots, v^{(u-1)}) \in (\mathbb{Z}/q\mathbb{Z})^u \right\},$$

with the convention $P_q^L(0) = P_q^L(1) = 0$ (p. 6). For $u \in \mathbb{N} \setminus \{1\}$, the paper also defines (p. 4):

$$N_q^L(u) := \begin{cases} \frac{u^2 - 1}{8} q & \text{if } u \text{ is odd}, \\[4pt] \frac{u(u - 2)}{8} q + \frac{u}{2} \left\lfloor \frac{q}{2} \right\rfloor & \text{if } u \text{ is even}, \end{cases}$$

and proves in Theorem 5 (p. 5) that $P_q^L(u) = N_q^L(u)$ whenever $q$ is even or $f(u)q \ge u - 1$ (where $f(u) = 1$ for odd $u$ and $f(u) = 2$ for even $u$).

On pp. 6–7, **Theorem 6** and the conjecture immediately following its proof read verbatim:

> **Theorem 6** *Let $q, u \in \mathbf{N} \setminus \{1\}$ and $q$ be odd. Let $u = aq + b$ with $a, b \in \mathbf{N}_0$ and $b < q$. Then*
> $$P_q^L(u) \ge a(u + b)\frac{q^2 - 1}{8} + P_q^L(b) \qquad (10)$$
>
> *One might conjecture equality in (10).*

## Verdict

**`YES` (`PROVED`)** — equality holds in (10) for **all** odd integers $q \ge 3$ and **all** integers $u \ge 2$ (and trivially for $u \in \{0, 1\}$ with $a = 0, b = u$):

$$P_q^L(u) = a(u + b)\frac{q^2 - 1}{8} + P_q^L(b) = \begin{cases} \dfrac{q u^2 - (q a^2 + 2ab + 2b)}{8} & \text{if } b \text{ is even}, \\[10pt] \dfrac{q u^2 - (q a^2 + q + 2ab)}{8} & \text{if } b \text{ is odd}. \end{cases}$$

See [PROOF.md](PROOF.md) for the complete self-contained elementary proof via the alternating cyclic transform $Z_j = \sum_{t=0}^{q-1} (-1)^t c_{j + mt}$ ($q = 2m + 1$) and [verify.py](verify.py) for the zero-float exact verification script.

## Scope and Non-Claims

- We prove exact equality in (10) for all odd $q \ge 3$ and all $u = aq + b$ with $a, b \in \mathbb{Z}_{\ge 0}$, $0 \le b < q$ (including the degenerate cases $u = 0, 1$ where both sides equal $0$). Together with Theorem 5 (which covers all even $q \ge 2$), this completely determines $P_q^L(u)$ for all $q \ge 2$ and all $u \ge 0$.
- In particular, equality in (10) strictly improves on the floored Wyner–Graham bound $\lfloor Q_q^L(u) \rfloor = \lfloor u^2(q^2-1)/(8q) \rfloor$ for cases with $u > q$ as well (for example, $P_{11}^L(16) = 348 < 349 = \lfloor Q_{11}^L(16) \rfloor$, verified in [verify.py](verify.py)).
- We do **not** claim priority over unpublished or paywalled follow-up papers (in particular Quistorff's own *Discrete Appl. Math.* 2006 paper, `doi:10.1016/j.dam.2006.01.009`), nor do we derive new tables of $A_q^L(n, d)$ or characterize the full set of extremal tuples achieving $P_q^L(u)$.
