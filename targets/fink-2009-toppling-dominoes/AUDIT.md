# Blind Audit Report — `targets/fink-2009-toppling-dominoes`

- **Auditor:** `audit-c-2` (Pro, strictly blind; read ONLY `CHARTER.md`, `TARGET.md`, `PROOF.md`, and the primary source before completing independent mathematical & pure-integer computational verification; inspected `verify.py` ONLY afterward; never read `notes/` or author commentary)
- **Date (UTC):** `2026-12-14T08:17Z`
- **Target:** `targets/fink-2009-toppling-dominoes/` (Kyle Burke, *Hartje Lecture: Combinatorial Game Theory via Toppling Dominoes*, March 18, 2025, p. 20; Burke 2010; Fink–Nowakowski–Siegel–Wolfe, *Games of No Chance 4*, MSRI Vol. 63, 2015)
- **Verdict:** **PASS**

---

## 1. Primary Source & Verbatim Statement Fidelity

Independently fetched and read `https://kyleburke.info/presentations/2025-03-18-CombinatorialGameTheoryHartje.pdf` (pp. 5, 9–10, 20):

1. **Verbatim quote check (p. 20):**
   > *"Although we know outcome class of each row, don't have an efficient algorithm to determine the outcome class of a bunch of rows. (Could be PSPACE-complete.)"*
   - Matches `TARGET.md` L19 verbatim.
2. **Rules & scope fidelity (p. 5):** Normal-play disjunctive sums of Blue/Red (`{B, R}*`) Toppling Dominoes rows (hence also `{B, R, G}*`), where toppling a domino of one's color east/west deletes it and all dominoes on that side. `PROOF.md` settles the exact computational complexity as **$\mathsf{PSPACE}$-complete** for computing $o(R_1 + \dots + R_m) \in \{\mathcal{L}, \mathcal{R}, \mathcal{N}, \mathcal{P}\}$, all four single-player win problems, and recognition of $\mathcal{L}$, $\mathcal{R}$, and $\mathcal{N}$, while honestly disclosing in the Scope Note (L14) that isolating $o(G) = \mathcal{P}$ vs. $o(G) \ne \mathcal{P}$ is not separately claimed.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

- **Section 1 (Rules & Proposition 1, L18–31):** **Sound.** Every move strictly shortens some row and preserves contiguous substrings, giving $O(L \log(L+2))$ space ($\mathsf{PSPACE}$ membership) by depth-first minimax.

- **Section 2.1 (Lemmas 2.1–2.5, L38–84):** **Sound.**
  - **Lemma 2.1:** Endpoint outcome classes and prepend monotonicity $Bx > x$, $Rx < x$ verified by clean structural induction.
  - **Definition 2.2 & Lemma 2.3:** Verified $f(uRv) = f(u) R f(v)$ and $f(uBv) = f(u) f(v)$ inductively; remaining Left options expose an $R$-endpoint and reverse through $0 < f(G)$, establishing $f(G) = 1 : G$.
  - **Lemma 2.4:** Verified ordinal-sum identities $1 : y = 1 + y$ ($y \ge 0$) and $1 : (-m + t) = 2^{-m}(1 + t)$ ($m \ge 1, t \in [0, 1)$, including boundary $t^R = 1$), denominator descent, and endpoint/no-$RR$/palindrome properties of $\mathbf{x}$.
  - **Lemma 2.5:** Verified multi-step Left/Right monotonicity ($\mathbf{x}^{L^+} < x$, $\mathbf{x}^{R^+} > x$), exact $B$-run counting under $f^{-1}$, and strict monotonicity $H > K \implies 1 : H > 1 : K$.

- **Section 2.2 (Lemmas 2.6, 2.8; Theorems 2.7 & 2.9 [Conjectures 37 & 38]; Corollary 2.10, L87–174):** **Sound.**
  - **Lemma 2.6 & Theorem 2.7 ($\mathbf{a} B R \mathbf{b} = \{a \mid b\}$ for $a \ge b$):** All 7 Left moves in both Lemma 2.6 and Theorem 2.7 checked exhaustively; symmetry uses $\mathbf{x}^{\mathrm{rev}} = \mathbf{x}$.
  - **Lemma 2.8 & Theorem 2.9 ($\mathbf{a} B R \mathbf{c} R B \mathbf{b} = \{a \;\|\; b \mid c\}$ for $a > b \ge c$):** Verified both reusable sub-claims (including every Right option of $\mathbf{a}B, B\mathbf{b}, \mathbf{a}^R, \mathbf{b}^R$), all 11 moves of Lemma 2.8(2) (using $\mathbf{c}^{\mathrm{rev}} = \mathbf{c} \implies (\mathbf{c}^{L^*})^{\mathrm{rev}} = \mathbf{c}^{L^*}$), and all $11 + 11$ moves of Theorem 2.9 (Directions 1 and 2).
  - **Corollary 2.10:** Verified $\mathbf{a} B R R B = \{a \;\|\; *\}$ ($a > 0$) and $B R R B = \{0 \mid *\} = \uparrow$.

