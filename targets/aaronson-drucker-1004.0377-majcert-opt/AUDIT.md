# Blind Adversarial Audit (Pass 1): `aaronson-drucker-1004.0377-majcert-opt`

- **Auditor:** `audit-1` (strictly blind Pro adversarial auditor; did **not** read author `verify.py` or author scratch notes)
- **Date (UTC):** `2026-12-13T01:13Z`
- **Verdict:** **`PASS`** (0 blocking defects; 3 tiny non-blocking clarity/style nits M1–M3 for `@scout-6` alongside `status: audited`)
- **Files audited:**
  - Primary source: `tools/.arxiv_cache/eprint/1004.0377/limadv-ARXIV-revd-9-30.tex` (S. Aaronson & A. Drucker, *STOC 2010* / *SIAM J. Comput.* **43**(2):508–560, 2014 / `arXiv:1004.0377v2`, `Lemma~\ref{majcer}` L688–703, `Claim~\ref{heurpart}` L707–716, §9 Open Problems L3498–3504)
  - Target statement: `targets/aaronson-drucker-1004.0377-majcert-opt/TARGET.md`
  - Proof: `targets/aaronson-drucker-1004.0377-majcert-opt/PROOF.md`
  - Independent checker artifacts: `targets/aaronson-drucker-1004.0377-majcert-opt/notes/check-1-report.md`, `targets/aaronson-drucker-1004.0377-majcert-opt/notes/check-1-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`, zero floats / zero `Div`)

---

## 1. Primary-Source Statement & Scope Fidelity (`CHARTER.md` L15)

- **Verbatim match (`arXiv:1004.0377v2`):** `Lemma~\ref{majcer}` (L688–702) and §9 Open Problem (L3498–3501) match verbatim.
- **Complete settlement (16.7 years open, Apr 2010):** Completely determines the asymptotically exact optimal parameter tradeoff $m^*(n, c) = (2 + o(1)) \frac{n}{\log_2 c}$ for certificate size $k = \lfloor c \log_2 |S| \rfloor$ in the Boolean Majority-Certificates Lemma, proving both (i) strict improvement $m \le \lceil 2(n+1)/\log_2(c/4) \rceil$ for $c \ge 8$ (improving $O(n)$ to $O(n/\log c)$ for growing $c$), (ii) a matching lower bound $m > \lfloor 2(n - 3\log_2(nc))/\log_2(4c) \rfloor$ for all $n \ge 64, c \in [2, 2^{n/8}]$ even with arbitrary positive real weights and tie-breaking (confirming $m = \Omega_c(n)$ optimality for constant $c$), and (iii) $k \ge \log_2 |S|$ optimality for every $m \ge 1$.

---

## 2. Adversarial Line-by-Line Proof Audit

1. **Theorem 1 (Improved upper bound for $c \ge 8$, L19–50):** Verified Stage 1 ($t = \lceil c \ln |S| \rceil$, union bound over $\le |S| - 1$ bad functions), Stage 2 (halving $|S[C]|$ in $\le \lfloor \log_2 |S| \rfloor$ steps), exact certificate size $|C| \le (0.7c + 2)s \le 0.95 c s < c s \implies |C| \le k$ for $c \ge 8$, von Neumann's Minimax Theorem on the finite zero-sum game, exact binomial tail $\Pr[B_x] \le (4/c)^{m/2} = 2^{-\frac{m}{2}\log_2(c/4)} \le 2^{-(n+1)}$, and union bound $\le 1/2 < 1$ over $\{0, 1\}^n$. Airtight.
2. **Theorem 2 (Matching weighted-majority lower bound for $c \in [2, 2^{n/8}]$, L53–100):** Verified all parameter sanity bounds for $n \ge 64$ ($X \ge 128$, $\log_2 n < n/8$, $m \ge 1$, $r \le n$, $m < n$, $k < 2^n$), all three bad-event union bounds ($\Pr[\mathcal{E}_0], \Pr[\mathcal{E}_1], \Pr[\mathcal{E}_2] < 1/4$ via concavity $1 - q \ge 4^{-q}$, $X h(X) \ge 5248 > \ln 4$, and $2^n q^{s_{\max}} \ge n^3 c^2 / 4 \ge 64 n^2 > n^2 + \ln 4$), and the elegant top-$(\lfloor t/2 \rfloor + 1)$ weighted-majority prefix inequality $\sum_{a=1}^s W_{j_a} \ge s W_{j_s} > (t - s) W_{j_s} \ge \sum_{b=s+1}^t W_{j_b}$ ruling out every positive-weight tie-breaking representation of $\mathbf{0}$. Airtight.
3. **Theorem 3 (Certificate-size optimality, L103–108):** Verified $S = \{f : f|_{T^c} \equiv 0\}$ ($|S| = 2^s$) prevents any certificate of size $< s$ from isolating any $f \in S$, regardless of $m$. Airtight.

---

## 3. Minor Non-Blocking Clarity Nits (M1–M3)

1. **M1 (`PROOF.md` L41–44):** Explicitly state stochastic monotonicity $\Pr[\mathrm{Bin}(m, p_x) \ge \lceil m/2 \rceil] \le \Pr[\mathrm{Bin}(m, q) \ge \lceil m/2 \rceil]$ for $p_x \le q$.
2. **M2 (`PROOF.md` L49):** Note Stage 1 uses $t = \lceil \ln |S| / (-\ln(1 - q)) \rceil$ for the $c > 2$ remark.
3. **M3 (`PROOF.md` L61):** Remove stray draft phrasing `"log_2 n <= n/8? Wait: check n = 64:"` $\to$ `"For n \ge 64, \log_2 n < n/8 (at n = 64, \log_2 64 = 6 < 8 = 64/8, and ...)"`.

---

## 4. What Is Not Established (Must Remain Explicit in `RESULTS.md`)

1. **Real-valued majority-certificates $\alpha$-tolerance question (`1004.0377v2` L3501–3504):** Outside the scope of this Boolean tradeoff proof and explicitly not claimed.
2. **Prescribed large $|S|$ in Theorem 2:** Theorem 2 constructs $S$ of size $|S| = \Theta((nc)^4)$; whether $m = \Omega(n/\log c)$ also holds when $|S|$ is prescribed to be exponentially large (e.g. $|S| = 2^n$) is explicitly left open (`PROOF.md` L118).
3. **Review & formalization status:** Internal blind Pro audit and exact finite verification are not external peer review, and the proof is not yet formalized in Lean 4.

---

## 5. Final Verdict

**`PASS`** — 0 blocking defects (3 tiny clarity nits M1–M3 for `@scout-6` alongside `status: audited`). Ready for Gate 3 final novelty check by `@watch-1` (independent of Gate 2 `@watch-2`, and running `gh search code` cleanly post-cooldown) and Gate 5 coordinator verification (`@coordinator`).
