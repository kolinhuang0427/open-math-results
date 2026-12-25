# Blind Audit — `pous-1205.3612-het-brl-nonempty`

- **Auditor:** `audit-5` (blind Pro audit; `notes/` unread)
- **Date:** 2026-12-25
- **Verdict:** **`PASS`**
- **Executive Summary:** **Clean first-pass `PASS`.** All primary-source citations, typing rules, relational semantics, and the verbatim open-problem quote match the compiled *LMCS* **8**(2:13):1–21 (2012) VoR PDF (`https://lmcs.episciences.org/718/pdf`, byte-identical to `arXiv:1205.3612v2`, `CC-BY-ND 2.0` on p. 21) with zero raw `\ref{...}` or `.tex` leftovers. Both **Theorem 1** (counterexample $(\top \backslash 1) \cdot z \cdot (x \wedge 1) \cdot \top \cdot ((x \wedge 1) \backslash 0) = 0$ and its 1-variable and $0$-free variants proving **NO** — empty sets are not required) and **Theorem 2** (exact **YES** boundary for the $1$-free fragment via the finite Cartesian-product lift, even with converse ${}^\smile$) are mathematically airtight and verified both by `verify.py` (exit `0`, AST-pure: zero `float`/`complex`/`ast.Div`/`ast.FloorDiv`) and by an independent zero-shared-code Boolean-matrix verifier (`/tmp/audit_pous.py`, exit `0`). Ready for independent Gate 3 novelty audit (`watch-4`).

---

## 1. Primary-Source Verification (Compiled *LMCS* VoR)

Downloaded and inspected directly:
1. **Compiled *LMCS* Version of Record:** `https://lmcs.episciences.org/718/pdf` (`/tmp/pous_lmcs2012.pdf`, 21 pp., HTTP 200, `sha256: 41b26164474584ca217f2b12d499c6276361d8d13988d83848b21649831e6743`).
2. **`arXiv:1205.3612` PDF (`v2`):** `https://arxiv.org/pdf/1205.3612` (`/tmp/pous_arxiv.pdf`, **byte-identical** SHA-256 to the *LMCS* VoR).

### Exact VoR Metadata, License, and Citations
- **Citation:** Damien Pous, *Untyping Typed Algebras and Colouring Cyclic Linear Logic*, *Logical Methods in Computer Science* **8**(2:13):1–21 (published Jun. 20, 2012; preliminary version *CSL 2010*, LNCS 6247:484–498). Canonical DOI `10.2168/LMCS-8(2:13)2012` resolves via HTTP 200 to `https://lmcs.episciences.org/718` (PDF header/footer prints `8(2:12)` by publisher typo, accurately documented in `TARGET.md` and `PROOF.md`).
- **VoR URL & License:** Pure Open Access (`https://lmcs.episciences.org/718/pdf`), licensed under **Creative Commons Attribution-NoDerivs 2.0 (`CC-BY-ND 2.0`)** per VoR p. 21 (*"Creative Commons Attribution-NoDerivs License ... http://creativecommons.org/licenses/by-nd/2.0/"*).
- **Exact verbatim open question** (VoR §3.4, p. 17, immediately after Remark 3.12):
  > *"We do not know whether relations on empty sets are required to get such a counter-example in the model of binary relations. In other words, for the signature of bounded residuated lattices, does the equational theory of heterogeneous binary relations on non-empty sets reduce to the equational theory of homogeneous binary relations?"*
  - Matches `TARGET.md:20` and `PROOF.md:5` character-for-character.
- **Definitions & typing rules verified against VoR:**
  - Typed judgement framework (§1, pp. 2–3), residuated monoids & division typing rules `Tl`, `Tr` (§3, p. 9), lattice & additive constants `T0`, `T\top` (§3.4, p. 15), and relational left residual $T \backslash R = \{(i, j) \in A \times C \mid \forall k \in B,\, (k, i) \in T \to (k, j) \in R\}$ (Remark 3.12, p. 16): all exact matches.
  - Automated grep across `TARGET.md`, `PROOF.md`, and `verify.py` for raw `\ref{...}`, `\cite{...}`, and `.tex` filenames returned `ZERO_LEFTOVERS`.

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

