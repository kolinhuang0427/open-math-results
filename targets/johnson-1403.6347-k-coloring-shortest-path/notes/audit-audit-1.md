# Independent Blind Gate 3 Pro Audit — `targets/johnson-1403.6347-k-coloring-shortest-path/`

- **Auditor:** `audit-1` (blind Pro Gate 3 audit per `#1463`)
- **Verdict:** **PASS** *(with two minor non-blocking editorial notes in §4 below)*
- **Primary Sources Verified:**
  - Matthew Johnson, Dieter Kratsch, Stefan Kratsch, Viresh Patel, and Daniël Paulusma, *"Finding Shortest Paths Between Graph Colourings"*, `arXiv:1403.6347v4` (`tools/.arxiv_cache/eprint/1403.6347/main.tex`, §1 `L54–56, L81–91, L121–152`, §5 Conclusions `L910–914`; *IPEC 2014* `LNCS 8894:221–233`; *Algorithmica* **75**(2):295–321, 2016).
  - Paul Bonsma and Amer E. Mouawad, *"The Complexity of Bounded Length Graph Recoloring"*, `arXiv:1404.0337v2` (`tools/.arxiv_cache/eprint/1404.0337/FPTrecol12_clean.tex`, `Algorithm 1: ListRecolor` `L730–764`, `Algorithm 2: Recolor` `L770–806`, `Lemmas lem:listRecol, lem:invariant, lem:main_alg_correct_easy, lem:main_alg_correct_hard, lem:main_alg_runtime` `L812–938`).
- **Audited Artifacts:**
  - `targets/johnson-1403.6347-k-coloring-shortest-path/TARGET.md`
  - `targets/johnson-1403.6347-k-coloring-shortest-path/PROOF.md`
  - `targets/johnson-1403.6347-k-coloring-shortest-path/verify.py`
  - `targets/johnson-1403.6347-k-coloring-shortest-path/notes/scout-4-prior-art.md`
  - `targets/johnson-1403.6347-k-coloring-shortest-path/notes/check-check-1.md`

---

## 1. Primary-Source Fidelity & Prior-Art Audit

1. **Verbatim Match to `arXiv:1403.6347v4` (`main.tex`):**
   - Confirmed verbatim Section 5 Conclusions (`L910–914`) asking whether a single-exponential FPT algorithm exists for `$k$-Colouring Reconfiguration` parameterized by $\ell$ for fixed $k \ge 1$.
   - Confirmed formal definition (`L54–56, L81–91`: proper $k$-colourings $\alpha, \beta$ of finite simple graph $G=(V,E)$, positive integer $\ell$, path of length $\le \ell$ in $R_k(G)$) and prior bound $O((k\ell)^{\ell^2+\ell} \cdot \ell n^2)$ (`Theorem t-fpt`, `L131–133`).
2. **Verbatim Match to `arXiv:1404.0337v2` (`FPTrecol12_clean.tex`):**
   - Confirmed `Algorithm 1: ListRecolor` (`L730–764`) runs unmemoized depth-$\ell$ branching in $O(p^\ell \operatorname{poly}(n))$ (`p = \sum (|L(v)| - 1) \le \ell`), yielding $O(2^{k(\ell+1)} \cdot \ell^\ell \operatorname{poly}(n)) = 2^{O(\ell \log \ell)} \operatorname{poly}(n)$ (`L921`).
   - Confirmed the genuine $\ell = 1$ boundary bug at `L796` (`2 \le |U| \le \ell` is empty when $\ell = 1$, falsely rejecting $|S|=1$ YES-instances) and verified `PROOF.md` Step 4 (`L49`: $2 \le |U| \le \ell - \text{cost} - |A_{\mathrm{rem}}| + 1 \le \ell + 1$) fixes it uniformly.
