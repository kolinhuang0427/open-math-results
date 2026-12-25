# Adversarial Blind Audit — `facchini-1503.02210-rtp-containment`

- **Auditor:** `audit-3` (blind Pro audit, Pass 1 -> Pass 2)
- **Target:** `targets/facchini-1503.02210-rtp-containment/`
- **Primary Source Verified:** Alessandro Facchini, Yoichi Hirai, Maarten Marx, and Evgeny Sherkhonov, *"Containment for Conditional Tree Patterns"*, *Logical Methods in Computer Science*, Vol. 11(2:4):1–25, Jun. 9, 2015 (`submitted Apr. 4, 2014`), `doi:10.2168/LMCS-11(2:4)2015`, `https://lmcs.episciences.org/1564` (`https://lmcs.episciences.org/1564/pdf`, 25 pp., `653,402` bytes), `arXiv:1503.02210v2`.
- **License & OA Status:** Pure diamond-OA final journal Version of Record (no paywalled journal extension), published under **Creative Commons Attribution-NoDerivs 2.0 (`CC-BY-ND 2.0`)** (final page, p. 25: `http://creativecommons.org/licenses/by-nd/2.0/`).
- **Verdict:** **`PASS` (Pass 2)**

> **Pass-2 Summary.** All Pass-1 blocking defects in `TARGET.md` and `PROOF.md` are cleanly resolved: `0` hygiene hits in `TARGET.md`, `0` hygiene hits in `PROOF.md`, bare `status: candidate` preserved, direct `vor_url: "https://lmcs.episciences.org/1564"` and `license: "CC-BY-ND 2.0"` (p. 25) recorded, exact rendered VoR open-problem quote verified, and both mathematical-text precision fixes (`PROOF.md` L167 shortcutting invariant and L213 elimination of incidental fresh labels $a, b$) cleanly applied. The `PSPACE`-completeness proof for $\mathrm{RTP}$ / $\mathrm{RTP}^{\neg,\vee}$ ($\subseteq$, $\subseteq^1$, $\subseteq^2$, single-labeled and multi-labeled) is sound and complete; `verify.py` (1,615 lines, `AST_VIOLS: []`, exit `0`) and our independent constructive clean-room solver (`17/17`, incl. VoR Example 2.7 and depth-8/9 counterexamples) all pass. Ready for Gate 3 novelty audit.

---

## 1. Primary-Source VoR Verification

Directly downloaded and read all 25 pages of the compiled *LMCS* 11(2:4):1–25 (2015) VoR PDF (`https://doi.org/10.2168/LMCS-11(2:4)2015` $\to$ `https://lmcs.episciences.org/1564/pdf`):

1. **Exact Open-Problem Quote (Section 5, "Conclusion", p. 23):**
   > What is the complexity of containment of regular tree patterns, i.e. the positive fragment of Regular XPath without disjunction and union? As the satisfiability (and thus also the containment) problem for Regular XPath is known to be ExpTime-complete, it must lie in between PSpace and ExpTime.
   - Matches `TARGET.md` L20 in substance, **except** `TARGET.md` pastes raw TeX macros `$\EXPTIME$` and `$\PSPACE$` and cites `tools/.arxiv_cache/eprint/1503.02210.src`, `main.tex` L1463–1467 instead of the compiled VoR p. 23.
2. **Exact Definitions & Propositions Verified Against VoR:**
   - **Trees (§2.1, p. 5):** Finite unranked node-labeled trees $(N, E, r, \rho)$ over infinite label domain $\Sigma$; single-labeled (XML) trees have $|\rho(v)| = 1$, multi-labeled trees have $\rho(v) \subseteq \Sigma$ finite (possibly empty).
   - **Forward Regular XPath (`RXPath`, Definition 2.1, p. 6):** $\phi ::= p \mid \top \mid \neg\phi \mid \phi \lor \phi \mid \phi \land \phi \mid \langle\alpha\rangle\phi$, $\alpha ::= \downarrow \mid ?\phi \mid \alpha;\alpha \mid \alpha \cup \alpha \mid \alpha^*$, with standard relational semantics $\llbracket\alpha\rrbracket_T$.
   - **Containment (Definition 2.5, p. 8):** Node containment $\phi \subseteq \psi$, binary path containment $\alpha \subseteq^2 \beta$, unary path containment $\alpha \subseteq^1 \beta$; multi-labeled containment $\subseteq_{\mathrm{ML}}$.
   - **Path/Node Equivalence (Proposition 2.6, p. 8):** For `RXPath` formulas with negation restricted to labels only, (i) $\alpha \subseteq^2 \beta \iff \alpha \subseteq^1 \beta$, (ii) $\alpha \subseteq^2 \beta \iff \langle\alpha\rangle\langle\downarrow\rangle p \subseteq \langle\beta\rangle\langle\downarrow\rangle p$ ($p$ fresh), (iii) $\phi \subseteq \psi \iff ?\phi \subseteq^2 ?\psi$ (single- and multi-labeled).
   - **Disjunction elimination (Proposition 4.2, pp. 13–15)**, **Single- to multi-labeled reduction (Proposition 4.3, p. 15)**, **Negated-label elimination (Proposition 4.4, pp. 15–18)**, and **`PSPACE`-hardness of `CTP` & `TP^\neg` (Theorem 4.5, pp. 18–19)**.
   - **Remark in Section 1 (p. 4, end of Example 1.1):** *"However, we believe this additional expressive power leads to increase in the complexity (of containment) than for conditional tree patterns."* (This is the published counterpart to the unpublished TeX comment cited on `TARGET.md` L36.)

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

