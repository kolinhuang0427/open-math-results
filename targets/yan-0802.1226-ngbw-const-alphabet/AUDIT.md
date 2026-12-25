# Blind Audit — `targets/yan-0802.1226-ngbw-const-alphabet/`

- **Auditor:** `audit-5` (blind Pro auditor; inspected only `TARGET.md`, `PROOF.md`, `verify.py`, and compiled primary-source PDFs — did not read `notes/`, `watch/AUDIT_SHORTLIST.md`, or prior board posts about this target).
- **Verdict:** **`PASS`** (Pass 2 — all Pass-1 blocking defects resolved and re-verified).
- **Summary:** The affirmative resolution of Qiqi Yan (*LMCS* **4**(1:5):1–20, 2008, §5.4 Remark 5.12, p. 17) — proving $2^{\Omega(N \log(Nk))}$ lower bounds for $C_{\mathrm{NGBW}}$, $C_{\mathrm{NSW}}$, and $D_{\mathrm{NGBW} \to \mathrm{DRW}}$ over a $7$-letter alphabet ($N = 3m+1$) and binary alphabet $\{0, 1\}$ ($N_{\mathrm{bin}} = 21m+7$), together with Corollary 3(a) (distinct strict supersets through $k \le \binom{N}{\lfloor N/2 \rfloor}$) and Corollary 3(b) (strictly minimal `Acc` through $k = 2^{\Theta(N)}$ over both $|\Gamma_7| = 7$ and $|\Gamma_2| = 2$) — is **completely sound, self-contained, and independently verified**. Pass 2 confirmed all fixes: all 11 raw `.tex`/`.arxiv_cache`/`\ref`/line-number leftovers removed (`LEFTOVER_HITS count=0`), compiled VoR quotes (`Remark 5.7`), `vor_url`, `license: "CC-BY-ND 2.0"`, and bare `status: candidate` verified in `TARGET.md`, Corollary 3(a) aligned to distinct strict supersets in `PROOF.md:157`, Fact 2.1(2) complete-vs-incomplete DRW note added (`PROOF.md:118`), all 10 `ast.FloorDiv` (`//`) operators eliminated from `verify.py` (475 lines, `TARGET_VERIFY_AST_HITS count=0`, exit `0`), and `PROOF.md` §6 aligned verbatim with `verify.py`.

---

## 1. Primary-Source Verification

- **Compiled VoR:** Qiqi Yan, *Lower Bounds for Complementation of $\omega$-Automata Via the Full Automata Technique*, *Logical Methods in Computer Science* **4**(1:5):1–20, 2008 (submitted Jul. 25, 2007; published Mar. 19, 2008; `doi:10.2168/LMCS-4(1:5)2008`; VoR PDF `https://lmcs.episciences.org/992/pdf`, 20 pp.). Journal version of *ICALP 2006*; pure open-access journal article with no paywalled extension.
- **arXiv comparison:** `/tmp/yan_lmcs.pdf` and `/tmp/yan_arxiv.pdf` (`arXiv:0802.1226v3`) are **byte-identical** (`SHA-256: 09e0317a542170a08749a58d9c41a1c0d4aedaa01d0f62a94a0822e0806ab14d`).
- **License (VoR p. 20, verified on rendered page image):** Creative Commons Attribution-NoDerivs 2.0 (`CC-BY-ND 2.0`, `http://creativecommons.org/licenses/by-nd/2.0/`).
- **Verbatim conjecture (VoR §5.4, Remark 5.12, p. 17, verified on rendered page image; exact match in `TARGET.md:21` and `PROOF.md:5`):**
  > *"For the above lower bound, by Remark 5.7, the alphabet involved in the proof is of a size polynomial in $n$. It seems difficult to fix a constant alphabet, but we conjecture this to be possible if we aim at a weaker bound like $2^{\Omega(n\log nk)}$."*

---

## 2. Mathematical Audit of `PROOF.md` (Pass 2)