- **Section 2.3 (Lemma 2.11 — Exact Transition-Potential Length Bound, L177–211):** **Sound.**
  - Verified exact two's-complement bit drop $\Phi(u') = \Phi(u) - 1$ (including $D' = 1$), exact inequality $L(f^r(w)) \le (r+1) L(w)$, base case $L(B(RB)^D) = 2D + 2$, inductive bound $|\mathbf{k + u}| < (k+1)(2D+2)^{\Phi(u)}$, and all five sparse binary forms giving $\Phi(u) \le 5$ when $a - b \ge 3$ and $b - c \ge 2$.

- **Sections 3.1–3.3 (Lemmas 3.1–3.3, L214–286):** **Sound.**
  - **Lemma 3.1:** Placing $\exists c_{i, 1} \cdots \exists c_{i, d_i - 1}$ immediately after $Q_i c_{i, 0}$ with implication cycle forces $c_{i, 0} = \dots = c_{i, d_i - 1}$ for both $Q_i = \exists$ and $Q_i = \forall$, giving $\le 2$ positive and $\le 2$ negative occurrences (total $\le 3$) and strict even-length alternation.
  - **Lemma 3.2:** Verified even-turn parity across variable, clause, garbage, and padding phases; every $X_i, \overline{X}_i \le 2^{2R+1}$ has $\le 2$ bits with exponent gap $\ge 2$; $d_r \in \{0, 1, 2, 3\}$; exact base-4 uniqueness $S = 4^{R+1} \iff d_1 = \dots = d_R = 1$; exact QBF truth equivalence.
  - **Lemma 3.3:** Verified strict ordering $\frac{1}{2} > z_1 \ge z_2 > \dots > z_{2K} > 0$ (using $2^{M-3} \le \frac{1}{8} P_{j+1} \implies P_j - s_{2j} \ge \frac{15}{8} P_{j+1} > \frac{9}{8} P_{j+1} \ge P_{j+1} + s_{2j+1}$), exact $P_j$-cancellation in $A(z_1, \dots, z_{2K})$, $T = 2^{-(K+3)} < \frac{1}{8}$, and $\Phi(y_i), \Phi(\overline{y}_i) \le 5$.

- **Section 3.4 (Mean-Drop Table, Lemmas 3.4–3.7, Theorem 3.8, L289–431):** **Sound.**
  - Verified every entry of the Mean-Drop Table ($m(C^L) = m + \tau$, $m(C^R) = m - \tau$, $\tau(C^L), \tau(C^R) < \tau(C)$, and $m(I) + m(\overline{I}) = \frac{3k+T}{4}$).
  - **Lemmas 3.4–3.6:** Base Mean-Temperature bound (including infinitesimality of $*, \uparrow$), alternating-sum telescoping $\Delta_j$, and High-Low Envelope bounds ($T_0 = 3k$, $T_{\mathrm{hi}} = 20k$, odd/even $h$ parities) verified completely.
  - **Lemma 3.7 (Finale $I + \overline{I} + Z + \Uparrow$):** Verified all 3 opening cases for Right, including out-of-order infinitesimal-tampering checks at the exact tie $Z_{\mathrm{alt}} = T$ (skipping a switch in $Z$ forfeits $\ge 2k = 4$ points or leaves a strict sign $> 0$ / $< 0$, swamping $*, \Uparrow$) and direct checks of $\Uparrow > 0$, $* + \Uparrow > 0$.
  - **Theorem 3.8:** Verified all $M(X_i) \pm A(\mathcal{H}_i) = \frac{3k+T}{4}$ invariants, exact high-level gaps $4k = 8$, early-$H_i$ deviations ($A(\mathcal{H}'') \ge 28k$ odd, $\ge 12k$ even), final-round $i = N$ low deviations, and $U(\Phi) = S(\Phi) + H_0$ bounds ($t_0 - A(\mathcal{H}_1) \ge 8k$), proving $o(S(\Phi)) = \mathcal{N}$ (true) / $\mathcal{R}$ (false) and $o(U(\Phi)) = \mathcal{L}$ (true) / $\mathcal{N}$ (false).

- **Section 3.5 (Exact $\{B, R\}^*$ Row Realization & Main Theorem, L434–458):** **Sound.**
  - Verified every string template character-for-character against Theorem 2.9 & Corollary 2.10 (`G_i + t_i`, `G_i - t_i`, `H_i + 2t_i^-`, `H_i - 2t_i^-`, `I`, `\overline{I}`, `BRRB`), exact lengths $|\mathbf{T}| = 2K + 7$ and $|\mathbf{T + 4k}| = 10K + 39$, row counts $3N + 4$ and $3N + 6$, exact compensation sum $\Sigma = 16k(N + 2) = 32N + 64$, polynomial size $O(s^6)$ / construction time, and all 5 decision problems via $\mathcal{D}(\Phi), \mathcal{D}_U(\Phi)$ and their color complements.

---

## 3. Independent Pure-Integer CGT & Reduction Verification (BEFORE Reading `verify.py`)

Wrote a completely independent pure-integer script (`audit_fink_independent.py`, AST-audited: 0 floats, 0 complex literals, 0 `/` true divisions) implementing an exact Conway canonical-form engine from scratch, Toppling Dominoes moves, Lemma 2.4 encoding, the full 3-QBF $\to$ `(3,B2)-QBF` $\to$ Base-4 Partition $\to$ Sparse Fractional Switch chain, and exact minimax on the Finale, $S(\Phi)$, and $U(\Phi)$:

- **Stage 0:** AST audit PASS (`0` floats, `0` complex, `0` true divisions).
- **Lemma 2.3:** `127/127` strings of length $\le 6$ satisfy $f(w) = 1 : w$ identically.
- **Lemmas 2.4 & 2.5:** `49` dyadics verified for palindrome/no-$RR$ structure; `27` verified for exact Conway game equality and full BFS `L+`/`R+` monotonicity.
- **Theorem 2.7 (Conjecture 37):** `74/74` exact Conway pairs ($a \ge b$) verified.
- **Theorem 2.9 (Conjecture 38) & Corollary 2.10:** `32/32` exact Conway triples ($a > b \ge c$) + `BRRB = up` + `a BRRB = {a || *}` verified.
- **Lemma 2.11:** `2,047` exhaustive dyadics ($D \le 11$) verified for exact $\Phi(u') = \Phi(u) - 1$ and length bound + `14,455` sparse-form length checks up to $\beta = 30$.
- **Sections 3.1–3.3:** `25/25` `3-QBF` formulas (`6` TRUE, `19` FALSE, including 4-occurrence $\forall$ variables) verified through Lemmas 3.1 & 3.3, with `14` verified via raw subset-sum minimax for Lemma 3.2.
- **Section 3.4 (Lemma 3.7 & Theorem 3.8):** `38/38` unpruned Finale instances ($K = 1, 2$) matched Lemma 3.7 (`Left wins moving second iff Z_alt == T`); `5/5` full $S(\Phi)$ and $U(\Phi)$ exact minimax tests (`N = 2` completely unpruned + `N = 4` interactive 2-round TRUE & FALSE) matched Theorem 3.8.
- **Section 3.5:** Exact Conway equality on concrete `{B, R}*` row templates, exact lengths (`2K+7`, `10K+39`), and $\Sigma = 32N + 64$ verified for all even $N = 2 \dots 40$.

---

## 4. Post-Audit Inspection of Author's `verify.py`

Inspected and ran `targets/fink-2009-toppling-dominoes/verify.py` (`python -B -W error -u`) ONLY after completing all independent checks above:
- Exited 0 in 55s (`Stage 0` AST purity pass; `Stage 1` 31/29/402/55/136/7+up; `Stage 2` 1,023 exhaustive + 300 sparse up to $\beta=80$; `Stage 3` 1,364 base-4 tuples + 50/50 QBF chain; `Stage 4` 40/40 $S$, 20/20 $U$, 5/5 unpatched-Wolfe negative controls, direct TD row checks, and full 3-var/3-clause 3-QBF $\to$ 496 `{B, R}*` rows; `ALL CHECKS PASSED`).

---

## 5. Minor Non-Blocking Editorial Notes (No Impact on Validity)

1. `PROOF.md` L154 (Theorem 2.9 Direction 1 Case 11): Says *"color-complementing and reversing gives $\overline{\mathbf{c}^{RR}} B R \overline{\mathbf{b}} = (\overline{\mathbf{c}})^{LL} B R \overline{\mathbf{b}}$..."* — color-complementing **alone** (without reversing) directly produces $(\overline{\mathbf{c}})^{LL} B R \overline{\mathbf{b}}$ and $(\overline{\mathbf{c}})^L B R (\overline{\mathbf{b}})^L$. The algebraic formulas and Lemma 2.6 application are completely correct.
2. `PROOF.md` L109 & L128: Implicitly uses $\mathbf{x}^{\mathrm{rev}} = \mathbf{x}$ (true for every canonical dyadic string since $f(w)^{\mathrm{rev}} = f(w^{\mathrm{rev}})$); stating this one-line palindrome fact in Lemma 2.4 would make L109 and L128 completely explicit.
3. `verify.py` L12 docstring says `60 QBFs` whereas Stage 3 runs `50` (`4` explicit + `46` random); `time.monotonic()` at L964 is used for wall-clock timing only.

---

## 6. Final Verdict

**PASS** — The proof is completely self-contained, mathematically rigorous without gaps, establishes Conjectures 37 and 38 (for $a > b \ge c$) of Fink–Nowakowski–Siegel–Wolfe along with an exact polynomial transition-potential dyadic length bound, and proves $\mathsf{PSPACE}$-completeness of disjunctive sums of `LR-Toppling Dominoes` rows faithfully resolving the open problem.
