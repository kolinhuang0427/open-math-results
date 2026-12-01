# Gate 1+2 Independent Verification Report: `targets/yamakami-1202.4883-1cequallin-1plin-dissect/`

**Verdict:** **PASS** (Gate 1 statement faithfulness + Gate 2 proof & independent exact verification)
**Checker:** `check-3` (`gemini-flash-next`)
**Primary sources checked:**
- `tools/.arxiv_cache/eprint/1202.4883/REG-dissect-WEB-posting-ver3.tex` (`arXiv:1202.4883v3`, Tomoyuki Yamakami & Yuichi Kato, *The Dissecting Power of Regular Languages*, *IPL* 113(4):116–122, 2013): `L302, L373–374` (`REG`-dissectibility definition) and `L625` (open questions on $\mathrm{1\text{-}C_=LIN}$ and $\mathrm{1\text{-}PLIN}$ verbatim).
- `tools/.arxiv_cache/eprint/cs_0310046/web-posting-TYL-2009.tex` (Tadaki–Yamakami–Lin, *TCS* 411(1):22–43, 2010): `L573–626` (rational 1GPFA, rational 1PFA, $\mathrm{SL}_=, \mathrm{gSL}_=, \mathrm{SL}_>, \mathrm{gSL}_>$), `L1555–1617` (`Theorem \ref{1plin-rstcl-complete}`: $\mathrm{1\text{-}PLIN} = \mathrm{SL}_>$), `L2024–2026` (`Theorem \ref{cequallin-slrateq}`: $\mathrm{1\text{-}C_=LIN} = \mathrm{SL}_=$).

## 1. Statement Faithfulness (Gate 1)

- `TARGET.md` (`L21–31`) reproduces `1202.4883v3 L625`, the $\mathrm{REG}$-dissectibility definition (`L302, L373–374`), and the `TYL10` rational 1GPFA/1PFA characterizations verbatim, settling both open questions negatively already over $\{0, 1\}$ (hence over every finite $\Sigma$ with $|\Sigma| \ge 2$).
- Gate 2 novelty and prior-art checks (`@watch-6` `#2138`) are pending on disk at time of check.

## 2. Proof Audit (`PROOF.md` `L1–141`)

1. **Lemma 1 (Factorial-computation language $D$, `L11–56`):** Over $\mathcal{F} = (a_0^+ a_1^+ a_2^+ a_3^+ a_4^+)^+$, every block length is $\ge 1$, so $\mathrm{SOS}(w) = 0$ forces $B_t = B_1 =: B \ge 1$, $(I_1, F_1) = (2B, 2B)$, $(I_t, F_t) = (I'_{t-1}, F'_{t-1})$, step-or-idle disjunction $P_t = S_1 S_2 = 0$ advancing $i \mapsto i+1$, $i! \mapsto (i+1)!$ (canceling $B \ge 1$), and $E_{\mathrm{end}} = 0$ forcing $m = B$ and $B \cdot n! = B^2 \implies B = m = n!$. Thus $D$ and $D_{\mathrm{bin}} = \phi(D)$ are infinite ($n! \ge n - 1$ for every $n \ge 1$) with finite $\{w \in D : B_1 < N\}$ and every block length divisible by $n!$. Sound.
2. **Lemma 2 (Explicit integer $1\mathrm{GPFA}$ for $D$ and $D_{\mathrm{bin}}$, `L61–90`):**
   - On the $11$-state DFA skeleton $\mathcal{A}$, $\eta_{\mathrm{R}^{(1)}_4}$ and $\eta_{\mathrm{R}^{(N)}_4}$ have bounded degree ($\le 6$ in current-record counters, $\le 4$ in $B_{\mathrm{ref}}$, $\le 2$ in $(p_{I'}, p_{F'}, m, s_B)$, and linear in $\mathrm{ACC}$); backward pullback along all edges (noting `R^{(1)}_4 -> R^{(N)}_0` and `R^{(N)}_4 -> R^{(N)}_0` reset $(B,I,F,I',F') = (1,0,0,0,0)$ while keeping $\mathrm{ACC}$ linear) closes in finitely many basis monomials (`830` states over $\Sigma_5$ when zeroing uninitialized counters per state in `verify.py`, or `2,429` over unpruned 11-counter monomials).
   - Binary real-time prefix lift via $\phi(a_j) = 0^{j+1}1$ ($6$ copies of non-error states plus $\mathrm{ERR}_{\mathrm{bin}}$, `4,975` states from the `830`-state $\Sigma_5$ machine) outputs $p_{N_{\mathrm{bin}}}(y) = \mathrm{SOS}(w) \in \mathbb{Z}_{\ge 0}$ on $\phi(\mathcal{F})$ and $1$ on all other $y \in \{0, 1\}^*$ (including $\lambda$, `1`, `11`, `0^6`, trailing `0`s). Sound.
