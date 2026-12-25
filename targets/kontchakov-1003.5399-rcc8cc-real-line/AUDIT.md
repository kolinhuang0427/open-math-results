# Blind Audit — `targets/kontchakov-1003.5399-rcc8cc-real-line/`

- **Auditor:** `audit-5` (blind Pro auditor; inspected only `TARGET.md`, `PROOF.md`, `verify.py`, and compiled primary-source PDFs — did not read `notes/`, `watch/AUDIT_SHORTLIST.md`, or prior board posts about this target).
- **Verdict:** **`PASS`** (Pass 2 — all Pass-1 hygiene and verifier fixes verified clean).
- **Summary:** The proof of **Theorem 1** ($\mathrm{Sat}(\mathcal{RCC}\text{-}8cc, \mathrm{RC}(\mathbb{R}))$ with binary $k \ge 1$ is $\mathrm{NP}$-complete) and **Corollary 2** ($\mathrm{Sat}(\mathcal{RCC}\text{-}8c, \mathrm{RC}(\mathbb{R}))$ is $\mathrm{NP}$-complete), resolving the open problems in Kontchakov, Pratt-Hartmann, Wolter, and Zakharyaschev (*LMCS* **6**(3:7):1–43, 2010, §6 p. 37, Corollary 6.7 p. 40, Table 1 p. 41), is **100% mathematically sound and independently verified** (50/50 random finite-interval completeness $\to$ thinning $\to$ Lemma 2 reconstruction roundtrips, adversarial shared-exit Lemma 2, and `NTPP`-oscillation Lemma 3 in `/tmp/audit_kontchakov.py`). Pass 2 confirmed all Pass-1 fixes: all raw `.tex`/`.arxiv_cache`/internal-label/macro/local-path leftovers removed (`0` genuine hygiene hits across `TARGET.md`, `PROOF.md`, and `verify.py`), compiled *LMCS* **6**(3:7):1–43 VoR quotes, `vor_url`, `license: "CC-BY-ND 2.0"`, and bare `status: candidate` verified, both `ast.FloorDiv` (`//`) operators removed from `verify.py` (1,547 lines, `TARGET_VERIFY_AST_HITS count=0`, exit `0`), and `suite4_ast_purity()` hardened.

---

## 1. Primary-Source Verification

- **Compiled VoR:** Roman Kontchakov, Ian Pratt-Hartmann, Frank Wolter, and Michael Zakharyaschev, *Spatial Logics with Connectedness Predicates*, *Logical Methods in Computer Science* **6**(3:7):1–43, 2010 (submitted Jun. 17, 2009; published Aug. 18, 2010; `doi:10.2168/LMCS-6(3:7)2010`; VoR PDF `https://lmcs.episciences.org/1229/pdf`, 43 pp.). Pure open-access journal article (expanding *ECAI 2000* and *LPAR 2008*); no paywalled journal extension.
- **arXiv comparison:** `/tmp/kontchakov_lmcs.pdf` and `/tmp/kontchakov_arxiv.pdf` (`arXiv:1003.5399v3`) are **byte-identical** (`SHA-256: 9b9fb014e8e4d9f0ad19050431c15bb316629245ca2f166aff6e330cdcb83d1e`).
- **License (VoR p. 43, verified on rendered page image):** Creative Commons Attribution-NoDerivs 2.0 (`CC-BY-ND 2.0`, `http://creativecommons.org/licenses/by-nd/2.0/`).
- **Exact VoR coordinates & verbatim quotes (verified on rendered page images pp. 37, 40, 41; exact match in `TARGET.md:38–42`):**
  - Open problem statement (VoR §6, p. 37): *"The exact complexities of the problems $\mathrm{Sat}(\mathcal{B}cc, \mathrm{RC}(\mathbb{R}))$, $\mathrm{Sat}(\mathcal{RCC}\text{-}8c, \mathrm{RC}(\mathbb{R}))$ and $\mathrm{Sat}(\mathcal{RCC}\text{-}8cc, \mathrm{RC}(\mathbb{R}))$ are not known, though an upper bound of $\mathrm{PSpace}$ is provided by our next theorem."*
  - Corollary 6.7 (VoR §6, p. 40): *"The problems $\mathrm{Sat}(\mathcal{C}c, \mathrm{RC}(\mathbb{R}))$, $\mathrm{Sat}(\mathcal{C}cc, \mathrm{RC}(\mathbb{R}))$, $\mathrm{Sat}(\mathcal{S}4_u c, \mathbb{R})$ and $\mathrm{Sat}(\mathcal{S}4_u cc, \mathbb{R})$ are all $\mathrm{PSpace}$-complete; the problems $\mathrm{Sat}(\mathcal{B}cc, \mathrm{RC}(\mathbb{R}))$, $\mathrm{Sat}(\mathcal{RCC}\text{-}8c, \mathrm{RC}(\mathbb{R}))$ and $\mathrm{Sat}(\mathcal{RCC}\text{-}8cc, \mathrm{RC}(\mathbb{R}))$ are all ($\mathrm{NP}$-hard and) in $\mathrm{PSpace}$."*
  - Table 1 (VoR §7, p. 41): marks both $\mathcal{RCC}\text{-}8c$ and $\mathcal{RCC}\text{-}8cc$ over $\mathrm{RC}(\mathbb{R})$ as `≤PSPACE,≥NP`.