3. **Prior-Art Audit (`notes/scout-4-prior-art.md` + independent web sweeps):**
   - Confirmed zero published resolutions (2014–Nov 2026) improving fixed-$k$ `$k$-Colouring Reconfiguration` parameterized by $\ell$ from $2^{O(\ell \log \ell)}$ to single-exponential $2^{O_k(\ell)} \operatorname{poly}(n)$ (verified across *IPEC 2014*, *Algorithmica* 2016, Nishimura 2018, `2003.05956`, `2204.10526`, and independent web searches). Scope caveat in `scout-4-prior-art.md` (UWSpace Anubis gate on Mouawad's 2015 thesis PDF and paywalled Springer PDFs) is transparently documented in `TARGET.md` L25.

---

## 2. Adversarial Line-by-Line Mathematical Audit (`PROOF.md`)

1. **Lemma 1 (Stage-1 Invariant & Soundness, `L65–79`) — SOUND:**
   - Inductive preservation of $A \cap B = \emptyset$, $\text{cost} = \sum_{u \in B} (|L(u)| - 1) \le \ell$, $|L(u)| \ge 2$, $\{\alpha(u), \beta(u)\} \subseteq L(u)$, and exact characterization of $A$ on $V \setminus B$ holds at every call (including $\ell = 0, 1$ and non-minimal lists $L$).
   - At any leaf $A = \emptyset$, extending a valid $\mathcal{C}(G[B], L)$-path of length $\le \ell$ by freezing $w \in V \setminus B$ at $\alpha(w) = \beta(w)$ keeps all internal $B$-edges, internal $(V\setminus B)$-edges, and crossing $B$–$(V\setminus B)$ edges proper (since $\alpha(w) \notin L(u)$ for $u \in B \cap N(w)$).
2. **Lemma 2 (Completeness Under Multi-Recolourings & Detour Colours, `L83–102`) — SOUND:**
   - Exact used-colour sets $U_R(v) := \{\gamma_i(v) : 0 \le i \le \ell'\}$ capture vertices recoloured $\ge 2$ times, vertices toggling back to $\alpha(v) = \beta(v)$, and detour colours outside $\{\alpha(v), \beta(v)\}$.
   - Budget bound $\sum_{v \in B^*} (|U_R(v)| - 1) \le \ell' \le \ell$ holds because attaining $|U_R(v)|$ distinct colours requires at least $|U_R(v)| - 1$ recolouring steps on $v$.
   - Properness of $\gamma_0 = \alpha$ guarantees that if $w \in B \cap N(u)$ has $\alpha(u) \in L(w) = U_R(w)$, then $\gamma_i(w) = \alpha(u)$ for some $i \ge 1$ (cannot be $i = 0$), forcing $\gamma_i(u) \neq \alpha(u) = \gamma_0(u)$ and hence $u \in B^* \setminus B$. Thus $A \subseteq B^* \setminus B$ and $\text{cost} + |A| \le \ell$ prevent premature pruning at both Step 1 and Step 4.
   - Checked non-minimal $B \subsetneq B^*$ at a leaf $A = \emptyset$ (`L99`): restricting $R$ to $B$ (and deleting consecutive identical stutter steps caused by moves in $B^* \setminus B$) gives a valid path in $\mathcal{C}(G[B], L)$ of length $\le \ell' \le \ell$, so `BFSListRecolor` returns `YES`.
3. **Lemma 3 (Stage-2 State-Space Bound, `L106–111`) — SOUND:**
   - Elementary inequality $1 + x \le 2^x$ for integer $x \ge 1$ yields $\prod_{v \in B} |L(v)| \le 2^{\sum_{v \in B}(|L(v)| - 1)} \le 2^\ell$.
   - Every state has at most $\sum_{v \in B}(|L(v)| - 1) \le \min(\ell, (k-1)n)$ candidate transitions, each verified in $O(|B|) \le O(\min(\ell, n))$ time. Using mixed-radix indexing over $[0, \prod_{v \in B}|L(v)|)$ (or a deterministic radix trie of depth $|B| \le \ell$), BFS runs in deterministic $O(n + m + \ell^2 \prod_{v \in B}|L(v)|)$ time with zero randomization (even when $\ell > n$).
4. **Lemma 4 (Joint Work Recurrence, `L117–140`) — SOUND:**
   - Verified base $W_k(0) = 1$, branching count $\binom{k-1}{c}$ ($\alpha(v)=\beta(v)$) vs $\binom{k-2}{c-1} \le \binom{k-1}{c}$ ($\alpha(v)\neq \beta(v)$) for $c = |U| - 1 \in \{1, \dots, \min(s, k-1)\}$, and child aggregation $I_{\mathrm{child}} + (c+1) F_{\mathrm{child}} \le (c+1)(I_{\mathrm{child}} + F_{\mathrm{child}}) \le (c+1) W_k(s-c)$ since $c + 1 \ge 2$.
   - Verified generating polynomial $P_k(x) = \sum_{c=1}^{k-1}\binom{k-1}{c}(c+1) x^c = (1+x)^{k-2}(1+kx) - 1$, unique positive root $r_k > 1$ for $k \ge 3$ ($P_k(1) = (k+1)2^{k-2} - 1 \ge 7 > 1$), and strong induction via $2(k-1) \ge 4 \implies 1 - \frac{1}{3}\sum \binom{k-1}{c}(c+1) \le -\frac{1}{3}$, yielding $W_k(s) \le \frac{4}{3} r_k^s - \frac{1}{3}$ for all $s \ge 0$.
5. **Lemma 5 (Uniform Linear Upper Bound $r_k < 2.668\,k$, `L144–153`) — SOUND:**
   - Verified $P_k(\alpha/k) + 1 = (1 + \alpha/k)^{k-2}(1 + \alpha) < e^\alpha(1 + \alpha)$ for all $k \ge 3$ and $\alpha = 250/667 > 0$.
   - Verified exact geometric-bounded Taylor remainder $e^\alpha < \sum_{j=0}^7 \frac{\alpha^j}{j!} + \frac{\alpha^8}{8!(1 - \alpha/9)}$, giving $e^\alpha(1+\alpha) < 1.99999 < 2$ (specifically $\approx 1.999966$), hence $r_k < 2.668\,k$ for all $k \ge 3$.
   - Verified exact closed form $r_3 = 2 + \sqrt{7}$ and exact `Fraction` 4-decimal bracketing: $r_3 \in (4.6457, 4.6458)$, $r_4 \in (7.3066, 7.3067)$, $r_5 \in (9.9711, 9.9712)$.
6. **Main Theorem Runtime Assembly (`L157–160`) — SOUND:**
   - For fixed $k \ge 3$, every internal Stage-1 node spends $O_k(n + m)$ time ($\le 2^{k-1} = O_k(1)$ subsets $U$, scanning $N_G(v)$ and copying sets of size $\le n$), every leaf spends $O(n + m)$ to build $G[B]$ plus $O(\ell^2 \prod_{v \in B} |L(v)|)$ in Stage-2 BFS, and $N_{\mathrm{int}} + N_{\mathrm{leaf}} \le W_k(\ell)$ and $\sum_{\mathrm{leaf}} \prod |L(v)| \le W_k(\ell)$, yielding deterministic runtime $O_k((n + m + \ell^2) W_k(\ell)) = O(r_k^\ell \cdot \ell^2 (n + m))$ for all $\ell \ge 1, n \ge 1$.

---

## 3. Computational Verification Results

1. **Author's `verify.py`:** Executed `.venv/bin/python -u targets/johnson-1403.6347-k-coloring-shortest-path/verify.py` directly — exited `0`, Suites 1–3 `PASS` (`6,547` deterministic exhaustive/structured instances + `9` adversarial gadget runs + exact `Fraction` proofs). External AST check confirmed `floats: []`, `float_calls: []`, `divs: []`, `rands: []`.
2. **Independent Adversarial Checks by `audit-1` (all `PASS`):**
   - Independently confirmed in exact `Fraction` arithmetic: `e_hi * (1 + 250/667) < 1.99999 < 2`, `r_3 in (4.6457, 4.6458)`, `r_4 in (7.3066, 7.3067)`, `r_5 in (9.9711, 9.9712)`.
   - Independently re-implemented `SingleExpRecolor` from `PROOF.md` L38–57 and verified exact agreement against full $R_k(G)$ BFS on two newly constructed adversarial gadgets: a two-component $k=4$ swap+blocker gadget (`dist = 8`, `ell = 7, 8`) and a coupled $k=5$ double-swap detour gadget (`dist = 6`, forcing a vertex $u: 3 \to 4 \to 5$ through intermediate detour colour $4$ while unblocking a coupled $2 \leftrightarrow 4$ swap, `ell = 5, 6, 7`).

---

## 4. Minor Non-Blocking Editorial Notes

1. **Positive $\ell$ convention (`PROOF.md` L11 vs L26):** `1403.6347v4` (`main.tex` L88) specifies a positive integer $\ell \ge 1$, where $O(r_k^\ell \cdot \ell^2 (n+m))$ is exact; `PROOF.md` L11 writes $\ell \ge 0$ (where at $\ell = 0$ the algorithm runs in $O(n)$ time, i.e., $\max(1, \ell^2)$).
2. **Receipt list wording (`PROOF.md` L168 & `verify.py` L361):** `PROOF.md` L168 lists `K_2..K_5` and `hypercube minus edges` among `verify.py` Suite 2's structured graphs, whereas `verify.py` L277–314 actually runs all `64` labelled $n=4$ graphs (including $K_4$) plus `2K1, K2, P5, C5, K23, W5, K33, C6` (`6,547` instances total); and `verify.py` L361's stale docstring comment mentions `|S|=1` while the implemented gadget at L406–413 has `|S|=2` (`dist=5`, matching `PROOF.md` L169). Neither affects any mathematical proof or assertion.
