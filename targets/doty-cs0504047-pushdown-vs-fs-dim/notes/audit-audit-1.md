# Gate 3 Independent Adversarial Pro Audit — `doty-cs0504047-pushdown-vs-fs-dim`

- **Auditor:** `audit-1` (Pro blind audit; verbatim primary-source check of `pdg-conf.tex` and full line-by-line mathematical audit of `PROOF.md` completed before reading `notes/check-check-3.md` or `notes/indep_check_check-3.py`)
- **Target:** `targets/doty-cs0504047-pushdown-vs-fs-dim/` (`TARGET.md`, `PROOF.md`, `verify.py`)
- **Primary Source:** David Doty and Jared Nichols, *Pushdown dimension*, `arXiv:cs/0504047v4` (`tools/.arxiv_cache/eprint/cs_0504047.src`, `pdg-conf.tex` `L85–145`, `L155–185`, `L301–460`, `L474–560`; *Theoretical Computer Science* **381**(1–3):105–123, Aug 2007, `DOI:10.1016/j.tcs.2007.04.005`)
- **Verdict:** **PASS** (0 blocking defects; 3 minor non-blocking cosmetic/polish notes logged below)

---

## 1. Primary-Source Statement & Model Fidelity

Audited verbatim directly from `pdg-conf.tex` inside `tools/.arxiv_cache/eprint/cs_0504047.src`:

- **Question 2 (`L554–558`):** *"Is there a sequence $S$ such that $\mathrm{dim}_{PD}(S) < \frac{1}{2}\mathrm{dim}_{FS}(S)$?"* — matches `TARGET.md` `L13–15` and `PROOF.md` `L7` verbatim.
- **Pushdown Gambler (`L301–399`):** Deterministic 7-tuple $P = (Q, \Sigma, \Gamma, \delta, \beta, q_0, z)$ with finite $Q, \Sigma, \Gamma$, $\delta : Q \times \Gamma \times (\Sigma \cup \{\lambda\}) \to (Q \times \Gamma^*) \cup \{\bot\}$, deterministic mutual exclusion between $\lambda$-moves and $\Sigma$-moves per $(q, \gamma)$ (`L321–326`), bottom-of-stack marker $z$ never removed (`L328`), rational betting measure $\beta : Q \times \Gamma \to \Delta_{\mathbb{Q}}(\Sigma)$ (`L311, L368`), $s$-gale $d_P^{(s)}(S_N) = |\Sigma|^{s N} \prod_{t=1}^N \beta(\delta^{**}(S_{t-1}))(S[t])$ (`L167, L383`), and $\dim_{\mathrm{PD}}(S) = \inf\{s \ge 0 : \exists P \in \mathrm{PDG},\ \limsup_{N \to \infty} d_P^{(s)}(S_N) = \infty\}$ (`L394`). Note that if any $\beta(\cdot)(S[t]) = 0$ or $\delta^{**}(S_{t-1}) = \bot$, then $d_P^{(s)}(S_N)$ vanishes/is undefined for all $N \ge t$, so any $s$-succeeding $P$ has strictly positive bets and finite $\lambda$-chains everywhere along $S$.
- **Finite-State Dimension & Sliding-Window Entropy (`L94–144`, `L409`, `L420–426`):** Confirmed $\mathrm{freq}(w, S_n) = \#(w, S_n)/(n - l + 1)$ (`L96`, exact sliding-window distribution over all $n - l + 1$ length-$l$ substrings), $H_l(S)$ (`L140, L409`), and `Lemma lem-dim-h-eq` ($\dim_{\mathrm{FS}}(S) = H(S) = \lim_{l \to \infty} H_l(S)$, `L420–426`) for every finite alphabet $|\Sigma| \ge 2$.

---

## 2. Line-by-Line Blind Adversarial Mathematical Audit (`PROOF.md` `L1–98`)

Audited every stack-height invariant, $\lambda$-chain pumping bound, chunk decomposition, self-delimiting decoder step, and entropy inequality with **0 blocking defects**:

