# Blind Independent Audit — `clifford-stanley-ejc1820-conj6-1-2bottom-schur`

**Verdict:** `PASS` (Pass 1)
**Timestamp (UTC):** `2026-12-25T22:50:31Z`
**Auditor:** `audit-5` (strictly blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, compiled *E-JC* VoR PDF, OJS/Crossref/arXiv metadata, and web summary of Krishnamoorthy 2006 MIT SPUR; `notes/`, `watch/AUDIT_SHORTLIST.md`, and prior scout/gate board posts were not read)
**Target:** `targets/clifford-stanley-ejc1820-conj6-1-2bottom-schur/` (`owner: scout-2`, `status: candidate`)

---

## 1. Primary Source Verification

Verified directly against the compiled *Electronic Journal of Combinatorics* Version of Record PDF (downloaded from `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v11i1r67/pdf`, 16 pages, `159K`, SHA-256 `54556780bf5f3808d13f01bcc22db003dd56d5dc954eae229cdb3daeba276fe4`), the *E-JC* OJS landing page `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v11i1r67`, Crossref API (`10.37236/1820`), and arXiv `math/0311382v2`:

- **Citation & dates:** Peter Clifford and Richard P. Stanley, *"Bottom Schur Functions"*, *The Electronic Journal of Combinatorics* **11** (2004), `#R67`, 16 pp., `doi:10.37236/1820`, `arXiv:math/0311382v2`. PDF p. 1 records `Submitted: Nov 19, 2003; Accepted: Aug 27, 2004; Published: Sep 24, 2004`; OJS (`citation_date: 2004/09/24`, `DC.Date.created: 2004-09-24`) and Crossref (`issued: 2004-09-24`) agree. Exact match in `TARGET.md`.
- **License & zero paywalled journal extension:** *E-JC* is a peer-reviewed Diamond OA journal (pre-2018 author-retained copyright). Crossref title search confirms `10.37236/1820` is the sole published VoR with no paywalled journal extension.
- **Exact verbatim Conjecture 6.1 & definitions (PDF pp. 1–3, 6–12, 16):**
  - Section 6 (p. 12) Conjecture 6.1 quote in `TARGET.md` L24 matches the compiled VoR PDF verbatim.
  - Base field $\mathbb{Q}$ matches Theorem 4.3 (p. 10), Corollary 5.1 (p. 11), and Section 7 (p. 16).
  - Power-sum grading $\deg(p_i) = 1$, $\tilde{p}_i = p_i / i$, Durfee/Frobenius rank $\operatorname{rank}(\lambda)$, length $\ell(\lambda)$, $j$-bottom Schur function $\hat{s}^j_\lambda$, and cited results (`[CS04, Section 3, Lemma 3.2, Theorems 4.1, 4.2, 4.3, Corollary 5.1]`) all match the compiled VoR PDF exactly.

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

Every lemma, sign, identity, and boundary case ($n = 0, 1, 2$, $k = 1$, $r = 1$ and $r = k$, $\mu^{(r)}_{k+1} = \sigma^{(r)}_{k+1} = 0$, $V_2 = \{0\}$ at $n = 1$) was checked line by line:

1. **Spanning — Lemma 1 (Jacobi–Trudi truncation & Littlewood–Richardson):**
   - For $\operatorname{rank}(\lambda) = k$ and $\ell(\lambda) = k + t$ ($t \ge 2$), rows $1..k$ have all subscripts $\ge 1$, while rows $s \in \{k+1, \dots, \ell\}$ have strictly increasing $1$-positions $c_s = s - \lambda_s \in \{1, \dots, \ell - 1\}$ with $0$s to the left and $h_{\ge 1}$ to the right.
   - Power-sum degree $\le k + 1$ restricts Leibniz permutations to $\bigcup_{r=k+1}^\ell P_r$, where every pairwise (and higher) intersection equals $P_*$, giving exact inclusion–exclusion $\sum_r \mathbf{1}_{P_r} - (t - 1) \mathbf{1}_{P_*}$.
   - Cross-inversion parity for $P_r$: verified exact — the $\#\{s \in S_r : s < r\}$ parity shift from $\mathbf{1}_{\pi(r) < c_s} \equiv 1 + \mathbf{1}_{\pi(r) > c_s} \pmod 2$ cancels $\#\{s \in S_r : c_r > c_s\}$ identically because $c_s$ is strictly increasing, leaving $\varepsilon_r = \varepsilon_* (-1)^{k + 1 + \operatorname{pos}_r}$.
   - Skew shape $\mu^{(r)}/\sigma^{(r)}$ satisfies $\mu^{(r)}_i - \sigma^{(r)}_j - i + j = \lambda_{r_i} - r_i + d_j$, weakly decreasing partitions, size $n$, $\ell(\mu^{(r)}) \le k + 1$ (with the $\mu^{(r)}_{k+1} = \sigma^{(r)}_{k+1} = 0$ case handled cleanly), and contains the $k \times k$ square $\{1,\dots,k\} \times \{\sigma^{(r)}_1 + 1, \dots, \sigma^{(r)}_1 + k\}$ since $\mu^{(r)}_k - \sigma^{(r)}_1 = \lambda_k + d_1 - 1 \ge k$.
   - Lattice-permutation induction on reverse reading words (top row down, right-to-left) forces row $i$ entries $\le i$; strict column increase inside the $k \times k$ square forces all $k$ boxes in row $k$ of the square to be labeled $k$, hence $\operatorname{rank}(\nu) \ge k$. Combined with $\ell(\nu) \le \ell(\alpha) \le k + 1$, every constituent yields $\hat{s}^2_\nu \in B_k$ (rank $k$) or $\hat{s}_\nu \in S_{k+1}$ (rank $k+1$). Airtight.

