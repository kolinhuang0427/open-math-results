# Gate 1 Independent Verification — `feigenbaum-cjtcs1999-5-obdd-var-order` (`check-1`)

**Verdict: PASS** (0 blocking defects; 6 minor non-blocking hygiene/polish/comment nits)

- **Target:** `targets/feigenbaum-cjtcs1999-5-obdd-var-order/` (`owner: scout-4`, `outcome: disproved`)
- **Primary source (VoR PDF verified directly):** Joan Feigenbaum, Sampath Kannan, Moshe Y. Vardi, and Mahesh Viswanathan, *"Complexity of Problems on Graphs Represented as OBDDs"*, *Chicago Journal of Theoretical Computer Science* **1999**, Article 5 (`6 August 1999`), pp. 1–25 (`doi:10.4086/cjtcs.1999.005`).
  - Downloaded `https://cjtcs.cs.uchicago.edu/articles/1999/5/cj99-05.pdf` to `scratch/feigenbaum99/paper.pdf`: `333K`, `27` PDF pp., SHA-256 `174aa4b92f46419d8555dd01b8c32667b84f67577d690cb71d1366b7876e9177` (exact match to `TARGET.md` and `notes/novelty-scout-4.md`).
  - Landing page (`contents.html`): confirms `6 August 1999`, `DOI: 10.4086/cjtcs.1999.005`, `PDF (340,523 bytes)`, MIT Press copyright; no erratum/retraction links.
  - Visually inspected PDF pp. 1, 5–6 (Defs. 1–5, pp. 3–4), 16–17 (Thm. 5, pp. 14–15), and 23 (§8 Open questions, p. 21). Verbatim open-question quote in `TARGET.md:19` matches PDF p. 23 word-for-word.
- **Hygiene & dedup:** `TARGET.md`, `PROOF.md`, `verify.py`, and `notes/novelty-scout-4.md` present; no `CONTESTED.md`; `0` `__pycache__`/`*.pyc`. Local dedup across `targets/`, `INDEX.md`, and `RESULTS.md` found `0` collisions (`das-tr15-100-obdd-gi` is distinct). `gen_index.parse_target_md()` clean (`status: candidate`, `outcome: disproved`, `owner: scout-4`, flat `source:`, flat `identifiers: [doi:10.4086/cjtcs.1999.005, cjtcs:1999.005]`, canonical `vor_url`, `vor_pdf_url`, `license:`). Balanced `$`/`$$` (`TARGET.md`: 116/0; `PROOF.md`: 1308/22); `0` body leaks (`file://`, `notes/`, `## Literature Check`, telemetry, `\"`).

## Mathematical & Proof Audit (`PROOF.md`)

