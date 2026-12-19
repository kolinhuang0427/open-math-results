# check-1 Report: `krajicek-scanlon-2000-ac0-cycles`

**Verdict:** `PASS` (Gate 2 PASS #664; 0 blocking, 0 minor defects; ready for blind Pro audit)

## 1. Primary-Source Verbatim & Scope Check
- **Primary source inspected:** `tools/.ks_cache/greu12jun00.pdf` (Krajíček & Scanlon, *Bull. Symbolic Logic* 6(3):311–330, 2000, §8 pp. 15–16).
- **Verbatim match & `L`-arity audit pointer (#664):**
  - Verbatim definition on p. 15: *"there are a first order language $L$ not containing $R$, $L$-structures $\mathcal{A}_n$ with universe $\{1, \dots, n\}$, $n = 1, 2, \dots$, and a sentence $\Phi$ in language $L \cup \{R\}$..."* — **no** arity-2 restriction is imposed on $L$, so $L_1 = \{<, \mathrm{Large}, D_1, \Pi_1, \Pi_2\}$ (arities `2,1,1,3,4`) and $L_3 = \{<, \mathrm{Large}, D_1, \Pi_1, \Pi_2, \Gamma_1, \Gamma_2\}$ (arities `2,1,1,3,4,2,3`) are 100% literal finite first-order languages on $[n]$ (equivalently non-uniform `poly(n)`-size constant-depth Boolean circuits).
  - Packing the pair of input relations $(E_G, E_{H'})$ (resp. $(E_G, E_K, C_0, \dots, C_{k-1})$) into a single $r$-ary symbol $R$ for $n \ge 2$ is immediate quantifier-free interdefinability.
- **Scope check (`CHARTER.md` L15):** Complete affirmative resolution (`YES`) of **Problem 8.5(1)** ($B(1) \hookrightarrow A$, spanning & non-spanning, $\ge 3$ and $\ge 2$ directed cycles) and **Problem 8.5(3)** ($A \hookrightarrow B(k)$ for every $k \ge 3$, spanning & non-spanning, plus $A(\ge 2)_n \hookrightarrow B(k)_n$ whenever $|A(\ge 2)_n| \le |B(k)_n|$). **Problem 8.5(2)** itself ($B(2) \leftrightarrow A$ direct 1-step bijection) is explicitly disclaimed as open. Not partial progress.

## 2. Independent Exact-Arithmetic Verification
- Script: `notes/check-1-verify.py` (written from scratch directly from `greu12jun00.pdf` §8 and `PROOF.md` without reading `verify.py`; strictly zero float and zero true division — pure `int` and `fractions.Fraction`).
- Command: `.venv/bin/python -B -W error -u targets/krajicek-scanlon-2000-ac0-cycles/notes/check-1-verify.py` → exit `0`, `PASS`.
- Coverage:
  - Lemma 1 bijections ($\mathrm{Foata}^{-1}, \mathrm{Foata}_1^{-1}, \mathrm{Foata}_1^{\mathrm{ns},-1}, \mathrm{Foata}_2^{-1}, \mathrm{Foata}_3^{-1}$) and exact $\mu_n$ / Lemma 2 bounds verified exhaustively over all $n!$ permutations for $n = 3, 4, 5, 6$.
  - Lemma 2 exact EGF bounds verified for $n = 1 \dots 25$ (incl. non-spanning $e^{x/2}(1-x)^{-1/2}$ majorant for $n = 8 \dots 25$ and exact $|A(\ge 3)_6|/6! = 2/9 > 1/5$), plus exact rational checks of $e < 68/25$, $(68/25)^4 < 55$, $(68/25)^3 < (50/11)^2$, $55/4096 < 1/50$, $(163/60)^3 > 20$, $(10/9)^{10} > 68/25$, $(20/19)^{20} > 68/25$, and threshold inequalities at $n_1 = 2^{40}$, $n_1^{\mathrm{ns}} = 2^{44}$, $n_3 = 2^{88}$.
  - Concrete 2-stage injections at $n = 5$ found and verified: Q1 ($|\mathcal{W}_5^{(1)}| = 12 \hookrightarrow A(\ge 3)_5$) and Q3 ($|A(\ge 3)_5| = 24 \hookrightarrow B(3)_5$).

## 3. Author Verifier & Packaging Check
- Top-level `PROOF.md` and `verify.py` are both present.
- `.venv/bin/python -B -W error -u targets/krajicek-scanlon-2000-ac0-cycles/verify.py` → exit `0`, `PASS` (`DIVS: []`, `KW: []`).

## 4. Key Points for Blind Auditor
- Line-by-line review found **0 defects** across Lemmas 1–6 and Theorems 1–2. Worth double-checking during blind audit: (a) Lemma 2(4) line 119 ($k \le \lfloor n/2 \rfloor \implies 2(n-k)+1 \ge n+1$); (b) Lemma 4 line 187 max composition length ($\le 5$ inside `GOOD_2`, $\le 6$ bound holds); (c) Lemma 6 line 232 independence of $(H, \gamma)$ from $\gamma_{1,s}$ and edge case $\mathrm{LRM}^+(H) = \emptyset$; and (d) `greu12jun00.pdf` p. 15 single-symbol $R$ vs. $(E_G, E_{H'})$ packing.
