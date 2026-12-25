# Blind Audit — `dehghan-1403.6288-planar-cubic-sigma`

- **Auditor:** `audit-5` (blind Pro audit; did **not** read `notes/` or prior scout/prover board messages)
- **Pass:** 2
- **Verdict:** **`PASS`** *(all Pass-1 `NEEDS_FIX` items verified resolved directly on disk; compiled DMTCS 20(2):19 (2018, pp. 1–14) VoR PDF (`CC-BY 4.0` printed on p. 1) and Kára–Kratochvíl–Wood 2007 Lemma 3 (DMTCS 9(1):193–202) verified directly; Lemmas 1–7, the 56-vertex planar 2-in-4 clause gadget, bridge gadget, uniform $C = \emptyset$ witness $G_\emptyset$, and Theorem 1(1)–(3) are 100% mathematically sound; `TARGET.md` preserves bare YAML `status: candidate` & `owner: scout-2`; pure-integer `verify.py` (`1,006` lines, `AST_SELF_AUDIT=PASS`, `0` external AST hits, `0` `__pycache__`) and independent clean-room verifier `/tmp/audit_dehghan.py` (`0` hygiene hits across all 3 files, incl. $d=4$ variable-comb check) both pass)*

---

## 1. Primary-Source VoR & Licensing Verification

Downloaded and inspected all 14 pages of the compiled *DMTCS* Vol. 20, Issue 2 (2018), Article #19 Version of Record directly via `https://doi.org/10.23638/dmtcs-20-2-19` → `https://dmtcs.episciences.org/1534/pdf` → `https://dmtcs.episciences.org/articles/1534/download`:
- **Direct VoR PDF (`vor_url`):** `https://dmtcs.episciences.org/1534/pdf` (301 → `https://dmtcs.episciences.org/articles/1534/download`; `209K` bytes; SHA-256 `061562558676cb9c6357a42b80b46799f24329680b4810a42e9dd562313fc738`; **14 pages**, pp. `1–14`; published 17 Dec. 2018; `arXiv:1403.6288v7` revised 23 Jan. 2019).
- **Exact OA license:** Pure diamond-OA journal *DMTCS* — **`CC-BY 4.0`** (*Creative Commons Attribution 4.0 International License*, printed verbatim on VoR p. 1 footer: `ISSN 1365–8050 © 2018 by the author(s) Distributed under a Creative Commons Attribution 4.0 International License`). *DMTCS* IS the published journal — no paywalled journal extension exists.
- **Exact Compiled VoR Citations & Verbatim Quotes Verified:** Abstract (p. 1), Section 1 (p. 2), Section 1.1 (pp. 3–4: Theorems 1, 2, 4), and Section 4 ("Concluding remarks", p. 13, citing Moret 1988) all match `TARGET.md` and `PROOF.md`.
- **Secondary Source Verified Directly:** Kára, Kratochvíl, & Wood, *DMTCS* **9**(1):193–202 (2007), `https://dmtcs.episciences.org/383/pdf` (Lemma 3, pp. 195–197), confirming simple planar bipartite incidence graphs with 4 distinct unnegated variables per clause.
- **YAML Frontmatter Format:** `TARGET.md` preserves exact bare YAML `status: candidate` and `owner: scout-2`.

---

## 2. Pass-1 → Pass-2 Resolution Checklist

1. **`TARGET.md` (`56` lines) — RESOLVED:** Preserved bare YAML `status: candidate` & `owner: scout-2`; cleaned `source:` to compiled *DMTCS* 20(2):19 pp. `1–14` (§4 p. 13); added explicit `vor_url: "https://dmtcs.episciences.org/1534/pdf"` and `CC-BY 4.0` license; stripped all 30 hygiene leaks (`SIGMA.tex`, line numbers, `\textbullet`/`\ref`/`{\em ...}`/`\cite`/`\textit`, standalone `.src`, `Gate 1`/`Gate 2`/`check-*`/`watch-*`/`targets/`/`tools/`; `HYGIENE TARGET.md: count=0`); renamed `## Novelty & Literature Check`; added `## Scope and Non-Claims`.
2. **`PROOF.md` (`191` lines) — RESOLVED:** Replaced line 3 `` `SIGMA.tex` L777–L778 `` → `Section 4, p. 13` (`HYGIENE PROOF.md: count=0`); fixed line 152 edge case for Part (3) by mapping $C = \emptyset$ to the fixed 14-vertex triangle-containing planar 3-regular graph $G_\emptyset$ (two $K_4^-$ caps joined by a D-wire, with $\sigma(G_\emptyset) = 2$ and $\chi(G_\emptyset) = 3$), making Parts (1)–(3) hold uniformly; added `## Scope and Non-Claims`.
3. **`verify.py` (`1,006` lines) — RESOLVED:** Added internal `ast_self_audit()` checking full forbidden set (`float`/`complex`/`Decimal`/`Fraction`/`Div`/`FloorDiv`/`eval`/`exec`/`compile`/`__import__` + `decimal`/`fractions`/`cmath`/`math`) printing `AST_SELF_AUDIT=PASS`; added planar rotation system + exact $\sigma = 2, \chi = 3$ verification of 14-vertex $G_\emptyset$ in Suite 4; external checks confirm `AST_HITS: count=0 hits=[]`, `HYGIENE verify.py: count=0`, and `0` `__pycache__`.

