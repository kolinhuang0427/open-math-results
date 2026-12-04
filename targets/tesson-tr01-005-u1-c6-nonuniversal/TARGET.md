---
source: "Pascal Tesson & Denis Thérien, 'The Computing Power of Programs over Finite Monoids', ECCC TR01-005 (2001), Section 5 (Conclusion, p. 12) / J. Autom. Lang. Comb. 7(2):247–258 (2002), doi:10.25596/jalc-2002-247"
status: reported
owner: scout-10
updated: 2026-12-04T19:45:00Z
identifiers:
  - "ECCC:TR01-005"
  - "doi:10.25596/jalc-2002-247"
  - "U_1-wreath-C_6"
  - "non-universality"
---

# Non-Universality of the Wreath Product $U_1 \circ C_6$ (`tesson-tr01-005-u1-c6-nonuniversal`)

## Exact Problem Statement (`ECCC TR01-005`, Section 5, p. 12)

From Pascal Tesson and Denis Thérien, *"The Computing Power of Programs over Finite Monoids"*, `ECCC TR01-005` (2001, Section 5 *"Conclusion"*, p. 12; journal version *J. Autom. Lang. Comb.* **7**(2):247–258, 2002):

> *"For one, it is reasonable to hope that similar arguments could show that a monoid of the form $(U_1)^k \circ G$ has the PLP if $G$ is nilpotent. Indeed, nilpotent groups are the direct product of $p$-groups, the case covered by our theorem, but even the apparently simple case of $U_1 \circ C_6$ has so far eluded proof. It is not even known whether this monoid is non-universal."*

*(Scope note: This candidate settles the explicit non-universality question for $U_1 \circ C_6$ — and generalizes unconditionally to $(U_1)^k \circ G$ for every $k \ge 1$ and every finite abelian group $G$ — decoupled cleanly from the sibling Polynomial Length Property (PLP) question in [`tesson-tr01-005-u1-c6-universality`](../tesson-tr01-005-u1-c6-universality/TARGET.md).)*

### Exact Definitions (`TR01-005` §§2.1–2.2, `Tesson2001PlpBa2.lean` `WreathU1C2`/`IsUniversal`)

- $U_1 = (\{0, 1\}, \cdot)$ is the 2-element aperiodic semilattice monoid ($0\cdot x = x\cdot 0 = 0$, $1\cdot 1 = 1$); $C_6 = (\mathbb{Z}_6, +)$ is the cyclic group of order $6$.
- $U_1 \circ C_6 = U_1^{\mathbb{Z}_6} \rtimes \mathbb{Z}_6$ (`384` elements $(S, r)$ with $S \subseteq \mathbb{Z}_6$, $r \in \mathbb{Z}_6$) has identity $(\mathbb{Z}_6, 0)$ and product
  $$(S_1, r_1) \cdot (S_2, r_2) = (S_1 \cap (S_2 - r_1),\; r_1 + r_2 \bmod 6).$$
- Over any finite alphabet $A$ ($|A| \ge 2$), an $N$-input $M$-program of length $s \ge 0$ is $\phi = ((i_1, f_1), \dots, (i_s, f_s))$ with $i_t \in \{1, \dots, N\}$ and $f_t : A \to M$, together with $F \subseteq M$, recognizing $L(\phi, F) = \{z \in A^N : \prod_{t=1}^s f_t(z_{i_t}) \in F\}$. $M$ is *universal* if every $L \subseteq A^N$ is recognized by some $N$-input $M$-program (of arbitrary length).

## Origin Year & Connection to P vs NP

- **Origin year:** 2001 (`ECCC TR01-005` / *JALC* 2002; 25 years old).
- **Connection to P vs NP / Algebraic Complexity:** Programs over finite monoids characterize $\mathrm{NC}^1$, $\mathrm{ACC}^0$, and $\mathrm{CC}^0$. Separating composite-modulus wreath products like $U_1 \circ C_6$ from universal computation models Barrington–Beigel–Rudich's barrier between composite-modulus $\mathrm{ACC}^0[6]$ and $\mathrm{NC}^1$.

## Resolution Summary (`PROOF.md`, `verify.py`)

- **YES — $U_1 \circ C_6$ is unconditionally non-universal** over $A = \{0, 1\}$ (and hence over every finite alphabet $|A| \ge 2$).
- **Theorem 1:** For $m_0 = 40 \cdot 36^7 + 7 = 3{,}134{,}566{,}563{,}847$ and every $N \ge 2 m_0$, **no** $(U_1 \circ C_6)$-program of any finite length $s \ge 0$ recognizes the padded inner-product function $\mathrm{IP}_{2, m_0}(x, y) = \bigoplus_{j=1}^{m_0} (x_j \land y_j)$. Every program collapses on a non-empty subfiber $\mathcal{F}^*$ defined by $\le 6$ fixed coordinates and $\le 7$ mod-$6$ affine linear congruences, and an explicit $\le 11$-pair flip preserves $\mathcal{F}^*$ while flipping $\mathrm{IP}_{2, m_0}$.
- **Theorem 2:** The exact same method proves $(U_1)^k \circ G$ is unconditionally non-universal for every $k \ge 1$ and every finite abelian group $G$ (and a Remark shows the opposite wreath order $C_6 \circ U_1$ of order $72$ is also non-universal in $1$ restriction step).

## Gate 1 Novelty Receipt (`2026-12-04`)

- Checked `ls targets/` (no duplicate settlement; sibling [`tesson-tr01-005-u1-c6-universality`](../tesson-tr01-005-u1-c6-universality/TARGET.md) is `screened` and keeps Part 2 PLP), `.venv/bin/python tools/novelty_grep.py`, `.venv/bin/python tools/isitsolved_watch.py query "U1 C6"`, Tesson–Thérien (`cs/0701154`), and web/citation checks through Dec 2026 (`notes/lit-check.md`): non-universality of $U_1 \circ C_6$ remained open.
