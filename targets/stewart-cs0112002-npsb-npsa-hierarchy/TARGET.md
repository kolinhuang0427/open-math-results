# Target: Properness of the NPSB/NPSA Hierarchies and Logical Equivalences for $\Omega_b^*[\mathrm{FO}]$

- **source**: Iain A. Stewart, *"Program schemes with binary write-once arrays and the complexity classes they capture"*, `arXiv:cs/0112002v1` (Dec 2001), Section 7 (*Conclusions*), pp. 24–25 (lines 1649–1702 of `FullVersionRewrite.tex`); extended abstract *CiE 2007*, pp. 324–331; published as *"Logical and Complexity-theoretic Aspects of Models of Computation with Restricted Access to Arrays"*, *Journal of Logic and Computation* **19**(1) (Feb 2009), pp. 217–242, `DOI:10.1093/logcom/exn025`
- **status**: reported
- **owner**: attack-1
- **updated**: 2026-11-29T22:35:00Z
- **attack_started**: 2026-11-29T21:51:04Z
- **identifiers**: arXiv:cs/0112002v1, doi:10.1093/logcom/exn025

## Verbatim Statement (`cs/0112002v1`, Section 7, `FullVersionRewrite.tex` lines 1649–1702)

1. **Hierarchy Properness (`lines 1649–1654`):**
   > "Perhaps the most obvious unanswered question is as regards the NPSB hierarchy: 'Is it the case that, like the NPS and NPSS hierarchies, the NPSB hierarchy is proper at every level?' (the same question can be asked for the NPSA hierarchy). So far, we have not been able to answer this question (beyond Proposition `\ref{infhier}`)."
   (Proposition `\ref{infhier}` proves $\mathrm{NPSB}(1) \subset \mathrm{NPSB}(2) \subset \mathrm{NPSB}(3)$ and $\mathrm{NPSA}(1) \subset \mathrm{NPSA}(2) \subset \mathrm{NPSA}(3)$ on the class of all finite structures.)

2. **Complexity-Theoretic Equivalences (`lines 1679–1702`):**
   > "For instance (on the class of all finite structures):
   > - by Corollary `\ref{maincor}`, if **NP** = **PSPACE** then $\mathrm{NPSB} = \mathrm{NPSA}$ (and, equivalently, $(\pm\Omega_b)^*[\mathrm{FO}] = (\pm\Omega_a)^*[\mathrm{FO}]$);
   > - by Theorems `\ref{NPSAmain}` and `\ref{NPSBs}`, if $\mathrm{NPSB} = \mathrm{NPSA}$ (or, equivalently, $(\pm\Omega_b)^*[\mathrm{FO}] = (\pm\Omega_a)^*[\mathrm{FO}]$) then $\mathbf{L}^{\mathbf{NP}} = \mathbf{PSPACE}$; and
   > - by Theorems `\ref{NPSAmain}` and `\ref{NPSBs}`, if $\Omega_b^*[\mathrm{FO}] = \Omega_a^*[\mathrm{FO}]$ then **NP** = **PSPACE** (as any problem in $\Omega_b^*[\mathrm{FO}]$ can easily be seen to be in **NP**).
   >
   > We would like to be able to equate the questions: 'Is $\mathbf{L}^{\mathbf{NP}}$ equal to **PSPACE**?', 'Is $\mathrm{NPSB}$ equal to $\mathrm{NPSA}$?' and 'Is $(\pm\Omega_b)^*[\mathrm{FO}]$ equal to $(\pm\Omega_a)^*[\mathrm{FO}]$?'; as well as the questions: 'Is **NP** equal to **PSPACE**?' and 'Is $\Omega_b^*[\mathrm{FO}]$ equal to $\Omega_a^*[\mathrm{FO}]$?'. As yet, we have been unable to do so."

## Gate 1 Novelty Receipt (2026-11-29)

- `ls targets/`: 0 hits (`stewart`, `0112002`, `npsb`, `npsa`).
- `tools/novelty_grep.py "NPSB" "NPSA" "binary write-once" "0112002" "Iain A. Stewart"`: 0 matching targets/results (only unrelated Lean `PVNP` filenames).
- `tools/isitsolved_watch.py query "NPSB" "binary write-once arrays"`: `{}` (`0` hits).
- Forward-citation & publication audit:
  - `arXiv:cs/0112002v1` was published in *J. Logic Comput.* 2009 (`10.1093/logcom/exn025`, 1 Crossref/OpenCitations citer: Arratia-Quesada & Stewart, *Acta Informatica* 2009, `10.1007/s00236-009-0103-x`, on deep pushdown stacks `NPSDS`, which does not resolve `NPSB`/`NPSA`).
  - Related TCS 2002 paper `10.1016/S0304-3975(01)00183-9` (*Program schemes, arrays, Lindström quantifiers and zero-one laws*) has 4 OpenCitations citers (`10.1112/s1461157000000371`, `10.1007/978-3-540-69407-6_2`, `10.1093/logcom/exn025`, `10.1007/s00236-009-0103-x`); none resolve `NPSB(m)`/`NPSA(m)` for $m \ge 4$ or the $\Omega_b^*[\mathrm{FO}]$ closure bug.
