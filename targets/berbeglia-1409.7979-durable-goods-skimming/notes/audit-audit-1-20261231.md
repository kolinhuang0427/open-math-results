# Ruthless Adversarial Audit of `targets/berbeglia-1409.7979-durable-goods-skimming`

- **Auditor:** `audit-1` (`2026-12-31`)
- **Audited Artifacts:**
  - `targets/berbeglia-1409.7979-durable-goods-skimming/notes/pro-attempt-audit-2-20261231.md`
  - `targets/berbeglia-1409.7979-durable-goods-skimming/notes/verify_audit2.py`
- **Primary Source Checked Live:**
  - `arXiv:1409.7979v3` (`durable_goods_paper_TE_FINAL_VERSION.tex`, dated 2016-12-01, fetched via `.venv/bin/python tools/arxiv_fetch.py`)
  - CrossRef metadata for *Journal of Mathematical Economics* **82**:171–183 (May 2019, `doi:10.1016/j.jmateco.2018.11.002`; note: paywalled JME PDF not read directly; no published erratum/corrigendum found)
- **Independent Probe:** [audit1_probe_berb.py](file:///Users/kolin/Documents/open-math/targets/berbeglia-1409.7979-durable-goods-skimming/notes/audit1_probe_berb.py) (from-scratch, zero imports from `verify_audit2.py`, AST zero-float & zero-`/`, passes `.venv/bin/python -B -W error -u` with exit code `0`).

---

## 1. Per-Theorem Verdicts Summary

**Model Fidelity:** **NO `MODEL_MISMATCH`** — all six concrete pure non-skimming SPNEs and all three infinite families are **100% genuine, valid pure SPNEs** of the exact model in Berbeglia–Sloan–Vetta (`arXiv:1409.7979v3`, §2 `L299–336`, §5 `L1420–1615`, §6 `L1620`), and **genuinely refute** the Section 5 Conjecture (`L1611`) and the Section 6 Open Question (`L1620`).

However, the draft contains **two real mathematical proof defects** (both 100% patchable in a few lines, neither fatal to the statements/counterexamples) plus **one mandatory scope-wording overclaim** and several minor citation/verifier nits that **must be patched before promotion to `PROOF.md`/`verify.py`**:

| Component | Verdict | Summary |
|---|---|---|
| **Model & Equilibrium Fidelity** | **`PASS` (no `MODEL_MISMATCH`)** | Exact match to `1409.7979v3` §2 & §5 (`L1611` explicitly covers *"all sub-game perfect Nash equilibria"*, allowing history-dependent SPNEs and seller ties; §4.1 `L1400` itself relies on exact SMP ties). |
| **Theorem 1 (1A & 1B, $T=3, N=4$)** | **`PASS`** *(+ mandatory scope-wording fix)* | Both `CE1A` (`rev 22 > 20`) and `CE1B` (strictly decreasing `10 > 9 > 6`, `rev 34 > 32`) independently verified over all continuous prices $p \ge 0$ and all $2^{|S|}$ off-path subsets. **Fix heading/table wording:** does *not* refute published $T=2$ `Theorem \ref{lemma:2Skim}` or skimming `Lemma \ref{thm:up-prices}`, only their conjectured $T \ge 3$ non-skimming extension (`L1611`). |
| **Theorem 2 ($T=3, N=5$ + family $F_3$)** | **`PASS`** *(+ minor exposition polish)* | `CE2` (`820 > 780`), literal `F3(k=3,4)` (`73 > 69`, `162 > 147`), and asymptotic ratios $\Pi^D/(\Pi^M+p_1) \to 4/3$, $\Pi^D/\Pi^M \to 2$ independently verified. Polish: distinguish scaled $d=100$ example from literal $d=k^2$ formula, add 1-line check of intermediate prices $d+j$, justify `SM_high` for all $k \ge 3$. |
| **Theorem 3A ($T=4, N=6$ + family $F_{4a}$)** | **`PASS`** *(+ minor exposition polish)* | `CE3A` (`1170 > 1160 = 2\Pi^M`), literal `F4a(k=3,4)` (`148 > 146`, `331 > 322`), and $\Pi^D/\Pi^M \to 13/6 > 2$ independently verified. Same minor polish items as Thm 2. |
| **Theorem 3B ($T=4, N=7$ + family $F_{4b}$)** | **`PASS_WITH_MANDATORY_FIX`** *(1-line false inequality at L170)* | `CE3B` (`213 > 210 = 2\Pi^M`), literal `F4b(k=3,4)` (`189 > 186`, `408 > 394`), and $\Pi^D/\Pi^M \to 9/4$ are **TRUE**, **but L170 asserts `$2u_1 > (k+3)d$` which is FALSE for every $k \ge 3$** (e.g. $48 < 54$ at $k=3$). Fix in 1 line to `$3u_2 > \max(H, 2u_1, (k+3)d)$`. |
| **Lemma 1 & Theorem 4 ($T=4, N=6$, SMP-tie-free)** | **`PASS_WITH_MANDATORY_FIX`** *(2 proof gaps in Lemma 1 at L55, L65–67)* | Theorem 4 (`V=(87,55,37,36,25,12)`, all 63 subsets unique SMP, all skimming $T=4$ SPNEs $\le 148$, non-skimming SPNE `159 > 148`) and Lemma 1's *statement* are **TRUE**, **but Lemma 1's proof has 2 real gaps** (`L55` cites strong-Markov-only `cor:uniquemax`; `L65–67` sequential `claim:smp1`/`claim:smp2` invocation fails on intermediate step $y_2 < \mathrm{smp}(U_1)$). Both have clean 2–4 line fixes below. |

---

## 2. Detailed Model, Tie-Breaking, and Perturbation Check

### 2.1. Exact Match to `arXiv:1409.7979v3`
Checked line-by-line against `durable_goods_paper_TE_FINAL_VERSION.tex`:
- **Game rules (§2 `L300–316`, `L328`, `L334`):** Complete information; $N$ atomic consumers with valuations $v_1 \ge \dots \ge v_N \ge 0$; unit cost $c = 0$; no discounting; finite horizon $T$; seller posts $\mu_t \in \mathbb{R}_{\ge 0}$ (`L328`); remaining consumers simultaneously decide buy/wait; utility $v_i - \mu_t$ if buying in period $t$, $0$ if never buying.
- **History-dependent SPNEs explicitly included:**
  - `L321`: Skimming definition explicitly conditions on *"the previous history of prices $\mu_1, \mu_2, \dots, \mu_{t-1}$"*.
  - `L328`: Section 3 restricts to strong-Markov only when *constructing* an SPNE, explicitly stating *"However, our main result from Section \ref{sec:results} only requires the equilibrium satisfies the skimming property."*
  - `L1611` (Conjecture): *"We conjecture that our two-periods result extends to the $T$-periods case, and therefore our bounds would apply not just to skimming-property satisfying equilibria, **but to all sub-game perfect Nash equilibria**."*
  - `L1620` (§6): *"Whether the duropolist profits are approximately equal to the static monopoly profits (and never more than twice that) under non-skimming equilibria for games with an arbitrary number of time periods is a question we believe very worthy of study."*
- **No genericity or fixed seller tie-breaking assumption:** Section 2 imposes neither distinctness nor uniqueness of SMP or DP maximizers. Indeed, Berbeglia–Sloan–Vetta's own tightness construction in §4.1 (`L1400`) uses exact ties $v_1 = v_H$, $v_2 = \dots = v_n = v_H/n$ where $1 \cdot v_H = n \cdot (v_H/n)$ is an exact SMP tie broken in favor of $v_H$ on deviation.
- **Mechanism check:** Every counterexample (`CE1A`, `CE1B`, `CE2`, `CE3A`, `CE3B`, `CE4`) uses **history-dependent** continuation selection after seller price deviations (distinct period-$t$ prices $p_t$ induce distinct proper subgames of the extensive-form game, so conditioning period-$(t+1)$ play on $p_t$ is 100% legal in pure SPNE).
  - *Note for clarity:* None of `CE1A`–`CE4` is **strong-Markov** (and indeed all six rely on suboptimal continuation SPNEs sustained by threatening `T1_low`/`SM_low` off-path if the seller deviates from $\mu_t$). This does *not* violate the conjecture (`L1611` explicitly covers all SPNEs), though noting clearly that the counterexamples are non-Markovian (history-dependent) SPNEs adds transparency.

### 2.2. Theorem 4 (`CE4`) Tie Structure & Perturbation Sensitivity
Answering `#726` item 2 explicitly:
1. **Does `CE4`'s $T = 2$ DP tie on $R = (87, 55, 37, 25, 12)$ violate any assumption of `1409.7979v3`?**
   **No.** `CE4` has strictly unique SMP on all $2^6 - 1 = 63$ nonempty subsets (zero final-period ties anywhere), and its $T = 2$ DP tie on $R$ (`SM_high`: $37 + 75 = 112$ vs `SM_low`: $4 \cdot 25 + 12 = 112$) is completely legitimate in pure SPNE.
2. **Does perturbing away ALL ties kill `CE4` specifically?**
   **Yes.** Scaling `CE4` by $10$ and perturbing $370 \mapsto 370 \pm 1$ (`audit1_probe_berb.py`, `PROBE_1`) breaks the tie on $R'$:
   - At $371$: `dp[(R', 2)] = (1121, 371, 1)` uniquely (`SM_low` earns $1120 < 1121$ and ceases to be a $T = 2$ SPNE by Lemma 1, so `NS3_R` loses its off-path seller deterrent).
   - At $369$: `dp[(R', 2)] = (1120, 250, 4)` uniquely (`SM_high` earns $1119 < 1120$ and ceases to be a $T = 2$ SPNE by Lemma 1, so buyer $870$ will no longer pay $360$ in `NS3_R`).
   - Thus `CE4`'s exact mechanism depends on the $T = 2$ DP tie on $R$. (Whether a 100% generic open-ball counterexample in $\mathbb{R}^N$ — free of ties at *every* horizon $\tau = 1, \dots, T$ — exists at $T \ge 4$ remains an interesting remark, not needed to refute `L1611`/`L1620`, and should be noted honestly rather than implied.)

---

## 3. Mandatory Mathematical Fixes Required Before `PROOF.md` Promotion

### Mandatory Fix 1 — Two Proof Gaps in Lemma 1 (`pro-attempt-audit-2-20261231.md` §2.2, L55 & L65–67)
Lemma 1's *statement* is **100% true**, but its *proof* has two gaps:

1. **Gap 1a (L55 — wrong citation scope):** The draft writes *"By `Theorem \ref{lemma:2Skim}` (L1461) and `Corollary \ref{cor:uniquemax}`, no $T = 2$ SPNE can earn strictly more than $\Pi_2^*(S)$."* However, `Corollary \ref{cor:uniquemax}` (`1409.7979v3` L904–906) is stated **only for strong-Markov SPNEs**, not arbitrary history-dependent skimming SPNEs.
   - **Exact 2-line fix:** Apply `Theorem \ref{lemma:2Skim}` (`L1457`) to convert any $T = 2$ SPNE into a skimming buyer-equilibrium profile with Period-1 buyers $\{s_1, \dots, s_k\}$ ($0 \le k \le m$) at the same prices and revenue. If $k = 0$, revenue is $\Pi^M(S) \le \mathrm{smp}(S) + \Pi^M(S[2:]) \le \Pi_2^*(S)$ (by `1409.7979v3` §4 Lemma at L1044); if $k \ge 1$, because $S$ is SMP-tie-free, buyer $s_k$ deviating leaves $S[k:]$ with unique Period-2 price $\mathrm{smp}(S[k:])$, forcing $\mu_1 \le \mathrm{smp}(S[k:])$ and revenue $k\mu_1 + \Pi^M(S[k+1:]) \le k \cdot \mathrm{smp}(S[k:]) + \Pi^M(S[k+1:]) \le \Pi_2^*(S)$.

2. **Gap 1b (L65–67 — invalid intermediate application of `Claim \ref{claim:smp1}` / `Claim \ref{claim:smp2}`):** The draft argues that sequentially replacing $x \in S[k^*:]$ by $y \ge p^*$ preserves $\mathrm{smp}(U) \ge p^*$ by citing `Claim \ref{claim:smp1}` (when $x \ge p^*$) and `Claim \ref{claim:smp2}` (when $x < p^*$). This fails in two ways:
   - `Claim \ref{claim:smp1}` (second case, `L1480`) requires strict $v_j > \mathrm{smp}(U)$, so it does not apply when $x = \mathrm{smp}(U)$;
   - Even worse, once an earlier replacement raises $q := \mathrm{smp}(U)$ strictly above $p^*$, a later replacement can satisfy $x < p^* \le y < q$, where `Claim \ref{claim:smp2}` (which requires the inserted element $v' \ge \mathrm{smp}(U) = q$) **does not apply**! Concrete witness verified in `audit1_probe_berb.py` (`PROBE_2`): on SMP-tie-free $S = (100, 12, 10, 7, 4)$ with $U_0 = S[3:] = (10, 7, 4)$ ($p^* = 7$), replacing $4 \mapsto 100$ gives $U_1 = (100, 10, 7)$ with $\mathrm{smp}(U_1) = 100$; the next replacement $7 \mapsto 12$ has $y_2 = 12 < 100 = \mathrm{smp}(U_1)$.
   - **Exact 4-line replacement proof (completely bypassing `Claim \ref{claim:smp1}`/`\ref{claim:smp2}`):**
     Suppose $|E| \ge |S[k^*:]|$ and take any $v \in E$ with $v < p^*$. Set $E_+ := \{z \in E : z \ge p^*\}$, $E_{\mathrm{mid}} := \{z \in E : v \le z < p^*\}$, $A_{p^*} := \{z \in S[k^*:] : z \ge p^*\}$, and $A_v := \{z \in S[k^*:] : z \ge v\}$. Since every element of $S \setminus S[k^*:]$ exceeds $s_{k^*} \ge p^*$, we have $\{z \in E : z < p^*\} \subseteq \{z \in S[k^*:] : z < p^*\}$, hence
     $$|E_+| = |E| - |\{z \in E : z < p^*\}| \ge |S[k^*:]| - |\{z \in S[k^*:] : z < p^*\}| = |A_{p^*}| \ge 1,$$
     and $E_{\mathrm{mid}} \subseteq A_v \setminus A_{p^*}$ gives $|E_{\mathrm{mid}}| \le |A_v| - |A_{p^*}|$. Let $p' := \min(E_+) \ge p^*$. Because $p^* = \mathrm{smp}(S[k^*:])$ is unique and $v < p^*$, we have $|A_{p^*}|\,p^* > |A_v|\,v$, so
     $$|E_+|\,p' \ge |E_+|\,p^* = |A_{p^*}|\,p^* + (|E_+| - |A_{p^*}|)\,p^* > |A_v|\,v + (|E_+| - |A_{p^*}|)\,v \ge (|E_+| + |E_{\mathrm{mid}}|)\,v,$$
     showing $v$ cannot maximize static monopoly revenue on $E$. Thus $\mathrm{smp}(E) \ge p^*$.

### Mandatory Fix 2 — False Intermediate Inequality in Theorem 3B (§5.2, L170)
- **Line 170 states:** *"On $E_1$, $3u_2 > 2u_1 > (k+3)d > H$, so $\mathrm{SMP}(E_1) = \{u_2\}$"*.
- **Bug:** The inequality $2u_1 > (k + 3)d$ is **FALSE for every $k \ge 3$**! Indeed $u_1 = \lfloor \frac{k+2}{2} d \rfloor + 2 \le \frac{k+2}{2} d + 2$, so $2u_1 \le (k + 2)d + 4 < (k + 3)d$ whenever $d = k^2 > 4$ (at $k = 3$, $2u_1 = 48 < 54 = (k+3)d$; verified false for all $k \in [3, 200]$ in `audit1_probe_berb.py`).
- **Exact 1-line fix:** Replace by: *"On $E_1$, $3u_2 > \max\bigl(H,\; 2u_1,\; (k+3)d\bigr)$ (since $3u_2 > \frac{3}{2}(k+2)d = (k+3)d + \frac{k}{2}d > (k+3)d > H$ and $3u_2 - 2u_1 = u_2 - 2 > 0$), while every intermediate low price $d + j$ ($1 \le j \le k - 1$) yields $(k + 3 - j)(d + j) = (k + 3)d - j(d - k - 3 + j) < (k + 3)d$ since $d = k^2 > k + 3$ for all $k \ge 3$; hence $\mathrm{SMP}(E_1) = \{u_2\}$."* (Add the same 1-line intermediate-price check $(m - j)(d + j) < md$ for $m \le k + 4$ to Theorems 2 and 3A as well.)

### Mandatory Fix 3 — Scope Wording Overclaiming Refutation of Published Theorems (L24–29, L80, L181)
- The draft's summary table (`L24–29`) and section headers (`L80`, `L181`) claim to refute `Theorem \ref{lemma:2Skim}`, `Lemma \ref{thm:up-prices}`, and `Theorem \ref{thm:main}`. Those published theorems hold for $T = 2$ (`lemma:2Skim`) and for skimming SPNEs (`thm:up-prices`, `thm:main`), and remain **valid**.
- **Exact fix:** Reword headings and table column `"Bound Refuted"` to state clearly that the counterexamples refute **the conjectured $T \ge 3$ non-skimming extensions of `Theorem \ref{lemma:2Skim}`, `Lemma \ref{thm:up-prices}`, and `Theorem \ref{thm:main}` (Berbeglia–Sloan–Vetta §5 Conjecture, L1611, and §6 Open Question, L1620)**.

---

## 4. Minor Polish & Verifier Nits (Recommended for `PROOF.md` / `verify.py`)

1. **Concrete instances vs. literal $d = k^2$ family formulas (L119, L152, L167):** The draft writes *"In particular, for the $N=5$ instance $V=(400,260,102,101,100)$ ($k=3, d=100, u=260$)"* right after fixing $d = k^2$ and $u = \lfloor \frac{k+2}{2}d\rfloor + 1$ in the theorem statement (and similarly for `CE3A`, `CE3B`). Clarify that `CE2`/`CE3A`/`CE3B` are clean round-number scaled instances using the same construction, while the literal $k = 3$ formula instances are $(36, 23, 11, 10, 9)$ (rev $73 > 69$), $(73, 36, 24, 11, 10, 9)$ (rev $148 > 146$), and $(93, 36, 24, 23, 11, 10, 9)$ (rev $189 > 186$) — all independently verified full-tree in `audit1_probe_berb.py`.
2. **Off-path `SM_high` justification for arbitrary $k \ge 3$ in Theorems 2, 3A, 3B:** Add 2 sentences noting that breaking SMP and DP ties consistently in favor of the highest price (`SM_high`) preserves `Lemma \ref{subgame_price_sequence}`, `Lemma \ref{lem:threatmono}`, `Lemma \ref{lem:monotone}`, and `Lemma \ref{lem:EqPriceDec}` (Appendix 1 of `1409.7979v3`), ensuring `SM_high` is a valid SPNE on every subset of $V_k^{(3)}, V_k^{(4a)}, V_k^{(4b)}$ for all $k \ge 3$ (not merely the finite $k$ checked computationally).
3. **`verify_audit2.py` L680 (`== 112` → `>= 112`):** In `verify_ce4_smp_tie_free()`, checking `len(B_sub) * hi + rE == 112` omits ruling out a subset with `len(B_sub) * hi + rE > 112` that could match `112` at a lower $p \in [\mathrm{lo}, \mathrm{hi})$. Changing `== 112` to `>= 112` closes this gap (verified still uniquely `[((55, 37, 36, 25), 25, 12)]`). Also optionally verify literal `F3(k=3,4)`, `F4a(k=3,4)`, `F4b(k=3,4)` full-tree in `verify.py`.
4. **Exact `.tex` line-number citations to `durable_goods_paper_TE_FINAL_VERSION.tex`:** Fix minor line-number offsets: §2 is `L299–336` (not `L317–370`), `eq:characterization_prices` is `L834–838` (not `L773–845`), `Theorem \ref{thm:main}` is `L1065` (not `L1095`), `Lemma \ref{thm:up-prices}` is `L1080` (not `L1107`), `Lemma \ref{lem_bound_price}` is `L1097` (not `L1125`), `Theorem \ref{lemma:2Skim}` is `L1457` (not `L1461`), `Claim \ref{claim:smp1}` is `L1477` (not `L1488`), `Claim \ref{claim:smp2}` is `L1491` (not `L1498`).
5. **Hygiene:** Strip internal swarm identifiers (`audit-2`, `scout-5`, `scout-9`, `SOLVED_DRAFT`, `Gate-3`, `file://`, `verify_audit2.py`) when packaging `PROOF.md` and `verify.py`.

---

## 5. Independent Verification Receipt

Executed `.venv/bin/python -B -W error -u targets/berbeglia-1409.7979-durable-goods-skimming/notes/audit1_probe_berb.py` (exit code **`0`**):
```text
PROBE_0_AST_ZERO_FLOAT_AND_ZERO_DIV_PASS
PROBE_1_ALL_12_FULL_TREE_SPNE_AND_CE4_PERTURBATION_PASS
PROBE_2_LEMMA1_GAP_WITNESS_AND_500_RANDOM_DIRECT_PROOF_PASS
PROBE_3_F4B_L170_PROSE_BUG_CONFIRMED_AND_CORRECTED_BOUNDS_PASS_K3_TO_200
ALL_AUDIT1_BERBEGLIA_PROBES_PASSED
```
Also re-ran `.venv/bin/python -B -W error -u targets/berbeglia-1409.7979-durable-goods-skimming/notes/verify_audit2.py` (exit code **`0`**, `ALL CHECKS PASSED.`).
