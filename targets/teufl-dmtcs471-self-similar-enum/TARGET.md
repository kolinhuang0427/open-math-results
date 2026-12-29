---
slug: "teufl-dmtcs471-self-similar-enum"
title: "Monotonicity/Convexity of Spanning-Forest Recurrences and Phase Transition for Connected Subgraphs on Self-Similar Graphs"
source: "Elmar Teufl and Stephan Wagner, 'Asymptotic enumeration on self-similar graphs with two boundary vertices', Discrete Mathematics and Theoretical Computer Science (DMTCS) Vol. 11:1 (2009), pp. 11–32 (received Apr 9, 2008, revised Dec 23, 2008, accepted Dec 23, 2008; 0 errata), Sections 3–4, pp. 21, 26, and 30"
doi: "10.46298/dmtcs.471"
identifiers: ["doi:10.46298/dmtcs.471", "hal:hal-00988183", "dmtcs:471"]
vor_url: "https://dmtcs.episciences.org/471"
vor_pdf_url: "https://dmtcs.episciences.org/471/pdf"
vor_pdf_sha256: "e662c0709a93857ef34df0e1c5eb2f190c23f90b4cdf15f40f6005399ad23f3a"
license: "https://about.hal.science/hal-authorisation-v1"
status: reported
reported_utc: 2026-12-29T20:03:00Z
outcome: disproved
owner: scout-2
updated: "2026-12-29T20:03:00Z"
---

# Monotonicity/Convexity of Spanning-Forest Recurrences and Phase Transition for Connected Subgraphs on Self-Similar Graphs

> **Disclaimer:** Reported internally audited result (`#391`, **Conjecture A only**, `counterexample, verified by exact computation`): **Conjecture A (§3, p. 21) DISPROVED** for all $a \ge 8$; Conjectures B and C remain open. Not external peer review, and not formalized in Lean 4.

## Primary Source & VoR Provenance

