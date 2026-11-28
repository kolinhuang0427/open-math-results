# Blind Adversarial Pro Audit — `targets/fleming-2611.05308-tfnp-rom-sep/`

- **Auditor:** `audit-3` (independent blind Pro audit; strictly avoided author `verify.py` and non-`check-check-2` scratch notes)
- **Verdict:** **PASS**
- **Charter Classification Label:** `written proof, internally audited`
- **Audited Files & Exact `md5` Fingerprints:**
  - `TARGET.md`: `b965fc576ea15952dc996e8e254ee58a`
  - `PROOF.md`: `ff87174eca10233c43d4125cac01fb92`
  - `notes/check-check-2.md`: `54543f6539356482f0ad33d61c58996b`
  - `notes/check-check-2.py`: `a36c3563f8d1fc9dde591e44825b03f6`

---

## 1. Primary Source, Metadata, Numbering, and Scoping Audit

Verified directly against live arXiv API (`http://export.arxiv.org/api/query?id_list=2611.05308`), `tools/.arxiv_cache/abs/2611.05308.html`, and extracted TeX (`defs.tex`, `main.tex`, `ppad-vs-fp.tex`) from `tools/.arxiv_cache/eprint/2611.05308.src`:

1. **Identity, Authors & Version:** *TFNP in the Random Oracle Model* by all 10 authors (Noah Fleming, Mika Göös, Ziyi Guan, Oliver Korten, Daniel Mitropolsky, Toniann Pitassi, Artur Riazanov, Dmitry Sokolov, Tianqi Yang, Weiqiang Yuan), `arXiv:2611.05308v1` / IACR ePrint `2026/2748` (`cs.CC`, `2026-11-03T18:17:50Z`, sole version, sole subject `cs.CC`). Matches `TARGET.md` and `PROOF.md`.
2. **Verbatim Quote (`main.tex` §1, L156):** Both `TARGET.md` L20 and `PROOF.md` L5 match `main.tex` L156 verbatim.
3. **Compiled Section & Theorem Numbering (`defs.tex` shared `theorem` counter, including `\begin{restatable}{lemma}` `lem:main` at `ppad-vs-fp.tex` L74):**
   - `§1` (`Introduction`, quote in `§1.1` L156), `§1.2.2` (`main.tex` L197), `§2.1` (`sec:tfnp-rom-def-short`, `main.tex` L276, fn. 2 at L289), `Appendix A` (`glossary`, `main.tex` L462).
   - **Theorem 10** (`thm:graph-existence`, `ppad-vs-fp.tex` L331), **Fact 2** (`fact:YZcode`, L377), **Definition 3** (`def:ueopl`, L452–463), **Theorem 15** (`thm:ueopl`, L472–478), **Lemma 29** (`lem:ROM_to_proof_complexity`, L1019), **Lemma 31** (`lem:robust-delayer`, L1061), **Lemma 37** (`lem:pwpp-lb-random-res`, L1180). Every single compiled number in `PROOF.md` matches the primary source exactly.
   - Well-spreadness monotonicity: by `ppad-vs-fp.tex` L35, $(3\tau/2, a, b)$-well-spreadness with $3\tau/2 = 9\ell/16 < \ell$ strictly implies $(\ell, a, b)$-well-spreadness.
4. **Honest Scoping:** `PROOF.md` (L16, L26) and `TARGET.md` (L16) explicitly scope what is unconditionally established vs. what remains open (intermediate $\omega(\log N) \le s \le \mathrm{polylog}(N)$ private coins against unbounded $(u, I)$-solvers, white-box circuit-description private-coin reductions, private-coin targets not containing $\mathsf{UEoPL}$ such as $\mathsf{PWPP}$, and public-coin pairs requiring lower bounds beyond $\mathsf{PLS}$).
   *(Minor non-blocking notes: in Lemma 3.2 L283/L310, $\log_2 |V_{\mathrm{box}}| = O(\ell^2 \log \ell + \ell \log p)$ uses $|E| = \ell^{2(d+1)}$ from Fact 3.0 as parenthetically noted, whereas for a general $\ell$-partite hypergraph $\log_2 |E| \le \ell \log_2 N$ is still $\mathrm{polylog}(N)$; `check-check-2.py` L147 docstring casually mentions `Def 4` while `PROOF.md` correctly cites `Definition 3`.)*

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

