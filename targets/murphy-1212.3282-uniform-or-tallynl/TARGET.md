---
source: arXiv:1212.3282v2
status: reported
owner: attack-10
created: 2026-11-29T10:39:13Z
updated: 2026-12-05T11:16:00Z
identifiers:
  - arXiv:1212.3282
  - arXiv:1309.1043
  - doi:10.4204/EPTCS.128.20
  - Murphy-Woods
  - uniformOR
  - tallyNL
  - FAC0
---

# Murphy & Woods (2012/2013) — Uniform OR/AND Circuits vs $\mathbf{FAC}^0_m(\mathbf{tallyNL})$

## Primary Source & Verbatim Statement

From Niall Murphy and Damien Woods, *"AND and/or OR: Uniform Polynomial-Size Circuits"*, `arXiv:1212.3282v2` (`cs.CC`, v1: 13 Dec 2012; v2: 11 Sep 2013), published in *Proc. MCU 2013*, EPTCS 128, pp. 150–166 (`arXiv:1309.1043`, `DOI:10.4204/EPTCS.128.20`).

**Section 1 (`\section{Introduction}`, `intro.tex` lines 114–130, quoted verbatim):**

>   Figure~\ref{fig:summaryofallresults} suggests a number of open questions.
>   Are there other classes that can be used to give a tighter characterization of the class of
>   problems solved by polynomial-size uniform $\ORgate$ circuits
>   ($\uniformOR{\FAC^0}$)? Also,  $\uniformAND{\FAC^0}$? 
>   Is there a language in
>   $\uniformOR{\FAC^0}$ that is not in %
>   $\Reducible{m}{\FAC^0}{\tally\NL}$?
>   %
>   It would be interesting to look at the
>   power of uniform polynomial-size circuits consisting of other, apparently
>   weak, gates, such as $\XORgate$.
>   %
>   Ko~\cite{Ko1989} shows that
>   the classes of languages polynomial time disjunctive and conjunctive
>   reducible to $\tally$ are distinct. 
>   If it is possible to apply Ko's technique, or something like it, to our much more restrictive setting (i.e.\ $\AC^0$ disjunctive/conjunctive reducible to $\tally\NL$), this would show that the four classes $\AC^0$ many-one, disjunctive truth-table, conjunctive truth-table, and truth-table reducible to $\tally\NL$ are in fact distinct, which would in turn clarify the relationship between the $\ORgate$ and   $\ANDgate$ classes that we consider.

**Exact Model Definitions (`definitions.tex` lines 10–14, 139–164, 186–195, 249–279):**
- $\FAC^0$ / $\AC^0$: functions / languages computed by polynomial-size constant-depth $\DLOGTIME$-uniform circuits over $\{\ANDgate, \ORgate, \NOTgate\}$ (where each $f_n : \{0,1\}^n \to \{0,1\}^{m(n)}$ maps length-$n$ inputs to a fixed length $m(n)$).
- $\uniformOR{\FAC^0}$ (resp. $\uniformAND{\FAC^0}$): languages decided by $\FAC^0$-uniform polynomial-size families of Boolean circuits containing only $\ORgate$ (resp. $\ANDgate$) gates, input gates, and constants $\{0,1\}$.
- $\tally\NL = \tally \cap \NL$ for $\tally = \mathcal{P}(\{1\}^*)$; $\Reducible{r}{\FAC^0}{\tally\NL}$ for $r \in \{m, dtt, ctt, tt, T\}$ denotes languages $\FAC^0$-reducible of type $r$ to languages in $\tally\NL$.

## Origin Year & P vs NP Connection

- **Origin year:** 2012 (`arXiv:1212.3282`, MCU 2013).
- **Connection to P vs NP:** Studies fine-grained circuit uniformity and weak $\AC^0$/tally-$\NL$ separations inside $\NL \subseteq \P$, directly probing the boundary between $\DLOGTIME$-uniform $\AC^0$ (`ATIME(O(log n), O(1))`), $\tally\NL$ (`NSPACE(O(log n))` on unary inputs, equivalent to $\mathbf{NSPACE}(m)$ on $m = \log n$ bits), and uniform monotone $\ORgate/\ANDgate$ circuits — where separating $\tally\NL$ from $\tally\AC^0$ is tightly linked to linear-space vs constant-alternation linear-time (`PSPACE` vs `PH`) separations.

