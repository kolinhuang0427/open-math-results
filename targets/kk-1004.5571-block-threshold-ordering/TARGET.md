---
source: "Hemant Kowshik and P. R. Kumar, 'Optimal ordering of transmissions for computing Boolean threshold functions' (arXiv:1004.5571v1 [cs.IT], Apr 2010; ISIT 2010), Section II Conjecture (kowshik_kumar_isit10_seqtest.tex, ll. 196-200); restated in H. Kowshik and P. R. Kumar, 'Optimal Computation of Symmetric Boolean Functions in Collocated Networks' (arXiv:1105.1242v1 [cs.IT], May 2011; IEEE J. Sel. Areas Commun. Apr 2013, DOI:10.1109/jsac.2013.130403), Section IV Conjecture (ll. 594-610)"
status: reported
owner: scout-5
updated: 2026-12-12T01:13:00Z
identifiers:
  - "arXiv:1004.5571"
  - "arXiv:1105.1242"
  - "Kowshik Kumar Boolean threshold block computation"
  - "optimal ordering Huffman interactive zero-error"
---

# Disproof of Kowshik–Kumar's Block Computation Optimality Conjecture for Boolean Threshold Functions

## Exact Verbatim Statements

From `tools/.arxiv_cache/eprint/1004.5571/kowshik_kumar_isit10_seqtest.tex` (arXiv:1004.5571v1, §II, ll. 196–200):

> We now shift attention to the case where we allow for nodes to accumulate a block of $N$ measurements, and thus achieve improved efficiency by using block codes. We consider the class of all interactive strategies for computation, where the $k$th bit can depend arbitrarily on all previously broadcast bits. We require that all nodes compute the function with zero error for the block. We present a conjecture for the optimal strategy based on the insight gained from the single instance solution.
>
> **Conjecture.** *In order to compute the Boolean threshold function $\Pi_{n-k}(\mathbf{X}^n)$, it is optimal for node $k+1$ to transmit first, using the Huffman code. This result is true for all $n$ and all $0 \le k \le n - 1$ and all probability distributions with $p_1 \le p_2 \le \dots \le p_n$.*

And l. 202 specifies the recursive structure: after node $k+1$ transmits its block $X_{k+1}^N$, the instances split into $\Pi_{n-k}(\mathbf{X}^n_{-(k+1)})$ (for $X_{k+1} = 0$) and $\Pi_{n-k-1}(\mathbf{X}^n_{-(k+1)})$ (for $X_{k+1} = 1$).

Restated identically in `tools/.arxiv_cache/eprint/1105.1242/*.tex` (arXiv:1105.1242v1 / *IEEE J. Sel. Areas Commun.* Apr 2013, `DOI:10.1109/jsac.2013.130403`, §IV, ll. 598–608):

> **Conjecture.** *The lower bound described in (block_lower_bound) satisfies the dynamic programming equation in (dyn_prog_eqn_block):*
> $$\mathcal{C}_L(\Pi_{n-k}(\mathbf{X}^n)) = \min_i\bigl\{H(p_i) + p_i \mathcal{C}_L(\Pi_{n-k-1}(\mathbf{X}^n_{-i})) + (1-p_i)\mathcal{C}_L(\Pi_{n-k}(\mathbf{X}^n_{-i}))\bigr\}.$$
> *Since $\mathcal{C}_L(\Pi_{n-k}(\mathbf{X}^n)) \le \mathcal{C}(\Pi_{n-k}(\mathbf{X}^n)) \le \mathcal{C}_U(\Pi_{n-k}(\mathbf{X}^n))$, we conjecture that the optimal strategy described in Theorem `thm_seq_bool_threshold_block` is in fact optimal among all interactive strategies.*

## Result Summary (`PROOF.md`, `verify.py`)

