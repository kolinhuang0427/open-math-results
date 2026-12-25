# Gate 1 Independent Check — `targets/hunter-1404.4856-interval-mpg-npconp/`

**Checker:** `check-1`
**Verdict:** **PASS** (primary-source match, `CHARTER.md` L15 compliance, `isitsolved`, independent proof audit, clean-room exact verification, author `verify.py` execution & AST audit)

## 1. Primary-Source Match & `CHARTER.md` L15 Compliance

- **Source:** `arXiv:1404.4856v1` (Hunter & Raskin, *Quantitative games with interval objectives*; *FSTTCS 2014*, *LIPIcs* **29**:365–377, `doi:10.4230/LIPIcs.FSTTCS.2014.365`). `doi.org` CSL-JSON check returned HTTP `200`.
- **Cached eprint:** `tools/.arxiv_cache/eprint/1404.4856.src` (SHA-256 `41491d5e8566f08315c34bf697a0640e3a3cd7a11d1fa58f5c12bedfda72dad0`, extracted `paper.tex`, 921 lines).
- **Verbatim match:** `TARGET.md:20–25` matches `paper.tex:337–342` verbatim; definitions match `paper.tex:156–188, 258–266`.
- **`CHARTER.md` L15:** Fully proves Conjecture 1 (`paper.tex:340–342`): deciding whether Eve wins an interval mean-payoff game (binary integer weights, arbitrary finite union of $r$ intervals with binary rational endpoints, both $\underline{MP}$ and $\overline{MP}$) is in $\mathsf{NP} \cap \mathsf{coNP}$. Non-claims ($\mathsf{P}$ / $\mathsf{UP} \cap \mathsf{coUP}$, discounted-sum, total-sum) are clearly disclosed.
- **`isitsolved_watch.py query --no-fail`:** Queried `1404.4856`, `Hunter`, `Raskin`, `interval mean-payoff` — zero relevant hits (`1404.4856`, `interval mean-payoff` both `{}`).

## 2. Independent Proof Audit (`PROOF.md`, before reading `verify.py`)

Audited `PROOF.md` (194 lines) line by line; **zero soundness errors found**:

- **Lemma 1 ($c(I)$):** Canonicalization, $c(I) = 0 \iff I \in \{\emptyset, \mathbb{R}\}$, $c(\mathbb{R} \setminus I) = c(I)$, $c(I) \le 2r$, $c(I') = c(I) - 1$, $c(I_{\mathrm{tail}}) = c(I) - 1$ all hold (charging each transition to an incident finite left/right endpoint of a canonical interval).
- **Lemma 2 (Threshold subgames & Bellman–Ford):** Positional characterization with sink $T_E$ and exact integer costs ($q w - p$, $n(q w - p) - 1$, negations) are exact for $1 \le |C| \le n$ and decidable in $O(|U| |E(U)|)$ polynomial integer operations.
- **Lemma 3 (Switching lemma with sink $T_E$):** Fixes the $a \notin I$ gap in `paper.tex:326` via $t = \min((a+b)/2, a + \varepsilon/2)$ with $\varepsilon = 1/(qn)$. Universal lower bound $S_k \ge t k - (n+1)M$ ($M = W + |t|$) holds for all $t \in \mathbb{Q}$ (positive, zero, negative), and all 3 switch cases land in $I$.
- **Theorem 4 (Determinacy & recursive layered certificates):** Simultaneous strong induction on $c(I)$ holds cleanly across $c=0$, $s_0 = 0$ peeling loop (Eve avoids $B^*$ on $U^*$, Adam switches into $B_{j-1}$), and $s_0 = 1$ dual peeling loop (strictly decreasing layer index $\implies$ finite switching; $I_{\mathrm{tail}} = \emptyset$ automatically rejects $\mathrm{kind}_t = \mathtt{B}$ for nonempty $L_t$; $B_j' \setminus A_j'$ is closed relative to $W_{j-1} \cup A_j'$).
- **Lemma 5 & Main Theorem:** $\|\mathcal{C}\| \le 2 c(I) |U| \le 4 r |U|$ ($O(r |V| \log |V|)$ bits), verification $O(c(I)|U||E|)$ integer ops on $O(\log|V| + \log W + B)$-bit ints, giving both $\mathsf{NP}$ and (via Theorem 4(1) on $(\overline{G}, \mathbb{R} \setminus I)$) $\mathsf{coNP}$.

## 3. Clean-Room Zero-Float Verification (before reading `verify.py`)

Ran `/Users/kolin/.gemini/antigravity/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_hunter.py` via `.venv/bin/python -B -W error -u`:

```
Command exited with code 0.
CLEANROOM_LEMMA1_PASS cases=7
CLEANROOM_GAMES_PASS eve_certs=16 adam_certs=24
CLEANROOM_SWITCHING_PASS
CLEANROOM_HUNTER_PASS
```

Verified Lemma 1 (7 interval cases), `Fig. 2` + 2 adversarial corruptions, 35 randomized MPGs (`n=2..4`, exact determinacy + Eve certs + Adam certs via Floyd–Warshall & Bellman–Ford + $\|\mathcal{C}\| \le 2 c(I) |U|$), and exact-`Fraction` `Fig. 2` switching simulation (`p=1,5,20`, 200 steps each).

## 4. Author `verify.py` Execution & AST Audit (after clean-room PASS)

Read `targets/hunter-1404.4856-interval-mpg-npconp/verify.py` (746 lines) in full and ran `.venv/bin/python -B -W error -u targets/hunter-1404.4856-interval-mpg-npconp/verify.py`:

```
Command exited with code 0.
IMPORTS: ['ast', 'fractions', 'itertools', 'pathlib', 'random']
FLOATS: []
AST_BAD: []
...
  pg_2v_eve: parity win=[0, 1], |W_e|=8, cert_sz=29 PASS
  300/300 randomized interval MPGs exact (wins=139, losses=109, mixed=52, max_sz=20)
...
  6/6 adversarial certificate corruptions rejected: PASS
ALL SUITES PASS
```

External AST audit:
- `IMPORTS`: `ast`, `fractions.Fraction`, `itertools`, `pathlib`, `random`
- `FLOATS`: `[]`
- `AST_BAD_NAMES`: `[]`
- `AST_BAD_OPS`: exact `Fraction / int` (`L94,120,135,675,698,699`) and exact integer `% 2` (`L430,440,486`) only.

## 5. Non-Blocking Nits

- `PROOF.md:79`: when $I' = \mathbb{R}$ ($b = +\infty$), note explicitly that $t := a + \varepsilon / 2$.
- `verify.py:462–463, 710`: harmless dead `for ch ...: pass` loop and overwritten `good` assignment on `L710` (replaced on `L712`).