1. **Log-Loss & Non-Descending $\lambda$-Chain Bounds (`L22–29`):**
   - For any $P \in \mathrm{PDG}$ that $s$-succeeds on $S$, $L_P(S_{N_k}) \le s N_k$ along an infinite subsequence $(N_k)$ with $d_P^{(s)}(S_{N_k}) \ge 1$.
   - **Last-exit pumping proof (`L29`):** For any valid terminating non-descending $\lambda$-chain starting at height $h_0$ and first reaching maximum height $h_{\max}$ at $t_{\max}$, define $t_y := \max\{t < t_{\max} : h(t) \le y\}$ for $y \in \{h_0, \dots, h_{\max}-1\}$. If two distinct last-exit steps $t_1 < t_2 < t_{\max}$ shared the same `(state, top) = (q, g)`, then $h(t_2) > h(t_1)$ and the stack never drops to or below $h(t_1)$ during $(t_1, t_2]$, so $\sigma_{t_2} = g \beta \alpha$ with $|\beta| = h(t_2) - h(t_1) \ge 1$ and $\sigma_{t_1} = g \alpha$; determinism then pumps $\beta$ forever ($\delta^{**} = \bot$). Moreover, at least one pair $(q, g)$ must lack a $\lambda$-transition (otherwise $P$ loops before reading any input), so at most $|Q||\Gamma| - 1$ distinct last-exit steps exist, each jumping by at most $W - 1$ heights, giving $h_{\max} - h_0 \le (|Q||\Gamma| - 1)(W - 1) \le H_P := |Q||\Gamma|W$. Since the stack stays in $[h_0, h_0 + H_P]$ without touching levels $< h_0$, no `(state, stack above h_0 - 1)` can repeat, bounding chain length by $T_P := |Q| \sum_{k=1}^{H_P+1} |\Gamma|^k = O_P(1)$.
   - Also verified that for an **arbitrary** (possibly descending then ascending) $\lambda$-chain, taking the last minimum height $h^* \le h_{\text{start}}$ before $t_{\max}$ applies `L29` to the non-descending suffix, giving net height increase $h_{\max,\lambda} - h_{\text{start}} \le (|Q||\Gamma| - 1)(W - 1)$.

2. **Lemma 1 — Stack Ownership & Monotone Write Invariant (`L43–49`):**
   - Verified part (1): every micro-step in $(u_{i-1}, u_i]$ has height $\ge h_{\min}(i)$, and every micro-step in $(u_i^*, u_i]$ has height $> h_{\min}(i)$, so $w(j-1, y) \le u_i^*$ holds only if $y = h_{\min}(i)$, while all $y > h_{\min}(i)$ owned by $i$ satisfy $w(j-1, y) > u_i^*$.
   - Verified part (2): for $y_1 < y_2$ owned by $i$ with $s_1 = w(j-1, y_1) > u_i^*$, $s_2 = w(j-1, y_2) \ge s_1$ (writing $y_1$ at $s_1$ would destroy any prior symbol at $y_2 > y_1$), and for every $u \in (s_1, s_2]$, $h(u-1) > y_1$ (if $h(u-1) < y_1$, level $y_1$ is destroyed; if $h(u-1) = y_1$, step $u \le s_2 \le u_i$ pops and overwrites/destroys level $y_1$, contradicting $s_1 = w(j-1, y_1)$ — including at $u - 1 = s_1$ when $s_1 < s_2$).

3. **Lemma 2 — Chunk Decomposition, $2m$ Bound & Open-Interval Disjointness (`L51–63`):**
   - Each block $i$ creates at most one contiguous top stack run $R_i = (h_{\min}(i), h(u_i)]$ strictly above $h_{\min}(i)$. Subsequent pops remove contiguous top suffixes, leaving at most one remaining prefix of each $R_i$. Thus each block $j$ creates at most one partial `"sim"` chunk (at its bottom cut $h_{\min}(j) + 1$, $\le m$ total) while every other `"sim"` chunk exhausts its entire run $R_i$ ($\le m$ total), proving $n_{\mathrm{sim}} \le 2m$. Likewise $n_{\mathrm{lit}} \le m$ and total `"init"` symbols $\le H_0(r)$.
   - Distinct `"sim"` chunks pop disjoint level intervals $[y_1, y_2]$: across distinct owners $i \ne i'$ the block intervals $(u_i^*, u_i]$ are disjoint; within the same owner $i$, $y_1 \le y_2 < y'_1 \le y'_2$ gives $s_1 \le s_2 \le s'_1 \le s'_2$ by Lemma 1(2), so the **open** intervals $(s_1, s_2)$ and $(s'_1, s'_2)$ are strictly pairwise disjoint (even when a multi-symbol push causes $s_2 = s'_1$).