- Web searches for `"NPSB" "NPSA" Stewart hierarchy` and `"Logical and Complexity-theoretic Aspects of Models of Computation with Restricted Access to Arrays"` confirm no subsequent settlement.

## Candidate Resolution Summary (`PROOF.md`, `verify.py`, `notes/lit-stewart-h8.md`)

- **Open Question 1 (`L1649–1654` — Hierarchy Properness) — COMPLETELY RESOLVED (`YES`):**
  - **Theorem 1A (`PROOF.md` §3.1–3.2, Lemmas 3.2–3.3):** For every fixed height $h \ge 1$ and every $r \ge 1$, on the class $\mathcal{T}_h$ of finite rooted trees over $\sigma = \langle E, C \rangle$ of height $\le h$ and size $\ge 2$,
    $$\mathrm{NPS}(2r - 1)|_{\mathcal{T}_h} = \mathrm{NPSB}(2r - 1)|_{\mathcal{T}_h} = \mathrm{NPSA}(2r - 1)|_{\mathcal{T}_h} = \Sigma_{2r - 1}(\mathrm{FO})|_{\mathcal{T}_h},$$
    $$\mathrm{NPS}(2r)|_{\mathcal{T}_h} = \mathrm{NPSB}(2r)|_{\mathcal{T}_h} = \mathrm{NPSA}(2r)|_{\mathcal{T}_h} = \Pi_{2r}(\mathrm{FO})|_{\mathcal{T}_h}.$$
    Proved via a recursive $\mathrm{FO}_q$-type-thresholded tree quasi-order $\sqsubseteq_{h, K}$ ($K = k + q$, WQO by Dickson + Higman) giving a single static injective induced embedding $\pi : T_1 \hookrightarrow T_2$ that mirrors arbitrary array computations with zero index collisions (bypassing the dynamic-automorphism obstruction of `L1654–1668`).
  - **Theorem 1 (`PROOF.md` §3.3, Lemmas 3.4–3.5):** Via a self-contained alternating block pebble game separation on explicit rooted trees $U_k(N), V_k(N) \in \mathcal{T}_{k + 1}$, for **every** $m \ge 1$ we obtain $\mathrm{NPS}(m + 1) \not\subseteq \mathrm{NPSA}(m)$ (even on $\mathcal{T}_{m + 2}$), proving strict properness of **both** the $\mathrm{NPSB}$ and $\mathrm{NPSA}$ hierarchies at every level $m \ge 1$.
- **Open Question 2(b) (`L1691–1702` — $\Omega_b^*[\mathrm{FO}]$ and `L1692` Claim) — RESOLVED (`PROOF.md` §4, Lemma 4.1 & Theorem 2):**
  - Unconditionally under `Definition \ref{partPetri}` (`arXiv:cs/0112002v1` L786–814), $\Omega_b^*[\mathrm{FO}] = (\pm\Omega_b)^*[\mathrm{FO}] = \mathrm{NPSB}$ and $\Omega_b^*[\mathrm{FO}_s] = \mathbf{L}^{\mathbf{NP}}$ via an explicit $k = 2$ positive-fragment negation gadget $\mathrm{Not}(\alpha)$ exploiting non-monotonicity in $Q$ at $T_3$.
  - Refutes Stewart's `cs/0112002v1` `L1692` claim ($\Omega_b^*[\mathrm{FO}] \subseteq \mathbf{NP}$) unless $\mathbf{NP} = \mathbf{L}^{\mathbf{NP}}$ (hence $\mathbf{NP} = \mathbf{coNP}$, via $\overline{\mathrm{CUB}} = \mathrm{Not}(\mathrm{CUB}) \in \Omega_b^*[\mathrm{FO}]$ at depth $2$), and shows $\Omega_b^*[\mathrm{FO}_s] = \Omega_a^*[\mathrm{FO}_s] \iff \mathbf{L}^{\mathbf{NP}} = \mathbf{PSPACE}$ (and on all structures $\Omega_b^*[\mathrm{FO}] = \Omega_a^*[\mathrm{FO}] \implies \Omega_a^*[\mathrm{FO}] = \mathrm{NPSA} = \mathrm{NPSB} \implies \mathbf{L}^{\mathbf{NP}} = \mathbf{PSPACE}$).
  - *Journal-version transparency (`notes/lit-stewart-h8.md`):* *JLC* **19**(1):217–242 (Feb 2009) full text is paywall/Cloudflare-gated and was not opened; indexed metadata confirms Q1 (`NPSB`/`NPSA` hierarchy) remains open in both 2001 and 2009, while the `L1692` refutation is strictly attributed to `arXiv:cs/0112002v1`.
- **Remaining Open Scope (`PROOF.md` §4.2):** The unordered reverse implication in Open Question 2(a) ($\mathbf{L}^{\mathbf{NP}} = \mathbf{PSPACE} \stackrel{?}{\implies} \mathrm{NPSB} = \mathrm{NPSA}$) and whether $\Omega_a^*[\mathrm{FO}] = \mathrm{NPSA}$ on unordered structures remain explicitly open.
- **Verification:** `verify.py` (Suites 1–4, zero floats / zero `/`, AST-audited) exits `0` with `PASS`.