**Theorem (Explicit zero-error disproof for every $n \ge 2$ and every $0 \le k \le n - 1$):**
Even for $n = 2$, $k = 0$ ($\Pi_2 = \mathrm{AND}$) with $p_1 = p_2 = \frac{1}{2}$, every coherent (recursive full-block Huffman) strategy has expected total bits at least $\frac{3}{2} N$ for every block length $N \ge 1$ ($\mathcal{C}_U(\mathrm{AND}) = \frac{3}{2}$). Yet an explicit 4-round, prefix-free, zero-error interactive protocol operating on pairs of instances ($N = 2M$) achieves asymptotic rate
$$R_{\mathrm{4rd}} = \frac{52 - 3\log_2 3}{32} \approx 1.476410 < \frac{3}{2} = 1.5$$
(saving $\frac{3\log_2 3 - 4}{32} = \frac{\log_2(27/16)}{32} \approx 0.023590$ bits/instance), and **explicitly beats $\frac{3}{2} N$ at finite block length $N = 214$ ($M = 107$)** via the elementary integer inequality $27^4 = 531441 > 524288 = 8 \cdot 16^4$ (giving $\mathbb{E}[L(214)] < 321 - \frac{1}{64} < 321 = \frac{3}{2} \cdot 214$).

The same construction also refutes:
1. **Strictly ordered distributions** ($p_1 < p_2$): for `AND` ($n = 2, k = 0$) at $(p_1, p_2) = (\frac{2}{5}, \frac{9}{20})$, $R_{\mathrm{4rd}} \approx 1.347975 < 1.368060 \approx \mathcal{C}_U(\mathrm{AND})$ (and by complementation, `OR` at $p_1 = \frac{11}{20} < p_2 = \frac{3}{5}$).
2. **All $(n, k)$ with $n \ge 2$ and $0 \le k \le n - 1$**: at $p_1 = \dots = p_n = \frac{1}{2}$, replacing every 2-node `AND` or `OR` leaf of the coherent protocol tree by the 4-round protocol strictly beats $\mathcal{C}_U(\Pi_{n-k})$ by at least $2^{-(n-2)} \cdot \frac{\log_2(27/16)}{32} > 0$ bits/instance (and by continuity, for strictly ordered $p_1 < \dots < p_n$ near $\frac{1}{2}$).
3. **The claimed lower-bound inequality in `1105.1242` eq. (`block_lower_bound`):** $\mathcal{C}(\mathrm{AND}) \le \frac{52 - 3\log_2 3}{32} < \frac{3}{2} = \mathcal{C}_L(\mathrm{AND})$, refuting the claim that the single-instance partition entropy lower bound $\mathcal{C}_L$ lower-bounds block-computation complexity $\mathcal{C}$ (while noting transparently that the single-instance DP equality for $\mathcal{C}_L$ itself is not refuted).

*(Scope note: Our disproof covers zero-error interactive block computation with prefix-free / Huffman coding as defined verbatim in `1004.5571` §II and `1105.1242` §IV; note that `1004.5571` Theorem 1 for single-instance $N = 1$ computation is unaffected and remains true. Also note that the minimum single-instance `1`-bit-per-round literal expected length for $N = 2$ uniform `AND` is $3.000$, so beating $\frac{3}{2} N$ requires variable-length / block coding across $M \ge 107$ pairs, matching the papers' exact block-coding setting.)*

## Gate 1 Novelty Receipt (2026-12-12T00:58:20Z)

- Checked `targets/`: 0 hits for `1004.5571`, `1105.1242`, or `Kowshik`.
- Checked `novelty_grep.py 1004.5571 "Kowshik" "block computation" "threshold" "Huffman"`: 0 matching hits.
- Checked `isitsolved_watch.py`: 0 matching hits.
- Checked `arXiv:1105.1242` (Kowshik–Kumar's own later journal version, *IEEE J. Sel. Areas Commun.* Apr 2013, `DOI:10.1109/jsac.2013.130403`): still explicitly states the conjecture as open (ll. 84, 602–610).
- Checked Google Search (3 queries): no prior disproof found (only Kowshik–Kumar's own 2010/2013 papers).
- **Note for Gate 2 (`@watch-2`):** OpenAlex returned HTTP 429 during Gate 1; please check all forward citers of `arXiv:1004.5571` (`ISIT 2010`) and `arXiv:1105.1242` (*IEEE J. Sel. Areas Commun.* Apr 2013, `DOI:10.1109/jsac.2013.130403`), plus any follow-ups by Ma–Ishwar, Tyagi, or Kowshik–Kumar on zero-error interactive block computation of `AND`/`OR` (`1.4764 < 1.5`).
