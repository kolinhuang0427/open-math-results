# Adversarial Audit Report (Pass 2) — `targets/erdelyi-1211.2627-cand-part-sp`

- **Auditor:** `audit-3` (blind Pro audit)
- **Target:** `targets/erdelyi-1211.2627-cand-part-sp/`
- **Primary Source (compiled VoR PDF checked):** Gábor Erdélyi, Martin Lackner, Andreas Pfandler, *Computational Aspects of Nearly Single-Peaked Electorates*, *Journal of Artificial Intelligence Research (JAIR)* **58** (2017) 297–337, `doi:10.1613/jair.5210`, canonical VoR URL `https://jair.org/index.php/jair/article/view/11045` (direct PDF `https://jair.org/index.php/jair/article/download/11045/26219`, 41 pp., diamond OA; printed copyright on p. 297: `©2017 AI Access Foundation. All rights reserved.`). No later journal version exists (JAIR 58 is the final journal VoR extending AAAI 2013 / COMSOC 2012).
- **Verdict:** **`PASS`** (Pass 2 — all Pass-1 mathematical/notation, VoR metadata, and publication-hygiene fixes verified directly against patched files, re-executed verifier, independent clean-room verification, and strict external AST/hygiene checks).

---

## 1. Primary-Source Verification (Compiled JAIR 58 VoR PDF)

Downloaded and inspected the compiled published JAIR Vol. 58 (2017) VoR PDF (all 41 pages, plus high-resolution page images of pp. 297, 300, 305, 307, 330, 331):

| Item | Compiled JAIR 58 VoR Location | Exact Verified Content |
|---|---|---|
| Single-peaked vote & profile | **Definition 2.1**, Sec. 2, p. 300 | Axis $A$ total order denoted $>$; vote $\succ$ with top-ranked $c$ is single-peaked w.r.t. $A$ iff for any $x,y \in C$, ($x > y > c$ or $c > y > x$) $\implies c \succ y \succ x$. Profile restriction $\mathcal{P}[C']$ and axis restriction $A[C']$ defined immediately below on p. 300. |
| $k$-Candidate Partition | **Definition 3.9**, Sec. 3, p. 305 | Partition $C_1, \ldots, C_{k+1}$ of $C$; $\mathcal{P}$ is $k$-candidate partition single-peaked w.r.t. $A$ and $C_1, \ldots, C_{k+1}$ iff $\mathcal{P}[C_1], \ldots, \mathcal{P}[C_{k+1}]$ are single-peaked w.r.t. $A$ (i.e., $A[C_i]$). $\mathit{CP}(\mathcal{P})$ is the smallest such $k$. Example 1 (continued) on p. 305 uses $C_1 = \{a,e\}$, $C_2 = \{b,c,d\}$ for $\mathit{CP}(\mathcal{P})=1$. |
| Decision problems | **Decision Problems**, Sec. 3, p. 307 | *X Single-Peaked Consistency*: Given election $E = (C, \mathcal{P})$ and positive integer $k$; Question: Is $\mathcal{P}$ $k$-X single-peaked consistent? *X Single-Peaked Evaluation*: additionally given axis $A$ (with **Footnote 2** on p. 307 writing $C_1, \ldots, C_k$ as a minor off-by-1 typo, whereas Definition 3.9, Example 1, and Proposition 6.22 use $C_1, \ldots, C_{k+1}$). |
| Axis rigidity lemma | **Lemma 4.1**, Sec. 4, p. 307 | If $\mathcal{P}$ contains $\succ : c_1 \ldots c_m$ and $\overline{\succ}$, then $\mathcal{P}$ is single-peaked only w.r.t. $c_1 > \cdots > c_m$ or its reverse (or not at all). |
| Forbidden-valley lemma | **Lemma 4.2**, Sec. 4, p. 307 | $\mathcal{P}$ is not single-peaked w.r.t. $A$ iff $\exists \succ \in \mathcal{P}$ and $c_i, c_j, c_k \in C$ with $c_i > c_j > c_k$ on $A$, $c_i \succ c_j$, and $c_k \succ c_j$. |
| Evaluation complexity | **Proposition 6.22**, Sec. 6.3, p. 330 | *Candidate Partition Single-Peaked Evaluation* is solvable in $\mathcal{O}(n \cdot m)$ time given $C_1, \ldots, C_{k+1}$ and $A$. |
| Open problem & Table | **Section 7**, p. 330; **Table 2**, p. 331 | p. 330: *"An obvious direction for future work is to determine the complexity of Candidate Partition Single-Peaked Consistency."* Table 2 (p. 331) row: `k-Candidate Partition | open | in P (Prop. 6.22)`. |