- **Section 1 ($\mathcal{B}^{(7)}_{m,k}$ and balanced minimal $\mathcal{F}$):** Sound. $|S| = 3m + 1$, strict termination of $\chi$-balancing via $\sum_j \chi(a_j)^2$, and $k - \chi(a_j) \ge \lfloor k/2 \rfloor$ are airtight.
- **Section 2 (Lemmas 1 & 2):** Sound. All transitions traced by hand and independently verified for $m = 2..6$: `park_0` kills $S \setminus B$, `visit(p, s)` deterministically returns $b_x \to b_x$ visiting $\{a_s\}$ iff $x = p$, and `step(p, q, s)` deterministically preserves $b_x$ ($x \neq p$) with no $A$-visit while branching $b_p$ into $(b_p, \emptyset)$ and $(b_q, \{a_s\})$.
- **Section 3 (PGCL-rankings, Lemmas 3 & 4):** Sound. Lemma 3(1)–(4), injectivity of $\langle f, g \rangle \mapsto \mathrm{seg}_{f,g}$, GC-segment property, and pairwise conflicts (Case I & Case II) are airtight and directly verified via SCC acceptance checks.
- **Section 4 (Theorems 1 & 2):** Sound. Lemma 5.3, Corollary 5.4 (VoR §5.2 p. 14), Streett pairs $\langle F_i, S \rangle$, and Fact 2.1(2) (VoR §2 p. 4, noting complete DRWs give $\ge |W|$ and incomplete DRWs $\ge |W| - 1$) yield the lower bounds for $C_{\mathrm{NGBW}}$, $C_{\mathrm{NSW}}$, and $D_{\mathrm{NGBW} \to \mathrm{DRW}}$. Binary trie encoding $\phi : \Gamma_7 \to \{0,1\}^3 \setminus \{111\}$ ($N_{\mathrm{bin}} = 21m + 7$) preserves exact run-to-run bijections and visited-$A$ sets; exact integer asymptotic certificates ($m! \ge (m/3)^m$, $\lfloor k/2 \rfloor \ge k/3$, $9^5 < 18^4$, $|W|^5 \ge (mk)^m$) are airtight.
- **Section 5 (Corollary 3):**
  - **Corollary 3(a) (`PROOF.md:157`, aligned with `TARGET.md:30`):** Distinct strict supersets proof verified — for $k' = \binom{m}{\lfloor m/2 \rfloor}$, subsets $U \subseteq S$ containing some $F_i \in \mathcal{F}$ are those with $|U \cap A| \ge \lfloor m/2 \rfloor$, totaling $\big(\sum_{j=\lfloor m/2 \rfloor}^m \binom{m}{j}\big) 2^{N - m} > 2^{N - 1} \ge \binom{N}{\lfloor N/2 \rfloor}$ for all $m \ge 2$ and both $N = 3m+1+d$ and $N_{\mathrm{bin}} = 21m+7+d$.
  - **Corollary 3(b) (`PROOF.md:160–169`):** Strictly minimal `Acc` via $\mathrm{seg}_{f,g} \cdot \mathtt{rot\_b}^m$ (and $\phi(\mathrm{seg}_{f,g} \cdot \mathtt{rot\_b}^m)$ over $|\Gamma_2| = 2$) verified sound through $k = 2^{\Theta(N)}$.

---

## 3. Computational Verification (Pass 2)

### 3.1 Target Verifier (`verify.py`, 475 lines)

Command: `.venv/bin/python -B -W error -u targets/yan-0802.1226-ngbw-const-alphabet/verify.py` (exit `0`).

Verbatim stdout:
```text
PASS: gadgets exact for m=2,3,4,5 (N=7,10,13,16, |Gamma|=7)
PASS: m=2, k=2, |W|=2 (min=2), checked=2, bin=True
PASS: m=3, k=2, |W|=12 (min=6), checked=12, bin=True
PASS: m=3, k=3, |W|=48 (min=6), checked=48, bin=True
PASS: m=4, k=2, |W|=24 (min=24), checked=24, bin=False
PASS: m=4, k=6, |W|=1944 (min=1944), checked=48, bin=False
PASS: Corollary 3(b) minimal extension m=3, total_k=4
PASS: Corollary 3(b) minimal extension m=4, total_k=23
PASS: Corollary 3(a) distinct strict supersets m=2..30
PASS: all exact integer asymptotic certificates verified
PASS: AST clean (zero float/complex/Decimal/Fraction/Div/FloorDiv/eval/exec/compile/__import__)
ALL CHECKS PASSED
```

### 3.2 Independent Zero-Shared-Code Verifier (`/tmp/audit_yan.py`)

Command: `.venv/bin/python -B -W error -u /tmp/audit_yan.py` (exit `0`).

Verbatim stdout:
```text
TARGET_VERIFY_AST_HITS count=0 hits=[]
LEFTOVER_HITS count=0
BALANCED_ACC_ALL_M2_5_OK
GADGETS_M2_6_OK
SCC_CONFLICT_OK m=2 k=2 |W|=2 bin=True
SCC_CONFLICT_OK m=3 k=2 |W|=12 bin=True
SCC_CONFLICT_OK m=3 k=3 |W|=48 bin=True
SCC_CONFLICT_OK m=4 k=2 |W|=24 bin=False
COROLLARY_3A_DISTINCT_SUPERSETS_OK m=2..30
COROLLARY_3B_BINARY_OK m=2,3
```
