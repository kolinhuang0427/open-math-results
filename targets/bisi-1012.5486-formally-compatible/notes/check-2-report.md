# `check-2` Report — `bisi-1012.5486-formally-compatible`

**Verdict: `PASS`** (zero blocking defects; 2 tiny harmless notation/filename notes).

## 1. Primary Source & Statement Verification

Confirmed `gzip -dc tools/.arxiv_cache/eprint/1012.5486.src` is byte-identical to `tools/.arxiv_cache/eprint/scan_1012.5486/paper.tex` (1,971 lines):

- **Title & authors (`paper.tex` L24, L100):** Cinzia Bisi and Giampiero Chiaselotti, *Extension results for boolean maps and a class of systems of linear inequalities*.
- **Open problems (`paper.tex` L1534–1540):**
  > **open problems :**
  > Q2) $\chi(W_+CTSyst(n,r))=\mathcal{FC}_+(n,r)$?
  > Q3) $\chi(W_-CTSyst(n,r))=\mathcal{FC}_-(n,r)$?
  Exact verbatim match with `TARGET.md` L17–21 and `PROOF.md` L7. Line 1542 confirms the paper only gave a non-total counterexample and left total Q2/Q3 open.
- **Definitions (`paper.tex` L105–128, L164–191, L220–242, L408, L1502–1532):** $I(n,r)$, total $(n,r)$-system, $W_\pm CTSyst(n,r)$, $A(n,r)$ order, $S(n,r)$ strings & $\sqsubseteq$, $\mathcal{BT}(n,r)$, $\mathcal{OP}(n,r)$, $w \mapsto w^*$, partition $w : w_1 \wr \cdots \wr w_k$, complemented pointwise, $\mathcal{FC}_\pm(n,r)$, and $\mathcal{FC}_\pm \subseteq \mathcal{W}_\pm$ (L1532) all match `TARGET.md` L31–34 and `PROOF.md` L13–29 verbatim.
- **`CHARTER.md` L15 compliance:** **YES.** Complete, unconditional disproof (**NO / FALSE**) of **both** Q2 and Q3 at $(n, r) = (7, 3)$ via explicit total maps $A_+ \in \mathcal{FC}_+(7,3) \setminus \chi(W_+CTSyst(7,3))$ and $A_- \in \mathcal{FC}_-(7,3) \setminus \chi(W_-CTSyst(7,3))$.

## 2. Analytical Verification

- **Pairwise reduction for pointwise complementation (`PROOF.md` L21):** For a total map satisfying $\mathcal{BT}(7,3)$, the pairwise rule $A(u) = A(v) = T \implies A(u \cup v) = T$ (disjoint nonempty $u^*, v^*$) implies pointwise complementation for all $k \ge 1$ (including partitions augmented with $\emptyset$, since $A(\xi_0) = P$). **Exact.**
- **Prose proofs for $A_+$ (`PROOF.md` L55–69) and $A_-$ (`PROOF.md` L102–113):** Checked every slice inclusion and every disjoint-union case ($T=P$, $T=N$, $|X|=0,1,2,3$ for $A_+$; $x_3$-membership split for $A_-$). All claims match the exact tables. **Sound.**
- **Exact 4-set Farkas contradictions (`PROOF.md` L73–81 and L117–125):**
  - **$A_+$:** `300|0123` ($P$) + `210|0014` ($P$) vs `100|0013` ($N$) + `320|0124` ($N$): both sum to $x_3 + x_2 + x_1 + 2y_1 + y_2 + y_3 + y_4$, yielding $0 \le \text{sum} < 0$.
  - **$A_-$:** `300|0012` ($P$) + `321|0034` ($P$) vs `310|0013` ($N$) + `320|0024` ($N$): both sum to $2x_3 + x_2 + x_1 + y_1 + y_2 + y_3 + y_4$, yielding $0 \le \text{sum} < 0$.
  - Neither identity uses ordering or sign inequalities, so both also hold under strict $x_1 > 0$. **Exact.**

## 3. Independent Zero-Float Verification & Author Script

- **Independent script:** `/Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_bisi1012.py` (written purely from `paper.tex` and `PROOF.md`, before reading `verify.py`). Parses both slice tables, `Min(P)`/`Max(N)` antichains, and Farkas witnesses directly from `PROOF.md`; checks $\mathcal{BT}(7,3)$, $\mathcal{OP}(7,3)$ over all $128 \times 128 = 16{,}384$ pairs, antichain independence & exact up-set/down-set agreement, pointwise complementation across all $4{,}139$ nonempty set-partitions of all $128$ elements (plus $\emptyset$-augmented partitions), total-sum signs, and exact Farkas coefficient vectors.
- **Run command:** `.venv/bin/python -B -W error -u` on both scripts — **both exit code `0`**:
  ```text
  [PASS] A_+: |P|=67, |N|=61, BT+OP(16384)+MinP/MaxN+FC(4139 parts)+Farkas[1, 1, 1, 2, 1, 1, 1]
  [PASS] A_-: |P|=33, |N|=95, BT+OP(16384)+MinP/MaxN+FC(4139 parts)+Farkas[1, 1, 2, 1, 1, 1, 1]
  ALL INDEPENDENT CHECK-2 SUITES PASSED
  === AUTHOR VERIFY ===
  A_+ (Q2): PASS |P|=67 |N|=61 leq_pairs=4410 partitions=4139 farkas_vec=[1, 1, 1, 2, 1, 1, 1]
  A_- (Q3): PASS |P|=33 |N|=95 leq_pairs=4410 partitions=4139 farkas_vec=[1, 1, 2, 1, 1, 1, 1]
  ALL CHECKS PASSED
  ```
- **External AST audit** (checking for `float` constants/calls, `ast.Div`, `ast.Pow`, `pow`, and `math`/`random`/`numpy`/`scipy`/`decimal`/`fractions`/`cmath`/`statistics` imports):
  ```text
  check2_bisi1012.py: bad=[]
  verify.py: bad=[]
  ```

## 4. Minor Non-Blocking Notes

1. `TARGET.md` and `PROOF.md` refer to the single-file gzipped source `1012.5486.src` as `main.tex` (locally decompressed as `scan_1012.5486/paper.tex`; byte-identical).
2. Raw `paper.tex` writes the zero symbol as `0^§`, rendered cleanly as $0^\wedge$ in `TARGET.md`/`PROOF.md`.
