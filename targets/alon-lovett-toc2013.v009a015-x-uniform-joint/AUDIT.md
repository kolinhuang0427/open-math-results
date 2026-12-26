# Independent Blind Adversarial Audit (Pass 1)

- **Target:** `targets/alon-lovett-toc2013.v009a015-x-uniform-joint/`
- **Auditor:** `audit-3` (Pro / `auto`, strictly blind: inspected ONLY `TARGET.md`, `PROOF.md`, `verify.py`, and the canonical *Theory of Computing* VoR; did NOT read `notes/` or prior board posts; did NOT modify `TARGET.md`, `PROOF.md`, or `verify.py`)
- **Audit Window (UTC):** `2026-12-26T11:59:22Z` – `2026-12-26T12:01:12Z`
- **Verdict:** **`PASS`** (0 blocking defects; 4 minor non-blocking editorial/precision notes)

---

## 1. Primary-Source VoR Verification

Fetched directly from the canonical publisher (*Theory of Computing*, `doi:10.4086/toc.2013.v009a015`):

- **Landing page:** `https://theoryofcomputing.org/articles/v009a015/` — HTTP `200 OK`, **0 errata / corrigenda / addenda** listed.
- **Canonical VoR PDF:** `https://theoryofcomputing.org/articles/v009a015/v009a015.pdf` — HTTP `200 OK`, `279,249` bytes, `19` pages (printed pp. `559–577`; Received August 19, 2012; Revised January 14, 2013; Published May 30, 2013; prelim. RANDOM'12), SHA-256 `b189314524623df6b261fa5090d5dcbe9e4cde44dced92b972cdf18b0918ed79` (**exact match** with `TARGET.md:11,21`), license `CC BY` printed on PDF p. 1.
- **Exact quote & visual check (PDF pp. 1–8 and 15–17 = printed pp. 559–566 and 573–575):**
  - Section 6 (*Summary and open problems*, printed p. 574 = PDF p. 16): `TARGET.md:23` matches verbatim character-for-character (including `"a X-uniform"` and `"i. e.,"`).
  - **Definitions & factor-of-2 check (§1.1 p. 564, §2 pp. 565–566):**
    - Printed p. 565 (PDF p. 7) explicitly defines statistical / total variation distance as the **$\ell_1$ norm without a $1/2$ factor**: $\mathrm{dist}(\mu, \mu') = \sum_x |\mu(x) - \mu'(x)|$. Matches `TARGET.md:25,33` and `PROOF.md:14,27,65` verbatim.
    - $X$-uniformity, $\varepsilon$-almost $X$-uniformity, Theorem 1.4 ($\mathrm{dist}(\mu, \mu') \le 3\varepsilon |X|^4$), Theorem 1.6 ($\varepsilon$-almost $(X \times X)$-uniform with $\varepsilon < 0.5|X|^{-7}$ supports an $X$-uniform $\mu''$), and Facts 2.3–2.5 (Maschke's theorem, Schur's lemma) match `TARGET.md` and `PROOF.md` accurately.

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

Audited line-by-line (`PROOF.md:1–120`):

1. **Maschke Decomposition & Trivial Case (`PROOF.md:27–38`):**
   - For finite nonempty $X$, $R_X(g)$ fixes $\mathbf{1}_X \neq 0$, so $e_0 \ge 1$ and $\sum_{i=1}^t d_i \le \sum_{i=1}^t e_i d_i = |X| - e_0 \le |X| - 1 < |X|$ (hence $d_i < |X|$ for all $i$). When $t = 0$, $R_X(g) = I_{|X|}$ for all $g \in G$ and $\mu' = \mu$ is trivially $X$-uniform. Exact.
2. **Step 1 — Primal–Dual LP Formulation (`PROOF.md:40–68`):**
   - Primal maximizes $t$ subject to $0 \le \nu(g) \le \mu(g)$, $\sum_g \nu(g) = t$, and $\sum_g \nu(g)(R_X(g)_{x,y} - p_{x,y}) = 0$ ($\forall x, y \in X$). Finite-dimensional, feasible at $(0, 0)$, bounded above by $1 \implies$ attains $t^* \in [0, 1]$ at $(t^*, \nu^*)$.
   - Strong LP duality yields $t^* = \min_{L \in V_X^0} \mathbb{E}_{g \sim \mu}[(1 + L(g))_+]$ (verified both directly via unrestricted $t \in \mathbb{R} \Rightarrow s = 1$ and with redundant $t \ge 0 \Rightarrow s \ge 1$ rescaled by $L/s$; see Minor Note 1).
   - For $t^* > 0$, $\mu' := \nu^*/t^*$ is a genuine probability distribution ($\mu' \ge 0$, $\sum \mu' = 1$), $X$-uniform ($\sum \mu'(g) R_X(g)_{x,y} = p_{x,y}$), satisfies $t^* \mu' = \nu^* \le \mu$ (hence $\operatorname{supp}(\mu') \subseteq \operatorname{supp}(\mu)$), and satisfies $\mathrm{dist}(\mu, \mu') = \sum_g |(\mu - \nu^*) - (\mu' - \nu^*)| \le \sum_g (\mu - \nu^*) + \sum_g (\mu' - \nu^*) = 2(1 - t^*)$ (since $\mu - \nu^* \ge 0$ and $\mu' - \nu^* = (1 - t^*)\mu' \ge 0$ each sum to $1 - t^*$). Exact.
3. **Step 2 — Sharpened Sup-Norm and Moment Bounds (`PROOF.md:70–96`):**
   - For nonzero real $L_0 \in V_X^0$ with $\mathbb{E}_G[L_0^2] = 1$: since $\mathbb{E}_G[L_0] = 0$ and $\mathbb{E}_G[R_i(g)_{j,k}] = 0$ by Schur's lemma, $L_0(g) = \sum_{i=1}^t \sum_{j,k \in [d_i]} \lambda_{i,j,k} R_i(g)_{j,k}$ with $\sum_{i,j,k} |\lambda_{i,j,k}|^2 / d_i = 1$ (Eq. (1)).
   - **Sup-norm (`PROOF.md:80–83`):** Unitarity gives $|R_i(g)_{j,k}| \le 1$; Cauchy–Schwarz and (1) give $|L_0(g)| \le (\sum_{i=1}^t d_i^3)^{1/2} \le (\sum_{i=1}^t d_i)^{3/2} < |X|^{1.5}$. Exact.
   - **Frobenius decomposition (`PROOF.md:85–90`):** $M := R_{X \times X}(\mu - U_G)$ has $|X|^4$ entries of magnitude $\le \varepsilon$, so $\|M\|_{\mathrm{Fr}}^2 \le \varepsilon^2 |X|^4$. Since $R_X(g)$ is real and $U$ is unitary, $U \otimes \overline{U}$ is unitary (with $\overline{U}^{-1} = \overline{U^{-1}}$) and block-diagonalizes $R_X \otimes \overline{R_X}$ into $e_0^2 \mathbf{1} \oplus \bigoplus_i e_0 e_i (R_i \oplus \overline{R_i}) \oplus \bigoplus_{i,i'} e_i e_{i'} (R_i \otimes \overline{R_{i'}})$. Using $\mathbf{1}(\mu - U_G) = 0$, $R_i(U_G) = \overline{R_i}(U_G) = 0$, real-valuedness of $\mu$ ($\|\overline{R_i}(\mu)\|_{\mathrm{Fr}} = \|R_i(\mu)\|_{\mathrm{Fr}}$), and $e_0, e_i \ge 1$ yields Eq. (2) and both inequalities of Eq. (3): $2\sum_i \|R_i(\mu)\|_{\mathrm{Fr}}^2 \le \varepsilon^2 |X|^4$ and $\sum_{i,i'} \|E^{(i,i')}\|_{\mathrm{Fr}}^2 \le \varepsilon^2 |X|^4$. Works identically for both abelian and non-abelian finite groups and arbitrary multiplicities $e_0, e_i \ge 1$. Exact.
   - **First moment (`PROOF.md:92–93`):** Cauchy–Schwarz with (1), $d_i < |X|$, and (3) yields $|\mathbb{E}_\mu[L_0]| \le (|X| \cdot \varepsilon^2 |X|^4 / 2)^{1/2} = \frac{1}{\sqrt{2}}\varepsilon |X|^{2.5} \le \varepsilon |X|^{2.5}$. Exact.
   - **Second moment (`PROOF.md:95–96`):** Writing $L_0(g)^2 = L_0(g)\overline{L_0(g)}$ and subtracting $\mathbb{E}_G[L_0^2] = 1$, Cauchy–Schwarz with $(\sum |\lambda_{i,j,k}|^2 / d_i)^2 = 1$, $d_i d_{i'} < |X|^2$, and (3) yields $|\mathbb{E}_\mu[L_0^2] - 1| \le (|X|^2 \cdot \varepsilon^2 |X|^4)^{1/2} = \varepsilon |X|^3$. Exact.
4. **Step 3 — Two-Case Lower Bound (`PROOF.md:98–109`):**
   - For $0 \le \varepsilon < \frac{1}{2}|X|^{-4}$ and $\sigma > 0$:
     - Case 1 ($0 < \sigma \le 2|X|^{1.5}$): $(1 + u)_+ \ge 1 + u$ gives $\mathbb{E}_\mu[(1 + \sigma L_0)_+] \ge 1 - \sigma \varepsilon |X|^{2.5} \ge 1 - 2\varepsilon |X|^4$.
     - Case 2 ($\sigma > 2|X|^{1.5}$): $(1 + u)_+ \ge u_+ = (|u| + u)/2$ and $|L_0| \ge L_0^2 / |X|^{1.5}$ give $\mathbb{E}_\mu[(L_0)_+] \ge \frac{1 - \varepsilon |X|^3 - \varepsilon |X|^4}{2|X|^{1.5}} \ge \frac{1 - 2\varepsilon |X|^4}{2|X|^{1.5}} > 0$; multiplying by $\sigma > 2|X|^{1.5}$ gives $\mathbb{E}_\mu[(1 + \sigma L_0)_+] > 1 - 2\varepsilon |X|^4$.
   - Hence $t^* \ge 1 - 2\varepsilon |X|^4 > 0$, $(1 - 2\varepsilon |X|^4)\mu' \le \mu$, $\operatorname{supp}(\mu') \subseteq \operatorname{supp}(\mu)$, and $\mathrm{dist}(\mu, \mu') \le 2(1 - t^*) \le 4\varepsilon |X|^4$. Exact.
5. **Permutation Corollary & Almost $X$-Uniform Remark (`PROOF.md:113–120`):**
   - Both Corollary (1) and (2) (summing over $(n - r)_{2k - r} \le n^{2k - 1}$ extra coordinates for $r$ distinct elements in $(x_1, x_2)$ when $2k \le n$) and the $\mathbb{F}_2^n$ Hamming-weight $\frac{n}{2} + 1$ counterexample remark are completely rigorous.

---

## 3. Verification Script, AST Audit, and Clean-Room Checks

### 3.1 `verify.py` Execution & External AST Inventory
- **Command:** `.venv/bin/python -B -W error -u targets/alon-lovett-toc2013.v009a015-x-uniform-joint/verify.py`
- **Exit code:** `0`
- **Verbatim stdout:**
  ```text
  OK: all exact pure-integer checks passed
  ```
- **External AST inventory (`verify.py`, `380` lines):**
  - `AST_NODES = 3205`
  - `IMPORTS = []` (**zero imports**)
  - `BINOPS = [('Add', 21), ('Mult', 97), ('Sub', 27)]`
  - `AUGOPS = [('Add', 6)]`
  - `UNOPS = [('USub', 15)]`
  - `CONSTS = [('int', 324), ('str', 15)]`
  - `BANNED_OPS = []`, `BANNED_NAMES = []`, `DISCLOSED_OPS = []` (strictly pure-integer `+`, `-`, `*`).

### 3.2 Independent Zero-Shared-Code Clean-Room `Fraction` LP Verification
Implemented an independent two-phase exact rational simplex solver (`fractions.Fraction`, zero floats, zero shared code with `verify.py`) solving BOTH primal and dual LPs directly on three nontrivial group actions beyond `verify.py`:
1. **Non-abelian $D_4$ ($|G| = 8$) acting on $X = [4]$:** exact strong duality $t^*_{\mathrm{primal}} = t^*_{\mathrm{dual}} = 499/500$, $\mathrm{dist}(\mu, \mu') = 4497/1996000 \le 2(1 - t^*) \le 4\varepsilon |X|^4$.
2. **Higher-multiplicity reducible action $S_3$ acting on $X = [3] \sqcup [3]$ ($e_0 = 2, e_1 = 2, |X| = 6$):** exact strong duality $t^* = 39991/40000$, $\mathrm{dist} = 13997/79982000$.
3. **Sparse support-hole test $S_4$ ($|G| = 24$) acting on $X = [4]$ with a perturbed $A_4$-supported $\mu$ (12 zero-probability entries, $\varepsilon = 1/10000 < 1/512$):** exact strong duality $t^* = 2499/2500$, $\mu'$ strictly supported inside $A_4$ ($\operatorname{supp}(\mu') \subseteq \operatorname{supp}(\mu)$), $\mathrm{dist} = 3/10000 \le 2(1 - t^*) = 2/2500 \le 4\varepsilon |X|^4$.
- **Verbatim clean-room stdout:**
  ```text
  CR_ALON_LOVETT_LP=PASS D4_t=499/500_dist=4497/1996000_dimV=5 S3dbl_t=39991/40000_dist=13997/79982000_dimV=4 S4sparse_t=2499/2500_dist=3/10000_eps=1/10000_dimV=9
  ```

### 3.3 Metadata, Hygiene, Siblings, and Cleanliness
- `tools/gen_index.parse_target_md`: parses cleanly (`slug: alon-lovett-toc2013.v009a015-x-uniform-joint`, non-empty flat `source: Noga Alon and Shachar Lovett, Almost k-Wise vs. k-Wise Independent Permutations, and Uniformity for General Group Actions, Theory of Computing, Vol. 9, Article 15, pp. 559-577 (published May 30, 2013; doi:10.4086/toc.2013.v009a015; CC BY 3.0)`, `status: candidate`, `owner: scout-2`, `updated: 2026-12-26T08:20:32Z`, `identifiers: ['doi:10.4086/toc.2013.v009a015', 'precursor:10.1007/978-3-642-32512-0_30']`, `contested: False`).
- **Siblings:** `0` sibling targets across all `targets/*/TARGET.md` (`chen-1605.00619-almost-kwise-szk-bpppath` is an unrelated 2016 BQP oracle-separation paper).
- **Hygiene & leaks:**
  - `TARGET.md` (`67` L, `7,086` B): `dd=0` (even), `sd=218` (even), `leaks=[]`, `## Scope and Non-Claims` (`TARGET.md:44–50`) explicitly states not externally peer-reviewed and not formalized in Lean 4 (`TARGET.md:50`).
  - `PROOF.md` (`120` L, `15,333` B): `dd=42` (even), `sd=522` (even), `leaks=[]`.
- **Scratch & cache hygiene:** All `/tmp/al_*` scratch files created during this audit deleted; `0` `__pycache__` / `.pyc` files; `TARGET.md`, `PROOF.md`, and `verify.py` untouched.

---

## 4. Blocking Defects & Minor Non-Blocking Notes

- **Blocking Defects:** **None.**
- **Minor Non-Blocking Notes (editorial / precision only):**
  1. **Primal sign of $t$ vs. dual $s \ge 1$ (`PROOF.md:45–59`):** Because the primal declares $t \in \mathbb{R}$ without an explicit $t \ge 0$ constraint (though $\nu \ge 0$ already enforces $t = \sum_g \nu(g) \ge 0$), the unrestricted-variable dual constraint on $t$ is strictly $s = 1$ rather than $s \ge 1$ (adding the redundant primal constraint $t \ge 0$ gives $s \ge 1$). Either way, strong duality yields the exact same formula $t^* = \min_{L \in V_X^0} \mathbb{E}_\mu[(1 + L)_+]$.
  2. **Sharper exponent in Permutation Corollary Part 2 (`PROOF.md:20,115`):** Because $x_1 \in [n]_k$ already contains $k$ distinct elements, $r \ge k$ (not just $r \ge 1$), so $(n - r)_{2k - r} \le (n - k)_k \le n^k$, giving an even sharper error $n^k \varepsilon$ and distance $4\varepsilon n^{5k} \le 4\varepsilon n^{6k - 1}$ for all $k \ge 1$. The stated $4\varepsilon n^{6k - 1}$ bound is 100% valid.
  3. **Peer-review / Lean-4 disclaimer placement (`TARGET.md:50` vs. `PROOF.md`):** Explicitly present in `TARGET.md:50` (`## Scope and Non-Claims`), not repeated inside `PROOF.md` itself.
  4. **Frontmatter `title:` vs. `parse_target_md`:** Standard YAML-frontmatter behavior of `gen_index.py` returns `title: ''` while cleanly extracting `source`, `status`, `owner`, `updated`, and `identifiers`.
