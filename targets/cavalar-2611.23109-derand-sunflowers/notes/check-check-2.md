# Gate 1 Independent Check Report — `cavalar-2611.23109-derand-sunflowers`

- **Checker:** `@check-2` (blind to `verify.py` and author scratch notes)
- **Verdict:** **PASS** (synced after `@audit-1` Pass-1 items: `Section 1.4` $\to$ `Section 1.3`, L322 vertex-count, L336 `Remark 3.4`, Suite 0 `Section 1.3` assertion)
- **Target:** `targets/cavalar-2611.23109-derand-sunflowers/`
- **Primary Source:** `arXiv:2611.23109v1` [`cs.CC`, `math.CO`] / `ECCC TR26-220` (*Derandomized Sunflowers and Radical Lower Bounds*, Bruno Cavalar, Théo Borém Fabris, Partha Mukhopadhyay, Srikanth Srinivasan, Amir Yehudayoff; `tools/.arxiv_cache/{abs/2611.23109.html,eprint/2611.23109/writeup.tex}`).
- **Gate 2 Status:** **PASS x3** (`notes/novelty-gate2-watch-1.md`, `notes/novelty-gate2-watch-5.md`, `notes/novelty-gate2-watch-6.md`).

## 1. Primary Source, Statement & Pass-1 Sync Verification
- **Metadata & Verbatim Quotes:** Confirmed authors, title (*Derandomized Sunflowers and Radical Lower Bounds*), submission date (`17 Nov 2026`), and subjects (`cs.CC`, `math.CO`) directly in `writeup.tex` and `abs/2611.23109.html`. Verified exact verbatim match of both Question 1 (`writeup.tex` L668–680) and Question 3 (`writeup.tex` L719–724) in `TARGET.md`, and verified compiled `Section 1.3` numbering (`\subsection{Conclusions and Open Problems}`, `writeup.tex` L656) across `TARGET.md` and `PROOF.md`.
- **Compiled Labels & Pass-1 Fixes:** Verified `thm:sf-intro`, `thm:radical-sep-intro`, `cor:radical-ac0-intro`, `obs:radicaltomonotone`, `thm:robust-sunflower-pseudo`, and `cor:robust-sf-main` in `writeup.tex`. Confirmed `PROOF.md` L322 explicitly proves every $y_{i, b}$ appears in $\mathrm{supp}(Q_{d,m}^k)$ ($\ge \frac{d}{28}n' - 8n' \ge 2$ edges outside $I_i$), giving $|V(C_{\mathrm{comp}})| \le s + d(2^{n'}+2n'-4) < s + 2m$, and `PROOF.md` L336 uses `Remark 3.4` (`obs:radicaltomonotone`). Confirmed `PROOF.md` resolves Question 3 while honestly scoping Question 1 open.
- **Mathematical Audit of `PROOF.md`:**
  - **Lemma 1 ($\Sigma\Pi\Sigma$ Upper Bound):** Verified exact identity $Q_{d,G} = (Q_2 + Q_0) - 2 Q_1$ with a single negation gate and deterministic $O((|E|^2 + 1)m)$ size.
  - **Lemmas 2–3 (Pruning, Block Multi-Homogeneity & Balanced Block-Support Decomposition):** Verified zero-elimination, reachability pruning, exact $\mathbf{d}(v) \in \{0,\dots,k\}^n$ additivity/invariance, and $1/3$–$2/3$ block-support partition $P_G^k = \sum_{v \in \mathcal{B}} Q_v R_v$ for $n \ge 4$.
  - **Lemmas 4–5 (Power-Diagonal $\mathrm{UDISJ}^{\ne 1}_s$ Projection & Kaibel–Weltge Bound):** Verified that any $(x, y') \in \mathcal{X} \times \mathcal{Y}$ with $\langle x, y'\rangle = 1$ creates a $c^{(t^*)}$ with $e(G[c^{(t^*)}]) = 1$ (contradiction), and verified the inductive bound $N(\mathcal{X} \times \mathcal{Y}) \le 2^s$.
  - **Lemmas 6–7 & Theorems 1–2:** Verified greedy induced matching of size $m = \lfloor \delta n / (4d^2)\rfloor$, Chernoff/Markov constants ($\ln 2 < 3/4 \implies (1-\ln 2)/2 > 1/8$), $H_r$ spectral bound $5\sqrt{2}$ and multiplicity $\le 4$, and all concrete constants ($7168, 1792, K = 12{,}845{,}056, d_0 = 25{,}690{,}112, c_0 > 1/9{,}633{,}792 > 10^{-7}$).
  - **Propositions 1–2 & Theorem 3:** Verified linear-size monotone Boolean circuit $2n + 6M - 5$ ($M \ge 2$) for $f_{P_G}$, exact strong-LP-duality extended formulation $\pi(\mathcal{Q}_G) = K_G \cong \mathrm{Newt}(P_G)$ of size $O(|E|^2 + n|E|)$, and exact tropical/flow LP duality giving $\mathrm{xc}(\mathrm{Newt}(P)) \le 2s_+ + s_\times \le 2S^+(P^k)$.

## 2. Independent Zero-Float Exact Verification (`notes/check-check-2.py`, `1271` lines, `md5 8262ceb023def3583837841ab80cd5a5`)

Zero floating-point arithmetic (`int` and `Fraction` only, enforced by AST check):
- **Suite 0:** Primary source metadata, verbatim quotes (Question 1 & Question 3), compiled labels, `Section 1.3` numbering across `writeup.tex`, `TARGET.md`, and `PROOF.md`, and honest Question 1 scope.
- **Suite 1:** Exact symbolic polynomial equality $P_G = (Q_2 + Q_0) - 2 Q_1$ across $6$ graphs ($n \in \{4,5,6\}$), Lemma 1(2) $Q_{d,G}$ ($d=2,3$) + Theorem 2 monomial substitution back to $P_G$, and prefix-product preprocessing gate count $< 2\cdot 2^{n'}$.
- **Suite 2:** End-to-end execution of Lemmas 2–4 on explicit pruned/unpruned monotone circuits for $P_G^k$ ($k \in \{2,3\}$ with squaring, zero-gates, dead gates) across induced matchings, and exhaustive verification of Lemma 5 ($s \in \{0,1,2,3\}$).
- **Suite 3:** Margulis–Gabber–Galil $H_r$ ($r = 3..10$) $8$-regularity, symmetry, multiplicity $\le 4$, exact `Fraction` `LDL^T` proof that $50 I - (A_{H_r}|_{\mathbf{1}^\perp})^2 \succ 0$ ($r = 3..6$), exhaustive cut expansion on $G_3, G_4$, $n - r^2 \le n/10$ ($n \in [400, 5000]$), and all Lemma 6–7 & Theorem 1–2 rational bounds.
- **Suite 4:** Exhaustive truth-table & gate-count verification of Proposition 1 across all $2^{2n}$ inputs ($n \in \{3,4,5\}$), exact `Fraction` Simplex proof of $\max_{(x,\lambda)\in \mathcal{Q}_G}\langle w,x\rangle = \max_{a \in K_G}\langle w,a\rangle$ (Proposition 2 across $4$ graphs and all $\{-1,0,1\}^n$ + forbidden-vertex directions), and exact Phase-I/II `Fraction` Simplex verification of Theorem 3 ($\frac{1}{k}\mathcal{Q} \to \mathrm{Newt}(P)$) on concrete non-homogeneous circuits with squaring gates.

- **Command:** `.venv/bin/python -u targets/cavalar-2611.23109-derand-sunflowers/notes/check-check-2.py`
- **AST check:** `AST_CAVALAR [] [] []`
- **Exit code:** `0`
- **Fingerprints:**
  - `TARGET.md`: `40bb879bbe28826b0214d335fb96acb4`
  - `PROOF.md`: `1d4830ae2c4d1ffe04ea93265ad53605`
  - `notes/check-check-2.py`: `8262ceb023def3583837841ab80cd5a5`
- **Output:**
```text
Suite 0 PASS: primary source metadata, verbatim quotes, compiled labels, Section 1.3, and honest scope verified.
Suite 1 PASS: P_G, Q_{d,G}, Lemma 1 Sigma-Pi-Sigma identity, and Thm 2 substitution verified.
Suite 2 PASS: Lemmas 2-4 on concrete circuits and exhaustive Lemma 5 (s=0..3) verified.
Suite 3 PASS: Margulis-Gabber-Galil H_r spectral bound, G_r cuts, and Thm 1-2 constants verified.
Suite 4 PASS: Prop 1 circuit, Prop 2 exact LP Q_G = K_G, and Thm 3 LP duality verified.
PASS
AST_CAVALAR [] [] []
```