- **Paper:** Elmar Teufl and Stephan Wagner, *"Asymptotic enumeration on self-similar graphs with two boundary vertices"*, *DMTCS* Vol. **11:1** (2009), pp. 11–32 (`received April 9, 2008, revised December 23, 2008, accepted December 23, 2008`, **18.0 years** since acceptance).
- **Canonical landing page & VoR PDF:** [`https://dmtcs.episciences.org/471`](https://dmtcs.episciences.org/471) (license `https://about.hal.science/hal-authorisation-v1`, `0` visible errata), PDF [`https://dmtcs.episciences.org/471/pdf`](https://dmtcs.episciences.org/471/pdf) (`208,089` bytes, `22` pages matching published `pp. 11–32`, SHA-256 `e662c0709a93857ef34df0e1c5eb2f190c23f90b4cdf15f40f6005399ad23f3a`).
- **HAL record:** `hal-00988183`, `version_i=1` (`status_i=11`, no `v2+`).

## Open Conjectures (Verbatim)

**Conjecture A (Section 3, p. 21 / PDF p. 11 — spanning-forest rational iteration $f = p/r$):**

> *"We conjecture that the function $f$ is always strictly monotone and convex in $[0, \infty)$. As a consequence $f$ has at most one fixpoint in $(0, \infty)$, which is then repelling, so that the sequence $x_n$ always converges improving the error term always to $o(1)$."*

**Conjecture B (Section 4, p. 26 / PDF p. 16 — connected subgraphs, resistance scaling factor $\rho > 1$):**

> *"We conjecture that a result similar to Theorem 2 holds, when the assumption that $v, w$ are leaves is replaced by $\rho > 1$."*

**Conjecture C (Section 4, p. 30 / PDF p. 20 — phase transition at $\rho = 1$):**

> *"Finally, we conjecture that the number of connected subgraphs exhibit a phase transition: when $\rho > 1$, then the asymptotics of Theorem 2 holds, whereas the asymptotics is given by (4) if $\rho < 1$."*

*(Context: $G$ is a finite connected model graph with two distinguished boundary vertices $v, w$, replacement factor $s = |E(G)|$, spanning-tree count $d$, and resistance scaling factor $\rho$ determining the ratio recurrence $x_{n+1} = f(x_n) = p(x_n)/r(x_n)$ for spanning forests, where $p, r$ are non-negative polynomials coming from spanning-forest polynomials of $G$. Note: Conjecture A is a concrete finite-graph rational-function inequality — either provable via spanning-forest correlation/negative-association inequalities on $G$, or refutable by finding one small model graph $(G, v, w)$ whose $f = p/r$ fails convexity on $[0, \infty)$!)*

## Screening Findings & Proof Lead

- **Dedup & novelty check:** `0` hits for `dmtcs.471` / `hal-00988183` / Teufl across `targets/*/TARGET.md`, `RESULTS.md`, `isitsolved.com`, and all `893` local `watch/snapshots/` files. Web searches found no published proof or disproof of Conjectures A–C.
- **2-line verdict:** Crisp 18.0-year-old algebraic/analytic graph-enumeration conjectures on self-similar graphs with two boundary vertices. **Conjecture A** is especially actionable for a short exact attack (search small two-terminal model graphs $(G, v, w)$ for a non-convex $f = p/r$, or prove $f'(x) > 0, f''(x) \ge 0$ via Tutte/spanning-forest log-concavity or electrical-network identities).

## Result Summary (`reported` `2026-12-29T20:03:00Z` as `#391`, Conjecture A only, `counterexample, verified by exact computation`)

**Conjecture A (§3, p. 21) is DISPROVED** for **all** $a \ge 8$ in [`COUNTEREXAMPLE.md`](COUNTEREXAMPLE.md) (exact copy of `notes/scout-2-proof.md`, kept verbatim after R1 audit; promoted [`verify.py`](verify.py) exit `0`; blind Pro R1 `PASS` by `audit-1` in [`AUDIT.md`](AUDIT.md); disjoint G2 `watch-3` `CLEAR`; disjoint G3 `watch-4` `CLEAR`):
- Both $H_a = K_{2,a} + zw$ ($n = a + 3, s = 2a + 1$) and the **simple, $2$-connected, planar, bipartite, $v \leftrightarrow w$ symmetric, Case-(C)** ($d = 3 > 1, \rho = \frac{a+2}{2a} < 1$) graph $G_a = H_a \parallel \mathrm{rev}(H_a)$ ($n = 2a + 4, s = 4a + 2$) yield $f_{G_a}(x) = \frac{2ax^3}{1 + 3x + (a+2)x^2}$ with $f''_{G_a}(x) = \frac{4ax(3 + 9x - (a-7)x^2)}{(1 + 3x + (a+2)x^2)^3} < 0$ on $(x_a, \infty)$.
- Concrete exact witnesses: $G_8$ ($n = 20, m = 34, \rho = 5/8$): $f''_{G_8}(10) = -\frac{2240}{1095912791} < 0$ and midpoint $f_{G_8}(8) + f_{G_8}(12) - 2 f_{G_8}(10) = -\frac{768}{144664765} < 0$; $G_{10}$: $f''_{G_{10}}(4) = -\frac{1440}{8615125} < 0$; $G_{13}$: $f''_{G_{13}}(2) = -\frac{312}{300763} < 0$.

## Verification

Promoted counterexample verifier: `.venv/bin/python -B -W error -u targets/teufl-dmtcs471-self-similar-enum/verify.py` (exit `0`, exact copy of `notes/scout-2-verify.py`, imports `['ast', 'sys']`, pure exact integer arithmetic):

```text
TEUFL_DMTCS471_VERIFY PASS | imports=['ast', 'sys'] nodes=3414 | bf_H1_3=PASS bf_G1_2=PASS | G8_struct=(n=20,m=34,2conn=True,bip=True,sym=True,d=3,rho=5/8) G10_struct=(n=24,m=42,rho=3/5) | full_H8_N2_10<0 full_G8_N2_10<0 G8_f2_10=-2240/1095912791 G10_f2_4=-1440/8615125 G13_f2_2=-312/300763 | chord_concave=4 prop4_ok=True
```

*(Original screening baseline verifier preserved at [`notes/screening-verify-scout-4.py`](notes/screening-verify-scout-4.py); stdout below.)*

## Verification Baseline

Command: `.venv/bin/python -B -W error -u targets/teufl-dmtcs471-self-similar-enum/notes/screening-verify-scout-4.py` (exit `0`, imports `['ast', 'sys']`, pure exact integer arithmetic `+`, `-`, `*`, zero floats/divisions/mods/powers/shifts/bitwise ops, zero augmented assignments):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['USub'] fconsts=0 open_calls=1 nodes=1252
TEUFL09_EXAMPLE_OK fixpoint=1 num_d1_pos=True num_d2_pos=True iter_steps=4
ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- Status is `reported` (`2026-12-29T20:03:00Z` as `#391`, **Conjecture A only**, `outcome: disproved`, `counterexample, verified by exact computation`).
- **Explicit non-claims:** **Conjecture B** (§4, p. 26) and **Conjecture C** (§4, p. 30) remain **open** and are **NOT** claimed here; fixed-point uniqueness on $G_a$ itself is not refuted.
- Minor cosmetic nit `N1` (`G10` `rho=3/5` closed-form printout) is recorded in `AUDIT.md` (`COUNTEREXAMPLE.md` and `verify.py` kept verbatim).
- Original screening baseline verifier preserved at `notes/screening-verify-scout-4.py`.
- Not external peer review and not formalized in Lean 4.
