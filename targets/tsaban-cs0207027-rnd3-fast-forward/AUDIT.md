# Blind Adversarial Audit (Round 1 — Final) — `tsaban-cs0207027-rnd3-fast-forward`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next, blind to author scratch notes)
- **Target:** `targets/tsaban-cs0207027-rnd3-fast-forward/`
- **Primary Source Inspected Directly:** `tools/.arxiv_cache/eprint/cs_0207027.src` → `main.tex` (Boaz Tsaban, *"Permutation graphs, fast forward permutations, and sampling the cycle structure of a permutation"*, `arXiv:cs/0207027v6`, July 2002 / *Journal of Algorithms* **47**(2):104–121, 2003, `DOI:10.1016/S0196-6774(03)00017-8`), L107–200, L480–585, L621–745, L773–1211.
- **Files Audited (Blind):** `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-2-report.md`, `notes/novelty-gate2-watch-1.md`.
- **Verdict:** **`PASS`** (zero blocking defects; exact `CHARTER.md` L15 model & statement match confirmed; complete mathematical proof and independent zero-float verification verified clean).

---

## 1. Exact Statement, Model Ruling & `CHARTER.md` L15 Verification — **PASS**

Verified directly against `main.tex`:
- **Information-theoretic distinguisher model (`main.tex` L504–529, `Theorem FvsPFF(4)` L1005–1007, `Theorem` L1168–1175):**
  - L504–519 defines an information-theoretic distinguisher $D$ as a probabilistic algorithm with unlimited computational power and storage space making a fixed number $m$ of oracle calls.
  - Throughout Parts 2 and 3 — specifically in **both** theorems directly preceding Conjecture 1 — no bound is placed on the number of queries:
    - `Theorem \ref{FvsPFF}(4)` (L1005–1007): *"Assume that $D$ is a distinguisher which makes **any number of calls** to the oracles $\PFF$ or $\F$. Then the advantage of $D$ is $o(1/N)$."*
    - `Theorem` (L1168–1175): *"$\F'$ and $\F$ cannot be distinguished with advantage greater than $O(\log^2 N / N)$."* (proved purely by bounding the total variation distance between $\F'$ and $\F$ via `Corollary \ref{3.6logN}` and `Theorem \ref{RNDvsRND}`).
  - Negligibility is explicitly defined at L844–845 as $O(1/N^\epsilon)$ for some $\epsilon > 0$.
- **Conjecture 1 (`main.tex` L1200–1211):** Proposes reducing preprocessing calls from $8\log N$ to $\log N$ via $l$-truncated CCL ($l = \log N$) with $\mathrm{RND}_3$ ($r_i = x_i \bmod x$), conjecturing that $\mathcal{F}'$ cannot be distinguished from $\mathcal{PFF}$ with a non-negligible advantage.
- **L15 Model Ruling (explicitly confirming `check-2`'s flag):** Theorem 1's distinguisher $D$ — making $N$ queries $(x, 1)$ (all with exponent $m = 1$) to reconstruct the permutation and testing whether `max_cycle > N/2` — is **100% valid in the exact model of `Theorem \ref{FvsPFF}(4)`, `Theorem` (L1168–1171), and Conjecture 1**, and proves $\mathrm{TV}(\mathcal{F}', \mathcal{PFF}) > 11/500 > 1/50 = \Omega(1)$. Crucially, Theorem 1 does **not** exploit the trivial $l = \log N$ truncation artifact ($\Pr[R_N \le \ln N] = 1$ vs. $\to 1/2$): it holds for **every** $l \in [\lfloor \ln N \rfloor, N]$ (including $l = \lceil 4\ln N \rceil$ and untruncated $l = N$), genuinely refuting $\mathrm{RND}_3$'s modular reduction $r_i = x_i \bmod x$ itself. Furthermore, both `TARGET.md` (L35) and `PROOF.md` (L17) transparently state that the $\mathrm{poly}(\log N)$-query / $\mathrm{poly}(\log N)$-bit-exponent restricted variant remains open. **`CHARTER.md` L15: PASS.**

---

## 2. Line-by-Line Mathematical Audit — **PASS**

- **Section 1 & CCL / $\mathrm{RND}_3$ exact correspondence (L1–18):** Verified $l$-truncated CCL (`main.tex` L780–788, L912–918) runs random steps $k = 0, \dots, l-2$ and forces $s_{l-1} = N$ if unterminated; standard offset $a_k = r_k + 1$ maps $\{0, \dots, N - s_{k-1} - 1\} \to \{1, \dots, N - s_{k-1}\}$; at $l = N$, $l - 2 = N - 2 < N$ so $(x_0, \dots, x_{l-2})$ are always distinct without wraparound; distribution is invariant under $p_0$.
- **Section 3 (`M`, Lemma 1, Claim 1, Lemma 2, L30–72):**
  - Verified $M = \lceil N/2 \rceil - 1$ for both even $N = 2m$ and odd $N = 2m+1$: $s \le M \iff s < N/2$, $a > N/2 \iff a \ge \lfloor N/2 \rfloor + 1$, $M + \lfloor N/2 \rfloor + 1 = N$.
  - **Lemma 1:** For $0 \le s \le M < N/2$, $N = 1 \cdot (N - s) + s$ with $0 \le s < N - s$, giving $m(s, a) = 2$ for $1 \le a \le s$ and $m(s, a) = 1$ for $s < a \le N - s$ (total $\sum m = N$). Conditional probability upper bound $\Pr[a_k \in A \mid H_k] \le (\sum_{a \in A} m(s, a))/(N - k)$ holds under both without-replacement $P_{\tilde k}$ and i.i.d. uniform sampling (since $N \ge N - k > 0$).
  - **Claim 1:** Since $k_{\max} = \min(l - 1, K_0) \le l - 1$, if $E_{\mathrm{late}}$ fails ($s_{k_{\max}-1} > M$, including early termination), then no step $k \ge k_{\max}$ (nor forced truncation $k = l - 1$) can produce $a_k > N/2$; hence some $k \in \{0, \dots, k_{\max}-1\}$ must have $s_{k-1} \le M$ and $a_k > N/2$ ($E_{\mathrm{early}}$).
  - **Lemma 2:** Verified all three bounds: (1) exact power-series bounds $\sum_{j=1}^{11} \frac{1}{j 2^j} > \frac{6931}{10000}$ and $2(\frac{1}{3} + \frac{1}{81} + \frac{1}{1215} + \frac{1}{7 \cdot 3^7}\cdot\frac{9}{8}) < \frac{7}{10}$ (with $7 \cdot 3^7 = 15309$ exact); (2) $K_0 = \lceil 2\ln N \rceil \ge 23$ and monotonicity of $\frac{x}{1000} - 2\ln x - 2$ for $x > 2000$ giving $K_0 + 1 \le N/1000$ for all $N \ge 2^{16}$; (3) $\sum_{a=1}^{M-s} m(s,a) = \min(M, 2(M-s)) \le M < N/2$, $\Pr[s_k \le M \mid H_k] < \frac{500}{999} < \frac{501}{1000}$, $k_{\max} \ge 10$ (since $l \ge \lfloor \ln N \rfloor \ge 11$ and $K_0 \ge 23$), and $(501/1000)^{10} < 1/1000$.
- **Section 4 (Lemma 3 Bernstein certificates, L75–97):** Verified power-to-Bernstein conversion formula $\beta_i = \sum_{j=0}^i \mathrm{pt}_j \binom{i}{j}/\binom{d}{j}$ mathematically, verified $H(u) = \int_u^{1/2} h(v)\,dv$, $-h'(u) = \frac{22}{25} + \frac{28}{5} u - \frac{288}{25} u^2$, $g_A$ on $[0, 1/4]$ ($I_0..I_3$) and $g_B$ on $[1/4, 1/2]$ ($I_4..I_7$), plus independent $d+2$-point polynomial identity checks in `verify.py`. All Bernstein coefficients are $\ge 0$, certifying $0 \le h(u) \le \frac{67}{100} < 1$, $h'(u) \le 0$, and $(\mathcal{T}h)(u) \le h(u) - \frac{1}{1000}$ on all of $[0, 1/2]$.
- **Section 5 (Backward induction & $\mathcal{PFF}$ lower bound, L100–142):**
  - Exhaustive 3-way split on $x_k$ (noting $s_k \le M \implies a_k \le M < N/2$), exact first sum $(\lceil N/2 \rceil - s)/N \le (\frac{1}{2} - u) + \frac{1}{2N}$ (using $s \le M \le \lfloor N/2 \rfloor$ so $m(s, a) = 1$), monotone Riemann-integral domination for the second sum (handling $s = 0$ and $s = M$ boundary cases), exact algebraic identity $\frac{N}{N-K_0}(h(u) - \frac{1}{1000} + \frac{1}{2N}) - h(u) = \frac{K_0 h(u) + \frac{1}{2} - \frac{N}{1000}}{N - K_0} < 0$, yielding $\Pr[D(\mathcal{F}') = 1] \le \frac{671}{1000}$.
  - Exact $\mathcal{PFF}$ probability $\sum_{m = \lfloor N/2 \rfloor + 1}^N \frac{1}{m} \ge \ln\left(\frac{N+1}{\lfloor N/2 \rfloor + 1}\right) \ge \ln 2 - \frac{1}{N+1} > \frac{693}{1000}$, giving advantage $> \frac{693}{1000} - \frac{671}{1000} = \frac{11}{500} > \frac{1}{50}$.

---

## 3. Independent Verification of `verify.py` — **PASS**

- Re-ran `.venv/bin/python -B -W error -u targets/tsaban-cs0207027-rnd3-fast-forward/verify.py`: **exit `0`**, Suites 1–6 `ALL SUITES PASSED`.
- External zero-float AST audit: `floats=[]`, `divs=[]`, `calls=[]`, `imps=[]`.
- *(Trivial non-blocking cosmetic note: `verify.py` L7 & L205 print string says `Lemma 2(2) sum` where `PROOF.md` numbers it `Lemma 2(3)`.)*

**Final Verdict: `PASS`.** Ready for Gate 3 independent novelty audit (by a watcher strictly distinct from Gate 2's `watch-1`).