### 2.1 Section 2 — Unconditional Black-Box Private-Coin Collapse (Theorem 1, Lemma 1.2, Corollary 1.3, Proposition 1.4)
- **Theorem 1 (`L82–184`):** Verified end-to-end:
  - Parameters: $W = KM + 1 \ge 2$, $T = 1 + \max\{W, M^2 \lceil \log_2(K^2 M) \rceil\} \ge W + 1 \ge 3$, $\log_2 T = O(\log M + \log K) = \mathrm{polylog}(N)$, pointer depth $\le 2v$, decoder depth $0$.
  - **Claim 1.1 (`L122–124`):** Exact characterization of active nodes and active predecessors on $[T] \times [T]$ under `def:ueopl` (`ppad-vs-fp.tex` L452–463); padding columns $j > W$ are strictly inactive and never targeted.
  - **Step 3 (`L126–139`):** All 5 $\mathsf{UEoPL}_T$ solution types are pairwise disjoint as solution outputs; Types 1, 3, 4, 5 always decode to a valid solution of $F$ in $0$ queries, and Type 2 fails *only* on the unique node $z = (T, \sigma_T(0))$.
  - **Step 4 (`L141–183`):** For every $k^* \in S(u) = \mathrm{Sol}_F(u) \times [K]$, $\Phi_{k^*}$ on $E_{k^*}$ fixes $t \le t^*(r; k^*)$ (preserving $\sigma_1(0) = 1$ and $t^*(r; k^*)$) and swaps $0 \leftrightarrow k^*$ on $t > t^*(r; k^*)$. At the seam $t = t^*$, $A_{t^*}(0) = A_{t^*}(k^*) = 0$ cuts all edges on tracks $\{0, k^*\}$ crossing from row $t^*$ to row $t^* + 1$, giving exact graph invariance $f_{\Phi_{k^*}(r)}(u) = f_r(u)$ on every $\mathrm{Succ}_{t,j}$ and $\mathrm{Pred}_{t,j}$. Injectivity of $\Psi\colon B \times S(u) \to \mathcal{R} \setminus B_{\mathrm{all}}$ gives $\Pr[\mathbf{r} \in B] \le \frac{1}{KC + 1}$, and independence across rows $t \in [T - 1]$ gives $\Pr[\mathbf{r} \notin E_{\mathrm{all}}] \le KC(1 - C^2/M^2)^{T - 1} \le 1/K$ (including boundary case $K = M = C = 1$), yielding total worst-case error $\le \frac{1}{KC+1} + \frac{1}{K} < \frac{2}{K}$ against all computationally unbounded $(u, I)$-solvers.
- **Lemma 1.2 & Corollary 1.3 (`L185–194`):** Deterministic zero-error right composition preserves private-coin error and bounds depth by $(d_f d_1, d_f d_2 + d_g)$; standard zero-error inclusions from $\mathsf{UEoPL}^{\mathrm{dt}}$ collapse $\mathsf{UEoPL}^{\mathrm{dt}}, \mathsf{EoPL}^{\mathrm{dt}} = \mathsf{CLS}^{\mathrm{dt}}, \mathsf{PPAD}^{\mathrm{dt}}, \mathsf{PPADS}^{\mathrm{dt}}, \mathsf{PPA}_q^{\mathrm{dt}}$ ($\forall q \ge 2$), $\mathsf{PPP}^{\mathrm{dt}}$, and $\mathsf{PLS}^{\mathrm{dt}}$ (plus direct $\mathsf{PLS}_T$ variant dropping $\mathrm{Pred}$). Remark 1.5 cleanly reconciles Theorem 1 with `2611.05308v1` Theorem 15 (`thm:ueopl`).
- **Proposition 1.4 (`L196–207`):** Verified disjoint fiber-size multisets between Case 1 ($o_0 \in \mathrm{Sol}_F(u)$, zero error) and Case 2 ($o_0 \notin \mathrm{Sol}_F(u)$, $KC + 1$ size-2 fibers), and verified exact $\tau_{\mathrm{out}}(\psi(\tau_{\mathrm{in}}(q))) = \psi(q)$ involution symmetry yielding exact Bayes-optimal error $\frac{M - C}{M(KC + 1)} < \frac{1}{K + 1}$.

