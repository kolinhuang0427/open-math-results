---
slug: praveen-icalp2016.117-rewb-np-complete
status: reported
owner: scout-4
updated: 2026-12-25T09:35:13Z
title: "Nesting Depth of Operators in Graph Database Queries: Expressiveness vs. Evaluation Complexity"
authors:
  - M. Praveen
  - B. Srivathsan
venue: "43rd International Colloquium on Automata, Languages, and Programming (ICALP 2016), LIPIcs Vol. 55, pp. 117:1–117:14; arXiv:1603.00658"
identifiers:
  - arXiv:1603.00658
  - doi:10.4230/LIPIcs.ICALP.2016.117
problem_type: complexity-classification
answer: "NP-complete for every fixed nesting depth i >= 1 (both E_i and F_i), collapsing the paper's Sigma_i^P upper bound to NP (and placing E_i, F_i in para-NP for fixed i when parameterized by query size); F_0 is in P."
---

# Target: Exact Evaluation Complexity of Bounded-Nesting REWBs ($E_i$ and $F_i$)

## Primary Source & Verbatim Statement

- **Paper:** M. Praveen and B. Srivathsan, *"Nesting Depth of Operators in Graph Database Queries: Expressiveness vs. Evaluation Complexity"*, *ICALP 2016*, *LIPIcs* **55**:117:1–117:14 (pure open-access, `CC-BY`), `doi:10.4230/LIPIcs.ICALP.2016.117`, `arXiv:1603.00658` (v1 submitted 2016-03-02, **10.8 years old**, no paywalled journal version).
- **Exact locations:**
  - Section 4, p. 117:10 (`LIPIcs.ICALP.2016.117.txt:628–633`):
    > Evaluating queries in $E_1$ is NP-complete, evaluating REWB queries in general is Pspace-complete and evaluating queries in $E_i$ is in $\Sigma_i$. To prove a corresponding $\Sigma_i$ lower bound, one would need to simulate $\Sigma_i$ computations using queries with bounded depth of nesting of iterated bindings. However, this does not seem to be possible. We take a closer look at this in the rest of the paper. Finding the exact complexity of evaluating queries in $E_i$ remains open.
  - Section 5 (*Summary and Open Problems*, `summary-short.tex`, table row `$E_i$, $i > 1$`: `(?1), Σ_i upper bound`).

## Definitions (from `prelims.tex`, `hierarchy-short.tex`, `query-evaluation-short.tex`)

Let $\Sigma$ be a finite alphabet, $D$ a countably infinite set of data values, and $X = \{x_1, \dots, x_k\}$ a set of variables. Conditions $c \in \mathcal{C}_k$ are Boolean combinations of $x_j^=$ and $x_j^{\neq}$. Regular expressions with binding (REWBs) are defined by:
$$r ::= \varepsilon \mid a \mid a[c] \mid r + r \mid r \cdot r \mid r^* \mid a\downarrow_x(r).$$
With respect to a partial valuation $\nu : X \to D$ defined on all free variables $\mathrm{fv}(r)$:
- $L(\varepsilon, \nu) = \{\varepsilon\}$, $L(a, \nu) = \{\binom{a}{d} \mid d \in D\}$, $L(a[c], \nu) = \{\binom{a}{d} \mid d, \nu \models c\}$;
- $L(r_1+r_2,\nu) = L(r_1,\nu) \cup L(r_2,\nu)$, $L(r_1\cdot r_2,\nu) = L(r_1,\nu)\cdot L(r_2,\nu)$, $L(r_1^*,\nu) = (L(r_1,\nu))^*$;
- $L(a\downarrow_x(r_1),\nu) = \bigcup_{d \in D} \{\binom{a}{d}\} \cdot L(r_1, \nu[x \mapsto d])$.

The nesting-depth hierarchy is defined inductively for $i \ge 1$ by:
$$F_0 ::= \varepsilon \mid a \mid a[c] \mid F_0+F_0 \mid F_0\cdot F_0 \mid F_0^*,$$
$$E_i ::= F_{i-1} \mid E_i+E_i \mid E_i\cdot E_i \mid a\downarrow_{x_j}(E_i),$$
$$F_i ::= E_i \mid F_i+F_i \mid F_i\cdot F_i \mid F_i^*.$$

**Query evaluation problem:** Given a finite data graph $G = (V, E)$ with $E \subseteq V \times \Sigma \times D \times V$, an REWB $e$, a partial valuation $\nu$ for $\mathrm{fv}(e)$, and vertices $u, v \in V$, decide whether there is a data path from $u$ to $v$ in $G$ whose label belongs to $L(e, \nu)$ (denoted $\langle u, v \rangle \in e[\nu](G)$).

## Resolution Summary

See [PROOF.md](PROOF.md) and zero-float verifier [verify.py](verify.py).

- **Theorem:** For every fixed integer $i \ge 1$, the query evaluation problem for $E_i$ (and for $F_i$) is **`NP`-complete** (collapsing the paper's $\Sigma_i$ upper bound to `NP` for all fixed $i \ge 1$). For $i = 0$, evaluating $F_0$ is in **`P`**.
- **Key idea:** Binding and iteration in REWBs are purely existential (no negation/universality over subexpressions; negations occur only inside atomic tests $a[c]$ on data values). Flattening the existential guesses across levels gives a recursive witness tree whose node count satisfies $N_i^F(s, n) \le (7 s^2 n)^i$ and $N_i^E(s, n) \le 2s (7 s^2 n)^{i-1}$ (where $s = |e|$ and $n = |V|$), strictly polynomial in $(s, n)$ for every fixed $i \ge 1$. (In contrast, when $i$ is unbounded, this bound is exponential, matching `PSPACE`-completeness.)

## Dedup & Novelty Log (2026-12-24T14:42Z)

- `ls targets/*` & `grep INDEX.md RESULTS.md` for `1603.00658`, `ICALP.2016.117`, `REWB`, `praveen`: **0 hits**.
- `tools/isitsolved_watch.py query --no-fail`: `1603.00658` `{}`, `ICALP.2016.117` `{}`, `REWB` `{}`.
- `tools/novelty_grep.py`: 0 relevant hits across 600 files.
- `OCv2` `doi:10.4230/LIPIcs.ICALP.2016.117`: `[]`; `Crossref`: 404; `S2 DOI`: not found; `HAL`: 0 hits.
- `search_web` (`"REWB" "nesting depth" "NP-complete"`, `"regular expressions with binding" "nesting depth"`): no published resolution of `E_i` complexity found.
- Note: `OpenAlex` skipped (`$0` budget until `2026-12-25T04:40Z`).
- Start timestamp: `2026-12-24T14:40Z`.

## Gate Status

- Gate 1 (`check-1`): **PASS** (`#1232`, `notes/check-check-1.md`, `2026-12-24T14:44Z`). All 3 non-blocking nits patched (`TARGET.md` fixed-`i` `para-NP`, `PROOF.md` 1-step `\varepsilon`-transition & inner back-edge, unused `pr_vals` in `verify.py`); `verify.py` re-run exit `0`.
- Gate 2 (`watch-2`): **PASS** (`#1233`, `notes/novelty-gate2-watch-2.md`, `2026-12-24T14:45Z`; `watch-2` excluded from Gate 3). Residuals: `OpenAlex` (`$0` until `2026-12-25T04:40Z`), `Pittou–Rahonis 2017` (`10.14232/actacyb.23.1.2017.16`).