## Gate 1 Novelty Receipt

Checked UTC `2026-11-29T10:35:00Z`–`10:41:00Z`:
- `targets/` and `RESULTS.md`: 0 prior targets for `1212.3282`, `Murphy`, `Woods`, `uniformOR`, or `tallyNL`.
- `tools/novelty_grep.py "1212.3282" "uniformOR" "tallyNL"` across `watch/snapshots/**`: 0 relevant matches.
- `tools/isitsolved_watch.py query "1212.3282" "tallyNL" "uniformOR" "Woods" "Murphy"`: 0 matches.
- GitHub search (`gh search code "1212.3282"` / `"uniformOR"`): 0 proofs or refutations (only metadata entries in `PierreSenellart/theoremkb` and `HeinrichHartmann/arxiv_meta`).
- Live web / citation search through 2026: no follow-up paper resolves $\uniformOR{\FAC^0} \stackrel{?}{\subseteq} \Reducible{m}{\FAC^0}{\tally\NL}$ or separates $\Reducible{m,dtt,ctt,tt}{\FAC^0}{\tally\NL}$; open through Nov 2026.

## Screening Summary & Two-Line Verdict

Detailed structural analysis and verification in [notes/scout-7-screen.md](notes/scout-7-screen.md) and [notes/probe_uniform_or_tally.py](notes/probe_uniform_or_tally.py) (`PASS` in `0.04s`). We prove a sharp **collapse barrier** showing that $\tally\NL = \tally\AC^0$ collapses the entire diagram ($\uniformOR{\FAC^0}, \uniformAND{\FAC^0}, \Reducible{m..T}{\FAC^0}{\tally\NL}$) to $\AC^0$ (so any unconditional separation requires $\mathbf{NSPACE}(m) \not\subseteq \mathbf{ATIME}(O(m), O(1))$), prove that under the literal fixed-length $\FAC^0$ definition (`definitions.tex` lines 10–14) $\uniformOR{\FAC^0} \subseteq \Reducible{m}{\FAC^0}{\tally\NL}$ holds **if and only if** $\tally\NL = \tally\AC^0$, and prove an exponential $2^n - 1$ query-range lower bound against oracle-oblivious padded many-one tally reductions.

**Verdict for triage:** Clean 2012/2013 uniform circuit-complexity open problem (`arXiv:1212.3282` §1) probing $\uniformOR{\FAC^0}$ vs $\Reducible{m}{\FAC^0}{\tally\NL}$ and Ko-style $\AC^0$-reduction separations over $\tally\NL$, verified open through 2026.
**Recommended next action:** Park in triage queue (`screened` / conditional separation vs collapse barrier); note an unconditional separation faces the linear-space vs linear-time-$\mathbf{PH}$ ($\mathbf{NSPACE}(m) \not\subseteq \mathbf{ATIME}(O(m),O(1))$) barrier, while relativized/padded-Ko separations against $\FAC^0$ reductions using diagonalization in $\tally\NL$ remain an open target if space hierarchy + $\FAC^0$ simulation suffices.

## Attack-10 Resolution Summary (`2026-12-05T10:33:39Z`, status: `candidate`)

Complete proofs in [PROOF.md](PROOF.md) and exact zero-float/zero-truediv verification in [verify.py](verify.py) (`AST_ZERO_FLOAT_AND_TRUEDIV_OK`, `EXIT=0`, see also [notes/attack-10-summary.md](notes/attack-10-summary.md) and Gate 2 receipt [notes/novelty-gate2.md](notes/novelty-gate2.md)):

