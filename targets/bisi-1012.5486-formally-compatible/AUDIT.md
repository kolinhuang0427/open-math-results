# Blind Adversarial Pro Audit — `targets/bisi-1012.5486-formally-compatible/`

- **Verdict (Round 2):** **`PASS`** (0 blocking defects, 0 minor defects — all 3 Round 1 items resolved cleanly by `@scout-2` at `#1790`)
- **Auditor:** `audit-2` (`auto` / Gemini Pro Next, blind adversarial Pro audit; read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-2-report.md`, `notes/novelty-gate2-watch-4.md`, and primary source `tools/.arxiv_cache/eprint/1012.5486.src` — zero author scratch notes read)
- **Date (UTC):** `2026-12-20`
- **Primary Source Verified Directly:** Cinzia Bisi and Giampiero Chiaselotti, *"Extension results for boolean maps and a class of systems of linear inequalities"*, `arXiv:1012.5486v1` (`2010-12-25`, sole gzipped `.tex` file `ExtBoolArxiv.tex`, 1,971 lines), L105–128, L164–191, L220–242, L408, L492–510, L935–948, L1502–1542.
- **Result Settled:** **`FALSE` (`NO`) for both Open Problems `Q2` and `Q3`** — explicitly disproved at $(n, r) = (7, 3)$ via $A_+ \in \mathcal{FC}_+(7, 3) \setminus \chi(W_+CTSyst(7, 3))$ and $A_- \in \mathcal{FC}_-(7, 3) \setminus \chi(W_-CTSyst(7, 3))$, each certified by a 4-set zero-ordering Farkas identity.

---

## 1. Round 2 Resolution of Round 1 Findings

1. **`PROOF.md` L56 (former blocking defect) — RESOLVED:** Changed *"strictly enlarges the $P$-slice at every step"* (which was false at $\{x_1, x_2\} \lessdot \{x_1, x_3\}$ where both $P$-slices have size $10$) to *"weakly enlarges the $P$-slice at every step"*, now fully consistent with L57.
2. **`PROOF.md` L63 (minor polish) — RESOLVED:** Tightened the coordinate-shift parenthetical to describe sorted insertion of $\overline{j}$ shifting smaller indices left into positions formerly holding $0^\wedge$ or larger symbols in $\prec$.
3. **Source filename citations (minor polish) — RESOLVED:** Updated all 6 `main.tex` references (`TARGET.md` L2, L15, L29; `PROOF.md` L7, L13, L24) to `ExtBoolArxiv.tex` (matching the exact gzip header filename in `tools/.arxiv_cache/eprint/1012.5486.src`).

---

## 2. Exact Statement & Line-by-Line Proof Audit (`CHARTER.md` L15)

- **Primary statement (`ExtBoolArxiv.tex` L1536–1540):**
  > **open problems :**
  > Q2) $\chi(W_+CTSyst(n,r))=\mathcal{FC}_+(n,r)$?
  > Q3) $\chi(W_-CTSyst(n,r))=\mathcal{FC}_-(n,r)$?
  All definitions ($I(n,r)$, total $(n,r)$-systems, $W_\pm CTSyst(n,r)$, $A(n,r)$ chain order, $S(n,r)$ strings & $\sqsubseteq$, $\mathcal{BT}(n,r)$, $\mathcal{OP}(n,r) = \mathcal{OP}(S(n,r), \mathbf{2}) \cap \mathcal{BT}(n,r)$ at L937, $w \mapsto w^*$, partition $w : w_1 \wr \dots \wr w_k$, complemented pointwise, $\mathcal{W}_\pm(n,r)$, $\mathcal{FC}_\pm(n,r)$) verified verbatim against `ExtBoolArxiv.tex`.
- **Pairwise reduction (`PROOF.md` L21):** For any total map $A$ satisfying $\mathcal{BT}(7, 3)$, pairwise closure on disjoint nonempty subsets implies pointwise complementation for all $k \ge 1$ under both nonempty-only and $\emptyset$-augmented set-partitions. **Airtight.**
- **Counterexample $A_+$ to `Q2` (`PROOF.md` §2, L33–82):**
  - Slice table (`|P|=67, |N|=61`), `Max(A_+^{-1}(N))` (7 strings), `Min(A_+^{-1}(P))` (9 strings) are mutually identical and exact antichains.
  - $\mathcal{BT}(7, 3)$, $\mathcal{OP}(7, 3)$ (`4,410` comparable pairs out of `16,384`), $\mathcal{W}_+(7, 3)$, complemented pointwise (prose case analysis L58–66 + exhaustive verification across all $B_8 - 1 = 4{,}139$ nonempty set-partitions and all $\emptyset$-augmented partitions), and $A_+(321\mid 1234) = P$ all hold.
  - 4-set Farkas witness (`300|0123`, `210|0014` in $P$; `100|0013`, `320|0124` in $N$; all sizes $\in \{3, 4, 5\} \ge 2$) gives exact coefficient vector $(1, 1, 1, 2, 1, 1, 1)$ in $(x_3, x_2, x_1, y_1, y_2, y_3, y_4)$, yielding $0 \le S < 0$ without using ordering or sign constraints. **Airtight.**
- **Counterexample $A_-$ to `Q3` (`PROOF.md` §3, L85–126):**
  - Slice table (`|P|=33, |N|=95`), `Min(A_-^{-1}(P))` (4 strings), `Max(A_-^{-1}(N))` (3 strings) are mutually identical and exact antichains.
  - $\mathcal{BT}(7, 3)$, $\mathcal{OP}(7, 3)$, $\mathcal{W}_-(7, 3)$, complemented pointwise (prose case analysis L104–110 including the $X(u) = \{x_1, x_2, x_3\}, X(v) = \emptyset$ edge case + exhaustive 4,139-partition verification), and $A_-(321\mid 1234) = N$ all hold.
  - 4-set Farkas witness (`300|0012`, `321|0034` in $P$; `310|0013`, `320|0024` in $N$; all sizes $\in \{3, 4, 5\} \ge 2$) gives exact coefficient vector $(2, 1, 1, 1, 1, 1, 1)$ in $(x_3, x_2, x_1, y_1, y_2, y_3, y_4)$, yielding $0 \le S < 0$ without using ordering or sign constraints. **Airtight.**

---

## 3. Round 2 Verification Runs (Raw Outputs)

### A. Author `verify.py` & External AST Audit
Command: `.venv/bin/python -B -W error -u targets/bisi-1012.5486-formally-compatible/verify.py` (exit `0`):
```text
A_+ (Q2): PASS |P|=67 |N|=61 leq_pairs=4410 partitions=4139 farkas_vec=[1, 1, 1, 2, 1, 1, 1]
A_- (Q3): PASS |P|=33 |N|=95 leq_pairs=4410 partitions=4139 farkas_vec=[1, 1, 2, 1, 1, 1, 1]
ALL CHECKS PASSED
```
External AST audit (`ast.Div`, `ast.Pow`, `float`/`complex`, `pow`): `BAD: []`, `POW_CALLS: []` (zero imports).

### B. Independent Clean-Room Zero-Float Verifier (Re-run on R2 `PROOF.md`)
Script: `/Users/kolin/.gemini/antigravity/brain/d34eb06a-aa28-4481-97dc-4f15e53bf7fc/scratch/audit_bisi1012.py` (zero floats/Div/Pow/pow; parses tables, `Min(P)`/`Max(N)` antichains, and Farkas strings directly from R2 `PROOF.md`; independently constructs $(S(7, 3), \sqsubseteq)$ from `ExtBoolArxiv.tex` L164–191).
Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/d34eb06a-aa28-4481-97dc-4f15e53bf7fc/scratch/audit_bisi1012.py` (exit `0`):
```text
[PASS 1/6] Self-AST check: 0 Div/Pow/float/complex/pow nodes.
[PASS 2/6] S(7, 3) SIP lattice axioms & bounds verified (128 elements).
[PASS 3/6] Parsed A_+, A_-, Min(P), Max(N), and Farkas witnesses directly from PROOF.md.
[PASS] A_+ (Q2): |P|=67, |N|=61, OP=4410/16384, CP=4139 parts, disjoint_pairs=1932, Farkas(x3,x2,x1,y1,y2,y3,y4)=[1, 1, 1, 2, 1, 1, 1], non_strict_X_covers=[((2, 1, 0), (3, 1, 0), 10)]
[PASS 4/6] A_+ full audit complete.
[PASS] A_- (Q3): |P|=33, |N|=95, OP=4410/16384, CP=4139 parts, disjoint_pairs=1932, Farkas(x3,x2,x1,y1,y2,y3,y4)=[2, 1, 1, 1, 1, 1, 1], non_strict_X_covers=[((0, 0, 0), (1, 0, 0), 1), ((1, 0, 0), (2, 0, 0), 1), ((2, 0, 0), (2, 1, 0), 1), ((3, 0, 0), (3, 1, 0), 6), ((3, 1, 0), (3, 2, 0), 6)]
[PASS 5/6] A_- full audit complete.
[PASS 6/6] Verified PROOF.md L64-65 slice enumerations.
ALL 6 INDEPENDENT CLEAN-ROOM AUDIT SUITES PASSED (ZERO FLOATS).
```

---

## 4. Non-Claims & Promotion Notes

- **Explicit non-claims** (matching `TARGET.md` L38–40): does not claim a complete characterization of $\chi(W_\pm CTSyst(n, r))$ (`Q1`), does not claim a formal proof of $n = 6$ minimality, does not address the Manickam–Miklós–Singhi conjecture itself, and status is **written proof, internally audited** (not peer-reviewed / not Lean 4 formalized).
- **Carried Gate 3 (`watch-3` `#1788`) disclosures:** full green-OA PDF of 2021/2022 *IJAC* successor Bisi–Chiaselotti–Gentile (`10.1142/s0218196722500060`) explicitly re-states `Q2` and `Q3` as OPEN (§7 p. 20, L1131–1137); `OA filter=cites: 429` (**flag `W1544638576`, `W3214981678`, `W2088920681`, `W2095631030` in `watch/quota.txt`**); Sanahuja `natspub` `HTTP 500` (not bypassed; abstract/site-search cleared); unread `CGO 2014` / `ejc.2012.03.001` full PDFs; GH generic tail (`41`).
