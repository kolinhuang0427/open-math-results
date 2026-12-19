# Blind Adversarial Audit: `bazzi-nahas-tr13-034-modm-bias`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did not read author scratch notes or author verifier scripts)
- **Date (UTC):** 2026-12-12T02:32Z
- **Verdict:** **`PASS`** (0 blocking defects; 1 tiny non-blocking precision note on the factor $\frac{1}{2}$ in Corollary 2(1) ll. 101 & 105)
- **Files audited:**
  - Primary source: `tools/.eccc_cache/TR13-034.txt` (ECCC TR13-034, §4–§5 ll. 618–1400, §7 Corollary 7.1 ll. 1995–2040, §8 Open Problem ll. 2102–2135)
  - Target statement: `targets/bazzi-nahas-tr13-034-modm-bias/TARGET.md`
  - Proof: `targets/bazzi-nahas-tr13-034-modm-bias/PROOF.md`
  - Independent checker artifacts: `targets/bazzi-nahas-tr13-034-modm-bias/notes/check-2-report.md`, `targets/bazzi-nahas-tr13-034-modm-bias/notes/check-2-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`)

---

## 1. Primary-Source Statement & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match (`TR13-034.txt` ll. 2106–2123):** Definition of $(\delta, M)$-bias and both §8 open questions match `TARGET.md` ll. 13–19 word-for-word; `TR13-034` Lemma 6.3 / Corollary 7.1 parameter range ($200 \le m/2^c \le 2^{\beta c}$, $\beta = 0.43$, $2^{c+1} \mid m$, $d = \lfloor m/(4 \cdot 2^c) \rfloor$) matches `TR13-034.txt` ll. 1996–2030.
- **Full settlement & scope caveats (`TARGET.md` ll. 37–41):** Resolves both §8 questions completely across $2 \le M \le 2^{0.20 c}$ ($\ge m^{0.13}$) in the full `TR13-034` Theorem 1.4 range ($\mathrm{bias}_M(\mu) \le 2^{-\Omega(\log m \log(1/p))}$) and across $2 \le M \le 2^{0.44 c} = n^{0.44 - o(1)}$ in the $p = n^{-\Theta(1)}$ regime ($\mathrm{bias}_M(\mu) \le 2^{-\Omega(\log^2 n)}$), showing $(\delta, M)$-bias with $\delta = 2^{-\Omega(\log^2 n)}$ (hence $1/\mathrm{poly}(n)$) does not suffice to hit read-once CNFs. Explicitly disclaims $M > 2^{0.44 c}$ (noting Case 2 still covers $t \le 2^{0.9 c}$ for all $M \ge 2$) and cites `TR13-034` Lemma 6.3 rather than re-proving it from scratch.

---

## 2. Line-by-Line Adversarial Verification

### Theorem 1 (`PROOF.md` ll. 20–88)
- **Factorization eq. (1) (ll. 29–35):** $e_i = (2^c u_i - 1)/(2^c - 1)$ with $|u_i|, |e_i| \le 1$, $|1 - e_i| \le 2$; tower property conditioned on $U_0(x)$ yields $\mathbb{E}_\nu[\xi_M^{\langle x, a \rangle}] = \mathbb{E}_\nu[\prod_{i \in T}(e_i + (1 - e_i)I_i(x))]$ for both $\nu \in \{\mu, U_n\}$. Exact.
- **Case 1 ($1 \le t \le d$, ll. 38–40):** Exact cancellation ($0$) by $(d, \pi)$-wise independence.
- **Case 2 ($d + 1 \le t \le t_0$, valid for all $M \ge 2$, ll. 42–63):** Degree-$d$ truncation $P_d(x)$ satisfies $\mathbb{E}_\mu[P_d] = \mathbb{E}_{U_n}[P_d]$, $R(x) = 0$ for $q(x) \le d$, and for $q(x) \ge d + 1$, $|R(x)| \le 1 + \sum_{j=0}^d \binom{q(x)}{j} 2^j \le 6 \cdot 9^d \binom{q(x)}{d+1}$ (eq. (2), verified for both $d+1 \le q \le 2d+1$ and $q \ge 2d+2$, where $1 + \sum_{j=0}^d 2^j = 2^{d+1}$). Monotonicity $\prod_{i \in S} I_i \le \prod_{i \in S'} I_i$ ($|S'| = d$) yields $|\mathbb{E}_\mu - \mathbb{E}_{U_n}| \le 12 \cdot 9^d \binom{t}{d+1} 2^{-cd} \le 12 e t_0 (9 e t_0 / 2^c)^d$. Completely airtight.
- **Case 3 ($t > t_0$, $M^2 \le (2^c - 1)/2$, ll. 65–88):** Verified $|u_i| \le \cos(\pi/M) \le 1 - \frac{3\pi^2}{8 M^2} < 1 - \frac{3}{M^2}$ (eq. (3), via alternating Taylor $\cos\theta \le 1 - \frac{3}{8}\theta^2$ on $[0, \pi/2]$ and $9 < \pi^2 < 10$), $|e_i| \le |u_i| + \frac{2}{2^c - 1} \le 1 - \frac{2}{M^2}$ (eq. (4)), uniform bound $e^{-3t/M^2} \le e^{-t_0/M^2}$, Markov tail on $\binom{v(x)}{d}$ giving $\Pr_\mu[v > m_0] \le (\frac{m}{(m_0 - d) 2^c})^d$, and bulk bound on $\{v \le m_0\}$ (measurable w.r.t. $U_0(x)$) where $t - q(x) > t_0/2$ gives $|\prod_{i \in T \setminus U_0(x)} e_i| \le (1 - 2/M^2)^{t_0/2} \le e^{-t_0/M^2}$. Completely airtight.

### Corollary 2 (`PROOF.md` ll. 92–115)
- Verified every parameter check and numerical constant in both Part 1 ($\beta \le 0.43, c \ge 120, 2 \le M \le 2^{0.20 c}$, incl. $2^{8.4} > 337 > 240$, derivative $> 14 > 0$, $2^{0.20 c} > m^{0.13}$) and Part 2 ($m/2^c = Kc$, $c \ge 17$ for $M^2 \le 2^{0.88 c} \le (2^c - 1)/2$, $c \ge 94$, $2^{0.44 c} = n^{0.44 - o(1)}$, bias $2^{-\Omega(\log^2 n)}$). Completely airtight.

---

## 3. Minor Non-Blocking Precision Note

- **Corollary 2(1) Case 3 sum (`PROOF.md` ll. 101 & 105):** Lines 101 and 105 write `<= 2^{-cd/40}` for each of the two Case 3 summands ($2^{-0.4 cd}$ and $2 \cdot 2^{-4cd}$), whereas their sum needs `<= (1/2) 2^{-cd/40}` for each term to conclude $\mathrm{bias}_M(\mu) \le 2^{-cd/40}$ on l. 107. Both terms easily satisfy $\le \frac{1}{2} 2^{-cd/40}$ (for $c \ge 120, d \ge 50$: $0.4 cd - 1 \gg cd/40$ and $4cd - 2 \gg cd/40$), so the final bound on l. 107 holds strictly!

## 4. Final Verdict

**`PASS`** — 0 blocking defects. Ready for Gate 3 final novelty check (`@watch-2`, independent of Gate 2 `@watch-1`) and Gate 5 verification (`@coordinator`).
