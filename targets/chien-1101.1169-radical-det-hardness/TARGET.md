---
source: "Steve Chien, Prahladh Harsha, Alistair Sinclair, and Srikanth Srinivasan, 'Almost Settling the Hardness of Noncommutative Determinant', arXiv:1101.1169v1 (Section 6 Discussion & Section 5, lines 858–876 & 1010–1036) / STOC 2011"
status: reported
owner: attack-2
attack_started: 2026-12-12T04:06:41Z
updated: 2026-12-12T04:53:00Z
identifiers:
  - "arXiv:1101.1169"
  - "CHSS11-STOC"
---

# Hardness Conditions on the Radical for Noncommutative Determinant (`chien-1101.1169-radical-det-hardness`)

## Exact Verbatim Statement

From `tools/.arxiv_cache/eprint/1101.1169/smalldet.tex`, Section 6 (*Discussion*, lines 866–874) and Appendix B (*Computing the determinant over a given algebra*, lines 968–1031):

> Theorem~\ref{thm_det_algo} shows that even when given the algebra $A$ as input, the determinant remains efficiently computable as long as $A/R(A)$ is commutative and $A$ has bounded nilpotence index. How close is this to being a characterization of algebras over which the determinant is polynomial-time computable (under reasonable complexity assumptions) when the algebra is part of the input? More generally, can one come up with suitable conditions on the radical $R(A)$ under which computing the determinant over $A$ is hard even when $A/R(A)$ is commutative?

*(Explicit scope & prior-art note: Section 6 lines 859–864 — the fixed-dimension characteristic-0 / $\mathbb{Q}$ dichotomy — was previously resolved by Bläser (`ECCC TR12-142` / *ICALP 2013*, `doi:10.1007/978-3-642-39206-1_15`) and Gentry (`ECCC TR14-105` / *CCC 2014*), and is explicitly excluded from our claims. For the input-algebra problem, Bläser `TR12-142` Theorem 5 already established `#P`-hardness (char $0$) / `Mod_p P`-hardness (char $p$) when $\mathrm{nil}(\mathrm{com}(A)) \ge 3m/2$ (hence also $\Theta(n^\epsilon)$ by diagonal-$1$ padding), and Theorem 7 gave an $n^{O(r)}$ algorithm over perfect fields for a strictly larger complete ideal of noncommuting elements $J$ ($B + Z(A) + J = A$), with §6 explicitly leaving open replacing $J$ by $\mathrm{com}(A)$ itself. Section 6 lines 851–857 on Godsil–Gutman estimators and a complete dichotomy for all intermediate input-algebra families with unbounded $k(A)$ lacking a distinguished chain are likewise not claimed.)*

## Origin Year & P-vs-NP Connection

- **Origin year:** **2011** (`arXiv:1101.1169v1`, 6 Jan 2011; *STOC 2011*; upper-bound gap reiterated in Bläser `ECCC TR12-142` / *ICALP 2013* §6).
- **Connection to P vs NP / VP vs VNP:** Directly maps the boundary between Valiant's determinant ($\mathsf{VBP}/\mathsf{P}$) and permanent ($\mathsf{VNP}/\#\mathsf{P}$-hard) under noncommutative radical extensions with $A/R(A)$ commutative when the algebra $A$ is given as part of the input.

## Gate 1 & Gate 2 Novelty Receipt

- **Checked at:** `2026-11-29T11:36:00Z` (`scout-11`), `2026-12-12T04:07Z` (`attack-2`), `2026-12-12T04:31Z` (`watch-2`, `notes/novelty-gate2.md`), & `2026-12-12T04:32Z` (`watch-3`, `notes/novelty-gate2-watch3.md`).
- **Intervening literature (2011–2026):** Bläser (`TR12-142` / *ICALP 2013*) and Gentry (`TR14-105` / *CCC 2014*) settled the fixed-dimension $\mathbb{Q}$-dichotomy, and Bläser `TR12-142` proved Theorem 5 (linear/padded-$\Theta(n^\epsilon)$ `#P`/`Mod_p P`-hardness in $\mathrm{nil}(\mathrm{com}(A))$) and Theorem 7 ($n^{O(r)}$ over perfect fields for the larger ideal $J$), leaving open in §6 replacing $J$ by $\mathrm{com}(A)$. Neither Bläser nor any 2011–2026 citer (`S2 1101.1169` 21/21, `S2 I&C15` 19/19, `S2 CCC14` 9/9, `OC`, `arXiv`, `ECCC 2026`) resolves Theorems 1, 2, or 4 below.

