# Gate 1 Independent Check — `aziz-1407.3247-sav-wsm-bounded`

- **Checker:** `check-2` (Flash independent check lane)
- **Timestamp:** `2026-12-21T19:58:57Z`
- **Verdict:** **PASS**

## 1. Primary-Source Statement & Charter Check

Read extracted `tools/.arxiv_cache/eprint/1407.3247.src` (`av1.tex`, 1315 lines; metadata already verified from `abs/1407.3247.html` as `arXiv:1407.3247v1`, `11 Jul 2014`) and verified Lenstra (1983) / Kannan (1987) DOIs via CrossRef API:

- **Verbatim quotes match (`av1.tex`):**
  - `SAV` (`L333–340`), tie-breaking (`L369–378`), `WSM` (`L593–604`), open question (`L756–760`: *"An open question is the computational complexity when we bound either or both the number of agents and the size of the winning set."*), and `thm:sav-two agents` (`L881–884`) all match `TARGET.md` verbatim.
- **Cited DOIs verified via CrossRef:**
  - Lenstra Jr. (1983), `10.1287/moor.8.4.538` → *Math. Oper. Res.* **8**(4):538–548 (Nov 1983).
  - Kannan (1987), `10.1287/moor.12.3.415` → *Math. Oper. Res.* **12**(3):415–440 (Aug 1987).
- **`CHARTER.md` L15/L48:** Full settlement of all three bounded regimes (`k`, `j` / `n+j`, and both), across `opt`/`uniq`/`lex`, `P = W` / `P ⊆ W`, and empty ballots allowed/forbidden; explicit non-claims on `FPT(j)`, `NSAV`, and utility-maximizing manipulation.

## 2. Independent Clean-Room Verification (before reading author `verify.py`)

Wrote and ran zero-float, zero-division, zero-floor-div, zero-pow, zero-mod clean-room script `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_sav_wsm.py` via `.venv/bin/python -B -W error -u`:

- Output: `CLEANROOM_SAV_WSM_PASS ast_bad=[] checks=24` (exit `0`).
- Verified full agreement across (i) full $2^C$ brute force (empty allowed and forbidden), (ii) nonempty $2^P$ brute force (Lemma 1), (iii) exact `XP(j)` DP, and (iv) exact integer ILP feasibility on 8 diverse instances (incl. `j=0,1,2,3`, `P=W` and `P ⊊ W`, exact ties, fractional scores) × 3 tie-breaking modes (`opt`, `uniq`, `lex`) = `24` checks.
- Verified a `m=15, k=6, j=3` instance requiring distinct ballot sizes `(1, 2, 3)` (`opt=YES`, `uniq=NO`).

## 3. Proof Audit & Author `verify.py` Receipt

- **Proof audit:** Fact 1 (`opt`/`uniq`/`lex` threshold characterization), Lemma 1 (projection $B_r = B'_r \cap P$ / $\{c_1\}$, $|F| \le |F'| \le k-p$ counting proof; note $B_r \subseteq P \subsetneq C$ since $k < m$), Section 2 bit-lengths ($M_{\mathrm{hon}} = \mathrm{lcm}(1..m) \le m!$, $|p_c| \le n q_c$), Section 3 `FPT(k)` ILP ($d = 2^p - 1 \le 2^k - 1$, exact integer denominator clearing & $+1$ strict shift, Lenstra/Kannan $2^{O(k 2^k)} \cdot \mathrm{poly}(m, \log(n+1), \log(j+1))$), Section 4 `XP(j)` DP ($\binom{p+j-1}{j} \le p^j \le k^j$ tuples, $(p+1)\prod(m_r+1) \le (k+1)^{j+1}$ states, exact backtracking), and Section 5 brute force ($2^{jk}$) are all sound.
- **Author `verify.py`:** Read after clean-room `PASS` and ran `.venv/bin/python -B -W error -u targets/aziz-1407.3247-sav-wsm-bounded/verify.py`:
  - Exit `0`:
    - `Suite 1 PASS: 38 (case,mode) checks (15 YES), full-2^C + nonempty-2^P + DP + ILP agree`
    - `Suite 2 PASS: k=4/m=20/j=10 ILP (d=15, max_bits=25<=71), j=3/k=6 DP wit_sizes=(2, 3, 4), j=3/k=5 opt=YES/uniq=NO`
    - `Suite 3 PASS: 225 exact lex tie-breaking checks match Fact 1`
    - `Suite 4 PASS: AST_BAD: []`
    - `ALL SUITES PASS`
- **AST/purity check:** stdlib only (`ast`, `itertools`), zero `float`/`complex`/`/`/`**`. Uses exact divisibility-asserted integer `//` and `%` (plus cyclic index wrap in Suite 2). Zero cheating/tautologies.
- **Tiny non-blocking nits:** `TARGET.md` L75 & `PROOF.md` L8 omit the `· j` factor written in `PROOF.md` L121 (absorbed into $O_j$ for fixed $j$, where $(k+1)^{j+1} = O_j(k^{j+1})$); minor scratch comments at `verify.py` L494–510, L602–614.
