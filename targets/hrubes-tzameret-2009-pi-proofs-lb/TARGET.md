---
source: "CCC 2009 (DOI:10.1109/CCC.2009.9) & SICOMP 44(2):340-383, 2015 (DOI:10.1137/130917788 / arXiv:1112.6265); surveyed in Pitassi-Tzameret arXiv:1607.00443v1 / ACM SIGLOG News 3(3) 2016 (SigLog-PIT.tex L23-145, SigLog-conclusion.tex L17-19)"
status: reported
owner: attack-34
updated: 2026-12-07T07:12:00Z
identifiers:
  - "DOI:10.1109/CCC.2009.9"
  - "DOI:10.1137/130917788"
  - "arXiv:1112.6265"
  - "arXiv:1607.00443v1"
  - "DOI:10.1145/2984450.2984455"
---

# Proof-Size Lower Bounds for PI Proofs ($\mathbb{P}_f$ and $\mathbb{P}_c$) of Polynomial Identities

## Primary Source & Verbatim Statement

- **Primary source:** Pavel Hrubeš and Iddo Tzameret, *The Proof Complexity of Polynomial Identities*, *Proc. 24th IEEE Conference on Computational Complexity (CCC 2009)* (`DOI:10.1109/CCC.2009.9`, Section 3.4 and Appendix C.3); and *Short Proofs for the Determinant Identities*, *STOC 2012* / *SIAM J. Comput.* 44(2):340–383 (2015) (`DOI:10.1137/130917788`, [`arXiv:1112.6265`](https://arxiv.org/abs/1112.6265)); surveyed in Toniann Pitassi and Iddo Tzameret, *Algebraic Proof Complexity: Progress, Frontiers and Challenges*, [`arXiv:1607.00443v1`](https://arxiv.org/abs/1607.00443v1) (*ACM SIGLOG News* 3(3):21–43, 2016; `DOI:10.1145/2984450.2984455`), local TeX cache `tools/.arxiv_cache/eprint/1607.00443/{SigLog-PIT.tex,SigLog-conclusion.tex}`.
- **Verbatim questions (`CCC 2009` Section 3.4 & Appendix C.3; `SigLog-PIT.tex` L26–30 & `SigLog-conclusion.tex` L17–19):**
  > "For the algorithm of Kayal and Saxena [KS07] the problem is open (see discussion in the appendix, Section C.3). The algorithm of Kayal and Saxena is an example of an elegant algorithm that cannot be prima facie formalized as an equational proof." (Hrubeš–Tzameret, *CCC 2009*, Section 3.4)
  >
  > "Can we efficiently *prove* polynomial identities? And specifically, is there a sequential proof system admitting polynomial-size proofs for all polynomial identities?" (`SigLog-PIT.tex` L27–29)
  >
  > "Lower bounds on PI proofs of polynomial identities? Almost no lower bound is known for these 'algebraic fragments' of Frege and Extended Frege." (`SigLog-conclusion.tex` L18)
- **System definition (`SigLog-PIT.tex` L50–93):**
  Lines of a $\mathbb{P}_f(\mathbb{F})$ proof are equations $F = G$ between algebraic formulas over a field $\mathbb{F}$. Inference rules are Symmetry ($\frac{F=G}{G=F}$), Transitivity ($\frac{F=G\;\; G=H}{F=H}$), and Congruence ($\frac{F_1=G_1\;\; F_2=G_2}{F_1 \circ F_2 = G_1 \circ G_2}$ for $\circ \in \{+, \cdot\}$); axioms are reflexivity ($F=F$), commutativity/associativity of $+,\cdot$, distributivity ($F\cdot(G+H) = F\cdot G + F\cdot H$), $F+0=F$, $F\cdot 0=0$, $F\cdot 1=F$, and field table identities $a \circ b = c$ ($a,b,c \in \mathbb{F}$). $\mathbb{P}_c(\mathbb{F})$ operates identically on algebraic circuits (with subcircuit merging). Over $\mathbb{F}_2$, $\mathbb{P}_f(\mathbb{F}_2)$ + Boolean axioms $x_i^2 + x_i = 0$ is equivalent to `Frege`, and $\mathbb{P}_c(\mathbb{F}_2)$ + Boolean axioms is equivalent to `Extended Frege` (`SigLog-PIT.tex` L132–142).

## Candidate Resolution Summary (`PROOF.md` & `verify.py`)

- **Resolved Open Problem (Hrubeš–Tzameret *CCC 2009*, Section 3.4 & Appendix C.3):** [`PROOF.md`](./PROOF.md) proves **Theorem 1**: every identically zero $\Sigma\Pi\Sigma(k)$ formula $C(x_1, \dots, x_n)$ of degree $d$ and top fan-in $k$ over **any field $\mathbb{F}$** (finite or infinite, of characteristic $0$ or $p > 0$) admits a division-free $\mathbb{P}_c(\mathbb{F})$ proof of total size $(n + 1)^{O(k)} \cdot (k(d + 1))^{O(k^2)}$ — polynomial in $n$ and $d$ for every constant $k$, uniformly across all characteristics (including $\mathbb{F}_p$ and $\mathbb{F}_2$, where Kayal–Saxena's unbounded-rank families defeat rank-based polynomial-size proofs). Combined with Hrubeš–Tzameret (2015, Theorem 2.2 / Corollary 2.3; `arXiv:1112.6265`, Theorem 5 / Theorem 21), this also gives polynomial-size depth-$O(\log^2(nd))$ $\mathbb{P}_c(\mathbb{F})$ proofs, and over $\mathbb{F}_2$ polynomial-size $\mathrm{NC}^2$-Frege proofs. The proof bypasses Appendix C.3's iterative-division obstacle via one-shot binomial Bézout partial fractions (Lemma 4) lifted across Kayal–Saxena local-ring towers $R_t$ via an explicit nilpotency proof $M^{D_t} \in \langle S_1, \dots, S_t \rangle$ (Lemma 3), $x_1$-homogenization with $x_1$-free linear denominators (Lemma 5), $w'$-power-series division elimination (Lemma 6), and a non-recursive $r$-tuple structure-constant finite-field extension elimination $\mathbb{P}_c(\mathbb{F}_{q^r}) \to \mathbb{P}_c(\mathbb{F}_q)$ (Lemma 7).
- **Honest Scope (What Remains Open):** Superpolynomial **lower bounds** for unrestricted $\mathbb{P}_f(\mathbb{F})$, unrestricted $\mathbb{P}_c(\mathbb{F})$, or general (non-analytic) depth-3 $\mathbb{P}_f(\mathbb{F})$ remain open. Likewise, whether **formula** proofs $\mathbb{P}_f(\mathbb{F}_p)$ (without circuit DAG sharing) achieve polynomial size for all $\Sigma\Pi\Sigma(k)$ identities in positive characteristic (e.g., Kayal–Saxena Lemma 2.3 over $\mathbb{F}_2$) remains open.
- **Mechanical Verification:** [`verify.py`](./verify.py) (standalone pure stdlib, 0 floats, 0 `ast.Div`) implements the full constructive compiler and an independent syntactic line-by-line $\mathbb{P}_c(\mathbb{F})$ checker across Suites 0–4 (all 7 Lemmas, 11 end-to-end formally verified proofs over $\mathbb{Q}$, $\mathbb{F}_2$, $\mathbb{F}_3$ up to height-3 local-ring towers $R_3$, simple minimal $k = 4$ identities, and affine non-homogeneous identities, exact KS07 unbounded-rank verification, and 5 adversarial negative verifier tests).

## Gate 1 Novelty Receipt

- `tools/novelty_grep.py`: 0 targets or claims on `PI proofs` / `P_f` / `P_c` (`watch/snapshots/discovered` entries for `Tzameret` cover `IPS_LIN`/`AC0[p]-Frege`, not `PI proofs`).
- `tools/isitsolved_watch.py query`: 0 relevant hits for `PI proofs` / equational `P_f`, `P_c`.
- **Citing-literature check (all 9 OpenCitations citers of `10.1109/CCC.2009.9`, 36 citers of `10.1137/130917788`, and 12 citers of `10.1145/2984450.2984455`, 2009–2026):**
  - **Hrubeš–Tzameret (2009/2015):** Proved lower bounds only on restricted fragments (analytic depth-3 formulas, non-cancelling / monotone, one-way proofs) and proved depth reduction (`Theorem thm:depth-reduction`) + quasi-polynomial $\mathbb{P}_f$ simulation of $\mathbb{P}_c$ and short proofs of $\det(AB)=\det(A)\det(B)$; left simulation of Kayal–Saxena (2007) explicitly open (`CCC 2009`, Section 3.4 & Appendix C.3).
  - **Impagliazzo–Mouli–Pitassi (*LICS 2020*), Govindasamy–Hakoniemi–Tzameret (*FOCS 2022*), Andrews–Forbes (*STOC 2022*), Hakoniemi–Limaye–Tzameret (*STOC 2024*):** Prove lower bounds on low-depth **IPS** / **PC** refutations of unsatisfiable ideals (`1 \in \langle f_1,\dots,f_m\rangle`), not general $\mathbb{P}_f$ / $\mathbb{P}_c$ equational proofs of polynomial identities (`F = G`).
  - **Tzameret–Cook (2021, `10.1145/3431922`) & Grochow–Pitassi (2018, `10.1145/3230742`):** Address uniform integral determinant proofs and PIT-axioms; neither simulates Kayal–Saxena's depth-3 PIT algorithm in $\mathbb{P}_c(\mathbb{F})$ over arbitrary fields, and superpolynomial lower bounds for unrestricted $\mathbb{P}_f$ / $\mathbb{P}_c$ remain open.

## Why It Matters for P vs NP

- Isolates the **pure algebraic core of Frege and Extended Frege**: over $\mathbb{F}_2$, $\mathbb{P}_f$ and $\mathbb{P}_c$ are literally `Frege` and `Extended Frege` stripped of $x_i^2 + x_i = 0$ (`SigLog-PIT.tex` L132–142), yet already enjoy Valiant-style depth reduction to $O(\log^2 n)$ depth (`thm:depth-reduction`) and sit right at the $\mathrm{PIT} \in^? \mathrm{NP}$ witness frontier.
- Resolving the simulation of Kayal–Saxena's local-ring PIT algorithm inside $\mathbb{P}_c(\mathbb{F})$ over arbitrary fields demonstrates that circuit PI proofs (and $\mathrm{NC}^2$-Frege over $\mathbb{F}_2$) can internalize non-rank-based algebraic-geometric PIT techniques even in positive characteristic where rank bounds grow as $\Omega(\log d)$.