### 2.2 Section 3 — Private-to-Public Compiler & Sharp Private-Coin Lower Bound Against $\mathsf{PLS}$ (Lemmas 2.1–2.2, Theorem 2)
- **Lemma 2.1 (`L216–225`):** Honest decoder $G_z$ tries all $L \le 2^s$ coins with depth $D \le 2^s(d_g + v_F)$. Pointwise failure of $(f_r, G)$ on $u$ implies $\mathrm{fail}(u, f_r(u), z) = 1$, hence $\Phi(u, r) = 1$; averaging over $(\mathbf{u}, \mathbf{r})$ yields $r^* \in \mathrm{supp}(\mu)$ with $\mathrm{err}_{\mathrm{pub}}(\mathrm{id}, f_{r^*}, G) \le \mathrm{err}_{\mathrm{priv}}(\mathrm{id}, f, g)$ for any distribution $\mu$ with $|\mathrm{supp}(\mu)| \le 2^s$.
- **Lemma 2.2 (`L227–248`):** Completely eliminates target grid-size ($\log M$) dependence! Every $H_o$ has depth $\le 2 d_f + D = W$, giving a width-$W$ DNF $B$ with $\Pr[B(\mathbf{u}) = 1] = \mathrm{err}_{\mathrm{pub}}(\mathrm{id}, f, G)$ (note `lem:robust-delayer` in `2611.05308v1` is completely independent of the number of terms of $B$). The downward-closed strategy walk down rows $1, \dots, M$ maintains $|\mathrm{fix}(\rho_i)| \le d_f$, extends to width $\le 2 d_f$ for $\mathrm{Succ}_{i+1, j_{i+1}}$, and extends to width $\le 2 d_f + D = W$ for honest $G$ on any sink/row-$M$ node, always forcing a fixed solution of $F$ or an accepting root-to-leaf term of $B$.
- **Theorem 2 (`L250–258`):** Combines Lemmas 2.1–2.2 with `2611.05308v1` Lemma 37 (`lem:pwpp-lb-random-res`) and Lemma 31 (`lem:robust-delayer`), giving $\mathrm{err}_{\mathrm{priv}} \ge (1 - W/N)^W \ge 1 - W^2/N$ for $W \le N$ (trivially valid at $W = N$ as well) and forcing $s \ge \frac{1}{2}\log_2(\delta N) - \log_2(d_g + 2) - 1$ whenever $d_f \le \frac{1}{4}\sqrt{\delta N}$ and $\mathrm{err}_{\mathrm{priv}} \le 1 - \delta$.