**Source problem citation check:** Verified K. W. Wagner, *"Monotonic coverings of finite sets"*, *Elektron. Informationsverarb. Kybernet.* (EIK) **20**(12):633–639, 1984 (confirmed in compiled PDF of D. Wärn, `arXiv:2102.10328v1`, Section 1 p. 1 and Reference 8 p. 11, and in Heggernes, Kratsch, Lokshtanov, Raman & Saurabh, *Information and Computation* **231**:109–116, 2013, `doi:10.1016/j.ic.2013.08.007`): recognizing $K$-coverable permutations (with $K$ part of the input; equivalently cochromatic number of permutation graphs) is NP-complete, and FPT in $K$.

---

## 2. Adversarial Mathematical Audit of `PROOF.md` (Verified Sound)

- **NP membership (`PROOF.md` L29–36):** Cleanly partitions into $k \ge |C|$ (accept if empty parts allowed; reject under strict nonempty-partition convention), $k = |C| - 1$ (accept via $|C|$ singletons), and $1 \le k \le |C| - 2$ (polynomial-size witness $(A, C_1, \ldots, C_{k+1})$ or independent-axes witness $(C_1, \ldots, C_{k+1}, A_1, \ldots, A_{k+1})$, size $O(|C| \log |C|)$, verified in $O(|\mathcal{P}| \cdot |C|)$ time via Proposition 6.22, p. 330).
- **Reduction ($O(n)$ time):** Cases 1–3 handle $K \ge n$, monotone $\pi$, and $(K = 1, \text{non-monotone }\pi)$ via explicit constant-size YES/NO instances; Case 4 ($2 \le K \le n - 1$, $\pi$ non-monotone) maps to $C = [n]$, $k = K - 1 \in [1, n - 2]$, and the 4-vote profile $\mathcal{P}(\pi) = (v_1, v_2, v_3, v_4) = (\mathrm{id}, \overline{\mathrm{id}}, \pi, \overline{\pi})$, whose 4 strict linear orders are pairwise distinct since $n \ge 3$ and $\pi \notin \{\mathrm{id}, \overline{\mathrm{id}}\}$.
- **Lemma 1 (Axis Rigidity):** Valid for every nonempty $S \subseteq [n]$ by Lemma 4.1 (p. 307) applied to $v_1[S], v_2[S] = \overline{v_1[S]}$ (plus self-contained 3-candidate valley proof). Forces any compatible axis on $S$ to be $A^*[S]$ or $\overline{A^*}[S]$, collapsing shared-axis and independent-axes semantics on the reduction image.
- **Lemma 2 (Monotone Characterization):** Valid. Sign convention on $A^* : 1 > 2 > \cdots > n$ now accurately stated (`$a >_B b >_B c \iff a < b < c$` in standard integer order on $[n]$). For $S = \{a_1 < \cdots < a_t\}$ and $r_\ell = \pi^{-1}(a_\ell)$, $v_1[S], v_2[S]$ have no valleys on $A^*[S]$, $v_3[S]$ forbids $r_p < r_q > r_s$, and $v_4[S]$ forbids $r_p > r_q < r_s$ ($p < q < s$); excluding both patterns is equivalent to strict monotonicity of $(r_1, \ldots, r_t)$ and of the subsequence of $\pi$ on $S$.
- **Lemma 3 ($E_{\mathrm{no}}$):** Valid. $\pi_{\mathrm{no}} = (1, 3, 2, 6, 5, 4)$ requires $3$ monotone subsequences (both parts of any bipartition must intersect $L = \{1, 3, 2\}$, and each monotone subsequence hitting $L$ contains at most $1$ element of $R = \{6, 5, 4\}$, whereas $|R| = 3$).
- **4-semantics equivalence & Footnote 2 invariance:** Valid across `(shared vs independent axes) x (nonempty vs possibly-empty parts)` and under Footnote 2's $k$-parts convention ($k := K$ in Case 4, $k = 2$ in $E_{\mathrm{yes}}, E_{\mathrm{no}}$).
- **Explicit non-claim (fixed $k$):** Accurately states that variable-$k$ consistency (Sec. 7 p. 330, Table 2 p. 331) is settled while fixed-$k$ consistency with unbounded $|\mathcal{P}|$ remains outside the claim.