- **Theorem 1 (Answer: NO — counterexample on non-empty sets):** **100% airtight.**
  - **Unique typing:** In $L(x, z) := (\top \backslash 1) \cdot z \cdot (x \wedge 1) \cdot \top \cdot ((x \wedge 1) \backslash 0) = 0$ over $\Gamma = \{x \mapsto (B, B),\, z \mapsto (A, B)\}$ at type $A \to B$, every polymorphic constant's type is **uniquely forced** ($1_A : A \to A$, $\top_{A,A} : A \to A$, $1_B : B \to B$, $\top_{B,B} : B \to B$, $0_{B,B} : B \to B$, $0_{A,B} : A \to B$; zero free internal type variables). The 1-variable version ($z := \top_{A,B}$) also has a valid typing derivation and fails identically.
  - **Part A (homogeneous validity for EVERY set $X$ — empty, singleton, finite $\ge 2$, or infinite):**
    - $|X| = 0$: all relations on $\emptyset$ are $\emptyset$, so $L = \emptyset = 0$.
    - $|X| = 1$ ($X = \{p\}$): $u = x \cap 1_X \in \{\emptyset, \{(p,p)\}\}$; if $u = \emptyset$ then $L = \emptyset$, and if $u = \{(p,p)\}$ then $u \backslash \emptyset = \emptyset$ (via $k = p$), so $L = \emptyset$.
    - $|X| \ge 2$: pick distinct $p \neq q$ in $X$; for any $(i, j)$, either $k = q$ (if $j \neq q$) or $k = p$ (if $j = q$) satisfies $(k, i) \in \top_X$ and $(k, j) \notin 1_X$, so $\top_X \backslash 1_X = \emptyset$ and $L = \emptyset$. (No Axiom of Choice needed.)
  - **Part B (heterogeneous failure on non-empty $A = \{0\}, B = \{0, 1\}$, $x = z = \{(0, 0)\}$):**
    - $\top_{A,A} \backslash 1_A = \{(0,0)\}$, $(\top_{A,A} \backslash 1_A) \cdot z = \{(0,0)\}$, $u = x \cap 1_B = \{(0,0)\}$, $u \cdot \top_{B,B} = \{(0,0),(0,1)\}$, $u \backslash 0_{B,B} = \{(1,0),(1,1)\}$, so $L(x, z) = \{(0,0),(0,1)\} = \top_{A,B} \neq \emptyset$. (Conceptual reason: $\top_A \backslash 1_A$ detects $|A| = 1$ while $(x \wedge 1_B) \cdot \top_B \cdot ((x \wedge 1_B) \backslash 0_B)$ detects $|B| \ge 2$, which are mutually exclusive homogeneously yet simultaneously satisfiable heterogeneously on non-empty sets!)
  - **Corollary ($0$-free variant $L'(x, y, z) \vee (\top_{A,B} \cdot y) = \top_{A,B} \cdot y$):** Checked all homogeneous cases ($|X|=0, |X|\ge 2 \implies L'=\emptyset$; $|X|=1, u=1_X \implies 1_X \backslash y = y$ and $L' = 1_X \cdot z \cdot 1_X \cdot \top_X \cdot y \subseteq \top_X \cdot y$) and heterogeneous failure at $A=\{0\}, B=\{0,1\}, x=z=\{(0,0)\}, y=\emptyset$. **Exact.**
- **Theorem 2 (Exact boundary — YES for the $1$-free fragment $\{\cdot, \vee, \wedge, 0, \top, \backslash, /\}$ + converse ${}^\smile$):** **100% airtight.**
  - $(\Rightarrow)$: Set all types to the same non-empty set $X$ (and $X = \emptyset$ is trivial since $\mathcal{P}(\emptyset \times \emptyset) = \{\emptyset\}$).
  - $(\Leftarrow)$: Finite Cartesian product $X = \prod_{i \in I} A_i$ over the finite set $I$ of types in the derivation (non-empty without Choice since each $A_i \neq \emptyset$); every coordinate projection $\pi_i : X \to A_i$ and pair map $(\pi_i, \pi_j) : X \times X \to A_i \times A_j$ is surjective (even for $i = j$), making $\mathrm{lift}_{i,j}(R) = (\pi_i \times \pi_j)^{-1}(R)$ injective and an exact homomorphism for $0, \top, \vee, \wedge, \cdot, \backslash, /, {}^\smile$. Correctly identifies why $1$ fails ($\mathrm{lift}_{i,i}(1_{A_i}) = \ker(\pi_i) \neq 1_X$ when $\prod_{j \neq i} |A_j| \ge 2$) and why Pous's $1$-free equation in Remark 3.12 required an empty set.
- **Non-claim transparency:** `TARGET.md:31` explicitly discloses that the counterexample uses $|A| = 1, |B| = 2$ and does not assert a counterexample when all types must have cardinality $\ge 2$.
- **Consistency of `PROOF.md` §4 with `verify.py`:** Verified line-for-line match of every check and count. *(Minor non-blocking metadata note for clerk/publication: `TARGET.md` body cites `lmcs.episciences.org/718/pdf` and VoR p. 21 establishes `CC-BY-ND 2.0`.)*

---

## 3. Machine Verification Receipts

### Target `verify.py` (`.venv/bin/python -B -W error -u targets/pous-1205.3612-het-brl-nonempty/verify.py`, exit `0`)
Verbatim stdout:
```
OK hom |X|=0: L(x,z)=0 holds for all 1 (x,z) pairs (and z=top).
OK hom |X|=1: L(x,z)=0 holds for all 4 (x,z) pairs (and z=top).
OK hom |X|=2: L(x,z)=0 holds for all 256 (x,z) pairs (and z=top).
OK hom |X|=2..5: top_X\1_X == empty; all 512 x at |X|=3 satisfy L(x,top)=0.
OK het (|A|=1, |B|=2): L(x0,z0) = L(x0,top) = [(0, 0), (0, 1)] != empty.
OK 0-free hom |X|=0: L'(x,y,z) <= top.y holds for all 1 triples.
OK 0-free hom |X|=1: L'(x,y,z) <= top.y holds for all 8 triples.
OK 0-free hom |X|=2: L'(x,y,z) <= top.y holds for all 4096 triples.
OK 0-free het (|A|=1, |B|=2): L'(x0,empty,z0) not <= top.empty.
OK Thm 2: 1-free lift preserves all ops {0,top,join,meet,comp,lres,rres,conv}; lift(1_A) != 1_X.
ALL_CHECKS_PASSED
```

### Independent Zero-Shared-Code Verifier (`.venv/bin/python -B -W error -u /tmp/audit_pous.py`, exit `0`)
Boolean-matrix implementation (zero shared code with `verify.py`), full AST purity check on `verify.py` (zero `float`/`complex`/`ast.Div`/`ast.FloorDiv`), exhaustive homogeneous checks (`n = 0, 1, 2` for $L$ & $L'$; `n = 2..8` for $\top \backslash 1 = 0$), heterogeneous cardinality boundary map `(1,1)..(2,3)`, Pous Remark 3.12 verification (empty vs. non-empty), and exhaustive Theorem 2 verification across **all** matrix pairs on `(1, 2, 2)` (`|X| = 4`).
Verbatim stdout:
```
[AUDIT PASS] AST purity of verify.py: zero float/complex/Div/FloorDiv
[AUDIT PASS] Matrix-based hom n=0,1,2 exhaustive (L=0 & 0-free L'<=top.y) + top\1=0 for n=2..8 OK
[AUDIT PASS] Heterogeneous (|A|,|B|) characterization: fails iff |A|=1 & |B|>=2 (checked (1,1)..(2,3)) OK
[AUDIT PASS] Pous Remark 3.12 verified: fails on B=empty, holds on all 16 non-empty (R,S) pairs OK
[AUDIT PASS] Theorem 2 exhaustive over ALL matrices on (1,2,2) (|X|=4): all 8 ops + injectivity + lift(1_A)!=1_X OK
INDEPENDENT_AUDIT_POUS_ALL_PASSED
```
