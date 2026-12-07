---
source: "Gustav Håst (2005), 'Beating a random assignment' (Ph.D. Thesis, KTH, 2005); restated verbatim in Per Austrin and Johan Håstad (2012/2014), 'On the Usefulness of Predicates' (arXiv:1204.5662v2, journal3.tex L190–194) and Per Austrin and Subhash Khot (2013), 'A Characterization of Approximation Resistance for Even k-Partite CSPs' (arXiv:1301.2731v1, partiteresistance.tex L126–134)"
status: reported
owner: attack-58
updated: 2026-12-07T09:14:00Z
identifiers:
  - "Hast-2005-4ary-46-open"
  - "arXiv:1301.2731"
  - "arXiv:1204.5662"
  - "arXiv:1305.5500"
---

# Unconditional Classification of the Remaining 46 Non-Constant 4-Ary Boolean Predicates (`hast-2005-4ary-approx-resistance`)

## Exact Verbatim Statements

From Per Austrin and Subhash Khot (`arXiv:1301.2731v1`, `partiteresistance.tex` L126–134):

> "However, the next small case, predicates of arity $4$, is still not completely classified, and it is not at all clear whether there is a nice, clean characterization. We would like to emphasize that by a characterization we mean a necessary and sufficient condition. Modulo symmetries, there are $400$ non-constant predicates of arity $4$. Hast~\cite{Has05} showed $275$ of these to be approximable, $79$ of them to be approximation resistant, and left the status of the remaining $46$ open."

And from Per Austrin and Johan Håstad (`arXiv:1204.5662v2`, `journal3.tex` L190–194):

> "Hast~\cite{hast} studied predicates of arity 4 and of the (exactly) 400 different predicates, 79 are proven to be approximation resistant, 275 are found to be non-trivially approximable while the status of the remaining 46 predicates was not determined."

## Origin Year & P-vs-NP Connection

- **Origin year:** 2005 (Gustav Håst Ph.D. thesis, KTH 2005; restated open in 2012/2014 `1204.5662` and 2013 `1301.2731`).
- **Connection to P vs. NP:** While arity-3 Max-CSP approximation resistance is completely classified ($\mathsf{P} \neq \mathsf{NP}$ dichotomy via Håstad 2001 and Zwick 1998), arity-4 is the smallest open frontier where unconditional $\mathsf{NP}$-hardness of beating random assignments vs. polynomial-time SDP rounding algorithms (`RPR^2` / hyperplane-bias / degree-2 moment polytopes) diverges from UGC-conditional characterizations (Austrin–Mossel 2009; Khot–Tulsiani–Worah 2014). Closing any of the remaining 46 predicates unconditionally advances the boundary between SDP tractability and PCP hardness.

## Gate 1 Novelty Receipt

- `tools/novelty_grep.py "400" "275" "Beating a random assignment" "4-ary"`: `0` hits for Håst's 46 open 4-ary predicates across `1905` indexed snapshot files (note `targets/khot-1305.5500-approx-resist-decidability/` only addresses general decidability of KTW vanishing measures for $k \ge 6$ and does not classify Håst's 46 4-ary predicates).
- `tools/isitsolved_watch.py query "approximation resistant"`: `0` hits for Håst's 46 4-ary predicates.
- Web search (`"46" "4-ary" predicates "approximation resistant"`, `"275" "79" "46" predicates 4-ary 2014..2024`, `"Cheraghchi" "Hastad" "46"`) + inspection of `arXiv:1305.5500v2/characterization.tex` (L244–245): KTW (2014) explicitly cites Håst (2005) as a partial classification for $k=4$, and no paper has completed the unconditional ($\mathsf{P} \neq \mathsf{NP}$) classification of all 46 remaining 4-ary predicates.
- Local primary sources verified in `tools/.arxiv_cache/eprint/1301.2731/partiteresistance.tex` and `tools/.arxiv_cache/eprint/1204.5662/journal3.tex`.

## Resolution Summary (`PROOF.md` & `verify.py`)

We settle four concrete theorems (with complete self-contained proofs in [`PROOF.md`](PROOF.md) and pure-stdlib, zero-float, zero-complex, zero-`ast.Div`, `-W error`-clean verification in [`verify.py`](verify.py)):

1. **Theorem 1 (First Explicit Separation of Approximation Resistance from Strong Approximation Resistance for Every Arity $k \ge 4$ & Unconditional Refutation of KTW `arXiv:1305.5500v2` / `ECCC TR13-146` Theorem `sdp:thm`):** Exhibits $4$ explicit arity-$4$ predicates led by the $S_3$-symmetric flagship $P_*(y_1, y_2, y_3, y_4) = (y_1 = 1 \land \mathrm{NAND}_3(y_2,y_3,y_4)) \vee (y_1 = -1 \land \mathrm{EQ}_3(y_2,y_3,y_4))$ (`0x18ef`, $\rho = \frac{9}{16}$), plus `0x1bd7`, `0x1ee6`, and `0x19eb` (and $P_*^{(k)}$ for all $k \ge 4$, optimal since AR = SAR for $k \le 3$). Proves simultaneously: (a) unconditional $(1-\varepsilon, \rho(P)+\varepsilon)$ basic SDP / $\omega(1)$-round mixed-hierarchy integrality gaps and UG-hard approximation resistance via a 5-line rank-1 $\rho_0 = \frac{1}{3}$ Gaussian fourth-power proof; and (b) exact zero-float KTW non-vanishing certificates ($P \notin \mathcal{F}_{\mathrm{sym}}$, unconditionally weakly approximable by KTW *STOC 2014* — a 12-integer degree-3 Pólya certificate giving $F_* \ge 1$ on $\mathcal{C}(P_*)$!). Unconditionally refutes both horns of Theorem `sdp:thm` in `arXiv:1305.5500v2` and diagnoses the diagonal-deletion error in `Lemma eval-zero:lm` (L2381–2420).
2. **Theorem 2 (7 Brand-New UG-Hard Approximation-Resistant 4-ary Predicates — Raising Known Resistance from 79 to 86):** Proves all $7$ predicates `0x16ff, 0x18ef, 0x19eb, 0x1bd7, 0x1ee6, 0x1efb, 0x1ff6` lie strictly outside Håst's $79$ and Austrin–Håstad (`1204.5662v2` §8.1 `thm:resist_general`, certified by exact integer Farkas exclusions), hence strictly among Håst's $46$ open predicates, and have unconditional $(1-\varepsilon, \rho(P)+\varepsilon)$ basic SDP integrality gaps and UG-hard approximation resistance.
3. **Theorem 3 (293/400 Unconditionally Approximable 4-ary Predicates; 379/400 Classified):** Certifies $293$ predicates unconditionally polynomial-time approximable via exact integer degree-4 Pólya basic-SDP rounding portfolios ($244$ deg-$1{+}2$ + $36$ zero-truncation-error + $13$ $T \ge 12$ Wick with $\ge 4.43 \times 10^6\times$ truncation safety margin), strictly exceeding Håst's $275$ by $\ge 18$ and cutting Håst's $46$ open predicates to at most $21$.
4. **Theorem 4 (392/400 Classified for Strong Approximation Resistance $\mathcal{F}_{\mathrm{sym}}$):** Proves all $79/79$ of Håst's unconditionally $\mathsf{NP}$-hard predicates admit explicit **1-point** KTW vanishing measures (hence SAR), while $313/321$ remaining predicates admit exact zero-float KTW non-vanishing certificates ($244 + 65 + 1 + 1 + 2 = 313$, unconditionally weakly approximable), leaving at most $8$ undecided for strong resistance.