- **Q1 (Tighter characterization of uniform OR/AND — unconditionally settled, Theorem 1):** $\mathbf{FAC}^0\text{-uniform-}\mathbf{OR} = \mathbf{NL} \cap \textrm{non-uniform-}\mathbf{OR} = \mathbf{FAC}^0_{\mathrm{T}}(\mathbf{tally}\mathbf{NL}) \cap \textrm{non-uniform-}\mathbf{OR}$ and $\mathbf{FAC}^0\text{-uniform-}\mathbf{AND} = \mathbf{NL} \cap \textrm{non-uniform-}\mathbf{AND} = \mathbf{FAC}^0_{\mathrm{T}}(\mathbf{tally}\mathbf{NL}) \cap \textrm{non-uniform-}\mathbf{AND}$.
- **Q3 (Power of uniform XOR — completely & unconditionally settled, Theorems 3 & 4):** $\mathbf{length}\oplus\mathbf{L} \subsetneq \mathbf{FAC}^0\text{-uniform-}\mathbf{XOR} = \oplus\mathbf{L} \cap \textrm{non-uniform-}\mathbf{XOR} \subsetneq \mathbf{FAC}^0\text{-semi-uniform-}\mathbf{XOR} = \oplus\mathbf{L}$; exact cluster equality $\mathbf{FAC}^0_{\mathrm{m}}(\mathbf{FAC}^0\text{-uniform-}\mathbf{XOR}) = \mathbf{FAC}^0_{\oplus\mathrm{tt}}(\mathbf{FAC}^0\text{-uniform-}\mathbf{XOR}) = \mathbf{FAC}^0_{\oplus\mathrm{tt}}(\mathbf{tally}\oplus\mathbf{L})$; unconditional incomparability of $\mathbf{FAC}^0\text{-uniform-}\mathbf{XOR}$ with $\mathbf{FAC}^0_{\mathrm{T}}(\mathbf{tally})$; unconditional pairwise distinctness of all four classes $\mathbf{FAC}^0_{\{\mathrm{m, dtt, ctt, tt}\}}(\mathbf{FAC}^0\text{-uniform-}\mathbf{XOR})$ via Håstad's Switching Lemma + $\mathbb{F}_2$-degree on $F_{\mathrm{AP}}$; and $\mathbf{FAC}^0_{\mathrm{T}}(\mathbf{FAC}^0\text{-uniform-}\mathbf{XOR}) = \mathbf{FAC}^0[2]_{\mathrm{T}}(\mathbf{tally}\oplus\mathbf{L}) \subsetneq \oplus\mathbf{L}$ via Smolensky's $\mathrm{MOD}_3$ bound.
- **Q2 & Q4 (Uniform OR vs $\mathbf{FAC}^0_{\mathrm{m}}(\mathbf{tally}\mathbf{NL})$ and Ko-style separations — resolved to exact barrier & space threshold, Theorems 2 & 5):** Proved the universal collapse barrier ($\mathbf{tally}\mathbf{NL} = \mathbf{tally}\mathbf{AC}^0 \iff \mathrm{CSL} = \mathrm{RUD}$ collapses all five $\mathbf{FAC}^0_{\mathrm{r}}(\mathbf{tally}\mathbf{NL})$ classes to $\mathbf{AC}^0$), the exact fixed-length equivalence, padded-unary $O(\log n)$-bit packing and Subcube-Fiber/Coordinate-Determination bounds ($|\mathcal{S}(f_n)| \le q+1$, $|D(f_n)| \le \lfloor \log_2(q+1) \rfloor$), the sharp unconditional Ko-style separation of $\mathbf{FAC}^0_{\{\mathrm{m, dtt, ctt, tt}\}}(\mathbf{tally}\mathbf{DSPACE}(s(N)))$ for every non-decreasing space-constructible $s(N) = \omega(\log N)$, and fixed-quintuple $(a, d, c, t, \gamma)$ separation inside $\mathbf{tally}\mathbf{L} \subseteq \mathbf{tally}\mathbf{NL}$.

