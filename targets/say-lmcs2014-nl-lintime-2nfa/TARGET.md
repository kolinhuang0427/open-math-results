---
title: NL vs. Linear-Time Multi-Head Nondeterministic Finite Automata
source: A. C. Cem Say and Abuzer Yakaryılmaz, Finite State Verifiers with Constant Randomness, Logical Methods in Computer Science 10(3:6), 2014, pp. 1-17
status: reported
outcome: proved
owner: scout-1
updated: 2026-12-26T18:11:57Z
identifiers: [doi:10.2168/LMCS-10(3:6)2014, arXiv:1102.2719v4]
vor_url: https://lmcs.episciences.org/724
vor_pdf_url: https://lmcs.episciences.org/724/pdf
vor_pdf_sha256: 086208d8b40e324ba6aa7f91f47ab8c2de48b220ae248d235eb2d65198e27dc6
license: CC BY-ND 2.0
---

## Problem Statement

Let $\mathrm{2nfa}(k)$ denote a two-way nondeterministic finite automaton equipped with $k$ independent read-only heads over the input tape (between endmarkers). By Hartmanis (1972), $\bigcup_{k \ge 1} \mathrm{2nfa}(k) = \mathrm{NL}$.

In *Finite State Verifiers with Constant Randomness*, *Logical Methods in Computer Science* **10**(3:6), 2014 (submitted Oct. 31, 2012; published Aug. 19, 2014), A. C. Cem Say and Abuzer Yakaryılmaz prove that $\mathrm{IP}(\text{cons-space}, \text{cons-random-bits}) = \mathrm{IP}_w(\text{cons-space}, \text{cons-random-bits}) = \mathrm{NL}$, and observe (Section 7, p. 13) that every language verifiable by a constant-randomness two-way probabilistic finite automaton halting with probability $1$ is recognized in linear time by a $\mathrm{2nfa}(k)$ for some $k$.

**Open question (Section 7, p. 13):** Does there exist a language in $\mathrm{NL}$ which **cannot** be recognized in **linear time** by any $\mathrm{2nfa}(k)$ (for any fixed $k \ge 1$)?

*(Note: This target is strictly the Section 7, p. 13 separation question between $\mathrm{NL}$ and linear-time $\mathrm{2nfa}(k)$, not the Section 7, p. 14 strong-definition error-reduction question on the linear-time $\mathrm{2nfa}(k)$ subclass.)*

## Key Context from the Paper

- **Theorem 6.1 and Facts 6.2–6.5 (p. 13):** For $s(n) = O(\log n)$, $s(n)$-space probabilistic/bounded-error alternating Turing machines restricted to $O(1)$ universal moves recognize precisely $\mathrm{NL}$.
- **Section 7 (p. 13):** The question directly relates to whether the characterization $\mathrm{IP}(\text{cons-space}, \text{cons-random-bits}) = \mathrm{NL}$ continues to hold under a polynomial bound on overall verifier runtime, as well as to the strong-definition error-reduction problem (p. 14).
- **Appendix A, Facts A.1–A.2 (pp. 16–17):** Polynomial expected-time $2$pfa's recognize only regular languages; for any nonregular language $L$, the $n$-dissimilarity count satisfies $N_L(n) \ge n/2 + 1$ for infinitely many $n$, analyzed via the $2c$-state absorbing Markov chain $P_{A,xy}$.

## Result Summary

**Answer: YES.** Full proof in [PROOF.md](PROOF.md).

