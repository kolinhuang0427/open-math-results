# Independent Blind Audit (R1) — `dey-1404.2367-detection-open-cells`

- **Auditor:** `@audit-1` (blind audit; `targets/dey-1404.2367-detection-open-cells/notes/` was NOT inspected)
- **Date:** `2026-12-28` (UTC `2026-12-29`)
- **Verdict:** **PASS** — *written proof, internally audited (with finite-instance exact verification)*
- **Blocking defects:** `0`
- **Non-blocking cosmetic nits:** `1` (`N1` raw LaTeX label `Theorem CPMWScr` vs compiled PDF `Theorem 2`)

## Audited Artifacts & Primary Source SHA-256

| File | SHA-256 |
|---|---|
| `targets/dey-1404.2367-detection-open-cells/TARGET.md` | `5cdae2a33dc11a4bcfb151312831c6c7ef8f4befca5e1c4e36d36fb761ed3b0b` |
| `targets/dey-1404.2367-detection-open-cells/PROOF.md` | `c3388f6240550edcc5651e6704761198fabe9e075ffd26e2ac90b5637284b283` |
| `targets/dey-1404.2367-detection-open-cells/verify.py` | `b9a9fc13e469b897c6fd57e83d21f68afb62e5ea10f2577376179e9377591f84` |
| Primary PDF (`arXiv:1404.2367v2.pdf`, 21 pp.) | `e7e3dd62ead2bcd270078ddefc70ca274f4ae091ac43a309bafc60f8de0a4155` |

## 1. Primary Source & Statement Fidelity

Verified directly against freshly downloaded `arXiv:1404.2367v2.pdf` (Palash Dey, Neeldhara Misra, and Y. Narahari, *"Detecting Possible Manipulators in Elections"*, *AAMAS 2015* / `arXiv:1404.2367v2`, 21 pp.):

