# Audit Report — `aisbett-dmtcs2141-132avoid-lex-pop`

- **Auditor:** `audit-2` (independent blind R1 audit; `targets/aisbett-dmtcs2141-132avoid-lex-pop/notes/` was **not** read prior to forming this verdict)
- **Date:** 2026-12-28
- **Verdict:** **PASS** (`0` blocking issues, `3` minor non-blocking notes `N1–N3`)
- **Verification label:** `counterexample, verified by exact computation` *(disproof of both parts of Question 5.3 via explicit $k = 6$ and $k = 8$ counterexamples verified by exact pure-integer enumeration in `verify.py`, with the universal closed-form Theorem 1 and all-$k \ge 8$ infinite-family Corollary 2 additionally `written proof, internally audited`)*
- **Gate 3 advisory:** Prior Gate 2 watcher is `watch-4`; route Gate 3 novelty verification to a disjoint watcher (`watch-1`, `watch-2`, or `watch-3`).

## Audited Artifact Checksums (SHA-256)

| File | SHA-256 |
| :--- | :--- |
| `targets/aisbett-dmtcs2141-132avoid-lex-pop/TARGET.md` | `eee9fe2b381ae30d9d1ad06faceb9f166f4e1e73c06c1b2ff49d204a954bb0e1` |
| `targets/aisbett-dmtcs2141-132avoid-lex-pop/COUNTEREXAMPLE.md` | `bcf793dd4c1b2ca50dbdf213b501c04b6b50140d9fdaf9d35b95d7002692ce17` |
| `targets/aisbett-dmtcs2141-132avoid-lex-pop/verify.py` | `9e913aa40885907634f01dbab1353f0f9b549c9758387a18033b8f921f860e1b` |
| Primary VoR PDF (`dmtcs2141.pdf`, *DMTCS* **17**(2):285–302, 18 pp., 307,548 B, downloaded from `https://dmtcs.episciences.org/2141/pdf`) | `b552a8307c0c6e0841e4bafbf24767a7367f0b8da98c685d04c5127b3fdfc7d6` |
| Preprint PDF (`arxiv1305.5128v3.pdf`, `arXiv:1305.5128v3`, 15 pp., 185,328 B, downloaded from `https://arxiv.org/pdf/1305.5128v3`) | `274e373655675c4fe5bf5bdbd1f4092f4aa9f1f08b4bb138bb3e39c7e3b6dafc` |

---

## 1. Primary-Source Fidelity Check

Downloaded and visually inspected both the publisher Version of Record (`dmtcs2141.pdf`, pp. 1–4 and pp. 10–18) and the preprint (`arxiv1305.5128v3.pdf`, pp. 12–15); both SHA-256 hashes match `TARGET.md:14–15` identically.