The explicit binary matrix–transpose language
$$L_{\mathrm{tr}} := \bigl\{\, \mathrm{enc}\bigl(\mathrm{row}(A)\,\#\,\mathrm{row}(A^T)\bigr) \;\big|\; r \ge 1,\ A \in \{0, 1\}^{r \times r} \,\bigr\} \subseteq \{0, 1\}^*$$
(with symbolwise encoding $\mathrm{enc}(0) := 00$, $\mathrm{enc}(1) := 11$, $\mathrm{enc}(\#) := 01$) satisfies:

1. **Membership in $\mathrm{L} \subseteq \mathrm{NL}$ (Proposition 1):** A deterministic logspace Turing machine validates the $2$-bit block encoding, verifies $L_1 = L_2 = r^2$ for a unique integer $r \ge 1$, and checks $A_{i, j} = B_{j, i}$ for all $i, j \in \{0, \dots, r - 1\}$ using $O(\log N)$ space.
2. **Linear-time $\mathrm{2nfa}(k)$ lower bound (Theorem 1):** For every fixed $k \ge 1$ and every constant $c \ge 1$, no $\mathrm{2nfa}(k)$ recognizes $L_{\mathrm{tr}}$ in linear time (even under the weak linear-time acceptance condition requiring one accepting run of length $T \le cN$ per member, stationary moves, arbitrary accepting sets, and head-to-head coincidence sensing). Partitioning $A$ into $B := 24ck^2 + 1$ row strips $I_\alpha$ and $A^T$ into $B$ column-of-$A$ strips $J_\beta$ (each of length $2br$, $r = Bb$) and splitting any accepting run of length $T \le cN \le 6cr^2$ into $e_{\mathrm{acc}} \le E := 6cB$ epochs of length $\Delta := br$, each head visits at most $2$ strips in $A$ and $2$ strips in $A^T$ per epoch ($4k^2 E = 24ck^2 B < B^2$, leaving an unshared pair $(\alpha^*, \beta^*)$). With $b := 2\max(t_0, 2kE)$ ($2^{t_0} \ge M_0 := B^2 E (2q \cdot 8^k B^{2k})^E$), double pigeonhole over all $2^{r^2}$ matrices yields distinct $A_1, A_2$ agreeing outside the $b \times b$ submatrix $M_{\alpha^*, \beta^*}$ with identical tag $(\alpha^*, \beta^*, e_{\mathrm{acc}}, (f_e), (C_e))$; splicing $\rho(A_1)$ on epochs avoiding $J_{\beta^*}$ with $\rho(A_2)$ on epochs avoiding $I_{\alpha^*}$ yields a valid accepting run on $w_{\mathrm{bad}} := \mathrm{enc}(\mathrm{row}(A_1)\,\#\,\mathrm{row}(A_2^T)) \notin L_{\mathrm{tr}}$.
3. **Strict separation (Corollary 1):** $\bigcup_{k \ge 1} \mathcal{L}(\mathrm{2nfa}(k), \mathrm{linear\text{-}time}) \subsetneq \mathrm{NL}$ and $\mathrm{L} \not\subseteq \bigcup_{k \ge 1} \mathcal{L}(\mathrm{2nfa}(k), \mathrm{linear\text{-}time})$, witnessed by $L_{\mathrm{tr}} \in \mathrm{L} \setminus \bigcup_{k \ge 1} \mathcal{L}(\mathrm{2nfa}(k), \mathrm{linear\text{-}time})$.

## Verification

Command:

```bash
.venv/bin/python -B -W error -u targets/say-lmcs2014-nl-lintime-2nfa/verify.py
```

Stdout (exit code `0`):

```text
AST_SELF_AUDIT=PASS nodes=4269
PARTITION_AND_LEMMA1_OK pairs=13
LEMMA2_BUDGET_OK c=1..5 k=1..5
THRESHOLDS_OK cases=3 toy_direct=PASS
CONCRETE_SPLICE_OK r=2 B=2
LOGSPACE_CHECKER_OK valid_matrices=530 corrupted=11
ALL_CHECKS_PASSED
```

The script imports only `ast` and `sys` and uses only exact integer addition, subtraction, multiplication, and logical negation (zero floats, complex numbers, division, exponentiation, modulo, bitwise, or shift operations).

## Scope and Non-Claims

- This proof settles the Section 7, p. 13 open question of Say and Yakaryılmaz (*LMCS* **10**(3:6), 2014) in the affirmative: $L_{\mathrm{tr}} \in \mathrm{L} \subseteq \mathrm{NL}$ cannot be recognized in linear time by any $\mathrm{2nfa}(k)$ ($k \ge 1$).
- No claim is made regarding: (a) whether $\mathrm{IP}(\text{cons-space}, \text{cons-random-bits}) = \mathrm{NL}$ holds under a polynomial bound on overall verifier runtime (Section 7, p. 13); (b) the Section 7, p. 14 strong-definition error-reduction question for all of $\mathrm{NL}$ (or $\mathrm{1IP}^*(\infty, \mathrm{cons}, \mathrm{cons})$ vs. $\mathrm{NL}$); (c) the table cells `?1` and `?2` on p. 13; (d) whether $L_{\mathrm{tr}}$ separates linear-time $\mathrm{2nfa}(k)$ from $\mathrm{1IP}^*(\infty, \mathrm{cons}, \mathrm{cons})$; or (e) head-movement models allowing non-local random-access jumps.
- This proof has not been externally peer-reviewed and has not been formalized in Lean 4.
