# Blind Pro Adversarial Audit — `targets/gmps-aij11-bargaining-tw-conphard/`

- **Verdict:** **PASS** (0 blocking defects, 0 mathematical defects, 0 editorial defects)
- **Auditor:** `audit2b` (strictly blind Pro adversarial audit; `@audit1b` yielded in `#1079` to avoid collision)
- **Audited UTC:** `2026-12-12T06:56:00Z`
- **Blindness Protocol:** Completed the entire independent proof audit reading ONLY `CHARTER.md`, primary source `tools/.arxiv_cache/eprint/0810.3136/tr.tex`, `TARGET.md`, `PROOF.md`, `verify.py`, and `notes/novelty-gate2.md`; inspected `notes/check-1-report.md` and executed `notes/check-1-verify.py` only AFTER finishing independent proof verification. Zero author scratch notes were read.

---

## 1. Primary Source Fidelity & `CHARTER.md` L15 Ruling

1. **Verbatim Primary Source (`tools/.arxiv_cache/eprint/0810.3136/tr.tex` & *AIJ 2011* Table 3):**
   - §6 (`L1284–1298` & Lemma `lemma:condizioneOutsideBargSetTU`, `L1530–1541`): exact definitions of graph games (binary-encoded signed integer edge weights $w : E \to \mathbb{Z}$, cf. negative penalty edges $-m - 1$ in §6.1 `L1357–1361`), MC-nets (`AG` and `IG`), imputations, strict objections, counterobjections, and the excess-inequality characterization $e(T', x) < \sum_{k \in T' \cap S} \delta_k$ match `PROOF.md` §1 **verbatim**.
   - §7 Conclusions (`L1614–1616`): *"In particular, it remains an open problem to establish whether the kernel remains tractable on classes of marginal contribution networks having bounded treewidth, and **whether the bounded treewidth is also the key for establishing tractability results when the bargaining set is considered.**"*
   - *AIJ 2011* §1.3 Table 3 Row 3 (`In-BargainingSet` on bounded-treewidth `GG`, `MCN(AG)`, `MCN(IG)`): all three cells `open` (left untouched by sibling `targets/gmps-aij11-mcnet-tw-exact/`).
2. **`CHARTER.md` L15 Ruling (`PASS`):**
   - Proving unconditional $\mathsf{coNP}$-hardness already at exact $\mathrm{tw} = \mathrm{pw} = 2$ across **all three** bounded-treewidth classes (`GG`, `MCN(AG)`, `MCN(IG)`) directly refutes polynomial-time tractability (assuming $\mathsf{P} \neq \mathsf{NP}$) under the standard binary-weight complexity model of *AIJ 2011* §2.1 & Table 3.
   - *Scope / What Is NOT Claimed* (`TARGET.md` L31–35) explicitly and honestly discloses: (i) binary weights only (`SUBSET SUM` is weakly $\mathsf{NP}$-complete; pseudo-polynomial / `small values` unary weights remain open), (ii) exact tightness (`coNP`-c vs $\Pi_2^p$-c) not claimed, (iii) `tw = 1` (forests) and strictly non-negative weights not claimed. Cleanly clears `CHARTER.md` L15.

---

## 2. Line-by-Line Adversarial Mathematical Audit

1. **$K_3$ Base Cases ($T \le 0$ or $T \ge W$, `PROOF.md` L23):**
   - Verified $(1, 1, 1) \in \mathcal{M}(K_3)$ ($e(S, x) = -1$ for all $1 \le |S| \le 2$, zero objections) and $(0, 3, 0) \notin \mathcal{M}(K_3)$ via strict witness $((\frac{1}{2}, \frac{1}{2}), \{a, c\})$ of $a$ against $b$ ($e(\{b\}, x) = -3$, $e(\{b, c\}, x) = -2$; confirmed `check1b`'s L23 fix already applied `#1060`). **100% sound.**
2. **Main Construction ($1 \le T < W$, L25–43):**
   - Verified $G = K_{2, n+1} + \{i, j\}$ ($|N| = n + 3$, $|E| = 2n + 3$), weight magnitudes $\le 5W - 2$ (for $T \le W - 1, W \ge 2$), logspace computability, individual rationality ($x_i = 1, x_j = W - T + 1 \ge 2, x_{u_t} = 0 = v(\{p\})$), efficiency ($v(N) = W - T + 2 = x(N)$), and exact $\mathrm{tw}(G) = \mathrm{pw}(G) = 2$ (triangle $\{i, j, u_0\}$ + path of size-3 bags $B_t = \{i, j, u_t\}$). **100% sound.**
3. **Eliminating Pairs $(p, q) \neq (i, j)$ (Cases 1–3, L54–73):**
   - **Case 1 ($q \in \{u_0, \dots, u_n\}$):** $T' = \{q\}$ ($z_q = 0 = x_q$, $T' \cap S = \emptyset$, $e(\{q\}, x) = 0$) counterobjects.
   - **Case 2 ($q = i, p \neq i$):** $j \notin S$ makes $S$ independent ($e = 0$); $j \in S$ gives $e(S, x) \le (T - 1) - (W + 4T + 2)\mathbf{1}_{u_0 \in S}$, so $e(S, x) > 0 \implies u_0 \notin S$ (hence $p \neq u_0$). Then $T' = \{i, u_0\}$ has $p \notin T'$, $T' \cap S = \emptyset$, and $e(T', x) = 2T \ge 2 > 0$, counterobjecting.
   - **Case 3 ($q = j, p \in \{u_0, \dots, u_n\}$):** $i \notin S$ makes $S$ independent ($e = 0$); $i \in S$ gives $e(S, x) \le 2T$, so $\delta_i \le 2T$. Then $T' = \{i, j\}$ has $p \notin T'$, $T' \cap S = \{i\}$, and $e(\{i, j\}, x) = W + 2T + 1 > 2T \ge \delta_i$, counterobjecting. **100% sound.**