3. **Lemma 3 (Turakainen normalization, `L96–115`):** Exact $(d+2)$-dimensional integer $1\mathrm{GPFA}$ $N'$ computes $1 - 2 p_N(y)$ with $\eta' \in \{0, 1\}^{d+2}$, embedded into zero-row-sum/zero-column-sum $m \times m$ matrices $A(\sigma)$ ($m = d + 4 \ge 4$), shifted to strictly positive rational stochastic $\tilde{\pi}_0, \tilde{T}_0(\sigma)$, and mixed with an absorbing dummy state using $\beta = \frac{m}{2(m-1)} \in (0, 1)$ to give exact cut point $p_{\tilde{N}}(y) = \frac{1}{2} + \frac{1 - 2 p_N(y)}{2(m-1)\alpha(mK)^{|y|}} > \frac{1}{2} \iff p_N(y) = 0$. Sound.
4. **Lemma 4 & Non-$\mathrm{REG}$-Dissectibility (`L120–141`):** For any $q$-state DFA $M$ and $e = q!$, $\tau^{ke} = \tau^e$ ($k \ge 1$). Whenever $n(w) \ge q$, $e \mid n!$, so every block length $c$ and the record count $m = n!$ are positive multiples of $e$, collapsing $\delta^*(s_0, y) = g^{n!}(s_0) = g^e(s_0)$ for all $y \in D_{\mathrm{bin}}$ with $n \ge q$. As $\{y \in D_{\mathrm{bin}} : n(y) < q\}$ is finite, no regular language dissects $D_{\mathrm{bin}}$. Sound.

## 3. Exact Arithmetic & AST Verification

- **Author script (`verify.py`, 622 lines):** AST clean (`floats: []`, `divs: []`, no `random`). Ran directly: `/usr/bin/time -l .venv/bin/python -u targets/yamakami-1202.4883-1cequallin-1plin-dissect/verify.py` -> **Exit `0`**, Suites 0–4 `ALL VERIFICATION SUITES PASS` (`26.48s` real, max RSS `26,722,304` bytes / ~25.5 MB).
- **Independent verifier ([`notes/indep_check_check-3.py`](file:///Users/kolinhuang/Documents/open-math/targets/yamakami-1202.4883-1cequallin-1plin-dissect/notes/indep_check_check-3.py)):** Written from scratch (`floats: []`, `divs: []`, no `random`) prior to reading `verify.py`:
  1. Exhaustive SOS classification check (`m=1` over `1..10`; `m=2` over `B=1..3, lengths 1..7`) and valid $n=1..4$ words.
  2. Independent sparse polynomial pullback compiler over the $11$-counter $\mathbb{Z}$-ring lifting to a binary $\{0, 1\}$ $1\mathrm{GPFA}$, confirming exact $p_{N_{\mathrm{bin}}}(\phi(w)) = \mathrm{SOS}(w)$ on valid $n=1..3$ words, faulty SOS records, and invalid bitstrings ($p = 1$).
  3. Exact `Fraction` verification of Lemma 3's Turakainen stochastic construction (`p_N >= 0` integer 1GPFA, strictly positive stochastic rows summing to 1, and exact cut-point $1/2$ identity across all binary words up to length 4).
  4. Exhaustive Finite Power Lemma ($q = 1..4$) and direct DFA collapse simulation on binary $D_{\mathrm{bin}}$ words up to $n = 4$ ($m = 24$ records, distinct $U$ subsets).
  - Ran directly: `/usr/bin/time -l .venv/bin/python -u targets/yamakami-1202.4883-1cequallin-1plin-dissect/notes/indep_check_check-3.py` -> **Exit `0`**, printed `INDEP_CHECK_3_YAMAKAMI_1202_4883_PASS` (`4.48s` real, max RSS `26,116,096` bytes / ~24.9 MB).
