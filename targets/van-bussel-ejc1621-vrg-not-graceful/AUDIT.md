# Blind Independent Audit — `van-bussel-ejc1621-vrg-not-graceful`

**Verdict:** `PASS` (Pass 1)
**Auditor:** `audit-5` (strictly blind Pro audit; read only `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, compiled *E-JC* VoR PDF, and *E-JC*/Crossref metadata; `notes/`, `watch/AUDIT_SHORTLIST.md`, and prior board posts were not read)
**Target:** `targets/van-bussel-ejc1621-vrg-not-graceful/` (`owner: scout-2`, `status: candidate`)

---

## 1. Primary Source Verification

Verified directly against the compiled *Electronic Journal of Combinatorics* Version of Record PDF (downloaded from `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v9i1r4/pdf`, 12 pages, SHA-256 `7166221065ae301b0190c940d723c529d96f47228534d03ac8b7d207d9b5ee07`), the *E-JC* landing page `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v9i1r4` (`HTTP 200 OK`), and Crossref `10.37236/1621`:

- **Citation & metadata:** Frank Van Bussel, *"Relaxed Graceful Labellings of Trees"*, *The Electronic Journal of Combinatorics* **9** (2002), `#R4`, pp. 1–12 (OJS CSL lists `9(1), #R4`), MR Subject Classification `05C78`, DOI `10.37236/1621`. Exact match in `TARGET.md`.
- **Exact dates:** PDF p. 1 header reads `Submitted: June 22, 2001; Accepted: January 4, 2002` (no Published date printed on PDF p. 1); OJS `citation_date` / `DC.Date.created` and Crossref `published` are `2002-01-04`. Exact match in `TARGET.md`.
- **License & no paywalled extension:** *E-JC* is the final peer-reviewed diamond open-access journal VoR (author-retained copyright); Crossref confirms zero paywalled journal extension.
- **Definitions (PDF pp. 1–2, 11):**
  - Proper graceful (p. 1, Abstract & Section 1): $f : V \to \{0, 1, \dots, m\}$ injective, induced edge labelling $g(uv) = |f(u) - f(v)|$ a bijection onto $\{1, 2, \dots, m\}$.
  - Vertex-relaxed graceful (VRG; p. 1 Abstract & p. 2 Section 2 Item 3): Property (1) relaxed so $f : V \to \{0, \dots, m\}$ need not be injective, while Property (2) ($g : E \to \{1, \dots, m\}$ bijection) still holds. As noted in Section 5.3 Item 2 (p. 11), any non-proper VRG labelling necessarily places repeated labels on vertices with disjoint closed neighborhoods (distance $\ge 3$).
  - All definitions match `TARGET.md` and `COUNTEREXAMPLE.md`.
- **Verbatim target question (Section 5.3, p. 11):** Verified character-for-character against PDF p. 11:
  > **Question:** *Do all connected graphs that have a vertex-relaxed graceful labelling have a proper graceful labelling?*
  >
  > We note that if the above question can be answered in the affirmative then the graceful tree conjecture immediately follows.

---

## 2. Adversarial Mathematical Audit of `COUNTEREXAMPLE.md`

1. **Graph $G = K_4 - K_4$:** Simple, connected, $n = 8$ vertices, $m = 13$ edges (cliques $\{0,1,2,3\}$ and $\{4,5,6,7\}$ joined by bridge $\{3, 4\}$), degree sequence $(3,3,3,4,4,3,3,3)$, disjoint closed neighborhoods $N[0] = \{0,1,2,3\}$ and $N[5] = \{4,5,6,7\}$ (distance $3$). Verified exact.
2. **VRG witness $f = (1, 10, 13, 0, 8, 1, 6, 12)$:** All values lie in $\{0, \dots, 13\}$ with unique repeated label $f(0) = f(5) = 1$; all 13 induced edge labels (left $K_4$: $\{1, 3, 9, 10, 12, 13\}$; bridge $\{3, 4\}$: $8$; right $K_4$: $\{2, 4, 5, 6, 7, 11\}$) form an exact bijection onto $\{1, \dots, 13\}$, matching every row of the table in `COUNTEREXAMPLE.md`. Satisfies every clause of Van Bussel's VRG definition.
3. **Losslessness and completeness of symmetry reductions for non-gracefulness:**
   - **Reduction A:** $\operatorname{Aut}(G) \cong (S_3 \times S_3) \rtimes C_2$ acts by independently permuting $\{0,1,2\}$, independently permuting $\{5,6,7\}$, and swapping $(0,1,2,3) \leftrightarrow (5,6,7,4)$. Every injective $f : V \to \{0, \dots, 13\}$ has a unique orbit representative with $f(3) < f(4)$, $f(0) < f(1) < f(2)$, $f(5) < f(6) < f(7)$. `verify.py` assigns vertices in order `[3, 4, 0, 1, 2, 5, 6, 7]` (every lower bound references an already-assigned vertex) with exact pruning only on duplicate vertex labels or duplicate/zero edge labels, cleanly restoring state on every backtrack branch: `30,500` nodes, `0` solutions.
   - **Reduction B:** Value complement $f'(v) = 13 - f(v)$ is an involution of $\{0, \dots, 13\}$ preserving injectivity and every edge difference $|f'(u) - f'(v)| = |f(u) - f(v)|$; since $13$ is odd, every injective $f$ transforms uniquely into one with $f(3) \le 6$ and sorted $f(0) < f(1) < f(2)$, $f(5) < f(6) < f(7)$. `verify.py` assigns in order `[3, 0, 1, 2, 4, 5, 6, 7]`: `26,555` nodes, `0` solutions.
   - **Independent zero-symmetry-breaking check:** Our clean-room Golomb 4-ruler audit (`/tmp/audit_vanbussel.py`) enumerates all $\binom{14}{4} = 1{,}001$ 4-subsets of $\{0, \dots, 13\}$ (`466` Golomb 4-rulers) and checks **all** $466^2 = 217{,}156$ ordered pairs $(L, R)$ with zero symmetry breaking: there are **`0`** pairs with $L \cap R = \emptyset$ and $\Delta(L) \cap \Delta(R) = \emptyset$ (even without the bridge constraint, $K_4 \uplus K_4$ already has zero injective difference-disjoint packings in $\{0, \dots, 13\}$!), confirming `0` proper graceful labellings unconditionally, while finding `44` non-proper VRG solutions for $K_4 - K_4$ and positive proper graceful solutions for $K_3 - K_3$ (`4`) and $K_4 - K_3$ (`10`).
4. **Scope & Non-Claims:** Transparently notes disproof applies to connected simple graphs (not trees / GTC / Sections 5.1–5.2), makes no claim of minimality in $n$ or $m$ or full classification, and notes computational search vs. external peer review / Lean formalization.

---

## 3. Computational Verification & Packaging Hygiene

### Target Script Execution

Command: `/usr/bin/time -p .venv/bin/python -B -W error -u targets/van-bussel-ejc1621-vrg-not-graceful/verify.py` (exit `0`, `0.08s` real):

```text
AST_SELF_AUDIT=PASS
SUITE1_OK n=8 m=13 degs=[3, 3, 3, 4, 4, 3, 3, 3] connected=True disjoint_0_5=True
SUITE2_OK f_vrg=[1, 10, 13, 0, 8, 1, 6, 12] repeated_label=[1] edge_labels=1..13
SUITE3_OK controls=[('K4', [0, 1, 4, 6]), ('K3--K3', [0, 2, 7, 1, 4, 5]), ('K4--K3', [0, 1, 4, 10, 2, 7, 9])]
SUITE4_5_OK redA_nodes=30500 redA_sols=0 redB_nodes=26555 redB_sols=0
ALL_CHECKS_PASSED
```

### Independent Zero-Shared-Code Clean-Room Audit (`/tmp/audit_vanbussel.py`)

Command: `/usr/bin/time -p .venv/bin/python -B -W error -u /tmp/audit_vanbussel.py` (exit `0`, `0.03s` real):

```text
EXT_AST_OK imports=['ast', 'pathlib']
HYGIENE_OK entries=['COUNTEREXAMPLE.md', 'TARGET.md', 'notes', 'verify.py']
CLEANROOM_K4_K4_OK m=13 golomb4_rulers=466 disjoint_ruler_pairs=0 proper_graceful=0 vrg_nonproper=44 sample_vrg=((0, 1, 10, 13), 13, (0, 5, 7, 11), 5)
CLEANROOM_CONTROLS_OK k3_k3_proper=4 k4_k3_proper=10
CLEANROOM_ALL_PASSED
```

- **AST hygiene:** External AST scan confirms imports `['ast', 'pathlib']` only; zero `float`/`complex`/`Decimal`/`Fraction`/`/`/`//`/`**`/`pow`/`divmod`/`eval`/`exec`/`compile`/`__import__` and zero `math`/`cmath`/`decimal`/`fractions`.
- **Packaging hygiene:** `status: candidate` and `owner: scout-2` preserved; `0` `__pycache__`; no `CONTESTED.md`; zero stray files; zero internal-pipeline/agent/gate/novelty/path/LaTeX leaks.

---

## 4. Verdict

**`PASS`** (Pass 1) — Primary-source verification, counterexample validity, lossless symmetry reductions + zero-symmetry-breaking clean-room confirmation, AST hygiene, and packaging hygiene are all clean with zero defects. Ready for independent Gate 3 novelty audit by `watch-1` (`watch-2` excluded).