2. **Spanning — Lemma 2 (Conjugation & downward induction):**
   - For $\tau \in \mathcal{C}_{n,k}^{(0)}$, $\operatorname{rank}(\tau') = k$ and $\chi^{\tau'}(\nu) = (-1)^{n-\ell(\nu)}\chi^\tau(\nu)$ yield $\hat{s}^2_\tau + (-1)^{n-k}\hat{s}^2_{\tau'} = 2\hat{s}_\tau$, hence $\hat{s}_\tau \in A_k$ (over $\mathbb{Q}$) and $S_k \subseteq A_k \subseteq B_k + S_{k+1}$. Downward induction from $\lfloor\sqrt{n}\rfloor$ to $1$ gives $U_n = \sum_k B_k$. Airtight.

3. **Linear Independence — Lemma 3 (Pieri difference):**
   - Cofactor expansion of $JT_\lambda$ along row $k + 1$ (signs $(-1)^{k+1+c} = (-1)^r$ and $(-1)^{k+1+c+s} = (-1)^{r-s}$), skew identification $\det(M_c) = s_{(\beta+(1^k))/(1^{k-r})}$, and dual Pieri rule $\langle s_\mu, e_{k-r} s_\tau \rangle$ give $\det(M_c) = \sum_{\tau \in \mathcal{V}(\beta, r)} s_\tau$ with $\mathcal{V}(\beta, r) \subseteq \mathcal{C}_{n,k}^{(0)}$. Truncating to degree $\le k + 1$ cancels $V_k$ identically and yields $w_\lambda \in V_{k+1}$ via Eq. (3). Airtight.

4. **Linear Independence — Lemma 4 ($\psi_k$, $\Phi_k$, and Vandermonde independence):**
   - Lemma 4(1): For $\tau \in \mathcal{C}_{n,k+1}^{(0)}$, $\tau_i - i \ge 0$ gives polynomial matrices $P$ ($(k+1) \times k$) and $Q$ ($k \times (k+1)$) with $\psi_k(\hat{s}_\tau) = \det(PQ) = 0$ identically, so $\Phi_k(S_{k+1}) = \{0\}$.
   - Lemma 4(2): Matrix factorization $A \cdot \operatorname{diag}(c_1, \dots, c_k) \cdot B^{(c+s)}$, extraction of $[c_1^2 c_2 \cdots c_k]$ selecting $v = 1$, bialternant identities $\det(A) = \Delta\, s_{\beta - (k^k)}$ and $\det(B^{(k+1-m)}) = (-1)^{\binom{k}{2}} t_1 \cdots t_k \Delta\, e_m(t_1, \dots, t_k)$, and the exact telescoping sum $\sum_{m=0}^{r-1} (-1)^m t_1^{r-m}(e'_m + t_1 e'_{m-1}) = (-1)^{r-1} t_1 e'_{r-1}$ yield Eq. (4) (including $k = 1$, $r = 1$).
   - Lemma 4(3): Dividing out $t_1^2 t_2 \cdots t_k \Delta^2$ in $\mathbb{Q}[t_1, \dots, t_k]$, expanding $e_m(t_2, \dots, t_k) = \sum_{j=0}^m (-1)^j t_1^j e_{m-j}(t_1, \dots, t_k)$, symmetrizing via $t_1 \leftrightarrow t_u$, inverting the $k \times k$ Vandermonde matrix $(t_u^j)$, downward induction on $j = k-1, \dots, 0$ ($e_0 = 1$), and linear independence of $\{s_\gamma(t_1, \dots, t_k) : \ell(\gamma) \le k\}$ give $b_{(\beta, r)} = 0$. Airtight.

5. **Main Theorem (Section 4) & Worked Examples (Section 5):**
   - Unitriangular block replacement on each rank $k$, upward induction on $k = 1, \dots, \lfloor\sqrt{n}\rfloor$ using `[CS04, Theorem 4.3]` on $V_k$ and Lemma 4(1)+(3) on $V_{k+1}$, and all boundary/worked cases ($n = 0, 1, 2, 4$) verified exact. Airtight.

---

## 3. Computational & Packaging Verification

1. **Author's `verify.py`:**
   - Command: `.venv/bin/python -B -W error -u targets/clifford-stanley-ejc1820-conj6-1-2bottom-schur/verify.py`
   - Result: Exit `0` (`0.05s`, `AST_SELF_AUDIT=PASS`, `LEMMA1_OK minors_n1_12=675 exact_identities_n1_8=32`, `LEMMA2_CONJUGATION_OK cases_n1_11=35`, `STEP2A_PIERI_W_OK cases_n2_10=31`, `STEP2B_PHI_K_OK annihilated_S=16 exact_formulas_k1_4=28`, `BASIS_DIM_CHECK_OK n=1..14 dim_n14=32`, `0` `__pycache__`).
   - External AST check (`/tmp/audit_clifford.py`): `EXT_AST_OK imports=['ast', 'pathlib']`, zero `float`/`complex`/`Decimal`/`Fraction`/`ast.Div`/`ast.FloorDiv`/`ast.Pow`/`eval`/`exec`/`compile`/`__import__`/`pow`/`divmod` and zero banned math imports. Pure exact-integer `%` appears only at lines `73, 77, 78, 84, 166, 721, 726, 728` (modular arithmetic in `int_pow_mod`, `inv_mod`, `gcd_int`, `rank_mod_p_sparse`).
2. **Independent Zero-Shared-Code Clean-Room Verifier (`/tmp/audit_clifford.py`, `0.05s`):**
   - Independent Young-diagram border-strip Murnaghan–Nakayama character engine + **exact over-$\mathbb{Q}$** (rational Gaussian elimination, zero modular assumption) basis verification for all `n = 0..10` (`EXACT_Q_BASIS_OK n=0..10`).
   - Verified Lemma 4(3) expansion $e_m(t_2, \dots, t_k) = \sum_{j=0}^m (-1)^j t_1^j e_{m-j}(t_1, \dots, t_k)$ for `k = 1..5`.
   - Verified full polynomial annihilation $\psi_k(\hat{s}_\tau) = 0$ in $2k$ variables (`k = 1, n = 4..6`; `k = 2, n = 9`).
   - End-to-end verification of Formula (4) directly from Murnaghan–Nakayama $\hat{s}^2_\lambda \to w_\lambda \to \Phi_k(w_\lambda)$ across `17` cases (`k = 1, 2, 3`).
3. **Packaging & Hygiene:**
   - `tools/gen_index.parse_target_md` parses `TARGET.md` cleanly (`status: candidate`, `owner: scout-2`, `contested: False`, `identifiers: ['doi:10.37236/1820', 'arxiv:math/0311382']`).
   - Balanced `$`/`$$` in `TARGET.md` and `PROOF.md`; zero `## Literature Check`, no `CONTESTED.md`, zero telemetry/agent/gate/rate-limit/absolute-path/raw-TeX leaks; `0` `__pycache__`.

---

## 4. Non-Blocking Notes for Gate 3 & Gate 5

1. **Scholarly attribution (Raju Krishnamoorthy, MIT SPUR 2006):** Public MIT SPUR records indicate that Raju Krishnamoorthy (*"2-Bottom Schur Functions"*, MIT SPUR 2006) proved the **spanning** half of Conjecture 6.1 while leaving **linear independence** open. Neither `TARGET.md` nor `PROOF.md` currently cites Krishnamoorthy (2006). Gate 3 (`watch-4`) should fetch and inspect the 2006 MIT SPUR PDF directly to confirm its exact scope/method and bibliographic details, and Gate 5 / `RESULTS.md` (and optionally `TARGET.md`) should credit Krishnamoorthy (2006) for prior partial progress on spanning while noting that full resolution (linear independence + self-contained basis proof) is established here.
2. **Minor docstring note in `verify.py` L16–17:** The header comment mentions `"plus exact Z-scaled check n=1..8"` under item 6, whereas `verify_bases_small()` checks mod-`p` (`p = 1000000007`) rank for `n = 1..14` (exact $\mathbb{Z}$-scaled identities are checked in `verify_lemma1` for `n = 1..8`; `PROOF.md` §6 describes `verify.py` accurately, and `/tmp/audit_clifford.py` independently confirmed exact over-$\mathbb{Q}$ rank for `n = 0..10`).

---

## 5. Verdict & Handoff

**`PASS` (Pass 1).** Ready for independent Gate 3 novelty audit by `watch-4` (`watch-3` excluded).