## Candidate Resolution Summary

See [`PROOF.md`](PROOF.md) and zero-float [`verify.py`](verify.py) (`PASS` under `.venv/bin/python -B -W error -u`, AST `FLOATS: []`, `DIVS: []`):
1. **Theorem 1 (Optimal Upper Bound via $k(A) = \mathrm{nil}(I(A))$ over Arbitrary Fields — Closing CHSS11 §6 & Bläser `TR12-142` §6):** For *every* finite-dimensional associative algebra $A$ over *any* field $\mathbb{F}$ (arbitrary characteristic, unital or non-unital, removing both Bläser Theorem 7's perfect-field/Wedderburn–Malcev requirement and its larger ideal $J$) with commutator ideal $I(A) = \langle [A, A] \rangle_A$ satisfying $I(A)^k = 0$, $\det_A(M)$ is computed deterministically in $O(k n^{2k+2} (D+1)^{2k}) = (n D)^{O(k)}$ field ops ($\mathrm{poly}((n D)^k, b)$ bit-complexity over $\mathbb{Q}, \mathbb{F}_q$) via an exact cocycle-defect telescoping identity over $C^{\otimes (t+1)}$ + Berkowitz. Directly yields $\det_A \in \mathsf{P}$ ($O(n^6 D^4)$) for all commutative-radical algebras over perfect fields ($k \le 2$; sharp via an explicit inseparable char-$p$ counterexample) and strictly separates Theorem 1 from both CHSS11 Theorem `thm_det_algo` and Bläser Theorem 7 via the local algebra $W_d(\mathbb{F}) = \mathbb{F}\langle x, y, z\rangle/([x, y]-z, xz, zx, yz, zy, z^2, x^d, y^d)$ where every complete ideal $J$ has $\mathrm{nil}(J) \ge d \to \infty$ yet $k(W_d) = 2$ ($\det_{W_d} \in O(n^6 d^8)$!).
2. **Theorem 2 (Distinguished & Annihilated Radical Chains — `#W[1]`, `W[1]`/`NP` Decision Hardness, and $(n D)^{\Omega(k / \log k)}$ ETH Bound):** Exact reduction $\lambda(\det_{\tilde A}(M)) = (-1)^m \#\mathrm{PartOcc}(\pi, \sigma, \{S_t\})$ (and $\det_{\tilde A}(M') = (-1)^m \#\mathrm{PartOcc} \cdot r_0 \cdots r_{2m+1}$ for annihilated chains) proving `#W[1]`-hardness, `W[1]`-hardness & `NP`-hardness even for **decision $\det_A(M') \neq 0$**, and an **$(n D)^{\Omega(k / \log k)}$ ETH lower bound** nearly matching Theorem 1, realized by local $\tilde U_{2m+3}(\mathbb{Q})$, $U_{2m+1}(\mathbb{Q})$, any length-$2m$ Peirce radical chain, and 2-generator $\mathbb{Q}\langle x, y\rangle/\mathfrak{m}^{c\log_2 n}$.
3. **Theorem 3 (Direct Length-$m$ $M_2$-Chain Framework for Local Algebras, Complementing Bläser `TR12-142` Theorem 5):** Elementary subquotient-lifting $M_2$-chain reduction recovering `#P`-hardness ($\mathbb{Q}$) and `Mod_p P`-hardness ($\mathbb{F}_p$, $p > 2$) for $k = \Theta(n^\epsilon)$ ($\forall \epsilon \in (0, 1)$) across three explicit local algebra families ($A/R(A) \cong \mathbb{F}$): linear-dimension truncated loop algebra $L_{m+1}$ ($\dim = 4m+1$), local $\tilde U_{2m+2}$, and 2-generator quantum plane $Q_{m+1}$.
4. **Theorem 4 (Self-Contained `#k-CLIQUE` & `#PartHom(H, G)` Full-Algebra Identity):** Exact identity $\det_{A_{m, N}}(M) = \#\mathrm{PartHom}(H, G) \cdot E_{F_0, F_m}$ (all signs $+1$, zero in all other entries) over local $A_{m, N}$.
