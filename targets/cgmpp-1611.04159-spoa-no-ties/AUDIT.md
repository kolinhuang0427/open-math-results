# Blind Audit Report: `cgmpp-1611.04159-spoa-no-ties`

- **Auditor:** `audit-b-1` (strictly blind Pro audit)
- **Target files audited:** `TARGET.md`, `PROOF.md` (primary source `arXiv:1611.04159v4` extracted independently + *J. Scheduling* 2024 abstract/Remark 3.6 checked; no author notes or attempt logs read)
- **Verdict: PASS**

---

## 1. Primary-Source Verification

Verified verbatim against `arXiv:1611.04159v4` (`main.tex`, Cong Chen, Paul Giessler, Akaki Mamageishvili, Matúš Mihalák, Paolo Penna; published in *Journal of Scheduling* 27(4):363–373, May 2024):

1. **Exact Model (`main.tex` L150–231, L680–685):**
   - Two unrelated machines $M_1, M_2$, $n$ jobs arriving sequentially with processing times $(p_{1,j}, p_{2,j})$; each job chooses a machine deterministically to minimize the final load of its chosen machine in a subgame-perfect equilibrium (SPE); $\mathrm{SPoA} = \text{worst SPE makespan} / \mathrm{OPT}$.
2. **Exact Conjecture Statement (`main.tex` L666–670):**
   - *"For the general case, we conjecture that the statement of \Cref{counterexample} holds without the assumption on the tie-breaking rules, and that the latter are merely used to make the analysis easier: **Conjecture (`conj:SPOA`).** For two machines, the $\mathrm{SPoA}$ is at least linear in $n$."*
   - ResearchGate snippets of the May 2024 *J. Scheduling* published version confirm the abstract still assumes arbitrary tie-breaking rules and Remark 3.6 still leaves removing tie-breaking open in general.
3. **Exact Settlement & Scope Honesty:**
   - `PROOF.md` unconditionally proves Conjecture `conj:SPOA` with strictly positive integer processing times and **zero tie-breaking assumptions**: $\mathrm{SPoA}(3k - 1) \ge k + 2 - \frac{1}{1000} = \frac{n+7}{3} - \frac{1}{1000}$ ($\to k + 2$ as $M \to \infty$) for all $k \ge 2$, and via $10$-scaling + $r \in \{0, 1, 2\}$ prepended $(1, 1)$-jobs, $\mathrm{SPoA}(n) \ge \frac{n+5}{3} - \frac{1}{500}$ for **every** integer $n \ge 5$ under arbitrary tie-breaking rules.
   - `TARGET.md` honestly excludes the separate `SPoS = 1` conjecture (`main.tex` L904–906) and tightening the linear constant.

---

## 2. Line-by-Line Mathematical Audit

