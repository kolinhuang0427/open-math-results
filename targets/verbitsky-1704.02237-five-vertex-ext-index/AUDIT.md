# Blind Audit — `verbitsky-1704.02237-five-vertex-ext-index`

- **Auditor:** `audit-5` (blind Pro audit; did **not** read `notes/`, `watch/AUDIT_SHORTLIST.md`, or prior scout/prover board messages)
- **Pass:** 2
- **Verdict:** **`PASS`** *(all 4 Pass-1 `NEEDS_FIX` items verified resolved directly on disk; primary-source compiled LMCS 15(1:25)2019 VoR PDF checked across all 24 pages; core theorem $4 \le E[F] \le W^*[F] \le W[F] \le D[F]$ for all $|V(F)| \ge 5$, Remark 3's $E[C_4] = E[2K_2] = 4$ / $(E[F]=3 \iff W^*[F]=3)$, pure-integer `verify.py` (`0` AST hits, `AST_SELF_AUDIT=PASS`), and independent zero-shared-code exhaustive set-based graph verifier `/tmp/audit_verbitsky.py` all pass)*

---

## 1. Primary-Source VoR & Licensing Verification

Downloaded and inspected all 24 pages of the compiled *LMCS* **15**(1:25) 2019 journal Version of Record directly via `https://doi.org/10.23638/LMCS-15(1:25)2019` → `https://lmcs.episciences.org/5261/pdf`:
- **Direct VoR PDF (`vor_url`):** `https://lmcs.episciences.org/5261/pdf` (`465,163` bytes; SHA-256 `fb7081a0c09dd0ab2fcb7d99fbefe26ad4183567b82aa3cde0c0c50c53bfbb85`; 24 pages, pp. `25:1–25:24`, published March 6, 2019; expanding *CSL 2017 / LIPIcs* **82**:40:1–40:16, `doi:10.4230/LIPIcs.CSL.2017.40`, `CC-BY 3.0`).
- **Exact OA license:** Pure diamond OA — `Creative Commons` (*LMCS* footer on p. 25:1; Episciences landing page cites arXiv non-exclusive distribution license on `arXiv:1704.02237v5`; preliminary *CSL 2017* under `CC-BY 3.0`). No separate paywalled version exists.
- **Exact Definitions Verified (§§2–4, pp. 25:5–25:19):**
  - $\mathrm{EA}_k$ (§3, p. 25:7): for every two disjoint sets $X, Y \subset V(G)$ with $|X \cup Y| < k$, there is a vertex $z \notin X \cup Y$ adjacent to all $x \in X$ and non-adjacent to all $y \in Y$. Thus $\mathrm{EA}_3$ is $|X \cup Y| \le 2$ (2-existentially closed).
  - $E[F]$ (§3, p. 25:7, defined for $|V(F)| > 1$, i.e. $|V(F)| \ge 2$): minimum $k$ such that $H \models \mathrm{EA}_k \implies F \sqsubseteq H$, equivalently maximum $k$ such that $\exists H$ with $H \models \mathrm{EA}_{k-1}$ and $F \not\sqsubseteq H$.
  - Lemma 3.1 (p. 25:7) & Eq. (7.1) (p. 25:23): $(1/2 - o(1))\ell \le E[F] \le W^*[F] \le W[F] \le D[F] \le \ell$.
  - Section 4 (pp. 25:9–25:19): determines $E[F] = W^*[F] = 3$ for $\{P_4, K_3+e, \overline{K_3+e}\}$, $E[K_4] = 4$, $E[K_{1,3}] = E[K_4 \setminus e] = 4$ (via $K_3 \square K_3$), and $W[C_4] = W^*[C_4] = 4$ via distance-regular graphs $Q_3, C_6$ (not $\mathrm{EA}_3$, leaving $E[C_4] \in \{3, 4\}$ undetermined in §4 — cleanly closed to $E[C_4] = E[2K_2] = 4$ by Remark 3's 12-vertex $C_4$-free $\mathrm{EA}_3$ graph $G_4$).
- **Verbatim §7 Items 3 & 5 (p. 25:23):** Match `TARGET.md` lines 8–9 verbatim.
- **Status Format:** `TARGET.md` preserves exact markdown `- **Status:** candidate` and `- **Owner:** scout-2` (no YAML frontmatter).

---

## 2. Pass-1 → Pass-2 Resolution Checklist

1. **`PROOF.md` line 57 (`(2, 2, 1)` row-partition check of $K_3 \square K_3$) — RESOLVED:** Fixed to state both $\{(0,0),(0,1),(1,1),(1,2),(2,0)\}$ and $\{(0,0),(0,1),(1,1),(1,2),(2,2)\}$ give $P_5$ (degree sequence $[1,1,2,2,2]$), while $\{(0,0),(0,1),(1,1),(1,2),(2,1)\}$ gives $\text{bull}$ (degree sequence $[1,1,2,3,3]$). Verified independently in `/tmp/audit_verbitsky.py`.
2. **`PROOF.md` line 77 & `## Scope and Non-Claims` — RESOLVED:** Domain tightened to $\ell \in \{2, 3\}$ citing VoR §3 p. 25:7 (`|V(F)| \ge 2`), and explicit `## Scope and Non-Claims` section added separating settled results from open questions (`W[F] = 4` vs. `5`, `E[F] = 4` vs. `5`, `E[F] < W*[F]` for `|V(F)| \ge 5`, `W[F] < D[F]`, `E[F] = (1 - o(1))\ell`, external peer review, Lean 4 formalization).
3. **`TARGET.md` hygiene, VoR metadata, verbatim quote, & Scope — RESOLVED:** Stripped internal `Gates`/`Slice` leaks (`HYGIENE TARGET.md: count=0`), preserved `- **Status:** candidate` & `- **Owner:** scout-2`, added direct `vor_url: https://lmcs.episciences.org/5261/pdf` + exact diamond OA license note, verbatim §7 Items 3 & 5 quotes with exact pagination (`pp. 25:5–25:7; p. 25:23`), and matching `Scope & Non-Claims` bullet.
4. **`verify.py` (`355` lines) internal `ast_self_audit()` — RESOLVED:** Added internal `ast_self_audit()` inspecting `Import`, `ImportFrom`, `Constant`, `Name`, `Attribute`, `Div`, and `FloorDiv`; verified `AST_SELF_AUDIT=PASS` and external `AST_HITS: count=0 hits=[]`.

---

## 3. Mathematical Audit Summary

- **Step 1 (Induced-subgraph monotonicity):** Every graph $F$ on $\ge 5$ vertices has a 5-vertex induced subgraph $F_0$, so $E[F] \ge E[F_0]$.
- **Step 2 (Three explicit $\mathrm{EA}_3$ witnesses):**
  - $G_1 = K_3 \square K_3$ (9 vertices), $G_2 = \mathrm{Circ}(13, \{1, 2, 4\})$ (13 vertices; self-complementary via $x \mapsto 5x \bmod 13$; all 6 distance rows verified), and $G_3 = C_5[C_5] \cong \mathrm{Circ}(25, \{1, 4, 6, 9, 10, 11\})$ (25 vertices; explicit bijection verified) all satisfy $\mathrm{EA}_3$ (checked for all $|X \cup Y| \in \{0, 1, 2\}$).
- **Step 3 & Step 4 (Avoiding all 34 five-vertex graphs & conclusion):**
  - Independent zero-shared-code set-based enumeration (`/tmp/audit_verbitsky.py`) exhaustively scans all $\binom{9}{5} = 126$ 5-subsets of $G_1$, all $\binom{13}{5} = 1287$ 5-subsets of $G_2$, and (after explicitly verifying translation vertex-transitivity of $C_5[C_5]$) all $\binom{24}{4} = 10626$ 5-subsets of $G_3$ containing $(0,0)$, confirming $|\mathrm{ind}_5(G_1)| = 5$, $|\mathrm{ind}_5(G_2)| = 22$, $|\mathrm{ind}_5(G_3)| = 27$, and $\mathrm{ind}_5(G_1) \cap \mathrm{ind}_5(G_2) \cap \mathrm{ind}_5(G_3) = \emptyset$.
  - Prime-graph modular decomposition proof that $C_5[C_5]$ avoids $\{P_5, \text{house}, \text{bull}\}$ is completely rigorous.
  - Remark 3's 12-vertex $G_4$ is $\mathrm{EA}_3$ and $C_4$-free and $\overline{G_4}$ is $\mathrm{EA}_3$ and $2K_2$-free (independently confirmed over all $\binom{12}{4} = 495$ 4-subsets), proving $E[C_4] = E[2K_2] = 4$, $E[F] = W^*[F]$ for all $|V(F)| \in \{2, 3, 4\}$, and $E[F] = 3 \iff W^*[F] = 3$ for all $|V(F)| \ge 2$.

---

## 4. Verbatim Verification Outputs (Pass 2)

### File Hygiene & `__pycache__`
- Line counts: `TARGET.md` (`28`), `PROOF.md` (`87`), `verify.py` (`355`).
- `find targets/verbitsky-1704.02237-five-vertex-ext-index -name '__pycache__'` → empty.
- Hygiene & AST audit across all three files: `AST_HITS: count=0 hits=[]`, `HYGIENE TARGET.md: count=0`, `HYGIENE PROOF.md: count=0`, `HYGIENE verify.py: count=0`.

### Target `verify.py`
Command: `.venv/bin/python -B -W error -u targets/verbitsky-1704.02237-five-vertex-ext-index/verify.py` (exit code `0`, `0.35s`):
```text
G1=K3[]K3 EA_3 OK; self-comp OK; misses 29/34 (5-vert), 6/11 (4-vert)
G2=Circ(13,{1,2,4}) EA_3 OK; self-comp (x->5x) OK; misses 12/34 (incl C4+K1, bowtie; 495-quadruple check OK)
G3=C5[C5]~=Circ(25,{1,4,6,9,10,11}) EA_3 OK; misses 7/34 (incl prime P5, house, bull)
G4 (12-vert) EA_3 & C4-free OK; co-G4 EA_3 & 2K2-free OK (E[C4]=E[2K2]=4)
Pairwise survivors: (1,2)=3, (1,3)=2, (2,3)=19, (1,2,3)=0
AST_SELF_AUDIT=PASS
ALL_CHECKS_PASSED
```

### Independent Exhaustive Set-Based Graph Verifier (`/tmp/audit_verbitsky.py`)
Command: `.venv/bin/python -B -W error -u /tmp/audit_verbitsky.py` (exit code `0`, `0.62s`):
```text
AST_HITS: count=0 hits=[]
HYGIENE TARGET.md: count=0
HYGIENE PROOF.md: count=0
HYGIENE verify.py: count=0
[INDEP PASS] K3[]K3 (2,2,1): (2,0) deg=[1, 1, 2, 2, 2] (P_5), (2,2) deg=[1, 1, 2, 2, 2] (P_5), (2,1) deg=[1, 1, 2, 3, 3] (bull)
[INDEP PASS] Exhaustive C(n,5) subset scan: |ind(G1)|=5, |ind(G2)|=22, |ind(G3)|=27, |G1&G2&G3|=0
[INDEP PASS] Exhaustive C(12,4)=495 scan: G4 EA_3 & C4-free (|ind4|=8), co-G4 EA_3 & 2K2-free
INDEP_VERBITSKY_COMPLETE
```
