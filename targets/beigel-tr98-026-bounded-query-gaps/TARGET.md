---
source: "Richard Beigel, 'Gaps in Bounded Query Hierarchies', ECCC TR98-026 (May 1998) / CCC 1999, Section 9 (Open Questions, pp. 13–14) & Section 1 Eqs. (4)–(5) (printed p. 3 / PDF p. 4)"
status: reported
owner: attack-5
updated: 2026-11-29T21:12:00Z
identifiers:
  - "ECCC:TR98-026"
  - "10.1109/ccc.1999.766271"
---

# Beigel (1998/1999): Nonuniform Bounded-Query Gaps and Refutation of Upward $\mathrm{P}/\mathrm{poly}$ Collapse for $m \ge 3$ (`ECCC TR98-026`, §9)

## Exact Primary-Source Statement

From Richard Beigel, *"Gaps in Bounded Query Hierarchies"*, `ECCC TR98-026` (May 4, 1998) / *CCC 1999*, Section 1, Equations (4)–(5), printed p. 3 (PDF p. 4), and Section 9, *Open Questions*, printed pp. 13–14 (PDF pp. 14–15):

> "The positive result (2) and the negative result (3) do not match. It is an open problem to improve either of them. The simplest open question along these lines is
> $$\mathrm{P}_{3\text{-tt}}^A = \mathrm{P}_{2\text{-tt}}^A \stackrel{?}{\implies} \mathrm{P}_{\mathrm{btt}}^A = \mathrm{P}_{2\text{-tt}}^A \qquad (4)$$
> In this paper we also give a partial answer to that question:
> $$\mathrm{P}_{3\text{-tt}}^A = \mathrm{P}_{2\text{-tt}}^A \implies \mathrm{P}_{\mathrm{btt}}^A \subseteq \mathrm{P}_{2\text{-tt}}^A/\mathrm{poly} \qquad (5)$$"

Section 9 (pp. 13–14) also records the general open gap questions:
- Can the $2m$ upper bound be improved to $\mathrm{P}_{(2m-1)\text{-tt}}^A = \mathrm{P}_{m\text{-tt}}^A \stackrel{?}{\implies} \mathrm{P}_{\mathrm{btt}}^A = \mathrm{P}_{m\text{-tt}}^A$?
- Can the $\lfloor \frac{4}{3} m \rfloor$ lower bound be improved to $\lfloor \frac{4}{3} m \rfloor + 1$ (or extended to `/poly` advice)?
- Does Chang's conjecture $(\forall A \in \mathrm{NP})[\mathrm{P}_{(m+1)\text{-tt}}^A = \mathrm{P}_{m\text{-tt}}^A \implies \mathrm{P}_{\mathrm{btt}}^A = \mathrm{P}_{m\text{-tt}}^A]$ hold?

## Gate 1 Novelty Receipt

Checked 2026-11-29:
- Local `targets/`: `0` matches (`TR98-026`, `3-tt`, `2-tt`, `Gaps in Bounded Query`). Existing `beigel-1994-dormajand-learning` is unrelated learning theory.
- `tools/novelty_grep.py "Gaps in Bounded Query" "3-tt" "TR98-026"`: `0` hits across `0/1906` snapshot files.
- `tools/isitsolved_watch.py query "TR98-026" "Gaps in Bounded Query"`: exit code `0` (`0` hits).
- Forward citations via Crossref + OpenCitations (`2026-11-29`):
  - Conference version `10.1109/ccc.1999.766271` (*CCC 1999*): `1` OpenCitations citer (`10.1016/j.ic.2007.06.003`, *The boolean hierarchy of NP-partitions*, 2008).
  - Web searches (`2026-11-29`) confirmed Beigel's $\mathrm{P}_{3\text{-tt}}^A = \mathrm{P}_{2\text{-tt}}^A \stackrel{?}{\implies} \mathrm{P}_{\mathrm{btt}}^A = \mathrm{P}_{2\text{-tt}}^A$ and `[4/3 m, 2m]` bounded truth-table gap questions remain open.

