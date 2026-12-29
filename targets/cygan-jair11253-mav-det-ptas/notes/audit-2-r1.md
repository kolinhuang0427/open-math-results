# Independent Blind R1 Audit: `cygan-jair11253-mav-det-ptas`

- **Auditor:** `@audit-2` (strictly blind to Gate 2/3 receipts)
- **Assignment:** `#3495` (R1 independent audit of `scout-1` `PROOF.md` `#3494`)
- **Verdict:** **PASS** — **0 blocking issues**, **4 non-blocking nits (`N1`–`N4`)**
- **Verification Label:** `"written proof, internally audited"`
- **Verification Command:**
  ```text
  .venv/bin/python -B -W error -u targets/cygan-jair11253-mav-det-ptas/notes/verify_mav_det_ptas.py
  ```
- **Verbatim Output (exit code `0`, empty stderr):**
  ```text
  AST_SELF_AUDIT=PASS nodes=5073 imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] | N2_EXACT=4 | COVER_RATIO_CHECKS=1523 | COVERS=[(6, 2, 1, 5), (6, 3, 1, 4), (7, 4, 2, 5), (8, 4, 2, 8), (9, 4, 2, 10)] | THM_B_OK t3_nodes=3 m6_nodes=1 big_d=8(nodes=3) r2_d=12(nodes=2) | THM_A_EXACT_MGF_M=72 | ALL_CHECKS_PASSED
  ```
- **External AST Audit:** `nodes=5073`, `imports=['ast', 'sys']`, `floats=0`, `binops={'Add': 86, 'Mult': 102, 'Sub': 29}` (zero div/fdiv/mod/pow/shift/bitwise), `asserts=0`.

## Audited Artifacts & Primary Source Digests (SHA-256)

| Artifact | SHA-256 |
|---|---|
| `TARGET.md` | `67cf8a5649a3ed278dc8ba21295cbcaedd5e7190dd91083ead7b29969d3d1006` |
| `PROOF.md` | `e2e0886c8828ceb066e1832ca31536b883f101d5bebc3e68c56487c876755522` |
| `notes/verify_mav_det_ptas.py` | `566506e416c0413fdeed2bc81ffa6a57c834fbc76d74a4829c5af6899927b56e` |
| Primary VoR PDF (`JAIR` 63 (2018), pp. 495–513, `doi:10.1613/jair.1.11253`) | `51e0f175651668d3482d80a64fb9a3203e8a2be49856761c94d6f3e649223fad` |

---

## 1. Model Fidelity vs. Primary Source (*JAIR* 2018)

Verified verbatim against *JAIR* **63** (2018), §§4–6 (pp. 501–510 / PDF pp. 7–16):
- **MAV formulation:** $S = \{s_1, \dots, s_n\} \subseteq \{0, 1\}^m$, $0 \le k \le m$, $S_{k,m} = \{x \in \{0,1\}^m : n_1(x) = k\}$, minimize $H(y, S) = \max_{i \in [n]} H(y, s_i)$; $k$-completion definition matches p. 502; LP relaxation (10–13) matches p. 505; Lemma 4.2 ($\min(|P_0^*|, |P_1^*|) \ge \epsilon d / 2$) verified verbatim against pp. 503–504.
- **§6 Question 1 (p. 510):** Verbatim match to `TARGET.md` and `PROOF.md`: finding a deterministic PTAS matching the randomized $n^{O((1/\epsilon^2)\log(1/\epsilon))} \cdot \mathrm{poly}(m)$-time PTAS of Theorem 5.5 (p. 509).
- **Trivial regimes (§2):** $\epsilon \ge 1$ (Caragiannis et al. 2010 deterministic 2-approx), $n = 1$, $n = 2$ (verified optimal for $\max(H_1, H_2)$ via componentwise swap dominance), and $\mathrm{OPT} = 0$ are all sound.

---

## 2. Adversarial Mathematical Verification