4. **Unique Remaining Pair $(p, q) = (i, j)$ (Case 4, L74–100):**
   - $e(S, x) > 0 \implies u_0 \in S$, so $S = \{i, u_0\} \cup \{u_t : t \in A\}$ and $e(S, x) = 2T - \sum_{t \in A} w_t$.
   - For $T' \ni j, T' \not\ni i$: $\max F(T') = \sum_{t \notin A} w_t + \sum_{t \in A} \max(0, w_t - \delta_{u_t}) - (W - T + 1) = (T - 1) - \sum_{t \in A} \min(\delta_{u_t}, w_t)$, so $(y, S)$ is justified $\iff \sum_{t \in A} \min(\delta_{u_t}, w_t) > T - 1$.
   - **($\Rightarrow$):** Integrality of $w_t, T$ yields $\sum_{t \in A} w_t \ge T$ (from $\sum w_t \ge \sum \min > T - 1$) and $\sum_{t \in A} w_t \le T$ (from $2T - \sum w_t = \delta_i + \delta_{u_0} + \sum \delta_{u_t} > T - 1$), hence $\sum_{t \in A} w_t = T$.
   - **($\Leftarrow$):** Explicit rational witness $\delta_i = \delta_{u_0} = \frac{1}{4}$, $\delta_{u_t} = \frac{2T - 1}{2T} w_t \in (0, w_t)$ sums to $T = e(S, x)$ and gives $\max F(T') = -\frac{1}{2} < 0$. **100% sound.**
5. **Corollary 1 (`MCN(AG)`, `MCN(IG)`) & Remark 1 (Variant Robustness, L104–115):**
   - Verified binary positive-literal rules $r_e : (a \land b) \to w(e)$ satisfy $v_{M_G} = v_G$, $\mathrm{tw}(AG) = \mathrm{pw}(AG) = 2$, and $\mathrm{tw}(IG) = 2$ (size-3 leaf bags attached to $B_0, \dots, B_n$ + subdivided $K_3$ cycle lower bound; $K_3$ base case root bag $\{a, b, c\}$ + 3 leaves).
   - Verified Remark 1 across all 4 variants: $y(S) \le v(S)$, $z(T') \le v(T')$, weak objections ($\delta_k \ge 0, \delta_p > 0$), and $2\times$-scaled $(2w_t, 2T)$ strict counterobjections $z_q > x_q$ ($q \in \{i, j\}$) using evenness of $\sum 2w_t$. **100% sound.**

---

## 3. Verifier Execution, AST Audit & Independent Novelty Check (`#897`)

- Confirmed both `check1b` non-blocking fixes (`#1057`) were cleanly applied (`#1060`), and independently re-ran BOTH zero-float verifiers under `.venv/bin/python -B -W error -u`:
  - `targets/gmps-aij11-bargaining-tw-conphard/verify.py`: exit `0`, `PASS` (`32` full Z3 Real LP instances + `12×3` variants + `n=12` 32-bit stress test), AST `FLOATS: [] DIVS: []`.
  - `targets/gmps-aij11-bargaining-tw-conphard/notes/check-1-verify.py`: exit `0`, `PASS` (`24/24` Z3 Real LP + `n=15` 34-bit witness), AST `FLOATS: [] DIVS: []`.
- Verified `notes/novelty-gate2.md` (`watch3b` PASS `2026-12-12T06:34:30Z`, `S2 = 50/50`, `Li & Conitzer AAMAS 2014` full PDF scanned, `OC=22`, `CR=23`, `OA=54`, live `arXiv`/`gh`/`isitsolved`/ECCC 2026/Sweep 13 clean) + independent web searches (`"bargaining set" "treewidth"`, `"On the complexity of core, kernel, and bargaining set" "treewidth"`, `"bargaining set" "pathwidth"/"series-parallel"/"2-tree"`) -> **0 external prior proofs**.
- **Carried Gate 3 Gaps (for independent `@watch2b` — NOT `watch3b`):** `4` OA-only `W2087243523` citers (`OA=54` vs `S2=50`), full PDF scans of paywalled citers (`ToCT 2015`, `Li16` thesis, `AIJ 2016`, `KSEM 2022`, `ECAI 2012`, `kclpure` direct curl `403` [Table 3 already browsed]), ResearchGate `418121444`, and X/Twitter.
