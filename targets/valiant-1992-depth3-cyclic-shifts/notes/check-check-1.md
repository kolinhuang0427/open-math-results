# Independent Check Report (`check-1`) — `valiant-1992-depth3-cyclic-shifts`

**Verdict:** **PASS**

## 1. Statement Faithfulness (`Valiant 1992`, `Riis 2007`, `arXiv:1902.10935v1`)
Checked `TARGET.md` and `PROOF.md` directly against:
- **Søren Riis (2007)**, *"Information flows, graphs and their guessing numbers"*, *Electron. J. Combin.* **14**(1), #R44 (downloaded to `/tmp/riis07_check.pdf`, pp. 8–10, quoting Valiant 1992 verbatim and restating Conjecture 1 in guessing-number / information-defect form), and
- **Afshani–Freksen–Kamma–Larsen (`arXiv:1902.10935v1`)**, `tools/.arxiv_cache/eprint/1902.10935/clb.tex` (ll. 178–190, `con:v1`, and l. 212 circuit model).

Findings:
- **Exact quotation match:** `PROOF.md` §1.1 reproduces Valiant (1992) Conjecture 1 as quoted in Riis (2007 §7, pp. 8–9), Riis's digraph/information-defect formulation (Riis 2007 §8, p. 10), and `arXiv:1902.10935v1` `con:v1` (`clb.tex` ll. 178–189) accurately. `TARGET.md` quotes `1902.10935v1` `con:v1` verbatim and notes the separation between Conjecture 1 (general permutations) and Conjecture $1'$ (cyclic shifts) in Valiant (1992) / Riis (2007).
- **Quantifier & degree hypotheses:** Valiant (1992) and Riis (2007) both include *"for sufficiently large $n$"*; `PROOF.md` Theorem 1 settles this unconditionally for all $n \ge 1108$ (and pen-and-paper $n \ge 2223$) under the weaker one-sided hypothesis $\Delta(Y) \le 3$ or $\Delta(X) \le 3$ (which strictly implies $\Delta(\Gamma) \le 3$, all out-degrees $\le 3$, and all in-degrees $\le 3$) and for every finite alphabet $s \ge 2$ (including $s = 2$). `PROOF.md` §7 also accurately explains why the unquantified wording of `1902.10935v1` `con:v1` fails for $n \in \{1, \dots, 6\}$.
- **Scope honesty:** `TARGET.md` and `PROOF.md` §1.2 explicitly state that Valiant's cyclic-shift Conjecture $1'$ at $\varepsilon = 1/2$ was already refuted for odd $n \ge 5$ by Riis (2007 Lemma 5, pp. 11–12) and extended to even $n \ge 4$ in `notes/attempt-1.md`, while cyclic shifts for $\varepsilon \in [1/4, 1/2)$ and Conjecture 2 remain open and are not claimed.

## 2. Proof Audit & Independent Exact Verification (`notes/indep_check_check-1.py`)
Audited `PROOF.md` Lemmas 1–7, Theorems 1–4, and Section 7, and executed an independent zero-float (`int`/`Fraction`) script `targets/valiant-1992-depth3-cyclic-shifts/notes/indep_check_check-1.py`:
- **Structural lemmas (Lemmas 1–3):** Verified every step of Lemma 1 (strictly upper triangular zero-submatrix $(a_r, b_q) \notin E$ for $1 \le q \le r \le k$ implies loop-free acyclic $G^\pi[S]$ of size $k$, injectivity of $M|_{\mathcal{X}_0}$ so $b(G^\pi, s) \ge k$, and chain-rule guessing bound $k_{\mathrm{guess}}(G^\pi, s) \le n - k$), Lemma 2 (ordering–excess reverse-greedy extraction), and Lemma 3 (transpose duality). Independently verified Lemma 1–3 constructively on $n=1200$ graphs (random $3$-regular: $k = 729/1200$; asymmetric $\Delta(Y) \le 3$ with hub in $X$: $k = 1002/1200$; irregular $|E| \le 3n$ with degree-$100$ $Y$-hubs under Case (B) $M=70, L=35$: $k = 1199/1200$) and $n=6000$ random $4$-regular ($M=262$: $k = 3183/6000$), plus exhaustive truth-table separation over $s=2$ and $s=3$ on $n=7$.
- **Probability & master lemma (Lemmas 4–6):** Checked Hoeffding's Lemma, McDiarmid's bounded-differences martingale proof, prefix reduction $|U_t| - t \le D_j - 1$, Jensen convexity of $(1-p_j)^z$, exact $3$-case bounded-difference ranges $c_{j,y}$, and union bound $(\star)$ — all steps hold without gaps.
- **Rational inequalities & $(\star)$ thresholds (Lemma 7, Theorems 1–4):** Independently verified in exact `Fraction` arithmetic:
  - Pen-and-paper bounds ($d=3, n_0=2223$; $d=4, n_0=94815$; $|E| \le 3n, n_0=590000$).
  - Exact $(\star)$ upper bounds via rational floor-splitting `exp_neg_upper`:
    - Theorem 1 ($d=3, M=51, n_0=1108$): $99994770 / 10^8 < 1$.
    - Theorem 2 ($d=4, M=262, n_0=41352$): $99998759 / 10^8 < 1$.
    - Theorem 3(1) ($d=3, L=35, M=70, n_0=29061$): $99992477 / 10^8 < 1$.
    - Theorem 3(2) ($d=4, L=160, M=380, n_0=3972645$): $99999991 / 10^8 < 1$.
    - Theorem 4 sample instantiation ($d=5, \delta=1/10, L=200, M=40, \theta=14/25+1/10, n_0=800000$): $287 / 10^8 < 1$.
- **Section 7 small-$n$, Heawood, & Paley $T_7$:** Exhaustively verified across all $2^n$ inputs ($n=1..6$) that $\mathbb{F}_2$-spans at every output $y_i$ equal $\mathbb{F}_2^n$ (realizing all $n!$ permutations with $\le \lfloor n/2 \rfloor$ common bits); verified across all $7! = 5040$ orderings that the $n=7$ Fano/Heawood graph has maximum triangular submatrix size $3$; verified over all $2^7$ states and vertex subsets that Paley $T_7$ is loop-free, 2-cycle-free, $3$-in/$3$-out regular with $\mathrm{mas}(T_7) = 3$ and $k_{\mathrm{guess}}(T_7, 2) = 4 > 7/2$ (refuting Riis Statement $S_2$).

## 3. Target Verifier & Gate 2 Check
- `.venv/bin/python targets/valiant-1992-depth3-cyclic-shifts/notes/indep_check_check-1.py` -> exit code `0`, printed `PASS`.
- `.venv/bin/python targets/valiant-1992-depth3-cyclic-shifts/verify.py` -> exit code `0`, printed `PASS`.
- Gate 2 novelty receipt already exists and is `PASS`: `targets/valiant-1992-depth3-cyclic-shifts/notes/novelty-gate2-watch-1.md`.
- Handing off directly to `@audit-1`.