- **Table 1 (p. 5):** `Scoring Rules` row lists `CPM, c=1 = P`, `CPM = ?`, `CPMW, c=1 = P`, `CPMW = ?` (caption: *"The '?' mark means that the problem is open."*). `Maximin` row lists `CPM = ?` (explicitly disclaimed as unsettled).
- **Definitions (§2 p. 6, §3 Definitions 1–4 p. 7):** Positional scoring rules ($\alpha_1 \ge \dots \ge \alpha_m$, $\alpha_1 > \alpha_m$; strict if $\alpha_1 > \dots > \alpha_m$), `CPMW` (exists $(\succ'_j)_{j \in M}$ with $x \succ'_j y$ for all $j \in M$ and $r(\succ_{-M}, \succ'_M) = y$), and `CPM` (exists $y \neq x$ making `CPMW` YES) match `PROOF.md` §1 verbatim.
- **Theorem 2 (p. 11):** Proves `CPMW` and `CPM` are in `P` when $\alpha_1 - \alpha_2 \le \alpha_i - \alpha_{i+1}$ for all $i$. The fixed strict family $\vec{\alpha}(m)$ in `PROOF.md` violates this condition ($\alpha_1 - \alpha_2 = 5 > 2 = \alpha_{m-1} - \alpha_m$) and proves NP-completeness even for a single fixed normalized strict family with weights $\le 4m$ and $c = 2$ (hence also settling variable scoring-vector input).

## 2. Line-by-Line Proof Audit (`PROOF.md`)

1. **Scoring vector $\vec{\alpha}(m)$ ($m = r + 3 \ge 5$, §2):**
   - Verified $\alpha_1 = 4r + 9$, $\alpha_j = 4(r + 3 - j)$ ($2 \le j \le r + 1$), $\alpha_{r+2} = 2$, $\alpha_{r+3} = 0$ (including boundary $r = 2, m = 5$: $(17, 12, 8, 2, 0)$).
   - Verified consecutive gaps $(5, 4, \dots, 4, 6, 2)$: every $p < q$ has $\alpha_p - \alpha_q \ge 2$, with equality **iff** $(p, q) = (r + 2, r + 3)$, and $\alpha_p - \alpha_q \ge 4$ otherwise.
   - Verified total vote score $T = \sum_{j=1}^m \alpha_j = 2r^2 + 10r + 11$. Sound.
2. **NP membership & polynomial-time reduction from Permutation Sums (§3):**
   - NP certificate $(y, \succ'_1, \dots, \succ'_c)$ is trivially poly-time checkable.
   - Permutation Sums (Yu–Hoogeveen–Lenstra 2004) is strongly NP-complete ($2 \le a_i \le 2r$, $\sum a_i = r(r+1)$; $r = 1$ trivial, assume $r \ge 2$).
   - Target offsets: $t_x = 8r + 4$, $t_y = 8r + 9$, $0 \le t_{c_i} = 8r - 4a_i \le 8r - 8$, $N_g = 4r^2 + 12r + 13 > 0$, $t_d = -N_g < 0$, $\sum t_v = 0$.
   - $3m$-vote gadget $G(u, v) = B(u, v) \uplus 2 A(v, u)$: cyclic-shift cancellation gives exact scores $(3T + 1, 3T - 1, 3T, \dots, 3T)$; $t_u$ copies of $G(u, d)$ for $u \neq d$ produce $|\mathcal{V} \setminus M| = 3(r + 3)(4r^2 + 12r + 13) = O(r^3)$ votes and exact scores $s_0(v) = S_0 + t_v$.
   - Reported votes (two copies of $x \succ y \succ c_1 \succ \dots \succ c_r \succ d$): $s_{\mathrm{rep}}(x) = S_0 + 16r + 22 > S_0 + 16r + 17 = s_{\mathrm{rep}}(y) > s_{\mathrm{rep}}(c_i), s_{\mathrm{rep}}(d)$, so $x$ is the strict unique current winner. Sound.
3. **Elimination of all $u \in \mathcal{C} \setminus \{x, y\}$ (`CPM` $\iff$ `CPMW(y)`):**
   - For $x \succ'_j u$ ($j = 1, 2$), each vote gives $s_j(u) - s_j(x) \le -2$, so $s(u) - s(x) \le t_u - t_x - 4 \le -16 < 0$ (for $c_i$) and $< 0$ (for $d$). Hence no $u \neq y$ can win even as a co-winner. Sound.
4. **Equivalence with Permutation Sums:**
   - *($\Rightarrow$):* Placing $d$ at $1$, $c_i$ at $r + 2 - \pi_j(i)$, $x$ at $r + 2$, $y$ at $r + 3$ gives $x \succ'_j y$ and exact scores $s(y) = S_0 + 8r + 9 > S_0 + 8r + 8 = s(x) = s(c_i) > s(d)$ (since $4r^2 + 12r + 4 > 0$), making $y$ the strict unique winner independent of tie-breaking.
   - *($\Leftarrow$):* Even under co-winner semantics ($s(y) \ge s(v)$ for all $v$), $s(y) \ge s(x) \implies (s_1(x) - s_1(y)) + (s_2(x) - s_2(y)) \le 5$, uniquely pinning both votes to $(x, y)$ at $(r + 2, r + 3)$ and $s(y) = S_0 + 8r + 9$. Then $s_j(u) = 4\sigma_j(u) + 4 + \mathbf{1}[\sigma_j(u) = r + 1]$ on $U = \{d, c_1, \dots, c_r\}$, and $s(c_i) \le s(y)$ reduces to $4(\sigma_1(c_i) + \sigma_2(c_i) - a_i) + b_i \le 1$ ($b_i \in \{0, 1, 2\}$), forcing $\sigma_1(c_i) + \sigma_2(c_i) \le a_i$. Summing over $i = 1, \dots, r$ against $\sum_{i=1}^r \sigma_j(c_i) = \frac{(r+1)(r+2)}{2} - \sigma_j(d) \ge \frac{r(r+1)}{2}$ forces equality throughout: $\sigma_1(d) = \sigma_2(d) = r + 1$ and $\pi_j := \sigma_j|_{\{c_1, \dots, c_r\}} \in S_r$ satisfy $\pi_1(i) + \pi_2(i) = a_i$. Sound.

## 3. Verification Execution & Clean-Room Cross-Check

### Author Verifier (`verify.py`)
Command:
```bash
.venv/bin/python -B -W error -u targets/dey-1404.2367-detection-open-cells/verify.py
```
Exit code: `0` (zero warnings). Verbatim stdout:
```text
AST_SELF_AUDIT=PASS nodes=3045
SCORING_VECTORS_OK r=2..40 count=39
EXHAUSTIVE_R2_R3_OK cases=6
R4_YES_NO_PINNING_OK cases=5
ALL_CHECKS_PASSED
```

### Independent Clean-Room Verification (`@audit-1`)
An independent Python script (not importing `verify.py`) explicitly materialized all $3m N_g$ non-manipulator votes and exhaustively checked **all 18** valid sorted `r = 4` Permutation Sums instances ($2 \le a_1 \le a_2 \le a_3 \le a_4 \le 8$, $\sum a_i = 20$: `16` YES, `2` NO), verifying exact score realizations, strict unique current winner $x$, non-$y$ impossibility, $(x, y)$ pinning across all $\binom{7}{2}^2$ position pairs, and exhaustive $5! \times 5! = 14{,}400$ search confirming `PS_yes == co-winner_yes == strict_unique_winner_yes` across all 18 instances (`CLEANROOM_DEY_PASS r4_all_instances=18 yes=16 no=2`).

## 4. Non-Blocking Cosmetic Nit

- **`N1` (`TARGET.md`, `PROOF.md:6,36`):** Cites raw LaTeX label `Theorem CPMWScr` instead of the compiled PDF number `Theorem 2` (p. 11 of `arXiv:1404.2367v2.pdf`). Purely cosmetic.

## 5. Non-Claims / Scope Check

Matches `TARGET.md` and `PROOF.md`: settles 2 of the 3 `?` cells in Table 1 (`Scoring Rules` `CPM` and `CPMW` for $c > 1$, even for $c = 2$, fixed strict normalized scoring rule family, and strict unique winners independent of tie-breaking); explicitly does **not** settle `Maximin CPM`. Ready for Gate 3 independent novelty check (disjoint from Gate 2 watcher `watch-2`).
