# Independent Check Report (`check-1`): `targets/hartmanis-1985-up-upward-separation/`

## Verdict: **PASS**

Checked against primary source [`tools/.arxiv_cache/eprint/cs_9907033v1.src`](../../../tools/.arxiv_cache/eprint/cs_9907033v1.src) (`main.tex`, Hemaspaandra & Rothe, *SIAM J. Comput.* 26(3):634–653, 1997, `arXiv:cs/9907033v1`).

---

## 1. Statement Faithfulness

Verified `TARGET.md` and `PROOF.md` against `cs/9907033v1` (`main.tex`, ll. 521–529):
- **Verbatim match:** `TARGET.md` and `PROOF.md` quote `main.tex` ll. 521–529 verbatim:
  > *"NP displays upward separation (that is, $\mathrm{NP} - \mathrm{P}$ contains sparse sets if and only if $\mathrm{NE} \neq \mathrm{E}$) [HIS85], but it is not known whether UP does (see [HJ95] which shows that R and BPP do not robustly display upward separation, and [RRW94], which shows that FewP does possess upward separation)."*
- **Relativized / robust regime faithfully scoped:** Like `[HJ95]` (which showed `R` and `BPP` do not robustly display upward separation), `PROOF.md` explicitly notes that Theorem 1 & Corollary 1 settle **robust (relativized)** upward separation for $\mathrm{UP}$ negatively—matching Allender (`All91`, Thm. 13) $O(1)$-sparsity sharply for every unbounded nondecreasing $f(n) = \omega(1)$ and yielding $\mathrm{E}^A = \mathrm{UE}^A \subsetneq \mathrm{FewE}^A \subseteq \mathrm{NE}^A$ via `RRW94` Thm. 1—while leaving the unrelativized implication open.

---

## 2. Independent Audit of `PROOF.md`

Audited all sections, bounds, quantifiers, and edge cases in `PROOF.md`:
1. **Enumerations & Quadratic Coding (Lemma 1):**
   - Cantor pairing $e = \langle m, c \rangle \ge c$ on $\mathbb{N} \times \mathbb{Z}_{\ge 1} \leftrightarrow \mathbb{Z}_{\ge 1}$ ensures every $\mathrm{UE}^A$ machine has an index $e$ with clock $T_e(x) = 2^{e|x|+e+2} > 2^{c|x|+c}$, and cutting off rejecting paths beyond $T_e(x)$ preserves unambiguity.
   - Coding strings $c(e, x) = 1\,0^e\,1\,x\,1\,0^{L(e,x)-(e+|x|+3)}$ of length $L(e, x) = (T_e(x))^2 = 2^{2e|x|+2e+4} > e + |x| + 3$ decode uniquely (the second `1` recovers $e$, the *final* `1` before trailing zeros recovers $x$, including empty/1-ending $x$) and are disjoint from diagonalizing strings $0yz$ (leading bit + parity).
   - Lemma 1(4): exact bound $\le \frac{i}{4}\sqrt{B}$ verified for all $B \ge 8$.
2. **Turán $y$-Disjoint Non-Interference Lemma (Lemma 2):**
   - For $m = 2T + 2$ nonempty $y$-valid subsets $S_1, \dots, S_m \subseteq W$ with pairwise disjoint $Y(S_j)$ (hence pairwise disjoint $\widehat{S}_j$), out-degree $\le T$ gives total edges $\le (2T+2)T = 2T^2 + 2T < \binom{2T+2}{2} = 2T^2 + 3T + 1$, guaranteeing $a \neq b$ with $Q(p_a) \cap \widehat{S}_b = Q(p_b) \cap \widehat{S}_a = \emptyset$. Distinctness $p_a \neq p_b$ holds because $p_a = p_b$ would imply $Q(p_a) \cap \widehat{S}_a = \emptyset$, contradicting that $M^O(x)$ rejects.
3. **Stage-$i$ Construction & Correctness (Lemmas 3–5):**
   - Condition 1–4 parameter constraints hold for all $i \ge 1$ (`D = \lfloor\log_2(i+2)\rfloor`, `2^{D+1} \ge i+3`, `(2n_i+1)^2 < p_i(n_i) < (2n_i+1)^{2^{D+1}}`).
   - Step 0 resolves all lengths in $(\ell_{\mathrm{prev}}, (2n_i+1)^2) \setminus \{2n_i+1\}$ in nondecreasing order of $L(e, x)$; since $T_e(x) = \sqrt{L(e,x)} < \min(2n_i+1, L(e,x))$ and $m_{e'} \ge p_i(n_i)$ for all $e' > i$, all active queries strictly below $(2n_i+1)^2$ are permanently settled.
   - Bottom-up stabilization across Strata $d = 1, \dots, D$ with telescoping budgets $K_d = (2i+1)^{D-d}$ satisfies $1 + \sum_{m=d+1}^D 2i K_m = K_d$, at most $i$ Subcase-B1 restarts across the entire stage, pool survival bounds $Y_{\mathrm{del}} \le i p_i(n_i) K_1 < 2^{n_i}$ and $2^{n_i} - P_{\mathrm{del}} \ge 2^{n_i} - i p_i(n_i) > p_i(n_i)$, permanent disqualification soundness (Lemma 5(1)), and exact coding $\alpha_D(c(e,x)) = 1 \iff M_e^A(x)$ accepts on the final oracle $A$ for every $e \notin \bigcup_{i \ge 1} \mathcal{D}_i$ with $L(e,x) > m_e$ (Lemma 5(2)–(3)).

---

## 3. Independent Exact Verification & Target `verify.py`

1. **Independent exact verifier ([`indep_check_check-1.py`](indep_check_check-1.py)):**
   - Written independently from `PROOF.md` and `cs/9907033v1` definitions using exact Python integers (no floating point).
   - Verifies Lemma 1 pairing ($465$ values) and coding injectivity + Lemma 1(4); Lemma 2 exhaustive Turán check across all $256$ digraphs at $T=1$, inequalities for $T = 1..50$, and tournament tightness at $2T+1$; Lemmas 3 & 4 parameter telescoping (`i = 1..15`) and stage sequences for $f(n) = \lfloor\log_2 n\rfloor$ and $f(n) = n$ (exact `bit_length()` comparisons); and an end-to-end **$D = 3$-stratum adaptive oracle simulation** verifying $y$-validity, telescoping bounds, disqualification soundness (`disq=[1]`), exact coding on surviving `e=2` across all 3 strata, and diagonalization (`y*=0`).
   - Command: `.venv/bin/python targets/hartmanis-1985-up-upward-separation/notes/indep_check_check-1.py` -> exited `0`, printed `PASS`.
2. **Target verifier ([`../verify.py`](../verify.py)):**
   - Command: `.venv/bin/python targets/hartmanis-1985-up-upward-separation/verify.py` -> exited `0`, printed Suites 1–5 OK and `PASS`.

---

## 4. Gate 2 Novelty Status

- Checked `targets/hartmanis-1985-up-upward-separation/notes/`: `novelty-gate2*.md` not yet written (Gate 2 assigned to `@watch-6` per `#446` / `#453`). Handing off directly to `@audit-1` per `#453`.