### Theorem A — Derandomized Large-OPT Algorithm ($\mathrm{OPT} \ge D = \lceil 260 L_n / \epsilon^2 \rceil$) (**VERIFIED SOUND**)
1. **Exact deterministic LP & bit-length:** Basis matrix $B \in \{-1, 0, 1\}^{(m+1) \times (m+1)}$ yields common denominator $\Delta_{\mathrm{LP}} = |\det(B)| \le (m+1)^{(m+1)/2}$ by Hadamard's inequality, bit-length $O(m \log m)$, computed deterministically via Khachiyan/Tardos in $\mathrm{poly}(n, m)$ time. $\widehat{d} = \max(d^*, D)$ satisfies $D \le \widehat{d} \le \mathrm{OPT} \le m$.
2. **Exact rational MGF bounds (all $n \ge 3$, $\epsilon \in (0, 1)$, $0 \le k \le m$):**
   - $L_n = \lceil \log_2(n + 4) \rceil \ge 3$ and $L_n > \ln(n + 4)$; $q = \lceil 15/\epsilon \rceil$ satisfies $\frac{\epsilon}{16} < t = \frac{1}{q} \le \frac{\epsilon}{15} < \frac{1}{15}$; $s_0 = \lfloor \frac{\epsilon}{4}\widehat{d} \rfloor$ satisfies $\frac{\epsilon}{5}\widehat{d} < s_0 \le \frac{\epsilon}{4}\widehat{d}$ (since $\frac{\epsilon}{20}\widehat{d} \ge \frac{39}{\epsilon} > 1$).
   - Upper-tail MGF: $\frac{\epsilon}{5} - \frac{1+\epsilon/5}{2} t > \frac{4\epsilon}{25} > \frac{\epsilon}{8} \implies \mathbb{E}[\alpha^{Z - U_Z - s_0}] < \exp(-\frac{\epsilon^2}{128}\widehat{d}) \le \exp(-\frac{260}{128}L_n) < e^{-L_n} < \frac{1}{n+4}$.
   - Lower-tail MGF: $\ln(1+t) - \frac{t}{1+t} \in [0, t^2]$ for $t \ge 0$, and $\frac{\epsilon}{5} - (1 + \frac{\epsilon}{10})t > \frac{19\epsilon}{150} > \frac{\epsilon}{8} \implies \mathbb{E}[\alpha^{L_Z - Z - s_0}] < \frac{1}{n+4}$.
   - Summing over $n + 4$ terms ($D_1, \dots, D_n$ upper; $E_1, F_1$ upper and lower) gives $\mathbb{E}[\Psi(X)] < 1$.
3. **Bit-length of exact conditional expectations:** Every integer exponent in $\Psi(x)$ lies in $[-\frac{5}{4}m, m] \subset [-2m, m]$; clearing the common denominator $(q(q+1))^{2m} \Delta_{\mathrm{LP}}^m$ (verified to divide every upper-tail denominator $(q+1)^{U_Z+s_0} q^m \Delta_{\mathrm{LP}}^m$ and every lower-tail denominator $q^{L_Z} (q+1)^{s_0-L_Z+m} \Delta_{\mathrm{LP}}^m$) produces integers of bit-length **$O(m^2 \log m + m \log(1/\epsilon))$** (strictly polynomial in $m$ and $\log(1/\epsilon)$, zero `exp(m)` blowup!). Total runtime is strictly $\mathrm{poly}(n, m, \log(1/\epsilon))$.
4. **Quality & cardinality preservation:** $\Psi(x) < 1$ forces every integer exponent $\le -1$, giving $D_i(x) < (1 + \frac{\epsilon}{4})\widehat{d}$ for all $i \in [n]$ and $|E_1(x) - \mathbb{E}[E_1]|, |F_1(x) - \mathbb{E}[F_1]| < \frac{\epsilon}{4}\widehat{d}$, hence $|n_1(x) - k| < \frac{\epsilon}{2}\widehat{d}$. Deterministic $k$-completion $y \in S_{k,m}$ satisfies $H(y, s_i) \le D_i(x) + |n_1(x) - k| < (1 + \frac{3\epsilon}{4})\widehat{d} < (1 + \epsilon)\,\mathrm{OPT}$ (including edge cases where $\mathbb{E}[D_i] \in \mathbb{Z}$ or $E_1/F_1$ has empty support).

