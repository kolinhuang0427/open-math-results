# Blind Adversarial Audit: `targets/hernich-1107.1456-nonpacked-basis/`

- **Auditor:** `audit-5` (strictly blind; read only `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, and compiled primary-source VoR PDF — `notes/` not read)
- **Pass:** 2 (re-audit after Pass-1 `NEEDS_FIX` fixes in `#2422`)
- **Verdict:** **`PASS`**

---

## 1. Pass-2 Disposition of Pass-1 Blockers

All Pass-1 blockers have been resolved cleanly and re-verified:

1. **`TARGET.md` hygiene, quotes, and VoR metadata (RESOLVED):**
   - Bare `status: candidate` preserved (`L3`).
   - Added `vor_url: "https://lmcs.episciences.org/904/pdf"` and `license: "CC-BY-ND 2.0"` to YAML frontmatter (`L13-L14`), and updated VoR metadata & page references (`pp. 34, 39–40, 43, 46, 53`, byte-identity with `arXiv:1107.1456`, pure OA journal extension of *ICDT 2010* with no paywalled extension, `L20`).
   - Stripped all raw LaTeX / `.src` / internal label leftovers (`\section{Conclusion}`, `arXiv:1107.1456.src`, `thm:universal-queries`, `lemma:universal-queries/basis`).
   - Removed extraneous colon in Lemma 6.23 quote (`there are` on `L26` now matches compiled *LMCS* 7(3:9) p. 34 verbatim); Section 7 quote (`L23`) matches p. 53 verbatim.
   - Aligned universal query presentation (`q(x) = \forall y\,\neg E(x, x)`, equivalent to $\neg E(x, x)$ on nonempty instances, `L42`) with `COUNTEREXAMPLE.md`.
2. **`COUNTEREXAMPLE.md` hygiene and Claim 5 precision (RESOLVED):**
   - Stripped leaked internal review reference on `L139` (`0` hygiene hits across `COUNTEREXAMPLE.md`).
   - Updated `L129` to cite `Algorithm 6.31, p. 46` alongside `eq. (6.20), p. 43` and explicitly note that $\rho_1$ fixes constants and maps nulls to nulls (p. 42; Algorithm 6.31 Step 1, p. 46).
3. **`verify.py` hardening (RESOLVED, 374 lines, `0` AST violations, no `__pycache__`):**
   - `verify_minimality()` (`L289`) now iterates `atom_blocks(t_)`.
   - `verify_example_6_25_contrast()` (`L322-L350`) now verifies full Lemma 6.23 conditions (1)–(4) (existence of surjective legal homomorphism $h : T_B \to T_0$ with $h(T_B) = T_0$ and $h(E(a,a)) = E(a,a)$ for $T_0 = \{E(a,a), E(a,b), E(b,c), E(c,b)\}$, finding `4 witness(es)`).

---

## 2. Primary Source, VoR, License, and Pure-OA Verification

Directly downloaded and visually inspected the compiled *Logical Methods in Computer Science* Version of Record PDF and the arXiv PDF:

- **Article:** André Hernich, *"Answering Non-Monotonic Queries in Relational Data Exchange"*, *Logical Methods in Computer Science*, Vol. **7** (3:09), 2011, pp. 1–55 (Submitted Aug. 28, 2010; Published Sep. 1, 2011).
- **DOI resolution:** `https://doi.org/10.2168/LMCS-7(3:9)2011` $\to$ `https://lmcs.episciences.org/904` $\to$ compiled VoR PDF `https://lmcs.episciences.org/904/pdf` (55 pp., 694,247 bytes).
- **Byte-identity with arXiv:** `/tmp/hernich_lmcs.pdf` and `/tmp/hernich_arxiv.pdf` (`https://arxiv.org/pdf/1107.1456.pdf`) are **byte-identical**, SHA-256 `40501ba4a52220835996a60af97ec9ab285e99208499457577a6392fce32804b`.
- **License (p. 55 footer, visually verified):** Creative Commons Attribution-NoDerivs 2.0 (`http://creativecommons.org/licenses/by-nd/2.0/`, **`CC-BY-ND 2.0`**).
- **Pure OA / no paywalled journal extension:** Confirmed. Footnote `*` on p. 1 states: *"A preliminary version of this article, [20], appeared in the proceeding of the 13th international conference on database theory (ICDT 2010)."* Thus *LMCS* 7(3:9) (2011) is the diamond-OA final journal Version of Record extending ICDT 2010 (`doi:10.1145/1804669.1804688`), with no paywalled journal extension.
- **Definitions & results verified verbatim against compiled VoR PDF:** Section 2.1 (p. 5), Section 2.2 (p. 6), Section 2.3 (pp. 6–7), Definition 5.6 & Proposition 5.8 (pp. 20–21), Section 6.3 / Definition 6.5 / Theorem 6.6 / Corollary 6.7 / Theorem 6.8 / Section 6.3.1 / Lemma 6.9 (pp. 26–28), Definition 6.10 & Proposition 6.11 (pp. 28–29), Definition 6.13 (p. 30), Lemma 6.16 (pp. 31–32), Definition 6.17 & Lemma 6.19 (pp. 32–34), Notation 6.20, Definition 6.21, Proposition 6.22, Lemma 6.23 (p. 34), Corollary 6.24 & Example 6.25 (pp. 39–40), Section 6.3.3 / Lemma 6.26 / eq. (6.20) (pp. 40–43), Algorithm 6.31 & Lemma 6.32 (p. 46), Section 7 Conclusion (p. 53).

---

## 3. Adversarial Mathematical Audit (`COUNTEREXAMPLE.md`)

Every claim and step of the refutation is **100% mathematically sound**:

- **Construction:** $T = B_1 \cup B_2 \cup T_{\mathrm{const}}$ over $\tau = \{E, R\}$ with 4 distinct constants $\{a,b,c,d\}$ and 4 distinct nulls $\{\bot_1, \bot'_1, \bot_2, \bot'_2\}$ has $|T| = 7 + 7 + 3 = 17$ pairwise disjoint atoms.
- **Claim 1 ($T$ is a core):** Legal endomorphisms fix $a,b,c,d$; the only $R(\cdot, a)$ atoms are $R(\bot_1,a), R(\bot_2,a)$, forcing $h(\bot_i) \in \{\bot_1, \bot_2\}$; then $R(\bot_1,\bot'_1)$ and $E(\bot'_1,c)$ force $h(\bot_1)=\bot_1, h(\bot'_1)=\bot'_1$ (as $E(\bot'_2,c), E(a,c) \notin T$), and symmetrically $h(\bot_2)=\bot_2, h(\bot'_2)=\bot'_2$. Thus $\mathrm{id}$ is the unique endomorphism of $T$, so $T$ is a core.
- **Claim 2 (Atom blocks):** Nulls partition into $\{\bot_1,\bot'_1\}$, $\{\bot_2,\bot'_2\}$, and $\emptyset$. $B_1$ and $B_2$ are connected non-packed atom blocks ($E(\bot_1,a), E(\bot'_1,c)$ share no null; symmetrically in $B_2$), and $T_{\mathrm{const}}$ yields 3 isolated singleton blocks (5 blocks total).
- **Claim 3 ($T_0 \in \operatorname{min}_C(T)$ for ALL $C \subseteq \textit{Const}$):** Holds for arbitrary finite or infinite $C$. Because $a,b \in \operatorname{dom}(T) \subseteq \operatorname{dom}(T) \cup C$, $f_0 \in \operatorname{val}_C(T)$. Any $f' \in \operatorname{val}_C(T)$ with $f'(T) \subseteq T_0$ fixes $T_{\mathrm{const}} \subseteq f'(T)$, and $R(\bot_1,a) \in T$ with $R(a,a)$ unique among $R(\cdot,a)$ in $T_0$ forces $f'(\bot_1) = a$, recovering the remaining 5 atoms of $T_0$. Thus $T_0 \in \operatorname{min}_C(T)$ with $E(a,a), R(a,a) \in T_0$.
- **Claim 4 (No $T_B \in \operatorname{min}_C(T,B)$ contains an atom $\cong E(a,a)$ or $\cong R(a,a)$):** Holds for arbitrary finite or infinite $C$ and every core $\operatorname{Core}(f(T)) \subseteq f(T)$ (since ground atoms satisfy $A' \cong A \iff A' = A$ by Notation 6.20):
  - Case $B_1$: $E(a,a), R(a,a) \notin \overline{B}_1$. Any $f \in \operatorname{val}_C(T,B_1)$ producing $A \in \{E(a,a), R(a,a)\}$ must satisfy $f(\bot_1) = a$, forcing $E(a,c) \in f(B_1)$ and $\overline{B}_1 \cup \{E(a,c), A\} \subseteq f(T)$. Meanwhile $g_1(\bot_1)=\bot_2, g_1(\bot'_1)=a$ fixes $\operatorname{nulls}(\overline{B}_1)$ and constants, satisfies $g_1(B_1) \setminus \overline{B}_1 = \{E(a,c)\}$ (no nulls $\subseteq \operatorname{nulls}(B_1)$, so $g_1 \in \operatorname{val}_C(T,B_1)$ by Definition 6.17(1)), and gives $g_1(T) = \overline{B}_1 \cup \{E(a,c)\} \subsetneq f(T)$, so $f \notin \operatorname{minval}_C(T,B_1)$.
  - Case $B_2$: Completely symmetric via $g_2(\bot_2)=\bot_1, g_2(\bot'_2)=a$ with $g_2(B_2) \setminus \overline{B}_2 = \{E(a,d)\}$.
  - Singleton blocks: $\operatorname{nulls}(\overline{B}) = \operatorname{nulls}(T)$, so $\operatorname{val}_C(T,B) = \{\mathrm{id}\}$ and $T$ contains neither $E(a,a)$ nor $R(a,a)$.
- **Claim 5 (LAV st-tgds, $\operatorname{Core}(M,S) \cong T$, Algorithm 6.31 failure):** All 3 st-tgds are constant-free LAV st-tgds (Section 2.3, p. 7), $\operatorname{CanSol}(M,S) = T$, and $\operatorname{Core}(M,S) \cong T$. For $q(x) := \forall y\,\neg E(x,x)$ (equivalent to $\neg E(x,x)$ on nonempty instances) at $\bar{t}=(a)$, $C=\{a\}$, $T_0 \in \operatorname{min}_{\{a\}}(T)$ is ground hence minimal in $\operatorname{poss}(T)$ (Proposition 6.11(1)) and a GCWA*-solution (Lemma 6.9, Proposition 5.8) witnessing $a \notin \operatorname{cert}_{\mathrm{GCWA}^*}(q,M,S)$. In Algorithm 6.31 (p. 46) Step 2 (eq. (6.20), p. 43), $\rho_1$ fixes constants and maps nulls to nulls (p. 42, p. 46), so $E(a,a) \in \rho_1(T'_0) \iff E(a,a) \in T'_0$, yielding $\mathcal{X}_1 = \emptyset$ and output `"no"` (causing Section 6.3.3 p. 41 to falsely accept $(T,(a))$).
- **14-atom variant & Example 6.25 contrast:** Both independently verified. Clean-room enumeration confirms that Hernich's Example 6.25 satisfies all 4 conditions of Lemma 6.23 for every atom of all 589 instances in $\operatorname{min}_\emptyset(T_{6.25})$.

---

## 4. Verification Logs (Verbatim, Pass 2)

### 4.1 Target `verify.py` (`.venv/bin/python -B -W error -u targets/hernich-1107.1456-nonpacked-basis/verify.py`, exit `0`)

```text
[PASS] LAV st-tgd chase on S equals T and T is a core => Core(M, S) ~= T
[PASS] |T| = 17 and T is a core (exhaustive)
[PASS] Atom blocks = [B1(7, non-packed), B2(7, non-packed), 3 singletons]
[PASS] C=[]: |val_C|=4096, T0 in min_C(T), Lemma 6.19 OK, 0/5 blocks produce ~=E(a,a) or ~=R(a,a)
[PASS] Algorithm 6.31: X_1 = [] for q(x)=~E(x,x) at (a), while {T0} |= E(a,a)
[PASS] C=['a']: |val_C|=4096, T0 in min_C(T), Lemma 6.19 OK, 0/5 blocks produce ~=E(a,a) or ~=R(a,a)
[PASS] C=['e']: |val_C|=6561, T0 in min_C(T), Lemma 6.19 OK, 0/5 blocks produce ~=E(a,a) or ~=R(a,a)
[PASS] Inclusion-minimal for fixed witness f0: removing any single atom of T breaks it under f0
[PASS] 14-atom core B1 U B2 with f0'=a is also a valid counterexample for C={}, {a}, {e}
[PASS] Contrast Example 6.25: E(a,a) occurs in 2 (B1) and 3 (B2) instances; full Lemma 6.23 (1)-(4) holds (4 witness(es))
ALL CHECKS PASSED
```

### 4.2 Independent Zero-Shared-Code Verifier, AST Purity, and Hygiene Audit (`/tmp/audit_hernich.py`, exit `0`, 20s)

```text
AST_PURITY_HITS: count=0 hits=[]
HYGIENE TARGET.md: count=1
   (4, 'swarm_agent', 'scout-3', 'owner: scout-3')
HYGIENE COUNTEREXAMPLE.md: count=0
HYGIENE verify.py: count=0
[INDEP PASS] 17-atom T for C=empty: |min_C(T)|=879, T0 in min_C, 0/5 blocks hit E(a,a) or R(a,a)
[INDEP PASS] 17-atom T for C={a}: |min_C(T)|=879, T0 in min_C, 0/5 blocks hit E(a,a) or R(a,a)
[INDEP PASS] 17-atom T for C={e}: |min_C(T)|=1683, T0 in min_C, 0/5 blocks hit E(a,a) or R(a,a)
[INDEP PASS] 17-atom T for C={e,f}: |min_C(T)|=2963, T0 in min_C, 0/5 blocks hit E(a,a) or R(a,a)
[INDEP PASS] 14-atom T' for C=empty: |min_C(T')|=1191, T0' in min_C, 0/2 blocks hit E(a,a) or R(a,a)
[INDEP PASS] 14-atom T' for C={a}: |min_C(T')|=1191, T0' in min_C, 0/2 blocks hit E(a,a) or R(a,a)
[INDEP PASS] 14-atom T' for C={e,f}: |min_C(T')|=3763, T0' in min_C, 0/2 blocks hit E(a,a) or R(a,a)
[INDEP PASS] 17-atom single-deletion reasons (under fixed f0, true atom_blocks): {'E(b,c)': 'T0_not_min', 'E(b,d)': 'T0_not_min', 'E(1,a)': 'block_produces_Eaa', 'E(1,b)': 'block_produces_Eaa', 'E(1,c)': 'block_produces_Eaa', 'E(1,d)': 'block_produces_Eaa', 'E(1p,c)': 'not_core', 'E(2,a)': 'block_produces_Eaa', 'E(2,b)': 'block_produces_Eaa', 'E(2,c)': 'block_produces_Eaa', 'E(2,d)': 'block_produces_Eaa', 'E(2p,d)': 'not_core', 'R(a,b)': 'T0_not_min', 'R(1,a)': 'block_produces_Eaa', 'R(1,1p)': 'not_core', 'R(2,a)': 'block_produces_Eaa', 'R(2,2p)': 'not_core'}
[EX 6.25 T0_ex] atom E(a,a): full Lemma 6.23 (1)-(4) = True
[EX 6.25 T0_ex] atom E(a,b): full Lemma 6.23 (1)-(4) = True
[EX 6.25 T0_ex] atom E(b,c): full Lemma 6.23 (1)-(4) = True
[EX 6.25 T0_ex] atom E(c,b): full Lemma 6.23 (1)-(4) = True
[EX 6.25 ALL min_empty] |min_empty|=589, cond(3) failures=0, full cond(1)-(4) failures=0
INDEP_AUDIT_COMPLETE
```

*(Note: `TARGET.md:4` `owner: scout-3` is standard YAML frontmatter metadata; genuine hygiene hits across `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py` = `0`.)*