1. **Exact verbatim quote verified (VoR §5, p. 300 / PDF p. 16):**
   - The definition of $\le_L$ on descending partitions of $n$ and **Question 5.3** quoted in `TARGET.md:23–26` match the VoR PDF verbatim (including Aisbett's omission of the reflexive case in defining $\ge_L$, which `COUNTEREXAMPLE.md:13` accurately notes and avoids by using strictly unequal partitions $S(T(\tau)) <_L S(T(\mu))$ throughout).
2. **Exact definitions verified (VoR §2 pp. 286–287 & §4 pp. 294–295):**
   - $S_n(132)$, pattern occurrence count $f(\sigma, \tau)$, popularity $A_n(\tau) = \sum_{\sigma \in S_n(132)} f(\sigma, \tau)$, empty-pattern convention $A_n(\emptyset) = |S_n(132)|$ (p. 287).
   - Binary tree bijection $T(\tau)$: pre-order (root, left, right) labeling by $n + 1 - i$ and in-order (left, root, right) readout recovering $\tau$ (p. 294); cross-checked against Proposition 4.1 (p. 294), Fig. 3 (p. 296), Fig. 6 (p. 299), and Proposition 5.1 (p. 299: $S(T(3241)) = \langle 2, 2 \rangle$, $S(T(3421)) = \langle 3, 1 \rangle$).
   - Spines (connected components after deleting all left-child edges) and spine structure $S(T(\tau))$ (descending partition of spine sizes, p. 294).
3. **Quantifier & Part 2 fidelity:**
   - Question 5.3 asks universally *"for all $n \ge k$ we have $A_n(\tau) \le A_n(\mu)$"* and *"do we have equality only when $n = k$?"*. Both parts are cleanly refuted using strict lexicographic inequality $S(T(\tau)) <_L S(T(\mu))$: equality occurs at $n = 7 > 6$ ($25 = 25$ and $22 = 22$), and strict reversal $A_n(\tau) > A_n(\mu)$ occurs at $k = 6, n = 8$ ($360 > 357$ and $284 > 283$) as well as at $n = k + 1$ for every $k \ge 8$ (starting at $k = 8, n = 9$ with $37 > 36$).

---

## 2. Line-by-Line Mathematical Verification

### Section 1: Explicit Counterexamples at $k = 6$ (`COUNTEREXAMPLE.md:25–51`)
- All four patterns $\tau = 543621$, $\mu = 456321$, $\tau' = 435261$, $\mu' = 345621$ are $132$-avoiding permutations in $S_6(132)$.
- Their binary trees, left-child deletions, and spine structures are exact:
  - $S(T(543621)) = \langle 3, 3 \rangle <_L \langle 4, 1, 1 \rangle = S(T(456321))$ (index $j = 1$: $3 < 4$).
  - $S(T(435261)) = \langle 2, 2, 2 \rangle <_L \langle 3, 1, 1, 1 \rangle = S(T(345621))$ (index $j = 1$: $2 < 3$).
- Exact popularity counts verified independently by brute force over all $C_7 = 429$ and $C_8 = 1430$ permutations:
  - $n = 7$: $A_7(543621) = A_7(456321) = 25$; $A_7(435261) = A_7(345621) = 22$.
  - $n = 8$: $A_8(543621) = 360 > 357 = A_8(456321)$; $A_8(435261) = 284 > 283 = A_8(345621)$.
- Parenthetical scope note (`COUNTEREXAMPLE.md:50`) DP gaps for $n = 9, \dots, 14$ (`82, 1274, 14796, 142904, 1213096, 9355464`) independently reproduced identically, with honest non-claim for general $n \ge 8$.

### Section 2: Proof of Theorem 1 (`COUNTEREXAMPLE.md:54–91`)
Checked every step and boundary case of the strong induction on $k \ge 0$ proving $A_{k+1}(\tau) = 1 + 2k + \sum_{i=1}^s \binom{a_i+1}{2} = \frac{1}{2}(\sum_{i=1}^s a_i^2 + 5k + 2)$:
1. **Algebraic identity:** $2(1 + 2k + \sum \binom{a_i+1}{2}) = 2 + 4k + \sum a_i^2 + \sum a_i = \sum a_i^2 + 5k + 2$ since $\sum a_i = k$. Exact.
2. **Base case $k = 0$:** $A_1(\emptyset) = |S_1(132)| = 1 = 1 + 0 + 0$. Exact.
3. **Equation (1) ($\Sigma(\tau) = \Sigma(L) + \Sigma(R) + r_0$):** Deleting the left-child edge from root $k$ splits the spines of $T(\tau)$ into the spines of $T(L)$, the non-root spines of $T(R)$, and the root spine of size $r_0 = b_0 + 1$ (replacing $b_0$ when $b_0 \ge 1$, or adding $r_0 = 1$ when $R = \emptyset$, $b_0 = 0$). Since $\binom{r_0+1}{2} - \binom{r_0}{2} = r_0$ holds for both $r_0 \ge 2$ and $r_0 = 1$ ($\binom{2}{2} - \binom{1}{2} = 1 - 0 = 1$), (1) holds uniformly.
4. **Case 1 ($k + 1$ not in the occurrence):** Since $|\sigma| = k + 1$ and $|\tau| = k$, the occurrence must be $S_L S_R$. Because $\min S_L > \max S_R$ and $S_L, S_R$ avoid $132$, such occurrences biject with valid splits $\tau = P Q$ ($\min P > \max Q$ if $P, Q \neq \emptyset$); distinct splits have distinct $|P| = i$ and hence distinct positions of $k + 1$ in $\sigma$, avoiding any double counting. For $\pi = L' m R'$, any intermediate split ($1 \le |P| \le m - 1$) forces $m \in P$ (else $P \neq \emptyset$ contains an element $< m \in Q$), so $P = L' m R_1$, $Q = R_2$ with $R_2 \neq \emptyset$; since $\min(L' m) > \max(R')$, validity reduces identically to $(R_1, R_2)$ being a valid split of $R'$ with $R_2 \neq \emptyset$. Both $R' = \emptyset$ ($c = 2 = r' + 1$) and $R' \neq \emptyset$ ($c(\pi) = 2 + (c(R') - 1) = c(R') + 1$) yield $c(\tau) = r_0 + 1$ by induction. Airtight.
5. **Case 2 ($k + 1$ in the occurrence):** Unique maximum $k + 1$ must occur as $k$ in $\tau = L k R$, forcing $S_L$ to contain $L$ and $S_R$ to contain $R$, so $i \in \{\ell, \ell + 1\}$ (both always in $\{0, \dots, k\}$ since $\ell + r = k - 1 \ge 0$). The two disjoint values $i = \ell + 1$ and $i = \ell$ contribute $A_{\ell+1}(L) \cdot A_r(R) = A_{\ell+1}(L)$ and $A_\ell(L) \cdot A_{r+1}(R) = A_{r+1}(R)$ respectively (remaining exact when $\ell = 0$ or $r = 0$ since $A_0(\emptyset) = A_1(\emptyset) = 1$).
6. **Inductive combination:** $(r_0 + 1) + (1 + 2\ell + \Sigma(L)) + (1 + 2r + \Sigma(R)) = 3 + 2(k-1) + \Sigma(\tau) = 1 + 2k + \Sigma(\tau)$ (valid since $\ell, r \le k - 1 < k$). Completely airtight.

### Section 2: Corollary 2 (`COUNTEREXAMPLE.md:94–106`)
1. **Realizability:** The recursive left-justified binary tree construction realizes every descending integer partition $\langle c_1, \dots, c_t \rangle$ of $k$ as $S(T(\tau))$ for a valid $\tau \in S_k(132)$.
2. **All $k \ge 8$ at $n = k + 1$:**
   - Even $k = 2r$ ($r \ge 4$): $\langle r, r \rangle <_L \langle r+1, 2, 1^{r-3} \rangle$ (valid descending partitions since $r - 3 \ge 1$ and $r + 1 \ge 5 > 2 > 1$), with exact gap $2(A_{k+1}(\tau) - A_{k+1}(\mu)) = 2r^2 - ((r+1)^2 + 4 + r - 3) = r^2 - 3r - 2 = r(r - 3) - 2 \ge 2 > 0$. Explicit $k = 8$ witness $\tau = 76548321$ ($\langle 4, 4 \rangle$) vs. $\mu = 67584321$ ($\langle 5, 2, 1 \rangle$) yields $A_9 = 37 > 36$.
   - Odd $k = 2r + 1$ ($r \ge 4$): $\langle r, r, 1 \rangle <_L \langle r+1, 2, 1^{r-2} \rangle$ has the exact same positive gap $r^2 - 3r - 2 \ge 2$. Together, even and odd cases cover every integer $k \ge 8$.
3. **Sharpness at $n = k + 1$:** Verified exhaustively that $\sum a_i^2$ strictly decreases in descending lex order for all $k \le 5$ ($k = 4$: $16 > 10 > 8 > 6 > 4$; $k = 5$: $25 > 17 > 13 > 11 > 9 > 7 > 5$), so $k = 6$ is minimal for ties/failures at $n = k + 1$.

---

## 3. Computational & Clean-Room Verification

### Provided `verify.py` Execution
Command:
```text
.venv/bin/python -B -W error -u targets/aisbett-dmtcs2141-132avoid-lex-pop/verify.py
```
Exit code: `0`. Verbatim stdout:
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=['Add'] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=1 bad_names=0 bad_attrs=0 nodes=3513
DMTCS2141_PUSH_OK all_perms_k1_6=196 parts_k1_10=138 k6_n7_eq=(25,25),(22,22) k6_n8_rev=(360,357),(284,283) k8_n9_rev=(37,36) inf_family_r=4..12 ALL_CHECKS_PASSED
```

### Independent Clean-Room Re-Verification
Ran an independent Python script from scratch without reusing any logic from `verify.py`:
1. Constructed $S_7(132)$ ($429$ permutations) and $S_8(132)$ ($1430$ permutations) by filtering **all** $7! = 5{,}040$ and $8! = 40{,}320$ permutations directly with the triple-loop $132$-avoidance definition.
2. Computed $S(T(\cdot))$ for all six explicit patterns using Aisbett's Proposition 4.1 (p. 294) parent-characterization rule directly and verified pre-order = $k, \dots, 1$ and in-order = $\tau$.
3. Counted $A_7$ and $A_8$ by direct `itertools.combinations` subsequence enumeration over $S_7(132)$ and $S_8(132)$, and $A_9$ over all $4{,}862$ unique $132$-avoiding permutations of length $9$.
4. Independently reproduced the $n = 9..14$ gaps `[82, 1274, 14796, 142904, 1213096, 9355464]` and verified strict monotonicity of $\sum a_i^2$ for $k \le 5$.

Clean-room stdout (exit code `0`):
```text
CLEANROOM_DMTCS2141_OK S7=429 S8=1430 S9=4862 k6_n7=(25,25),(22,22) k6_n8=(360,357),(284,283) k8_n9=(37,36) gaps_9_14=[82, 1274, 14796, 142904, 1213096, 9355464] k7_n8_revs=0 k7_n8_ties=[((4, 1, 1, 1), (3, 3, 1)), ((3, 1, 1, 1, 1), (2, 2, 2, 1))]
```

---

## 4. Non-Blocking Notes

- **`N1` (`COUNTEREXAMPLE.md:45`, literal preprint typo nuance):** The parenthetical remark states that *"the VoR's `≤_L` and the preprint's `≤_{RL}` definitions ... coincide as lexicographic order on descending integer partitions."* Literally, `arXiv:1305.5128v3` p. 14 contains a reversed-sign typo (`<a_1,...,a_s> ≤_{RL} <b_1,...,b_t>` if `a_j > b_j`), which contradicted its own Proposition 4.1 and was corrected to `≥_L` in the published VoR (`dmtcs.2141` p. 300). The intended order matches, and the target statement is the VoR Question 5.3, where every inequality in `COUNTEREXAMPLE.md` is exact.
- **`N2` (`verify.py:5`, docstring nit):** The module docstring says `"no augmented assignments"`, whereas the AST self-audit (`verify.py:60–61, 80`) explicitly allows integer `+=` (`augops=['Add']`). Purely cosmetic.
- **`N3` (`TARGET.md:33`, wording precision):** The summary bullet labels $k = 6$ *"Minimal-length counterexamples at $k = 6$ ($n = 7$ and $n = 8$)"*, whereas `COUNTEREXAMPLE.md` proves minimality of $k = 6$ specifically at $n = k + 1$ (Corollary 2(2)). (An independent DP check confirms $k = 5$ remains strictly monotone in lex order for $n = 6, \dots, 19$, though an all-$n$ proof for $k = 5$ is not included in `COUNTEREXAMPLE.md`.)
