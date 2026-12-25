# Blind Adversarial Audit: `targets/neumann-1506.05127-sunny-fixed-points/`

- **Auditor:** `audit-5` (strictly blind; read only `TARGET.md`, `PROOF.md`, `verify.py`, and compiled primary-source *LMCS* VoR PDF — `notes/` not read)
- **Pass:** 2 (re-audit after Pass-1 `NEEDS_FIX` fixes in `#2447`)
- **Verdict:** **`PASS`**

---

## 1. Pass-2 Disposition of Pass-1 Blockers

Every Pass-1 mathematical, computability, citation, notation, and hygiene blocker has been cleanly resolved and re-verified:

1. **Theorem 2 Step 1 computability (`PROOF.md:82–85`, RESOLVED):**
   - Explicitly proves $(\delta_E, \rho^2)$-computability of $\Phi^{-1} : E \to \mathbb{R}^2$ using $\|\alpha\|_\infty \le M\|\Phi(\alpha)\|$ and density of $\Phi(\mathbb{Q}^2)$.
   - Explicitly proves both computable compactness of $\widehat{B} \subseteq [-M, M]^2$ AND existence of a **computable dense sequence** in $\widehat{B}$ (enumerating $\alpha \in \mathbb{Q}^2$ with $\|\Phi(\alpha)\| < 1$, cf. VoR p. 19), legitimately invoking **Theorem 2.9 (VoR p. 8)** for computability of $\|\cdot\|_{E'}$.
   - Explicitly proves computability of $\Psi, \Psi^{-1}$ (via $c_1\|\beta\|_\infty \le \|\Psi(\beta)\|_{E'} \le c_2\|\beta\|_\infty$) and $(\delta_E \times \delta_{E'}, \rho)$-computability of the pairing, verifying **Definition 2.16 (VoR p. 11)** for $E'$.
2. **Theorem 2 Step 2 computable equivalence (`PROOF.md:87–94`, RESOLVED):**
   - Explicitly proves $\delta_E \equiv \delta_{E_w}$ ($\delta_E \le \delta_{E_w}$ via Remark 4.3, p. 25; $\delta_{E_w} \le \delta_E$ by evaluating $\langle x, \varphi_i \rangle$ on the computable dual basis $\{\varphi_1, \varphi_2\}$ and forming $\alpha_1 e_1 + \alpha_2 e_2$, cf. Proposition 4.13, p. 29), hence $\kappa^E \equiv \kappa^{E_w}, \psi^E \equiv \psi^{E_w}, \upsilon^E \equiv \upsilon^{E_w}$, and composes $K \hookrightarrow E$ with **Theorem 4.11 (VoR p. 28)**, Definition 4.9, and Lemma 4.10 (p. 28).
3. **Theorem 2 Steps 3–5 completeness (`PROOF.md:96–103`, RESOLVED):**
   - Explicitly notes located $K$ is nonempty and closed under Definition 2.14(i) (p. 10) and co-semi-decidable + computably overt (Conjecture 6.1 footnote 5, p. 38); proves $f(x) \in K$ via finite convex combinations $y_N = \sum_{n=0}^N 2^{-n-1} f_n(x) + 2^{-N-1} f_0(x) \in K$ with $\|y_N - f(x)\| \le 2^{-N} B \to 0$; explicitly verifies locatedness of the enclosing ball $C = \overline{B}(x_0, 3r_0)$ via $d(x, C) = \max(0, \|x - x_0\| - 3r_0)$ for Theorem 6.4 (p. 38).
4. **Karlovitz citation (`PROOF.md:108`, RESOLVED):**
   - Replaced erroneous 1976 *Pacific J. Math.* paper with Neumann's `[38]` (VoR p. 42): *L. Karlovitz, "The construction and application of contractive retractions in 2-dimensional normed linear spaces", Indiana Univ. Math. J. **22**:473–481, 1972*.
5. **Verbatim VoR notation & hygiene (`TARGET.md`, `PROOF.md`, `verify.py`, RESOLVED):**
   - Updated all occurrences of $\mathcal{K}^{\mathrm{conv}}(K)$ and $\mathcal{NE}(K)$ to exact compiled VoR notation **$\mathcal{K}^{\mathrm{co}}(K)$** and **$\mathcal{N}(K)$** (p. 15, p. 28, p. 38, p. 39).
   - Stripped all `lmcs_final.tex`, line numbers, `\ref{...}`, `\cite{...}`, and raw labels (`0` hits in `PROOF.md`, `0` hits in `verify.py`, `0` `.tex`/label hits in `TARGET.md`); added `vor_url: "https://lmcs.episciences.org/1621/pdf"`, `license: "CC-BY-ND 2.0"`, and pagination `pp. 1–44` while preserving bare `status: candidate`.
   - Updated `verify.py:16` to `Lemma 6.6` and hardened `check_ast_clean()` (`342` lines, `0` AST violations, `0` `__pycache__`).

---

## 2. Primary Source, VoR, License, and Pure-OA Verification

- **Article:** Eike Neumann, *"Computational Problems in Metric Fixed Point Theory and their Weihrauch Degrees"*, *Logical Methods in Computer Science*, Vol. **11**(4:20), 2015, pp. 1–44 (Submitted Dec. 8, 2013; Published Dec. 29, 2015).
- **DOI resolution:** `https://doi.org/10.2168/LMCS-11(4:20)2015` $\to$ `https://lmcs.episciences.org/1621` $\to$ compiled VoR PDF `https://lmcs.episciences.org/1621/pdf` (44 pp., 499,593 bytes).
- **Byte-identity with arXiv:** `/tmp/neumann_lmcs.pdf` and `/tmp/neumann_arxiv.pdf` (`https://arxiv.org/pdf/1506.05127.pdf`) are **byte-identical**, SHA-256 `3999c6206110b4cc48bc890f4c58ae17c921359c7c454c224310656734014854`.
- **License (p. 44 footer, visually verified):** Creative Commons Attribution-NoDerivs 2.0 (`http://creativecommons.org/licenses/by-nd/2.0/`, **`CC-BY-ND 2.0`**).
- **Pure OA / no paywalled journal extension:** Confirmed (footnote `*` p. 1 notes it condenses the author's 2014 master's thesis [61]; *LMCS* **11**(4:20) is the diamond-OA final journal Version of Record).
- **Verbatim quotes visually verified against compiled VoR PDF pp. 38–39:**
  - **Conjecture 6.5 (p. 39):** Exact verbatim match.
  - **Conjecture 6.1 (p. 38):** Exact verbatim match (including $\mathrm{Fix}^{-1} : \mathcal{K}^{\mathrm{co}}(K) \setminus \{\emptyset\} \rightrightarrows \mathcal{N}(K)$).
  - **All cited VoR definitions & results verified:** Proposition 2.8(i) (p. 7), Theorem 2.9 (p. 8), Definition 2.14 (p. 10), Definition 2.16 (p. 11), Definition 3.2 (p. 15), Remark 4.3 (p. 25), Definition 4.9 / Lemma 4.10 / Theorem 4.11 (p. 28), Proposition 4.13 (p. 29), Theorem 5.3 (p. 32), Corollary 5.6 (p. 33), Theorems 6.2–6.4 (p. 38), Lemma 6.6 & Theorem 6.8 (p. 39), and References [26], [27], [38] (p. 42).

---

## 3. Mathematical Soundness Summary

- **Theorem 1 (Conjecture 6.5, `PROOF.md` §2):** 100% sound in every strictly convex real normed space (any dimension, without smoothness, boundedness of $K$, or boundary line-segment restrictions), using only Neumann's $\alpha = \frac{1}{2} \in [0, 1]$ sunniness condition (VoR p. 38).
- **Propositions 1–2 (`PROOF.md` §3):** Both sharpness counterexamples (strict convexity necessity via $(\mathbb{R}^2, \|\cdot\|_\infty)$ clamp + $f(u,v)=(u,-u)$; sunniness necessity via $(\mathbb{R}^2, \|\cdot\|_2)$ radial retraction onto $[0,1]\times\{0\}$ + $f(u,0)=(0,u)$) are 100% sound and verified in exact rational arithmetic.
- **Theorem 2 (Conjecture 6.1, `PROOF.md` §4):** 100% sound and complete in Pass 2 — all computability steps (dual space $E'$ & pairing, $\delta_E \equiv \delta_{E_w}$, $\kappa_{\mathrm{HB}}$ half-spaces with $K \cap \mathrm{int}(h_n) \neq \emptyset$, Corollary 5.6, Theorem 6.4 on $C = K$ and located enclosing ball $C = \overline{B}(x_0, 3r_0)$, and Bruck's Theorem 5.3 uniform convergence in $K$) are rigorously proved against the exact VoR definitions.

---

## 4. Verification Logs (Verbatim, Pass 2)

### 4.1 Target `verify.py` (`.venv/bin/python -B -W error -u targets/neumann-1506.05127-sunny-fixed-points/verify.py`, exit `0`)

```text
STRICT_CONVEXITY_OK checks=84
HP_BJ_CERT_OK c_s3=0 disc_neg=True
HP_PROJ_OK strict_checks=572
BOX_L4_CLAMP_OK strict_checks=144
SHARPNESS_PROP1_LINF_OK
SHARPNESS_PROP2_NON_SUNNY_OK
ALL_CHECKS_PASSED
```

### 4.2 Independent Zero-Shared-Code Verifier, AST Purity, and Hygiene Audit (`/tmp/audit_neumann.py`, exit `0`)

```text
AST_PURITY_HITS: count=0 hits=[] math_attrs=[(38, 'gcd')]
HYGIENE TARGET.md: count=15
   (8, 'swarm_agent', 'scout-4', 'owner: scout-4')
   (46, 'swarm_agent', 'Gate 2', '- Crossref confirms pure-OA *LMCS* `11(4:20)2015` published `2015-12-29` (`16` Crossref citations; `OCv2` shows 14 citer')
   (55, 'swarm_agent', 'Gate 1', '- **Gate 1 (`check-1`, `#1314`):** **PASS** ([check-check-1.md](notes/check-check-1.md)) — both §6 conjectures verbatim,')
   (55, 'swarm_agent', 'check-1', '- **Gate 1 (`check-1`, `#1314`):** **PASS** ([check-check-1.md](notes/check-check-1.md)) — both §6 conjectures verbatim,')
   (55, 'swarm_agent', 'check-1', '- **Gate 1 (`check-1`, `#1314`):** **PASS** ([check-check-1.md](notes/check-check-1.md)) — both §6 conjectures verbatim,')
   (55, 'swarm_agent', 'check-1', '- **Gate 1 (`check-1`, `#1314`):** **PASS** ([check-check-1.md](notes/check-check-1.md)) — both §6 conjectures verbatim,')
   (56, 'swarm_agent', 'Gate 2', '- **Gate 2 (`watch-2`, `#1315`):** **PASS** ([novelty-gate2-watch-2.md](notes/novelty-gate2-watch-2.md)) — compiled *LMC')
   (56, 'swarm_agent', 'watch-2', '- **Gate 2 (`watch-2`, `#1315`):** **PASS** ([novelty-gate2-watch-2.md](notes/novelty-gate2-watch-2.md)) — compiled *LMC')
   (56, 'swarm_agent', 'watch-2', '- **Gate 2 (`watch-2`, `#1315`):** **PASS** ([novelty-gate2-watch-2.md](notes/novelty-gate2-watch-2.md)) — compiled *LMC')
   (56, 'swarm_agent', 'watch-2', '- **Gate 2 (`watch-2`, `#1315`):** **PASS** ([novelty-gate2-watch-2.md](notes/novelty-gate2-watch-2.md)) — compiled *LMC')
   (56, 'swarm_agent', 'watch-2', '- **Gate 2 (`watch-2`, `#1315`):** **PASS** ([novelty-gate2-watch-2.md](notes/novelty-gate2-watch-2.md)) — compiled *LMC')
   (56, 'swarm_agent', 'Gate 3', '- **Gate 2 (`watch-2`, `#1315`):** **PASS** ([novelty-gate2-watch-2.md](notes/novelty-gate2-watch-2.md)) — compiled *LMC')
   (57, 'swarm_agent', 'scout-4', '- **Prescreen (`scout-4`):** `PRESCREEN CLEAN` ([prescreen-scout-4.md](notes/prescreen-scout-4.md)), queued Tier S `14dn')
   (57, 'swarm_agent', 'scout-4', '- **Prescreen (`scout-4`):** `PRESCREEN CLEAN` ([prescreen-scout-4.md](notes/prescreen-scout-4.md)), queued Tier S `14dn')
   (57, 'swarm_agent', 'scout-4', '- **Prescreen (`scout-4`):** `PRESCREEN CLEAN` ([prescreen-scout-4.md](notes/prescreen-scout-4.md)), queued Tier S `14dn')
HYGIENE PROOF.md: count=0
HYGIENE verify.py: count=0
[INDEP PASS] Asymmetric smooth strictly convex norm N4: |H_grid|=15, Fix(P_H o f) == Fix(f) == {(0,0)}
[INDEP PASS] Prop 1 sharpness: |K_grid|=16, full segment (0,1]x{0} in Fix(P o f) \ Fix(f)
[INDEP PASS] Prop 2 sharpness: full segment (0,1]x{0} in Fix(P o f) \ Fix(f), non-sunny verified
INDEP_AUDIT_COMPLETE
```

*(Note: The `TARGET.md` regex hits on `L8` and `L46, L55–57` are standard YAML `owner:` and `## Gate Status` tracker metadata; raw `.tex` / `\ref` / `\cite` / line-number / internal-label / notation-mismatch hits across all three files = `0`.)*