### 2.3 Section 4 — New Romantica Separations $\mathsf{PPA}_q \not\subseteq \mathsf{PLS}$ for Every $q \ge 2$ (Fact 3.0, Lemmas 3.1–3.3, Theorem 3)
- **Lemma 3.1 (`L270–273`):** $k = q / p$, domain size $k M' \equiv kr \not\equiv 0 \pmod q$, $P'(x, i) = P(x) \times [k]$ has exact depth $1$, $0$-query decoder, zero error.
- **Lemma 3.2 (`L282–336`):**
  - Threshold expansion $h_u(v)_j = \sum_{a=1}^{p-1} \mathbf{1}[h_u(v)_j \ge a]$ and Fermat's Little Theorem give $p_e(u) \equiv \mathbf{1}[\sum_{v \in e} h_u(v) = 0^r \pmod p] \pmod p$ and $\sum_\iota c(e, \iota) m_{e, \iota}(u) \equiv \epsilon_e p_e(u) \pmod p$.
  - Because $G$ is $\ell$-partite and $\sigma_{S(e, \iota)}$ is an involution on $E_{S(e, \iota)}$ flipping $\epsilon_e$, $(e', \iota)$ preserves $S(e, \iota)$ and $m_{e, \iota}(u)$ identically while giving $\mu(e, \iota) + \mu(e', \iota) = p$ and $(p - \mu(e, \iota)) + (p - \mu(e', \iota)) = p$ for every prime $p \ge 2$ (including $p = 2$).
  - Exclusion of $v^* = (e^*, \bot^r, 1)$ verified across all 3 cases: Case 1 has $\beta \ge 2$; Case 2 has $m = 0$ while $m_{e^*, \bot^r}(u) = 1$; Case 3 forces $e \ne e^*$ since $h_u|_{e^*} \equiv 0^r$ makes $m_{e^*, \iota}(u) = 0$ for all $\iota \ne \bot^r$ and $\mu(e^*, \bot^r) = 1$.
  - Case 3b suffix DP ($E_r = 1, O_r = 0$, $E_{j-1} = E_j + s_j O_j$, $O_{j-1} = O_j + s_j E_j$) with base-$|Q_j|$ mixed-radix coordinate ranking runs in $\mathrm{poly}(\ell, p)$ time, never divides by zero (even when $Q_j = \emptyset \implies s_j = 0$, since `rem < c_bot` always selects $\bot$ and $E_j \ge 1$), and partitions $\{e\} \times \mathcal{A}(e; u)$ into consistent size-$p$ blocks since $p \mid L(e; u)$. Query depth is $\le \ell$, decoding $(e, \iota, \alpha) \mapsto e$ takes $0$ queries.
- **Lemma 3.3 (`L338–347`):** Verified non-emptiness, downward closure, no fixed solution, and $b$-robust extension ($\ge p^r - b$ valid extensions via $|S| \le W + \ell$ and $(\ell, W + \ell, b)$-well-spreadness).
- **Theorem 3 (`L349–365`):** Combines Fact 3.0, Lemmas 2.1, 2.2, 3.1, 3.2, 3.3, and `2611.05308v1` Lemma 31 (`lem:robust-delayer`). All asymptotic exponent calculations verified: $\log_2 N = (2\ell - 1)\log_2 \ell$, $W b / p^r \le \exp(-\Omega(\frac{\log N}{p \log\log N}))$, public-coin depth up to $\exp((\log N)^{1/4 - o(1)})$, and bounded-coin private-coin separation up to $s = \Omega((\log N / \log\log N)^{1/4}\log\log N)$.

---

## 3. Independent Computational Verification

1. **Gate 1 Verifier (`notes/check-check-2.py`):**
   - Command: `.venv/bin/python -u targets/fleming-2611.05308-tfnp-rom-sep/notes/check-check-2.py`
   - Output: exit `0`, `PASS: All independent zero-float checks succeeded.` (Suites 0–4).
   - AST check: `AST_FLOATS=[]`, `FLOAT_CALLS=[]`, `DIVS=[]`. Non-circular.
2. **Independent Auditor Adversarial Stress Tests (zero-float Python):**
   - **TEST 1 (Theorem 1 boundary $M = 1, K = 1, T = 3, C = 1$):** Verified exact Type-1 solution behavior and error $0 \le \frac{1}{2} < 2$.
   - **TEST 2 (Lemma 3.2 empty-coordinate $Q_0 = \emptyset, s_0 = 0$ edge case on $p = 3, \ell = 5, r = 2$):** Verified exact DP `rank`/`unrank` bijection and zero-division safety across all 21 non-solution edges (`pos=15` with $\epsilon_e = +1$, `neg=6` with $\epsilon_e = -1$).
   - **TEST 3 (Lemma 2.2 with non-trivial honest decoder $D = 2$, $d_f = 1, W = 4 < N = 5$ on $\mathsf{PWPP}_5 \to \mathsf{PLS}_3$):** Verified width-4 partial-injection strategy walk always terminates in a fixed accepting term of $B$.

---

## 4. Final Verdict

**PASS (`written proof, internally audited`).** Ready for fresh `<1h` Gate 3 novelty checks (`watch-1`, `watch-5`, `watch-6`, including `airr.science`, arXiv, GitHub, ECCC, IACR, complexity venues).