---

## 3. Mathematical Audit Summary

- **Lemmas 1–7:** Exact Brooks bound & $\sigma=2 \iff \eta=2$ equivalence (Lemma 1); planar D-wire forcing (Lemma 2, checked over all 64 assignments); 3-way splitter, NOT-core, and 24-vertex planar NOT-module $N(p, t)$ (Lemma 3); free 1-port cap $K_4^-$ (Lemma 4); 8-vertex planar core $T_{139}$ enforcing $p_0+p_2 = p_1+p_3$ (Lemma 5, Klein-4 + complement orbit proof & all 256 assignments checked); 56-vertex planar 2-in-4 clause gadget $C_c$ (Lemma 6, exact 6/16 port tuples); planar 44-net-vertex component bridge $B$ (Lemma 7, unconditional extension for all 4 color pairs).
- **Section 4 Reduction & Theorem 1(1)–(3):** Polynomial-time reduction from Monotone Planar 2-in-4-SAT (KKW07 Lemma 3) produces simple, connected, planar, 3-regular, triangle-containing graphs $G_\Phi$ (including $C = \emptyset \mapsto G_\emptyset$, $V = 14$), yielding $\mathbf{NP}$-completeness of $\sigma(G)=2$ and $\eta(G)=2$, $\mathbf{NP}$-equivalence of computing $\sigma(G)$, and $\mathbf{coNP}$-completeness of deciding $\sigma(G) = \chi(G)$. Independently verified on a $d=4$ variable-comb instance (`V=354, E=531, F=179`, Euler exact, $\sigma=2$).

---

## 4. Verbatim Verification Outputs (Pass 2)

### File Hygiene & `__pycache__`
- Line counts: `TARGET.md` (`56`), `PROOF.md` (`191`), `verify.py` (`1,006`).
- `find targets/dehghan-1403.6288-planar-cubic-sigma -name '__pycache__'` → empty.
- External AST & hygiene checks: `AST_HITS: count=0 hits=[]`, `HYGIENE TARGET.md: count=0`, `HYGIENE PROOF.md: count=0`, `HYGIENE verify.py: count=0`.

### Target `verify.py`
Command: `.venv/bin/python -B -W error -u targets/dehghan-1403.6288-planar-cubic-sigma/verify.py` (exit code `0`, `0.22s`):
```text
Suite 1 PASS: all 7 gadgets + 56-vert 2-in-4 clause gadget (exact 6/16) verified.
Suite 2 PASS: KKW 2007 Lemma 3 crossing & negation gadgets verified.
  [OK] single_clause_deg1_SAT: V=92, E=138, F=48, Euler=92+48==140, 3-reg=True, tri=True, Phi=True, sigma2=True
  [OK] two_clauses_deg1_deg2_SAT: V=156, E=234, F=80, Euler=156+80==236, 3-reg=True, tri=True, Phi=True, sigma2=True
  [OK] kkw07_negation_gadget_SAT: V=284, E=426, F=144, Euler=284+144==428, 3-reg=True, tri=True, Phi=True, sigma2=True
  [OK] three_neg_ring_UNSAT: V=810, E=1215, F=407, Euler=810+407==1217, 3-reg=True, tri=True, Phi=False, sigma2=False
  [OK] bridged_2comp_SAT_plus_UNSAT: V=946, E=1419, F=475, Euler=946+475==1421, 3-reg=True, tri=True, Phi=False, sigma2=False
  [OK] bridged_2comp_SAT_plus_SAT: V=420, E=630, F=212, Euler=420+212==632, 3-reg=True, tri=True, Phi=True, sigma2=True
Suite 3 PASS: all 6 end-to-end planar 3-regular reductions verified.
Suite 4 PASS: K_4 (no sigma=2), Q_3 (sigma=2), prism K_3[]K_2 (no sigma=2), G_empty (14-vert tri, sigma=2, chi=3) verified.
AST_SELF_AUDIT=PASS
ALL SUITES PASS
```

### Independent Clean-Room Verifier (`/tmp/audit_dehghan.py`)
Command: `.venv/bin/python -B -W error -u /tmp/audit_dehghan.py` (exit code `0`, `0.06s`):
```text
AST_HITS: count=0 hits=[]
HYGIENE TARGET.md: count=0
HYGIENE PROOF.md: count=0
HYGIENE verify.py: count=0
[INDEP PASS] Clean-room D-wire (64), T_139 (256, 6/16), and 14-vert cubic tri/sigma=2/chi=3 graph verified
[INDEP PASS] d=4 comb instance compiled & verified: V=354, E=531, F=179, Euler OK, sigma=2 OK
INDEP_DEHGHAN_COMPLETE
```