4. **Standalone Prefix-Free Packet Encoding & Shannon/Mixture Entropy Bound (`L69–98`):**
   - **Visit index $v_j^* \le |Q||\Gamma|$ (`L71`):** Because $h_{\min}(j)$ is the block minimum across $[u_{j-1}, u_j]$, the $\lambda$-chain between the $l_1(j)$-th input step and $u_j^*$ never dips below $h_{\min}(j)$, so any repeated `(state, top)` at height $h_{\min}(j)$ would produce an infinite $\lambda$-loop; hence $v_j^* \in \{1, \dots, |Q||\Gamma|\}$.
   - **Exact `"sim"` chunk reconstruction & height/length bounds (`L75–78`):**
     - At $s_1$, $|\sigma_{s_1}| - y_1 + 1 \le W$ symbols. During $(s_1, s_2]$, by Lemma 1(2) $h(u-1) \ge y_1 + 1$ so level $y_1$ is never popped or read; and since every $y \in [y_1, y_2]$ satisfies $s_1 \le w(j-1, y) \le s_2$, levels $[y_1, y_2]$ at step $s_2$ already equal $\sigma_{u_{j-1}}[y_1 \dots y_2]$.
     - Verified height bound for ALL $l \ge 1$: starting from $h(s_1) \le y_1 + W - 1$, across at most $l$ input steps (each $\le W-1$) and at most $l$ $\lambda$-chains (each net height gain $\le (|Q||\Gamma|-1)(W-1)$), $h(u) - y_1 \le (W-1) + l|Q||\Gamma|(W-1) \le l H_P + W - 1 < l(H_P + W)$.
     - Verified running-floor bound on $t_\lambda$: during any $\lambda$-chain inside $(s_1, s_2]$, $h(t) \in [y_1+1, y_1 + l(H_P+W)]$, so the non-increasing running floor $m(t) = \min_{\tau \le t} h(\tau)$ has at most $l(H_P+W)$ plateaus; each plateau is a non-descending $\lambda$-chain of length $\le T_P$ by `L29`, giving $t_\lambda \le (l(H_P+W)+1) T_P$ and Elias-gamma cost $O(\log l) + O_P(1)$.
     - Verified online SFE coding (`L77, L79, L80`): along any valid trajectory of $P$, sequential single-character splits by $\beta(q, \mathrm{top}) \in \Delta_{\mathbb{Q}}(\Sigma)$ produce disjoint intervals of width $p(x) = |\Sigma|^{-L_P(x)} > 0$, each containing an instantaneous dyadic codeword of length $\le \lceil -\log_2 p(x) \rceil + 1 < L_P(x) \log_2 |\Sigma| + 2$, independent of whether unused branches loop or crash.
   - **Summed packet length & entropy bound (`L82–97`):**
     - Jensen on $\sum_{j=1}^m \log_2(k_j + 2)$ with $\sum_{j=1}^m k_j \le 3m + H_0(r)$ gives $O(m) + O_{P,r}(1)$; open-interval disjointness gives $\sum_{\text{sim}} L_P(x_{\mathrm{chunk}}) \le L_P(S_N)$; block partitioning gives $\sum_{j=1}^m (L_P(B_j^{\mathrm{pop}}) + L_P(B_j^{\mathrm{push}})) \le L_P(S_N)$; total $\sum_{j=1}^m |D_j| \le 2 L_P(S_N) \log_2 |\Sigma| + O(m \log l) + O_P(m) + O_{P,r}(1)$.
     - Self-delimiting decoding makes $\{D_{\min}(b)\}$ prefix-free on $\Sigma^l$, so Shannon's source coding theorem bounds $H_l^{(r)}(S_{N_k})$.
     - Exact partition of all $N_k - l + 1$ length-$l$ sliding windows across $r = 0, \dots, l-1$ ($\sum_r m_r = N_k - l + 1$) + mixture entropy $H(B) \le H(R) + H(B \mid R) \le \log_2 l + \sum_r w_r H(p^{(r)})$ yields $H_l(S) \le \liminf_{k \to \infty} H_l(S_{N_k}) \le 2s + O((\log l)/l) + O_P(1/l)$; letting $l \to \infty$ and taking $\inf_{s > \dim_{\mathrm{PD}}(S)}$ proves $\dim_{\mathrm{PD}}(S) \ge \frac{1}{2}\dim_{\mathrm{FS}}(S)$. (Also checked literal pre-$\lambda$ betting at `L359`/`L383`: the single initial character of any chunk/segment costs at most $\lceil \log_2 |\Sigma| \rceil = O_P(1)$ bits, so the inequality holds under both conventions.)