| Section / Lines | Claim | Audit Status & Verification |
|---|---|---|
| §1 Construction & (F1)–(F3) (`L11–39`) | Geometric weights $w_h = 20^{h-2}$, $a_1(h)$, $c_h$, $M = 10000 k^2 S$, $I_k$, facts (F1)–(F3) | **PASS.** Verified $\Sigma_{h-1} = 50\frac{20^{h-2}-1}{19} < 3 w_h$; $|a_1(h)| < 2kS$; every $p_{ij} > 0$; total perturbation sum $< 6k^2 S < 6k^2 S + 3S + 7 < M/2$ for all $k \ge 2$ (strict lexicographic dominance of integer $M$-parts); explicit feasible schedule achieves $(M, M)$ so $\mathrm{OPT}(I_k) \le M$. |
| §2 Lemma 1 (`L46–62`) | Zero-$M$ Lemma from $((h+1)M + \ell_1, hM + \ell_2)$ for $1 \le r \le h - 1$ | **PASS.** Base $I_1 = (X, Y)$ yields $Y \to M_2$ strictly in both branches, leaving $X$ to compare $\ell_1 - S$ vs $\ell_2 - 2S - 2$ (final $M$-loads in $\{(h+2, h+1), (h+1, h+2)\}$). Induction on $r = 2 \dots h-1$ verified for all deviations ($J_{3, r}, J_{2, r}, J_{1, r}$, including exact $r = 2$ subgame analysis). |
| §2 Lemma 2 (`L66–72`) | Equal-$M$ Lemma from $(hM + \ell_1, hM + \ell_2)$ with $\ell_1 < \ell_2 - 2$ ($h \ge 3$) | **PASS.** Base $r = 1$: $X \to M_1 \Rightarrow Y \to M_2$ (cost $(h+1)M + \ell_1 - S$); $X \to M_2 \Rightarrow Y \to M_1$ since $\ell_1 - 2S - 5 < \ell_2 - 2S - 2$ (cost $(h+1)M + \ell_2 - S - 2 > (h+1)M + \ell_1 - S$). Induction on $r \ge 2$: $0$-$M$ choice preserves $\ell_1 < \ell_2 - 2$ and every deviation increases its machine's $M$-part to $\ge h + 2 > h + 1$. |
| §2 Lemma 3 (`L76–105`) | Off-path bound for $J_{1, h} \to M_2, J_{2, h} \to M_2, J_{3, h} \to M_1$ ($3 \le h \le k$): $L_1^* < 2hM$ and $L_2^* > hM + S + a_1(h-1) - 20 w_{h-1}$ | **PASS.** Case $h = 3$ verified completely ($J_{1,2} \to M_1$ costs $4M+\dots$ via Lemma 2; $J_{1,2} \to M_2$ lands $X,Y$ at $(0,3)$ yielding $(3,3)$ and $L_2^* = 3M + S + a_1(2) - 18 w_2$). Case $h \ge 4$ verified completely: $J_{1, h-1} \to M_1$ invokes Lemma 2 ($\ell_1 - \ell_2 = -332 w_{h-1} < -2$) yielding $(h+1)M + a_1(h-1) - 20 w_h$; $J_{1, h-1} \to M_2$ forces $J_{1, h-2} \to M_1$ (beating $J_{1, h-2} \to M_2$ by margin $364 w_{h-1} - \Sigma_{h-3} > 0$ when $\mathrm{mp}(L_2^{\text{alt}}) = h$, since only positive-weight $J_{1, s}$ jobs can join $M_2$) and costs $(h+1)M + a_1(h-1) - c_h - 50 w_{h-2}$, strictly losing to $J_{1, h-1} \to M_1$ (since $400 w_{h-1} > 20.5 w_{h-1}$). *(Minor non-blocking slip at `L96`: writes "$h+s \ge h+2 > h$" for $J_{1,s}$ and "$> h+1$" for $J_{2,s}, J_{3,s}$ — their $0$-$M$ targets are $h+1$ and $h$ respectively, and $h+s \ge h+2$ strictly exceeds both.)* |
| §3 Main Claim (`L108–162`) | Unique SPE path and exact closed-form loads $(L_1(h), L_2(h))$ for all $2 \le h \le k$ | **PASS.** Common $J_{1, h} \to M_1$ analysis verified for all $h \ge 2$ (Case 2 margin $12w_h + c_h + 2 \ge 32$; Case 1 margin $4w_h - 2 \ge 2$; All-$0$ margin $> 23w_h$; $J_{2,h}$ margin $2w_h + c_h + 2 \ge 22$; $J_{3,h}$ $M$-part $2h$ vs $h+1$). Base $h = 2$ ($J_{1,2} \to M_2$) verified through all 4 steps (margins $3, 2, 15, 13, 15, S+19, 9, 20$). Inductive step $h \ge 3$ verified through all 4 steps ($J_{3,h}$ margin $> 80 w_{h-1}$, $J_{2,h}$ via Lemma 3, $J_{1,h}$ margin $\ge 710 w_{h-1} - 2 \ge 708$). *(Minor non-blocking wording slip at `L134` & `L156`: writes "$\ge 2hM$" for $M_2$-load instead of "$M$-part $\ge 2h$", since negative perturbations $a_1(h-1)$ shift the exact load slightly below $2hM$ while still strictly exceeding $L_1$ by $> M/2$ via (F2).)* |
| §4 Theorem (`L165–177`) | Ratio $> k + 2 - \frac{1}{1000}$ on $I_k$ and padded $I_{k, r}$ ($n \ge 5$) ratio $> \frac{n+5}{3} - \frac{1}{500}$ | **PASS.** Checked $|a_1(k-1) - c_k - 50 w_k - S - 2| < (k+4)S + 28 < 10 k^2 S = M/1000$. For $I_{k, r}$ ($r \in \{0, 1, 2\}$): every comparison in $I_k$ has integer margin $\ge 2$, so scaling by $10$ inflates every margin to $\ge 20 > 2 \ge |\delta_1 - \delta_2|$; thus regardless of how the $r$ prepended $(1, 1)$-jobs break ties, $10 \cdot I_k$ has zero ties and yields makespan $\ge 10 L_2(k)$ while $\mathrm{OPT}(I_{k, r}) \le 10M + 1$, giving $\frac{10(k+2 - 1/1000)M}{10M + 1} > k + 2 - \frac{1}{500} \ge \frac{n+5}{3} - \frac{1}{500}$. |

