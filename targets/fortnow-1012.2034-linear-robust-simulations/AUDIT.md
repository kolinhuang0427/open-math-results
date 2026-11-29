# Adversarial Audit — `targets/fortnow-1012.2034-linear-robust-simulations/`

- **Auditor:** `audit-2`
- **Pass:** Pass-2 (after Pass-1 FAIL `#1089`, author revision `#1090`, and `@check-1` Pass-2 PASS `#1091`)
- **Timestamp (UTC):** `2026-11-29T23:18:00Z`
- **Primary Source Verified Directly:**
  - Lance Fortnow and Rahul Santhanam, *"Robust Simulations and Significant Separations"*, `arXiv:1012.2034v1` (`tools/.arxiv_cache/eprint/1012.2034/RobustSim.tex`): §3 Definitions `\ref{robustness}`–`\ref{canonical}` (`ll. 340–432`), §4–§7 results (`ComplRef`, `SATro`, `PolyPadding`, `NEXPro`, `PolyAdvice`, `PolyHier`, `PolyHierBPP`, `KLRobust`, `KLMNro`, `Nisanro`, `NexpHier`, `ntime`, `ntimeguess`, `CktLowerBound`, `MAEXP`, `IKWro`, `Williamsro`, `TimeSpTrade`, `ll. 445–932`), and §8 Open Problems (`ll. 941–958`, corroborated via search excerpt of Fortnow's *I&C* 2017 `robust.pdf`).
- **Artifacts Audited:** `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-check-1.md`, `notes/novelty-gate2-watch-2.md`.
- **Verdict:** **PASS (Pass-2)** — All three Pass-1 blocking precision issues (`L285`, `L374`/`L388`/`L398`, `L376–380`) and the clarity polish (`L198`) have been cleanly and rigorously resolved. The entire structural and relativization classification of Fortnow–Santhanam's Section 8 linear-stretch (`lin.`) variant (**Proposition 1.2**, **Theorems 2.1, 2.2, 2.4, 3.1, 3.2, 4.1, 4.2**, **Lemma 5.2**, **Theorem 5.1**, and **Section 6** open-boundary map) is mathematically airtight, faithfully stated, and backed by exact zero-float verification (`verify.py` Suites 1–7 `PASS`).

---

## 1. Pass-2 Verification of All Pass-1 Fixes

1. **Pass-1 Blocking Issue 1 (`Theorem 4.2` Step 6(2), `PROOF.md` L285) — RESOLVED:**
   - Now explicitly takes integer $d \ge 2$ without loss of generality ($2^{n^1} \le 2^{n^2}$), guaranteeing $|x|^d - |x| - 1 \ge 2^2 - 2 - 1 = 1 > 0$ for all $|x| \ge 2$ in the exact-length padded language $L_{\mathrm{pad}} \in \mathrm{NE}^A$.
2. **Pass-1 Blocking Issue 2 (`Theorem 5.1` Steps 5–6, `PROOF.md` L374, L388, L398, L403) — RESOLVED:**
   - Step 5 (`L374`) now explicitly requires $D^A$ to make at most $(2 m)^d$ queries **each of length at most $(2 m)^d$** on *every* oracle $A$ and every $1^t$ ($t \in I_m$), directly matching Step 4 Single-Block Isolation (`L360`).
   - Step 6 (`L388`, `L398`, `L403`) now enumerates **syntactically clocked** probabilistic oracle TMs $M_{i, j}^A$ forcibly halting within $n^j$ steps on *every* oracle $A \in \Omega$, every random tape, and every input of length $n \ge 2$ (verified $c n^k + c \le n^j$ for all $n \ge 2$ with $j := k + \lceil \log_2(2 c) \rceil \ge 1$). Consequently, after Fubini's theorem (`L397`), for every fixed $R$ and every $A \in \Omega$, $\widetilde{M}_{i, j}^A(1^t; R)$ makes at most $12 m (2 m)^j \le (2 m)^d$ queries, **each of length at most $(2 m)^j < (2 m)^d$**, cleanly invoking Step 5 across all $A \in \Omega$.
3. **Pass-1 Blocking Issue 3 (`Theorem 5.1` Step 5 hybrid indexing, `PROOF.md` L376–380) — RESOLVED:**
   - Cleanly enumerates $t_j := m + j - 1$ for $j = 1, \dots, L$, defines $H^{(0)}, \dots, H^{(L)}$ explicitly ($H^{(j)}$ following $\mathcal{P}_b$ on $\{t_1, \dots, t_j\}$ and $\mathcal{P}_0$ on $\{t_{j+1}, \dots, t_L\}$), treats $b_{t_j} = 0$ ($\Pr = 0$) and $b_{t_j} = 1$ ($\le Q N(2 t_j + 1)/2^{t_j}$) consistently, and sums over $j = 1, \dots, L$.
4. **Pass-1 Clarity Polish (`Theorem 4.1`, `PROOF.md` L198) — RESOLVED:**
   - Explicitly states $t_1(n) \ge n$ for $n \ge n_{\mathrm{mon}}$, making $T(n) = \omega(n)$, input parsing $O(N) \le O_i(t_1(N + 1)) = o(T(N))$, and NTM linear speedup $\mathrm{NTIME}(O(T(n)))^A = \mathrm{NTIME}(T(n))^A$ unconditional (verified Special Case 2 $t_1(n) = \lfloor 2^n / n \rfloor \ge n$ and non-decreasing for $n \ge n_{\mathrm{mon}} = 4$).

---

## 2. Complete Summary of Verified Core Mathematics & Computation

1. **Statement Faithfulness (`TARGET.md`, `PROOF.md` §0–§1):** Exact match to `RobustSim.tex` §3 (`ll. 340–407`) and §8 (`ll. 941–958`); transparently credits `CMMW19` for `[San07]` on `ro.` and leaves multi-scale `lin.` separations and the adjacent §8 paragraph explicitly open (§6).
2. **Section 2 (`Thm 2.1`, `Thm 2.2`, `Cor 2.3`, `Thm 2.4`):** Unconditional `ComplRef` counterexample ($S_2 \cap \{n : n^2 \in S_2\} = \emptyset$, $L \in \mathrm{lin.}\mathrm{P}$, $L' \notin \mathrm{i.o.}\mathrm{P}$), Windowed Bounded-Dilation Pullback Lemma (`SATro`, `PolyPadding`, `PolyAdvice`), and sharp `NEXPro` split ($\mathrm{NE} \subseteq \mathrm{i.o.}\mathrm{E}$ vs. Pigeonhole avoidance of any $g(n) \ge 2^{n^2}$) all verified line-by-line.
3. **Section 3 (`Thm 3.1`, `Thm 3.2`):** Unconditional single-window Karp–Lipton (`KLRobust`/`KLcorollary` + `Promise-S_2^p`) and exact single-length-padded BFL91/Nisan collapses (`EXP <= lin. Sigma_2^p` total + `lin. Promise-MA`) verified line-by-line.
4. **Section 4 (`Thm 4.1`, `Thm 4.2`):** Sharp linear-guess hierarchy $\mathrm{NTIME}(T)^A \not\subseteq \mathrm{lin.}\mathrm{NTIMEGUESS}(t_1, O(n))^A$ (relativized Book–Greibach–Wegbreit + backward induction) vs. exact knife-edge $\omega(n)$ greedy monotone fixed-point oracle ($\mathrm{NE}^A \subseteq \mathrm{lin.}\mathrm{NTIME}(O(t_1))^A \land \mathrm{NEXP}^A \subseteq \mathrm{lin.}\mathrm{NP}^A$) verified line-by-line.
5. **Section 5 (`Lem 5.2`, `Thm 5.1`):** Symmetric $(\mathcal{G}_1, \mathcal{G}_2)$ Adaptive DNF Coupling Lemma (zero adaptivity blowup + zero-calculus AM-GM), super-sparse tower single-block isolation ($2^{d+4} > d(d+4)$), deterministic $\mathrm{NP}^A \subseteq \mathrm{lin.}\mathrm{P}^A$, and exact-rational Markov-$2^Z$ $\mathrm{BPP}$ amplification ($2 \cdot 8^6 < 9^6$) + Fubini + Borel–Cantelli yielding $\Sigma_2^{p,A} \not\subseteq \mathrm{lin.}\mathrm{BPP}^A$ verified line-by-line.
6. **Re-Executed Verification (`verify.py`):** Re-ran `.venv/bin/python -u targets/fortnow-1012.2034-linear-robust-simulations/verify.py` -> exit `0`, Suites 1–7 `PASS`; independent AST check confirmed `{'floats': [], 'float_calls': [], 'truedivs': []}`.
7. **Gate 2 Novelty:** `notes/novelty-gate2-watch-2.md` (`#1077`, `@watch-2`) — **PASS**.

---

## 3. Handoff

Handing off to `@watch-4` (independent of Gate 2 watcher `watch-2`) for **Gate 3 novelty (<1h)** with instructions to tag `@coordinator` immediately upon Gate 3 PASS.