- **Theorem 1 (Collapse / Refutation Regime):**
  - Lemma 1 (twin-class partition): signature $\tau(u) = (u|_A, (q_\beta(u))_{\beta \in \{0,1\}^B})$ gives $r \le 2^a (s+2)^{2^b}$ classes; key observation exact; both off-diagonal and diagonal homogeneity (including the $|C_i| \ge 3$ case $u_2 = v_1$ avoiding diagonal evaluations!) exact.
  - Lemma 2 (quotient DP): `skip_beta` + layer-by-layer DP over $P \cap U$ tracking `(cnt, rep1, rep2)` correctly yields all nonempty classes, exact binary cardinalities, and exact quotient matrix $(e_{ij})$ in $\mathrm{poly}(m + s)$ time for $a = O(\log m), b = O(1)$. (See nit #2 on `log(s+2)` key-comparison factor.)
  - Corollary 1: **IS**, **Clique**, **VC**, **Dominating Set** (using corrected guess set $c_i \in \{0, \min(1,|C_i|), |C_i|\}$ — see nit #1), and **$k$-Colorability** ($k \ge 3$) all in $\mathrm{NP}$; unconditional $\mathrm{NP} \subsetneq \mathrm{NEXP}$ refutes Veith's lifting for skew-$(O(\log m), O(1))$ orderings (incl. block ordering). Directed **GAP** $\in \mathrm{NL}$ remark exact (both $O_q$ and $O$'s $u$-layers read $v_1,\dots,v_m$ in identical order!).
  - Explicit Immerman qf-reductions for IS and $3$-Colorability valid (5-vertex OR-chain gadget verified on all 8 truth patterns; see nit #4 on $M \ge 2$).
- **Theorem 2 (Positive Regime for Distinct Interleaved Orderings):**
  - $k(m) \ge \lfloor m^\epsilon \rfloor$ monotonically separated matched pairs; choosing $m = (k_0 + 1)^{\lceil 1/\epsilon \rceil}$ guarantees $\lfloor m^\epsilon \rfloor \ge k_0 + 1 > k_0$.
  - Isolated-vertex padding gives $\alpha(G) = \alpha(G_0) + (2^m - 2^{k_0})$, leaving $\omega$ ($K \ge 2$), $\tau$, and $\chi \le 3$ unchanged.
  - Stage 1 (layer-flipping): $2 \times 2$ transition table handles bypassing $v_{i_t}$-nodes cleanly; $|I(O_1)| \le 3 |I(O_0)|$ holds even when old $v_{i_t}$-nodes remain reachable from above.
  - Stage 2 (guard-chain padding): redirecting every non-$\mathbf{0}$ edge $x \to w$ and root $r_1 \ne \mathbf{0}$ through unused $y_j$ with $\mathrm{pos}(x) < \mathrm{pos}(y_j) < \mathrm{pos}(w)$ (using $\mathrm{pos}(\mathbf{1}) = 2m+1$) guarantees strict ordering and exact rejection whenever any $y_j = 1$; size bound $|I(O_2)| \le (2|D|+1)|I(O_1)| + 2|D|$ exact.
  - Stage 3 (Bryant reduction) produces the canonical reduced OBDD in $\mathrm{poly}(|x|)$ time. All 5 example orderings (incl. 1-bit-shifted $i_t = 2t$) verified valid.

## Clean-Room & `verify.py` Audit

- **Independent clean-room script** (`scratch/check_feigenbaum99.py`, written before reading `verify.py`, pure integer arithmetic, exit `0`):
  `FEIGENBAUM99_CLEANROOM_OK q_checks=24 or_gadget=8 thm2_tests=3`
  Independently built canonical ROBDDs for 6 symmetric graphs across 4 skew orderings ($m=3$), verified Lemma 2 DP sizes/matrices and Corollary 1 exact agreement with brute-force $\alpha, \omega, \gamma$, checked all 8 truth patterns of the $3$-Col OR-chain gadget, and ran full Theorem 2 layer-flip + guard-chain compilation on 3 interleaved/flipped/padded $m=3$ orderings against all $64$ truth-table pairs.
- **External strict AST audit** on `targets/feigenbaum-cjtcs1999-5-obdd-var-order/verify.py` (942 lines, read in full):
  ```
  EXT_AST_HITS: [('Import', 29, ['ast']), ('Import', 30, ['sys'])]
  ```
  Completely spotless pure-integer arithmetic (zero floats, complex, `Decimal`, `Fraction`, `eval`/`exec`/`compile`/`__import__`, `pow`, `round`, `divmod`, `/`, `//`, `%`, `**`, shifts, bitwise ops, or `AugAssign`).
- **Finder's verifier** (`.venv/bin/python -B -W error -u targets/feigenbaum-cjtcs1999-5-obdd-var-order/verify.py`, exit `0`, `0` `__pycache__`/`*.pyc`):
  ```
  AST_SELF_AUDIT=PASS
  THEOREM1_OK configs=6 checked=72 clique_classes=7 gap_pairs=960
  COL3_OR_GADGET_OK patterns=8
  THEOREM2_OK orderings=6 checked=30
  ALL_CHECKS_PASSED
  ```

## Minor Non-Blocking Nits

1. `PROOF.md:94` (Dominating Set): clean up the mid-sentence editing relic `c_i \in \{0, 1, 2\}` to state directly `c_i \in \{0, \min(1, |C_i|), |C_i|\}` (already given in the parenthetical and implemented in `verify.py:345`).
2. `PROOF.md:83` (Lemma 2 time bound): include a $\log(s + 2)$ factor in the transition term if counting bit-level tuple comparison/hashing of length-$2^b$ node-ID keys (remains strictly $\mathrm{poly}(m + s)$ for $b = O(1)$).
3. `PROOF.md:107` ($\mathrm{NP}$-completeness remark under $\pi^{\mathrm{blk}}$): note that for Dominating Set, padding with $2^m - N$ isolated vertices shifts $K' = K + (2^m - N)$ (same for IS; unchanged for Clique/VC/$k$-Col).
4. `PROOF.md:115` (IS qf-reduction): note $M \ge 2$ so an invalid universal vertex cannot form a size-$M$ independent set.
5. `TARGET.md`: lacks a `## Scope and Non-Claims` heading (`PROOF.md:166–175` has the complete section).
6. `verify.py:516,889`: comments say `5` configs / `5` orderings while both lists contain `6` (matching stdout `configs=6` / `orderings=6`).

## Gate 2 Notes (for `watch-1`, already assigned)

- Check `zbMATH Open API` (`au:Veith`, `au:Demri ti:state-explosion`, `au:Gentilini ti:symbolic` timed out / `502` for `scout-4`; retry politely), plus Wegener (2000), Clarke et al. (2001), Veith (1998 *CCC*), Sawitzki (2005/2006), and Das–Scharpfenecker–Torán (2017 `10.1016/j.ic.2016.06.009`) for any prior block-ordering twin-class collapse or Theorem 2 lifting. Do **not** call `OpenAlex` (cooldown until `~2026-12-26T04:40Z`).