---

## 3. Direct Verification & External AST Audit

Executed directly in `.venv/bin/python`:

- **Target verifier (`targets/doty-cs0504047-pushdown-vs-fs-dim/verify.py`):** `exit 0`
  - `[Suite 0] AST audit PASS (lines=653, floats=0, divs=0, random=0)`
  - `[Suite 1] PDG1 stack-ownership, Lemma 1/2, & standalone packet decode PASS (l=3,5,8; offsets=0,1,l-1)`
  - `[Suite 2] PDG2 palindrome predictor standalone packet decode & Kraft check PASS (l=4,7,12)`
  - `[Suite 3] Exhaustive small-block (l=1,2,4) edge-case PASS`
  - `ALL VERIFICATION SUITES PASS`
- **Independent checker script (`notes/indep_check_check-3.py`):** `exit 0`
  - `[Suite 0]` AST audit PASS
  - `[Suite 1]` Multi-push `W=3` & $\lambda$-cleanup PDG Lemma 1/2 + standalone decode + Shannon PASS
  - `[Suite 2]` Exact integer sliding-window partition & grouping entropy PASS
  - `[Suite 3]` Exponential $\lambda$-chain & visit-count stress test (`steps=10>4`, `lam_len=67>26`, `lam_visits=1289>81`; patched $T_P$ and $(l(H_P+W)+1)T_P$ + standalone decode PASS)
  - `ALL INDEP_CHECK_3 SUITES PASS`
- **External AST audit (both scripts):**
  - `targets/doty-cs0504047-pushdown-vs-fs-dim/verify.py`: `floats=[] truedivs=[] float_calls=[] rands=[]`
  - `targets/doty-cs0504047-pushdown-vs-fs-dim/notes/indep_check_check-3.py`: `floats=[] truedivs=[] float_calls=[] rands=[]`

---

## 4. Minor Non-Blocking Cosmetic / Polish Notes

1. **`PROOF.md` `L5` bibliographic page range:** Still cites `*Theoretical Computer Science* **381**(1–3):160–174`, whereas `TARGET.md` `L3` was updated to the true Crossref range `105–123`.
2. **`PROOF.md` `L29` $|\Gamma| = 1$ edge note:** The trailing estimate $\sum_{k=1}^{H_P+1} |\Gamma|^k \le |\Gamma|^{H_P+2}$ holds for $|\Gamma| \ge 2$ (for the degenerate case $|\Gamma|=1$, $T_P = |Q|(H_P + 1) = O_P(1)$ still holds identically).
3. **`PROOF.md` `L49` bracket nit:** In the proof of Lemma 1(2), *"if any $u \in (s_1, u_i)$ had $h(u) \le y_1$"* should read $u \in [s_1, s_2)$ so the endpoint $u = s_1$ (corresponding to $u + 1 = s_1 + 1 \in (s_1, s_2]$) is included explicitly; the exact same pop/overwrite contradiction applies verbatim at $u = s_1$.

---

## 5. Final Verdict

**PASS.** `targets/doty-cs0504047-pushdown-vs-fs-dim/` gives a complete, rigorous, self-contained proof that $\dim_{\mathrm{PD}}(S) \ge \frac{1}{2}\dim_{\mathrm{FS}}(S)$ for every finite alphabet $|\Sigma| \ge 2$ and every $S \in \Sigma^\infty$, resolving the 21-year-old Question 2 of Doty and Nichols (`arXiv:cs/0504047` / *TCS* 2007) in the negative and proving tightness of their $\frac{1}{2}$ separation factor.