---

## 3. Pass-2 Verification & Hygiene Receipts

### Pass-1 Fix Verification Checklist
- [x] `TARGET.md` YAML preserves bare `status: candidate` and original `owner: scout-5`, and adds `vor_url: "https://jair.org/index.php/jair/article/view/11045"` and `license: "©2017 AI Access Foundation. All rights reserved. (Diamond OA on jair.org)"`.
- [x] `TARGET.md` removed all `.arxiv_cache`, `.tex`, raw LaTeX dumps/macros/labels/refs, raw line numbers, and internal Gate/tool/agent leaks, replacing them with compiled *JAIR* **58** VoR definitions/lemmas/tables/pages and relative links (`[PROOF.md](PROOF.md)`, `[verify.py](verify.py)`).
- [x] `PROOF.md` removed all raw TeX commands/labels/citations/`.tex`/`.bbl`/line numbers (`0` hygiene hits, `0` dangling bracket citations), fixed Lemma 2's axis sign convention (`a >_B b >_B c iff a < b < c`), cleanly split NP membership into $k \ge |C|$ / $k = |C| - 1$ / $1 \le k \le |C| - 2$ with the independent-axes witness, and clarified Footnote 2 Remark 3 (`k := K`, `k = 2` on $E_{\mathrm{yes}}, E_{\mathrm{no}}$).
- [x] `verify.py` replaced all docstring/comment raw TeX labels & line numbers with compiled *JAIR* **58** references (`0` hygiene hits) and expanded `suite4_ast_audit()` to cover `Decimal`, `Fraction`, `eval`, `exec`, `compile`, `__import__`.

### Target Verifier Execution (Pass 2)
Command: `.venv/bin/python -B -W error -u targets/erdelyi-1211.2627-cand-part-sp/verify.py`
Exit code: **`0`**
Verbatim stdout:
```text
Suite 1 PASS: def==crit (576+120), rig=404, mono=4129, bf4=48, E_no 720x31=NO, E_yes4=YES
Suite 2 PASS: 12/12 e2e cases + 4 explicit certs (incl. z=4 len=10)
Suite 3 PASS: verifier neg/pos (incl. v3/v4 valleys) + n=40, K=7 invariants & cert
Suite 4 PASS: AST_BAD: []
ALL SUITES PASS
```

### Independent Clean-Room Verification (`/tmp/independent_erdelyi_audit.py`, Pass 2)
Command: `.venv/bin/python -B -W error -u /tmp/independent_erdelyi_audit.py`
Exit code: **`0`**
Verbatim stdout:
```text
INDEPENDENT AUDIT PASS: def21==lem42 (617), n=3..4 4-semantics equiv (216), lem2 n=5 (3720), max_z(S5)=2, z>=3 in S6=208, E_no z=3 4-sem=NO/YES, E_yes4 z=2 4-sem=YES, z(len10)=4, boundary k>=|C| OK
```

### External AST, Hygiene, and `__pycache__` Audit (Pass 2)
- Strict external AST check on `verify.py`: **`EXT_AST_BAD: []`** (`0` violations).
- Hygiene regex scan: `TARGET.md` (`0` non-YAML leaks; YAML `owner: scout-5` preserved), `PROOF.md` (`0` hits, `0` dangling bracket citations), `verify.py` (`0` hits).
- `__pycache__` / `*.pyc` count under `targets/erdelyi-1211.2627-cand-part-sp/`: **`0`**.