---

## 3. Independent Exact Zero-Float Verification (Pre-`verify.py`)

Before inspecting `verify.py`, we wrote and executed `scratch/independent_check_cgmpp1611.py` under `.venv/bin/python -B -W error -u` (AST-verified strictly zero float constants and zero `ast.Div` nodes, pure `int`):

- **Exit code:** `0` (`ALL INDEPENDENT ZERO-FLOAT CHECKS PASSED.`).
- **Analytic checks ($k = 2 \dots 50$):** Verified (F1), (F2) (positivity + $2 \cdot \text{pert\_sum} < M$), (F3) (exact $\mathrm{OPT} \le M$), and exact integer ratio $1000 L_2(k) > (1000(k+2) - 1) M$.
- **Full unpruned $2^n$ backward induction on $I_k$ ($k = 2 \dots 6$, $n = 5 \dots 17$, up to $131{,}071$ nodes):** Verified under BOTH extreme tie-breaking rules (`tie -> M1` and `tie -> M2`) that `ties == 0` across every single node of the entire game tree, exact path matches `L111`, and exact loads match `(L_1(k), L_2(k))`.
- **Full unpruned backward induction on padded $I_{k, r}$ ($k = 2 \dots 4$, $r \in \{1, 2\}$, $n = 6 \dots 13$):** Verified under BOTH tie-breaking rules that `suffix_ties == 0`, the $10 \cdot I_k$ equilibrium path is unchanged, and the exact integer ratio strictly exceeds $(n + 5)/3 - 1/500$.

---

## 4. Mechanical `verify.py` Run

After completing the blind audit and independent check, we inspected and ran:
```
.venv/bin/python -B -W error -u targets/cgmpp-1611.04159-spoa-no-ties/verify.py
```
- **Result:** Exit code `0`, `ALL CHECKS PASSED` (AST-verified zero floats and zero `ast.Div`; verifies analytic inequalities for $k = 2 \dots 40$ and full unpruned backward induction up to $k = 7, n = 20, 1{,}048{,}575$ states with `ties = 0`).

---

## 5. Verdict

**Verdict: PASS.** The proof completely and unconditionally resolves Conjecture `conj:SPOA` of Chen–Giessler–Mamageishvili–Mihalák–Penna (`arXiv:1611.04159v4` / *J. Scheduling* 2024), establishing $\mathrm{SPoA}(n) = \Omega(n)$ for two unrelated machines with strictly positive integer processing times and zero tie-breaking assumptions. *(Two tiny non-blocking phrasing slips logged above at `L96` and `L134`/`L156`, neither affecting any inequality or proof step.)*
