# Independent Gate 1 + Gate 2 Verification Receipt (`check-1`)

**Target:** `targets/thomas-2009-circumscription-affine/`
**Primary Sources:**
- `tools/.arxiv_cache/eprint/1009.1990/nml_survey.tex` (L778–790, L807–808, L913–939)
- `tools/.arxiv_cache/eprint/1006.4923/abduction.tex` (L1613)
- `tools/.arxiv_cache/eprint/2603.05055/main.tex` (L2316–2320)
**Checker:** `check-1`
**Verdict:** **PASS** (Gate 1 verbatim fidelity + Gate 2 line-by-line mathematical proof audit + independent from-scratch verifier + existing `verify.py` + AST hygiene all pass with `0` blocking defects)

---

## 1. Gate 1 — Statement & Definition Fidelity

- **Definitions (`nml_survey.tex` L778–790, L807–808 vs `TARGET.md` L17–20):** Exact match for $\leq_{(P,Z)}$ ($\sigma \cap P \subseteq \sigma' \cap P$ and $\sigma \cap Q = \sigma' \cap Q$) and circumscriptive inference $\Gamma \models_{(P,Z)} \varphi$ (whether $\varphi$ holds in every $\leq_{(P,Z)}$-minimal model of $\Gamma$).
- **Open Question (`nml_survey.tex` L933–939 vs `TARGET.md` L22–23):** Verbatim match: for arbitrary $B$-formula queries $\varphi \in \mathcal{L}(B)$, the complexity for $\mathrm{L}_2 \subseteq [B] \subseteq \mathrm{L}$ was only known to be $\oplus\mathrm{L}$-hard and in $\mathrm{coNP}$ (confirmed still open in `1006.4923/abduction.tex` L1613 and March 2026 `2603.05055/main.tex` L2316–2320).
- **Resolution scope (`PROOF.md` L7):** Proves $\mathrm{CIRC\text{-}INF}(B, B\text{-formula}) \in \mathrm{P}$ for every finite basis $B$ with $\mathrm{L}_2 \subseteq [B] \subseteq \mathrm{L}$ (i.e., $[B] \in \{\mathrm{L}_2, \mathrm{L}_0, \mathrm{L}_3, \mathrm{L}\}$).

---

## 2. Gate 2 — Line-by-Line Mathematical Audit of `PROOF.md`

