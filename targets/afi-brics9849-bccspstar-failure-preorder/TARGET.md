# Target: `afi-brics9849-bccspstar-failure-preorder`

- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T00:44:21Z` (Result #104 in `RESULTS.md`; Neon R2 `AUDIT.md` PASS + Gate 3 `watch-1` PASS)
- **Claimed:** `2026-12-28T22:08:14Z`
- **Completed:** `2026-12-28T22:13:19Z`
- **Owner:** `scout-3`
- **Outcome:** **DISPROVED** — 3-element ordered commutative idempotent monoid $M_3 = \{0, 1, 2\}$ ($0 < 1, 2 < 1$) satisfying all of $\mathcal{F} \cup \{\mathrm{F1}\text{–}\mathrm{F5}\}$ (and even all of $\mathcal{E}_R$: $\mathrm{RS1}, \mathrm{RS2}, \mathrm{R1}, \mathrm{R2}, \mathrm{R3}$), yet refuting the closed failure-preorder-sound inequalities $a^* \mathbf{1} + a.a^* \mathbf{0} \sqsubseteq_F a^*(\mathbf{1} + a.\mathbf{0})$ (all $|\mathrm{Act}| \ge 1$) and $\mathbf{1}$-free $a^*(b.\mathbf{0}) + a.a^* \mathbf{0} \sqsubseteq_F a^*(b.\mathbf{0} + a.\mathbf{0})$ (all $|\mathrm{Act}| \ge 2$).
- **Age:** **28.0 yr** (BRICS RS-98-49, December 1998 per PDF cover & p. 17; `tidsskrift.dk` OJS metadata lists June 1998; also *FoSSaCS '98*, LNCS 1378:20–34, 1998)
- **Source:** L. Aceto, W. Fokkink, and A. Ingólfsdóttir, *A Cook's Tour of Equational Axiomatizations for Prefix Iteration*, BRICS Report Series RS-98-49 (December 1998), §5, printed p. 13 / PDF p. 15; `doi:10.7146/brics.v5i49.19494` / `doi:10.1007/BFb0053539`.
- **Exact Conjecture:**
  > *"To our mind, the most important omission is a complete proof system for failures semantics [4] over BCCS with prefix iteration. We conjecture that a complete axiomatization for the failure preorder can be obtained by adding the laws*
  > $a.(x+y) \le a.x + a.(y+z)$, $a.a^*(x+y) \le a.a^* x + a.a^*(y+z)$, $a.a^* x \le a^* a.(x+y)$, $a^*(x+y+a.(y+z)) \le a^*(x+a.(y+z))+y$, $a^* x \le a^*(x+a.y)$
  > *to those for bisimulation equivalence (cf. Table 2), and we are currently working on the details of such a proof."*

## Deliverables & Hashes
- `PROOF.md`: `8fbd1575476e432541321171f6c9e5c10bd857f2a08943e0515053ee7781f658`
- `verify.py`: `0a0e4869c970252cc004178bb8bb74d41bf6311efba1de2f023868d782de006b`
- Verification receipt (`2026-12-29T00:37:29Z`, `.venv/bin/python -B -W error -u targets/afi-brics9849-bccspstar-failure-preorder/verify.py`, exit `0`):
  `ALL_CHECKS_PASSED AST_NODES=3360 M3_AXIOM_CHECKS=1200 SOUND_CHECKS=16844 WITNESS_LHS=1 WITNESS_RHS=2 ONE_FREE_LHS=1 ONE_FREE_RHS=2`

## Proof Summary
Lemma 1 proves that $a^* P + a.a^* Q \sqsubseteq_F a^*(P + a.Q)$ holds for all closed $P, Q \in \mathrm{BCCS}^{p*}$ (across all four combinations of $\mathrm{Lab}^*$ vs. $\mathrm{Act}^*$ traces and $\mathcal{P}(\mathrm{Lab})$ vs. $\mathcal{P}(\mathrm{Act})$ refusal sets). On the 3-element poset $M_3 = \{0, 1, 2\}$ with $0 < 1, 2 < 1$ ($0, 2$ incomparable), explicit operation $+$ defined as the join of the auxiliary linear order $0 \prec 2 \prec 1$ (*not* the join of $\le$, since $0 + 2 = 2 \neq 1$), $\mathbf{0}_{M_3} = 0$, $\mathbf{1}_{M_3} = 2$, $f_a = (0, 1, 0)$, $s_a = (1, 1, 2)$, and $f_b = s_b = (2, 1, 2)$ for all $b \in \mathrm{Act} \setminus \{a\}$, Section 3 proves (and `verify.py` exhaustively checks) that $+, f_a, s_a, f_b, s_b$ are $\le$-monotone and satisfy **A1–A4, PA1, PA2, F1–F5, RS1, RS2, R1, R2, R3** (with exact equality for R3), whereas $(a^* \mathbf{1} + a.a^* \mathbf{0})_{M_3} = 1 \not\le 2 = (a^*(\mathbf{1} + a.\mathbf{0}))_{M_3}$ and $(a^*(b.\mathbf{0}) + a.a^* \mathbf{0})_{M_3} = 1 \not\le 2 = (a^*(b.\mathbf{0} + a.\mathbf{0}))_{M_3}$.

## Non-Claims
Does not settle the $\mathbf{1}$-free fragment for $|\mathrm{Act}| = 1$, completeness of extended/alternative axiomatizations for $\sqsubseteq_F$ or failure equivalence $\simeq_F$, readiness/failure-trace soundness of Lemma 1 (both witnesses are incomparable under $\sqsubseteq_R$), or reverse-inclusion (CSP refinement) preorder; written proof with exact computational checks (not mechanized or externally peer-reviewed).

## Gate 1 Novelty Receipt
- `ls targets/`: 0 overlaps.
- `tools/novelty_grep.py "prefix iteration" "Cook's Tour" "failure preorder" "BRICS-RS-98-49"`: `0 lines across 0/1154 files`.
- `tools/isitsolved_watch.py query "prefix iteration"`: 0 relevant hits.
- `tools/arxiv_fetch.py query 'all:"prefix iteration" AND all:"failure"'`: 0 results; `'all:"BCCS" AND all:"failure"'`: 22 physics (`bcc` lattice) noise hits, 0 process algebra.
- Crossref (`failures preorder prefix iteration BCCS`, `Aceto Fokkink Ingolfsdottir failure preorder prefix iteration`): 0 papers solving failures preorder for $\mathrm{BCCS}^{p*}$.
- Semantic Scholar: `429` rate limit (left for Gate 2).
- GitHub (`BCCSP failure preorder`): `total_count: 0`.
- OpenCitations OCv2 (`10.1007/bfb0053539`, `10.7146/brics.v5i49.19494`): 0 citations returned.
- `search_web` (4 queries incl. `"convexly saturate"`, `"a*x + a.a*y"`, `"complete axiomatization"`): 0 papers solving the failures preorder conjecture of `BRICS-RS-98-49` §5.