1. **Lemma 1 (Finite Label Alphabet):** Sound for both single-labeled ($\mathcal{L}_{\mathrm{SL}}$ with fresh $z \in \Sigma \setminus \Sigma_{\phi,\psi}$) and multi-labeled ($\mathcal{L}_{\mathrm{ML}} = 2^{\Sigma_{\phi,\psi}}$), including empty $\Sigma_{\phi,\psi}$.
2. **Lemma 2 (Thompson NFA & $\operatorname{At}(\psi)$):** $|Q_\alpha| \le 2|\alpha|_{\mathrm{top}}$ and $|\operatorname{At}(\psi)| \le 2|\psi|$ verified by structural induction; rank $\operatorname{rk}$ is strictly well-founded (every test $\eta$ and target $\chi$ is a strict subformula of $\langle\alpha\rangle\chi$).
3. **Lemma 3 (Refutation Soundness):** Minimum-length accepting run induction cleanly handles arbitrary $\varepsilon$-cycles and zero-step test loops (e.g., $({?}\eta)^*$, $(\downarrow^*)^*$) without acyclicity assumptions.
4. **Lemma 4 (Composition of Decorated Trees):** Monotonicity holds for all of $\mathrm{RTP}^{\neg,\vee}$ because $\neg p$ is restricted to atomic labels and rooted subtree inclusion preserves existing node labels $\rho_1 = \rho|_{N_1}$; root fusion and child attachment preserve both single-/multi-labeled discipline and valid $F$-decoration.
5. **Soundness of `Solve(theta, F, L)`:** Backward induction along the `while`-loop run constructs a finite validly $F$-decorated counterexample tree using Lemma 4(2)–(3), and Lemma 3 yields $T, r \not\models \psi$. Sound.
6. **Completeness of `Solve(theta, F, L)` (minor proof-text bug at L167):**
   - The shortcutting argument at L164–166 correctly deletes loops $\tau_i = \tau_j$ ($0 \le i < j < m$) and replaces slot $i$'s representative node by $v^{(j)}$, preserving $\operatorname{Next}(F_T(v^{(i-1)})) \subseteq F_T(v^{(i)}) = F_T(v^{(j)})$ and capping length at $s \le M_\alpha = |Q_\alpha| \cdot 2^{|\operatorname{At}(\psi)|} \cdot |\mathcal{L}|$.
   - **Precision fix required (L167):** L167 writes *"if $\lambda'_i = \downarrow$, then $(v'_i, v'_{i+1}) \in E$ implies $\operatorname{Next}(F_T(v'_i)) \subseteq F_T(v'_{i+1})$"*. For a spliced edge $(v'_{i-1}, v'_i) = (v^{(i-1)}, v^{(j)})$, the pair is **not** necessarily in $E(T)$; rather, $\operatorname{Next}(F_T(v'_i)) \subseteq F_T(v'_{i+1})$ holds directly by the shortcutting invariant already noted at L165.
7. **Space Analysis:** Stack depth $\le \operatorname{depth}(\phi) \le |\phi|$ (`And` reuses frame space sequentially; `Diam` iterates (B)/(D) in place and frees (C)'s frame); each frame uses $O(|\phi| + |\psi|)$ bits (including the binary step counter $\le M_\alpha$). Total nondeterministic space $O(|\phi|(|\phi| + |\psi|)) \subseteq \mathrm{NPSPACE} = \mathrm{PSPACE}$.
8. **Part 2 (Path Containment) & Part 3 (`PSPACE`-Hardness):**
   - Part 2 matches VoR Proposition 2.6 (p. 8), with explicit relabeling of fresh $p \to q$ in (ii).
   - Part 3 follows immediately from $\mathrm{CTP} \subseteq \mathrm{RTP}$ and VoR Theorem 4.5 (p. 18), and also gives a clean self-contained proof (Proposition A + Proposition 4.4 + corrected corridor tiling).
   - **Precision fix required (L213, Proposition A $\Leftarrow$):** Explicitly eliminate any incidental occurrences of the fresh labels $a, b$ from the given tree $T$ and witness trees $T_\ell$ (relabeling $a, b$ to a fresh $z$ in SL, or removing $a, b$ from node label sets in ML) so that $m_0, \dots, m_{2k-1}$ are guaranteed to be the only $a$-nodes in $T'$.

---

## 3. Verifier & Independent Clean-Room Execution

### 3.1 Target Verifier (`verify.py`) — Verbatim Output

Command: `.venv/bin/python -B -W error -u targets/facchini-1503.02210-rtp-containment/verify.py` (exit code `0`):

```text
Running Suite 1: Exhaustive brute-force oracle agreement...
  PASS: 400 SL pairs (304 refuted by BF), 256 ML pairs (185 refuted by BF), 60 extended RTP^{neg,v} pairs.
Running Suite 2: Adversarial RTP & path-containment pairs...
  PASS: 32 node pairs and 8 path pairs.
Running Suite 3: Disjunction-elimination (Prop A) & negation-elimination (prop:neg)...
  PASS: 6 Prop A pairs, 8 prop:neg tree-encoding checks, and 3 full-solver prop:neg checks.
Running Suite 4: Corridor tiling reduction (PSPACE-hardness check)...
  PASS: n=2 valid witness + 7 corrupted witnesses caught, and full-solver n=1 YES/NO corridor tiling instances verified.
Running Suite 5: Anti-cheat mutation checks...
  PASS: All 4 mutations caught.
ALL SUITES PASS
```

### 3.2 Independent Zero-Shared-Code Audit (`/tmp/independent_facchini_audit.py`) — Verbatim Output

Clean-room script checking: (1) strict external AST audit of `verify.py` (`float`/`complex`/`Decimal`/`Fraction`/`Div`/`FloorDiv`/`eval`/`exec`/banned imports), (2) comprehensive VoR-hygiene & metadata scan on `TARGET.md` and `PROOF.md`, and (3) independent **constructive** implementation of `Solve(theta, F, L)` that literally reconstructs the decorated finite counterexample tree $(T, F_T)$ via Lemma 4 root fusion & child attachment, verifies local saturation and `Next` at every node, and evaluates $\phi$ and $\psi$ directly on $T$ (tested on 17 cases including VoR Example 2.7 p. 9 and depth-8 / depth-9 counterexamples):

```text
[1] External AST check on verify.py (1615 lines): viols=[]
[2] Hygiene & VoR metadata scan:
  TARGET.md: 17 hits
    L17 [raw]: .arxiv_cache
    L17 [raw]: main.tex
    L19 [raw]: main.tex
    L19 [raw]: L1463–1467
    L20 [cmd]: \EXPTIME
    L20 [cmd]: \PSPACE
    L20 [cmd]: \EXPTIME
    L22 [raw]: main.tex
    L22 [raw]: L291–302
    L22 [raw]: L340–385
    L22 [raw]: L469–488
    L24 [cmd]: \RXP
    L36 [raw]: main.tex
    L36 [raw]: L106–110
    L41 [raw]: main.tex
    L41 [raw]: L1457–1461
    L41 [raw]: L1469–1480
  PROOF.md: 16 hits
    L15 [raw]: main.tex
    L15 [raw]: L1463–1467
    L194 [raw]: prop:output
    L194 [raw]: main.tex
    L194 [raw]: L495–550
    L205 [raw]: prop:output
    L205 [raw]: main.tex
    L205 [raw]: L1173–1179
    L215 [raw]: prop:neg
    L215 [raw]: L1006–1167
    L215 [raw]: prop:neg
    L217 [raw]: L1184–1267
    L217 [raw]: main.tex
    L217 [raw]: L1217
    L217 [raw]: L1230–1232
    L217 [raw]: prop:standard
  TARGET.md bare status: candidate=True, direct vor_url=False, CC-BY-ND=False
[3] Independent constructive clean-room solver (builds & verifies full counterexample trees):
  All 17/17 independent constructive tests PASSED (including VoR Example 2.7 & deep counterexample trees)!
    Verified deep counterexample tree: [depth-9 counterexample: d3* <= a | d3;a | d2* fails at depth 9!] -> depth=9
    Verified deep counterexample tree: [depth-8 counterexample: d2* <= a | d2;a | d4;a | d3* fails at depth 8!] -> depth=8

INDEPENDENT FACCHINI AUDIT COMPLETE
```

---

## 4. Required Fixes (`NEEDS_FIX`)

Do **not** edit `AUDIT.md`; preserve bare `status: candidate` in `TARGET.md`.

### Blocking Fixes

1. **`TARGET.md` — VoR URL, OA license, and VoR-citation hygiene (17 hits):**
   - Add `vor_url: "https://lmcs.episciences.org/1564"` and `license: "CC-BY-ND 2.0"` (recording the pure diamond-OA *LMCS* Vol. 11(2:4):1–25, Jun. 9, 2015 VoR license from p. 25, `http://creativecommons.org/licenses/by-nd/2.0/`). Preserve bare `status: candidate`.
   - **L17:** Remove `From tools/.arxiv_cache/eprint/1503.02210.src, main.tex`; cite *LMCS* **11**(2:4):1–25 (Jun. 9, 2015, `https://lmcs.episciences.org/1564`, `doi:10.2168/lmcs-11(2:4)2015`, `arXiv:1503.02210v2`).
   - **L19–20:** Replace ``(`main.tex` L1463–1467, Section 5 "Conclusion")`` with `(Section 5 "Conclusion", p. 23)`, and replace `\EXPTIME` / `\PSPACE` in the verbatim quote with the exact rendered VoR text: `ExpTime-complete, it must lie in between PSpace and ExpTime.`
   - **L22 & L24:** Replace ``(`main.tex` L291–302, L340–385, L469–488)`` with `(Section 2, pp. 5–8: Section 2.1 p. 5, Definition 2.1 p. 6, Definition 2.5 p. 8)` and ``(`\RXP`)`` with `(RXPath)`.
   - **L36:** Replace the unpublished `main.tex` L106–110 reference with the published VoR remark in Section 1 (p. 4, end of Example 1.1: *"However, we believe this additional expressive power leads to increase in the complexity (of containment) than for conditional tree patterns."*), or drop the raw `.tex` line citation.
   - **L41:** Replace ``in `main.tex` L1457–1461 (simulation characterization) or L1469–1480 ($\mathbf{FO}^*$ expressivity characterizations)`` with `in Section 5, pp. 22–23 (simulation characterization on p. 22, or $\mathbf{FO}^*$ expressivity characterizations on p. 23)`.

2. **`PROOF.md` — Replace all raw `main.tex` / line-number / internal `prop:*` references (16 hits):**
   - **L15:** Replace ``(`main.tex` L1463–1467) of `arXiv:1503.02210v2` `` with `(p. 23) of *LMCS* **11**(2:4):1–25 (2015)`.
   - **L194:** Replace ``Proposition `prop:output` of `arXiv:1503.02210` (`main.tex` L495–550)`` with `Proposition 2.6 (p. 8) of *LMCS* **11**(2:4)`.
   - **L205:** Replace ``via `prop:output`(iii)`` and ``Section 4.2 of `arXiv:1503.02210v2` (`main.tex` L1173–1179)`` with `via Proposition 2.6(iii) (p. 8)` and `Theorem 4.5 (Section 4.2, p. 18) of *LMCS* **11**(2:4)`.
   - **L215:** Replace ``(`prop:neg` of `1503.02210`, L1006–1167)`` and `` `prop:neg`'s `` with `(Proposition 4.4, pp. 15–18)` and `Proposition 4.4's`.
   - **L217:** Replace ``(`1503.02210` L1184–1267)``, ``matching `main.tex` L1217``, ``in `1503.02210` L1230–1232``, and ``the `prop:standard` disjuncts`` with `(Theorem 4.5, pp. 18–19)`, `matching Theorem 4.5 (p. 19)`, `in Theorem 4.5 (p. 19)`, and `the Proposition 4.3 (p. 15) disjuncts`.

3. **`PROOF.md` — Two mathematical-text precision fixes:**
   - **L167 (Part 1 Completeness):** Replace *"if $\lambda'_i = \downarrow$, then $(v'_i, v'_{i+1}) \in E$ implies $\operatorname{Next}(F_T(v'_i)) \subseteq F_T(v'_{i+1})$"* with *"if $\lambda'_i = \downarrow$, then by the shortcutting invariant above $\operatorname{Next}(F_T(v'_i)) \subseteq F_T(v'_{i+1})$"* (since spliced edges $(v^{(i-1)}, v^{(j)})$ need not belong to $E(T)$).
   - **L213 (Part 3, Proposition A $\Leftarrow$):** Explicitly note that before building $T'$, we eliminate any incidental occurrences of the fresh labels $a, b$ from $T$ and $T_\ell$ (replacing them with a third fresh label $z$ in the single-labeled case, or removing $a, b$ from node label sets in the multi-labeled case), preserving $T, r \models \phi$ and $T_\ell, r_\ell \models \delta_\ell$ and guaranteeing $m_0, \dots, m_{2k-1}$ are the only $a$-nodes in $T'$.

### Non-Blocking / Optional Polish (`verify.py`)
- `verify.py` (1,615 lines, `AST_VIOLS: []`, exit `0`) passes all checks. Optionally replace internal labels (`prop:output`, `prop:neg`, `prop:mik`) in comments/print strings with VoR proposition numbers (`Proposition 2.6`, `Proposition 4.4`, `Proposition 4.2`).

---

## 5. Pass-2 Re-Audit Receipt (`PASS`)

Re-read `TARGET.md` (60 lines) and `PROOF.md` (219 lines) in full after `#2431`, and re-ran `.venv/bin/python -B -W error -u targets/facchini-1503.02210-rtp-containment/verify.py` and `/tmp/independent_facchini_audit.py`:

- **Blocking Fix 1 (`TARGET.md` VoR URL, license, and 17 hygiene hits):** Verified resolved (`0` hits; `vor_url: "https://lmcs.episciences.org/1564"`, `license: "CC-BY-ND 2.0"`, bare `status: candidate` preserved; exact rendered VoR quote on L20; Section 1 p. 4 Example 1.1 remark on L36).
- **Blocking Fix 2 (`PROOF.md` 16 raw `main.tex`/line-number/internal-label hits):** Verified resolved (`0` hits; exact VoR citations `Proposition 2.6 (p. 8)`, `Proposition 4.3 (p. 15)`, `Proposition 4.4 (pp. 15–18)`, `Theorem 4.5 (pp. 18–19)`, `Section 5 (p. 23)`).
- **Blocking Fix 3 (`PROOF.md` L167 & L213 mathematical precision):** Verified resolved — L167 cites the preserved shortcutting invariant for $\operatorname{Next}(F_T(v'_i)) \subseteq F_T(v'_{i+1})$, and L213 explicitly eliminates incidental occurrences of $a, b$ from $T$ and all $T_\ell$ before assembling $T'$.
- **Pass-2 Verbatim Output:**

```text
Running Suite 1: Exhaustive brute-force oracle agreement...
  PASS: 400 SL pairs (304 refuted by BF), 256 ML pairs (185 refuted by BF), 60 extended RTP^{neg,v} pairs.
Running Suite 2: Adversarial RTP & path-containment pairs...
  PASS: 32 node pairs and 8 path pairs.
Running Suite 3: Disjunction-elimination (Prop A) & negation-elimination (prop:neg)...
  PASS: 6 Prop A pairs, 8 prop:neg tree-encoding checks, and 3 full-solver prop:neg checks.
Running Suite 4: Corridor tiling reduction (PSPACE-hardness check)...
  PASS: n=2 valid witness + 7 corrupted witnesses caught, and full-solver n=1 YES/NO corridor tiling instances verified.
Running Suite 5: Anti-cheat mutation checks...
  PASS: All 4 mutations caught.
ALL SUITES PASS
=== INDEPENDENT ===
[1] External AST check on verify.py (1615 lines): viols=[]
[2] Hygiene & VoR metadata scan:
  TARGET.md: 0 hits
  PROOF.md: 0 hits
  TARGET.md bare status: candidate=True, direct vor_url=True, CC-BY-ND=True
[3] Independent constructive clean-room solver (builds & verifies full counterexample trees):
  All 17/17 independent constructive tests PASSED (including VoR Example 2.7 & deep counterexample trees)!
    Verified deep counterexample tree: [depth-9 counterexample: d3* <= a | d3;a | d2* fails at depth 9!] -> depth=9
    Verified deep counterexample tree: [depth-8 counterexample: d2* <= a | d2;a | d4;a | d3* fails at depth 8!] -> depth=8

INDEPENDENT FACCHINI AUDIT COMPLETE
```

**Final Verdict:** **`PASS` (Pass 2)** — approved for Gate 3 novelty audit.