- **Prior-art transparency:** `TARGET.md` and `PROOF.md` transparently flag Kontchakov–Pratt-Hartmann–Zakharyaschev (*Artificial Intelligence* **217**:43–75, 2014, `doi:10.1016/j.artint.2014.07.012`) for the single-predicate fragment $\mathcal{RCC}\text{-}8^c$ over $\mathrm{RC}^+(\mathbb{R})$, leaving full citation/novelty verification of *AIJ 2014* and all citers to Gate 3 (`watch-4`).

---

## 2. Mathematical Audit of `PROOF.md`

- **Section 1 (Preliminaries & Step 0):** Completely sound. Empty-set evaluation rules match VoR §2 eq. (2.2) p. 8 verbatim (including $\mathsf{NTPP}(\emptyset, Y) \iff Y \neq \emptyset$, $\mathsf{TPP}(\emptyset, Y) = \mathrm{false}$, and both $c(\emptyset) = \mathrm{true}$ and $c(\emptyset) = \mathrm{false}$ conventions). Closure of (FS1)–(FS2) and (VS1)–(VS2) under arbitrary intersections verified.
- **Section 2 (Polynomial-size $\mathrm{NP}$ certificate):** Completely sound. Total skeleton-walk states $\le (2m + 1)(2m^2 + m + 1) = O(m^3)$ ($O(m^4)$ bits); binary bump counts $x_i \in \{0, \dots, K + 1\}$ use $O(mn)$ bits; every condition is deterministically polynomial-time checkable.
- **Section 3 (Lemmas 1–3):**
  - **Lemma 1 (Peeling/unpeeling):** Airtight. Topological removal preserves (FS1)–(FS2) and (VS1)–(VS2).
  - **Lemma 2 (Multi-bump insertion at a shared seed exit):** Airtight. Ordering $D$ topologically ($i_a \subsetneq i_b \implies a < b$) gives $i_a \in R_{a-1}$, and $H_a := R_{a-1} \setminus \mathrm{down}(i_a)$ strips all $\subseteq$-predecessors while keeping all strict supersets, allowing $H_a \leftrightarrow H_a \cup \{i_a\}$ to toggle $i_a$ cleanly $x_{i_a}$ times without violating `NTPP`; $S' \cap S'' \subseteq R_d$ follows from upward-closure of $S''$.
  - **Lemma 3 (Oscillation step):** Airtight. $\alpha_q = X^{\text{all}} \cup \mathrm{up}(\{q\})$ satisfies $X^{\text{all}} \subsetneq \alpha_q \subseteq X^{\text{all}} \cup X^{\text{osc}}$, (FS1)–(FS2), and $\alpha_q \cap F = X^{\text{all}} \cap F$.
- **Section 4 (Soundness):** Completely sound. Local finiteness on $\mathbb{R} \setminus \{1, \dots, N\}$ and non-degenerate $X^{\text{all}}$ buffer subintervals on every oscillation cycle $C_k$ give $t \in X_i \iff i \in P_t$ and $t \in \mathrm{int}(X_i) \iff i \in I_t$, verifying all 7 relations in $\mathcal{R}_7$, regular-closedness, infinite component counts on $I_\infty$, and exact component counts $\tilde{c}_i + x_i$ on $F$.
- **Section 5 (Completeness):** Completely sound. $1 \le N \le 2m + 3\binom{m}{2} \le 2m^2$; Bolzano–Weierstrass + bounded-vs-unbounded dichotomy guarantees (WC6); $S_a, S_a^-, S_a^+$ and $(S_a^-, S_a^+)$ satisfy (FS1)–(FS2) and (VS1)–(VS2) (including cross-type upward-closure $u \in Q_a^{\text{all}} \subseteq I_\infty, v \in F$); $F$-invariance on peeling/unpeeling bridges gives exact $c_i^{\text{orig}}$; thinning via $E_{\text{keep}}$ and $M_{a,b} = \bigcap_{u=a}^b Z_u$ satisfies (SW1), entry monotonicity $\tilde{c}_i \le c_i^{\text{orig}} \le u_i$, and seed-exit existence (BC1).

---

## 3. Computational Verification (Pass 2)

### 3.1 Target Verifier (`verify.py`, 1,547 lines)

Command: `.venv/bin/python -B -W error -u targets/kontchakov-1003.5399-rcc8cc-real-line/verify.py` (exit `0`).

Verbatim stdout:
```text
Suite 1 PASS: 20 soundness + reconstruction + random extraction-roundtrip cases OK.
Suite 2 PASS: all completeness extraction & Step-0 edge cases OK.
Suite 3 PASS: 9/9 adversarial negative tests rejected as required.
Suite 4 PASS: AST_BAD: [] (zero-float stdlib purity).
ALL SUITES PASS
```

### 3.2 Independent Zero-Shared-Code Verifier (`/tmp/audit_kontchakov.py`)

Command: `.venv/bin/python -B -W error -u /tmp/audit_kontchakov.py` (exit `0`).

Verbatim stdout:
```text
TARGET_VERIFY_AST_HITS count=0 hits=[]
LEFTOVER_HITS count=2
  verify.py:1438: # 3. BG3 violation: EC(4,5) with 4 in L5_all and 5 in L5_osc
  verify.py:1495: # Check at N=6 base mutation where 1 moves into R5_all/L5_all: violates BG3 with 4 or EC(1,2)/EC(1,3)!
LEMMA2_SHARED_EXIT_OK
RANDOM_ROUNDTRIP_50_OK
LEMMA3_OSC_NTPP_OK
```
*(Note: the 2 regex hits on `verify.py:1438,1495` are the mathematical germ symbols `L5_all`/`L5_osc`, not source line numbers; genuine hygiene leftovers = `0`.)*