- **Step 1 (`L23–28`):** Every connective $g \in B \subseteq \mathrm{L}$ is affine over $\mathbb{F}_2$, so $\Gamma$ compiles to $Ax = b$ and $\varphi$ to $c^T x = d$, with counterexamples characterized by $x \in V' = \{x : Ax = b, c^T x = d \oplus 1\}$ being $(P, Z)$-minimal in $\mathrm{Sol}(Ax = b)$. Handles $\Gamma = \emptyset$, unsatisfiable $\Gamma$, and constant $\varphi \in \{\bot, \top\}$.
- **Step 2 / Lemma 1 (`L30–35`):** $y <_{(P,Z)} x$ inside $\mathrm{Sol}(Ax=b)$ holds iff $y = x \oplus \tilde{w}$ with $\tilde{w} \in K_Q = \{w \in \ker(A) : \pi_Q(w) = 0\}$ and $0 \neq \pi_P(\tilde{w}) \subseteq \mathrm{supp}(\pi_P(x))$. Equivalently, $S = P \setminus \mathrm{supp}(\pi_P(x))$ restricts $W = \pi_P(K_Q)$ injectively, i.e., $S$ contains a column basis $I$ of $G_W$ ($|I| = k = \dim W$). Sound including $k = 0$ and $m = 0$.
- **Step 3 (`L37–43`):**
  1. $V' = \emptyset \implies \Gamma \models_{(P,Z)} \varphi$ (`True`).
  2. $m = |P| = 0$ ($V' \neq \emptyset$) $\implies$ every model is $(P,Z)$-minimal $\implies$ `False`.
  3. $K_P \not\subseteq \ker(c)$: any $(P,Z)$-minimal model $x \in \mathrm{Sol}(Ax=b)$ (e.g., minimizing $|\pi_P(x)|$) either lies in $V'$ or flips via $w^* \in K_P \setminus \ker(c)$ without changing $\pi_P(x)$ (hence preserving $(P,Z)$-minimality by Lemma 1) into $V'$ $\implies$ `False`.
  4. $K_P \subseteq \ker(c) \implies \pi_P(V') = u_0 + L'$ with $L' = \pi_P(K \cap \ker(c))$.
  5. $W \subseteq L' \implies$ a minimal-Hamming-weight element $p \in u_0 + W \subseteq \pi_P(V')$ avoids $W \setminus \{0\}$ and lifts into $V'$ $\implies$ `False`.
- **Step 4 / Lemma 2 (`L45–59`):** When $V' \neq \emptyset$, $K_P \subseteq \ker(c)$, and $W \not\subseteq L'$, $\dim(L_P / L') = 1$ gives $W' = W \cap L'$ of dimension $k - 1$ ($k \ge 1$) and $W = W' \oplus \mathrm{span}(w_0)$, $L' = W' \oplus T$. On every $k$-subset $I$ with $\det(A_0[:, I]) = 1$, $H_I = W'|_I$ is a hyperplane in $\mathbb{F}_2^I$ with normal $n_I$ satisfying $n_I(w_0|_I) = 1$, so:
  - $T|_I \not\subseteq H_I \iff \exists j \in \{1,\dots,r\}$ with $\det(B_j[:, I]) = 1$ (making $H_I + T|_I = \mathbb{F}_2^I \ni u_0|_I$);
  - otherwise $u_0|_I \in H_I \iff n_I(u_0|_I) = 0 \iff \det(B_0[:, I]) = 1 \oplus n_I(u_0|_I) = 1$.
  Note: even if $w_0 \oplus u_0 \in W'$ so $\mathrm{rank}(B_0) = k - 1 < k$, `PROOF.md` L59 accurately observes that $M(B_j)$ has rank $\le k$, so a common independent set $I$ of size $k$ in $(M(A_0), M(B_j))$ exists iff $\det(A_0[:, I]) = \det(B_j[:, I]) = 1$ (checked cleanly including $k=1$, $r=0$, and $\mathrm{rank}(B_0)=k-1$).
- **Step 5 (`L61–62`):** Clearly deterministic polynomial time. (Minor non-blocking notation note: in `L62`, total runtime is $O(|\Gamma| + |\varphi| + sn^2 + n^5)$ if counting $|\Gamma|+|\varphi|$ AST parsing and $m \le n$ Edmonds matroid-intersection passes each up to $k \le n$ augmentations of $O(m k^2 + m^2)$ bit operations, or $O(|\Gamma|+|\varphi|+sn^2+n^4)$ with incremental rank updates — clearly poly-time in input size.)

---

## 3. Verification Runs & AST Hygiene

1. **Independent from-scratch verifier (written before reading `verify.py`):** [`notes/indep_check_check-1.py`](file:///Users/kolinhuang/Documents/open-math/targets/thomas-2009-circumscription-affine/notes/indep_check_check-1.py)
   - Command: `.venv/bin/python -u targets/thomas-2009-circumscription-affine/notes/indep_check_check-1.py`
   - Result: Exit `0`, `ALL CHECKS PASSED`:
     - `[1/3]` Handcrafted edge cases (`Gamma=[]`, unsat `Gamma`, `P=[]`, `k=1, r=0, rank(B_0)=k-1`, `k=2`) passed.
     - `[2/3]` Exhaustive $2^n$ brute-force cross-check passed on `950` instances (`n=2..5`, all 4 clones `L2/L0/L3/L`, `True=354, False=596`), with every `False` instance constructively extracting a verified $(P,Z)$-minimal counterexample witness.
     - `[3/3]` Direct Lemma 2 algebraic equivalence across `357` $(W, L', u_0)$ subspace triples (`m=4..6`).
2. **Existing verifier:** [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/thomas-2009-circumscription-affine/verify.py)
   - Command: `.venv/bin/python -u targets/thomas-2009-circumscription-affine/verify.py`
   - Result: Exit `0`, Suites 0–3 `PASS` (`600` clone-$B$ trees, `900` exhaustive all-partition instances, `5,000` stress instances with verified $(P,Z)$-minimal witnesses).
3. **AST hygiene audit (both files):**
   - `verify.py`: `lines=568 floats=[] divs=[] float_calls=[] random=[]`
   - `notes/indep_check_check-1.py`: `lines=626 floats=[] divs=[] float_calls=[] random=[]`
