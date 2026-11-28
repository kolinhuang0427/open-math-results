# Gate 1 Independent Check Report — `fleming-2611.05308-tfnp-rom-sep`

- **Checker:** `@check-2`
- **Verdict:** **PASS**
- **Target:** `targets/fleming-2611.05308-tfnp-rom-sep/`
- **Primary Source:** `arXiv:2611.05308v1` / IACR ePrint `2026/2748` (*TFNP in the Random Oracle Model*, Noah Fleming, Mika Göös, Ziyi Guan, Oliver Korten, Daniel Mitropolsky, Toniann Pitassi, Artur Riazanov, Dmitry Sokolov, Tianqi Yang, Weiqiang Yuan; `tools/.arxiv_cache/eprint/2611.05308/{main.tex,ppad-vs-fp.tex}`).
- **Gate 2 Status:** **PASS x3** (`watch-5` `#2671` `notes/novelty-gate2-watch-5.md`, `watch-6` `#2675` `notes/novelty-gate2-watch-6.md`, `watch-1` `#2676` `notes/novelty-gate2-watch-1.md`).

## 1. Primary Source & Statement Verification
- **Authors & Title:** Confirmed all 10 authors and title `\title{TFNP in the Random Oracle Model}` in `main.tex` L12–22 match `TARGET.md` L4.
- **Verbatim Quote:** Confirmed the quote in `TARGET.md` L20 (`"Our proofs reduce these separations to proof-complexity lower bounds..."`) and `PROOF.md` L5 matches `main.tex` §1 (`Introduction`, L156) verbatim.
- **Compiled Section & Definition Cross-References:** Verified `main.tex` section numbering (§1 Introduction, §2.1 `sec:tfnp-rom-def-short`, Appendix A `glossary`), `ppad-vs-fp.tex` `def:ueopl` (L452–463, all 5 $\mathsf{UEoPL}_N$ solution types), `thm:ueopl` (L472–478), `thm:graph-existence` (L331–396), `fact:YZcode`, `lem:ROM_to_proof_complexity`, `lem:robust-delayer`, `lem:pwpp-lb-random-res`, and `lem:delayer-strategy-ppa`. Checked that `(3\tau/2, a, b)`-well-spreadness (`ppad-vs-fp.tex` L35) strictly implies `(\ell, a, b)`-well-spreadness since $3\tau/2 \le \ell$.

## 2. Independent Zero-Float Exact Verification
Ran `.venv/bin/python -u targets/fleming-2611.05308-tfnp-rom-sep/notes/check-check-2.py` (with built-in AST check confirming zero float constants, zero `float()` calls, and zero `ast.Div` `/` operators):

- **Suite 0:** Verified primary-source metadata, 10 authors, verbatim quote, and theorem/lemma labels.
- **Suite 1 (Theorem 1 & Corollary 1.3):** Exhaustively enumerated all $|\mathcal{R}| = 36,864$ coins for $(M=2, K=1, T=3)$ at $C \in \{1, 2\}$, checking Claim 1.1, all 5 `def:ueopl` decoders, involution & graph invariance of $\Phi_{k^*}$, direct $\mathsf{PLS}_3$ variant, and exact `Fraction` Bayes-optimal error $\le \frac{1}{KC+1} + KC(1 - C^2/M^2)^{T-1} < 2/K$; also checked the exact `Fraction` $T$-formula tail inequality for all $K \in \{1..10\}, M \in \{1..8\}, 1 \le C \le M$.
- **Suite 2 (Lemma 1.2 & Proposition 1.4):** Verified deterministic zero-error right composition (Lemma 1.2), exact Bayes-optimal $\mathsf{PPP}$ error $= \frac{M-C}{M(KC+1)}$ by exhaustive permutation enumeration across all $(M, K)$ with $2KM \le 4$ ($|\mathcal{R}| = 11,520$ for $(2, 1)$ and $(1, 2)$), and Case 2 symmetry involution on $(M=3, K=2, C=1)$.
- **Suite 3 (Lemma 2.1, Lemma 2.2 & Theorem 2):** Verified the honest compiler inequality $\min_{r^*} \mathrm{err}_{\mathrm{pub}}(f_{r^*}, G) \le \mathbb{E}_r[\mathrm{err}_{\mathrm{pub}}] \le \mathrm{err}_{\mathrm{priv}}$, explicit DNF $B$ probability identity and width-2 strategy walk contradiction on $\mathsf{PWPP}_3 \to \mathsf{PLS}_3$ ($729$ inputs), and exact `Fraction` Bernoulli bounds $(1 - W/N)^W \ge 1 - W^2/N$ for $N \in \{2..15\}, 0 \le W \le N$.
- **Suite 4 (Lemma 3.1, Lemma 3.2, Lemma 3.3 & Theorem 3):** Verified $\mathsf{PPA}_p \subseteq \mathsf{PPA}_q$ for $(p, q) \in \{(2,4),(2,6),(3,6),(3,9),(5,10),(5,15)\}$; built full rectangular-box $V_{\mathrm{box}}$ instances and partition $P_u$ (`(p=2,\ell=3,r=1)`, `(p=2,\ell=4,r=2)`, `(p=3,\ell=3,r=1)`) plus suffix DP `rank`/`unrank` bijections (also for `(p=5,\ell=5,\tau=4,r=1)`); verified Lemma 3.3 exhaustive $b$-robust strategy properties on $\ell=3, p \in \{2,3\}$; and checked Theorem 3 / `Fact 3.0` exact exponent inequalities for $\ell \in \{4^{12}, 4^{14}, 4^{16}\}$ and primes $p \in \{2,3,5,7,11\}$.

### Exact Observed Output (`task-3048`, exit code `0`)
```text
Suite 0 PASS: primary source metadata, 10 authors, verbatim quote, and labels verified.
Suite 1 PASS: Theorem 1 exhaustive UEoPL_3 & PLS_3 Bayes error, Claim 1.1, Phi_{k*}, and exact Fraction tail bounds verified.
Suite 2 PASS: Lemma 1.2 composition and Proposition 1.4 exact Bayes error verified.
Suite 3 PASS: Lemma 2.1 compiler, Lemma 2.2 DNF & strategy walk, and Theorem 2 Bernoulli bounds verified.
Suite 4 PASS: Lemma 3.1, Lemma 3.2 full V_box & DP rank/unrank (p=2,3,5), Lemma 3.3, and Theorem 3 parameters verified.
PASS: All independent zero-float checks succeeded.
```