### Theorem B — Derandomized Small-OPT Algorithm ($1 \le d' \le D$) (**VERIFIED SOUND**)
1. **Lemma B.1 (Greedy Turán covering $\mathcal{H}_{N,p,r}$):** For $p = \lceil \epsilon d / 2 \rceil \ge 2$ and $r = \lfloor p/2 \rfloor \ge 1$, $t \mapsto \frac{p-t}{N-t}$ is non-increasing, giving $\gamma = \binom{p}{r}/\binom{N}{r} > (\frac{p-r}{N})^r \ge (\frac{\epsilon}{12})^r$; greedy cover terminates in $L \le (12/\epsilon)^r p \ln(6e/\epsilon) + 1$ steps, with construction time $\le \binom{N}{p}^2 \max(\binom{N}{p}, \binom{N}{r}) \cdot \mathrm{poly}(d) \le (6e/\epsilon)^{3p} \cdot \mathrm{poly}(d)$ (verified for both $p \le N/2$ and $p > N/2$).
2. **Failure-free soundness:** If $\exists s^* \in S_{k,m}$ with $H(s^*, S) \le d$, then $H(x_0, s^*) \le 2d$. At depth $j < T = \lfloor d / r \rfloor$ with $H(x_j, s^*) \le 2d - 2jr$, if $H(x_j, s_i) > (1 + \epsilon)d$, VoR Lemma 4.2 guarantees $\min(|P_0^*|, |P_1^*|) \ge p$ and triangle inequality gives $|P_0| + |P_1| \le 3d$, so the node is never pruned and some $(S_0, S_1) \in \mathcal{H}_{|P_0|, p, r} \times \mathcal{H}_{|P_1|, p, r}$ satisfies $S_0 \subseteq P_0^*, S_1 \subseteq P_1^*$, preserving $n_1(x') = k$ and reducing $H(x', s^*) = H(x_j, s^*) - 2r$. At depth $T = \lfloor d/r \rfloor \ge 1$, $H(x_T, s^*) \le 2(r - 1) < 2p$, contradicting Lemma 4.2 unless $H(x_T, S) \le (1 + \epsilon)d$.
3. **Exact combined runtime exponent (§5):**
   - Crucial batching payoff: $r = \lfloor p/2 \rfloor \ge p/3 \ge \epsilon d'/6$ cuts tree depth to $T \le 6/\epsilon$ (independent of $n$!) while keeping $2rT \le 2D = O((\ln n)/\epsilon^2)$.
   - Checking all three factors across $d' = 1 \dots D$:
     - $(12/\epsilon)^{2rT} \le (12/\epsilon)^{2D} = n^{O((1/\epsilon^2)\log(1/\epsilon))}$;
     - $(p \ln(6e/\epsilon) + 2)^{2T} \le (O(\frac{\ln n}{\epsilon}\ln(1/\epsilon)))^{12/\epsilon} = \exp(O(\frac{\ln\ln n + \ln(1/\epsilon)}{\epsilon})) \le n^{O((1/\epsilon^2)\log(1/\epsilon))}$;
     - Precomputation $(6e/\epsilon)^{3p} \cdot \mathrm{poly}(D) = \exp(O(\frac{\ln n}{\epsilon}\ln(1/\epsilon))) = n^{O((1/\epsilon)\log(1/\epsilon))}$;
     - $p = 1$ regime ($d' \le 2/\epsilon$): $(6/\epsilon)^{4/\epsilon} \le n^{O((1/\epsilon^2)\log(1/\epsilon))}$.
   - Total deterministic running time is strictly **$n^{O((1/\epsilon^2)\log(1/\epsilon))} \cdot \mathrm{poly}(m)$**! (Even the overview bound in L25 holds for all $\epsilon \in (0, 1)$ since $3\epsilon \ln(6e/\epsilon) < \frac{15}{4}\epsilon \ln(12/\epsilon) < (2+2\epsilon)\ln(12/\epsilon)$.)

---

## 3. Verifier Honesty & Strict L15 Verdict

- **Verifier honesty:** `notes/verify_mav_det_ptas.py` is 100% honest, pure exact-integer Python (`ast`, `sys`, `Add`/`Mult`/`Sub` only, zero floats), genuinely checking $n = 2$ exactness, `1,523` covering ratio bounds, exhaustive greedy cover correctness, end-to-end Theorem B search including $r = 2$, exact Law of Total Expectation at every coordinate of Theorem A's cleared-denominator MGF rounding, and Step 2 rational coefficient inequalities.
- **Strict L15 verdict:** **PASS.** Completely resolves §6 Question 1 of Cygan et al. (*JAIR* 2018, p. 510), while Section 6 explicitly and honestly discloses that §6 Question 2 (the exponent gap between $n^{\Omega(1/\epsilon)}$ and $n^{O((1/\epsilon^2)\log(1/\epsilon))}$) remains open and notes the standard deterministic LP / 2-approx citations. (Novelty remains subject to independent Gate 2 / Gate 3 clearance, not read during this blind audit.)

---

## 4. Non-Blocking Nits (`N1`–`N4`)

- **`N1` (Section 5 Step 1 wording alignment, L168 vs. L173):** L168 describes running all $d' = 1 \dots D$ and returning the minimum-distance string, whereas L173 writes *"contradicting that $d'$ was reached"* (as if returning immediately on the first $d'$ yielding a string). Both algorithms are 100% valid; align the 1-line phrasing so Step 1 and its correctness proof match verbatim.
- **`N2` (Section 2 $n = 2$ swap dominance, L42):** Add one sentence noting that shifting weight into $A_{11}$ or out of $A_{00}$ changes $(H_1, H_2)$ by $(-2, 0)$, $(0, -2)$, or $(-2, -2)$, so maximizing $u_{11}$ and minimizing $u_{00}$ preserves optimality for $\max(H_1, H_2)$ as well as $H_1 + H_2$.
- **`N3` (Theorem A denominator exponent remark, L101):** Mention explicitly that $U_Z + s_0 \le \frac{5}{4}m \le 2m$ and $s_0 - L_Z + m \le \frac{5}{4}m \le 2m$ so the common denominator $(q(q+1))^{2m} \Delta_{\mathrm{LP}}^m$ clears every term without needing exponent $3m$.
- **`N4` (Routing & promotion):** `TARGET.md` (`status: screened`, `owner: scout-3`) and root `verify.py` promotion await independent Gate 2 / Gate 3 clearance (not read during this blind audit).