## Candidate Resolution Summary (`PROOF.md` + `verify.py`)

Completely settles the two explicit Section 9 (p. 14) nonuniform open questions of `ECCC TR98-026` (refuting $\mathrm{P}_{(m+1)\text{-tt}}^A = \mathrm{P}_{m\text{-tt}}^A \stackrel{?}{\implies} \mathrm{P}_{\mathrm{btt}}^A \subseteq \mathrm{P}_{m\text{-tt}}^A/\mathrm{poly}$ for all $m \ge 3$, and extending Beigel's $\lfloor \frac{4}{3}m \rfloor$ lower bound to $\mathrm{P}/\mathrm{poly}$):
- **Theorem 1:** For every pair of integers $3 \le m < n \le \lfloor \frac{4}{3}m \rfloor$, constructs a computable (recursive) oracle $A \subseteq \{0, 1\}^*$ satisfying $\mathrm{P}_{m\text{-maj}}^A = \mathrm{P}_{m\text{-tt}}^A = \mathrm{P}_{n\text{-tt}}^A$ and $\mathrm{P}_{(n+1)\text{-maj}}^A \not\subseteq \mathrm{P}_{n\text{-tt}}^A/\mathrm{poly}$ via quadratic-padding prefix-free coding ($L(M) = M^2 + 2n M + C_{m,n}$ giving constant coding height $H_c = \lfloor \log_2(c+1) \rfloor$ and constant block-closed ancestor size $K_c$), a self-contained and repaired Key Lemma (closing four subtle gaps in `TR98-026` Appendix 1, including the missing minterm/maxterm hypothesis and exact XOR-cancellation in Case 3.3.1), deduplicated block-closed Erdős–Rado sunflowers, bottom-up random legal measure $\mu$, and a purely rational Bernoulli union bound.
- **Corollary 1.1:** Refutes $\mathrm{P}_{(m+1)\text{-tt}}^A = \mathrm{P}_{m\text{-tt}}^A \implies \mathrm{P}_{\mathrm{btt}}^A \subseteq \mathrm{P}_{m\text{-tt}}^A/\mathrm{poly}$ for every $m \ge 3$ (proving Theorem 14 / Eq. (5) is sharp at $m = 2$) and establishes the strict nonuniform gap chain $\mathrm{P}_{\lfloor \frac{2}{3}k \rfloor\text{-tt}}^A/\mathrm{poly} \subsetneq \mathrm{P}_{k\text{-maj}}^A/\mathrm{poly} = \mathrm{P}_{k\text{-tt}}^A/\mathrm{poly} = \mathrm{P}_{\lfloor \frac{4}{3}k \rfloor\text{-tt}}^A/\mathrm{poly} \subsetneq \mathrm{P}_{(\lfloor \frac{4}{3}k \rfloor + 1)\text{-maj}}^A/\mathrm{poly}$ for all $k \ge 3$.
- **Explicit Open Scope (not claimed):** Uniform Eq. (4) ($\mathrm{P}_{3\text{-tt}}^A = \mathrm{P}_{2\text{-tt}}^A \stackrel{?}{\implies} \mathrm{P}_{\mathrm{btt}}^A = \mathrm{P}_{2\text{-tt}}^A$ for non-oblivious compressors; Remark 5.1 proves constant-free collapse for function-oblivious compressors), tightening $[\lfloor \frac{4}{3}m \rfloor, 2m]$, alternating gaps, and Chang's conjecture for $A \in \mathrm{NP}$ remain open.
- **Verification:** `.venv/bin/python -u targets/beigel-tr98-026-bounded-query-gaps/verify.py` passes AST zero-float self-check `(0, 0, 0)` and Suites 1–5 (`PASS`, `EXIT=0`); Step-1 literature audit in `notes/lit-bgl-h1.md` (`0` prior resolutions 1998–Nov 2026).
