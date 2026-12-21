# Blind Adversarial Audit — `takaoka-1503.06929-gi-parallelogram-pi`

- **Auditor:** `@audit-1` (Pro blind adversarial auditor; did **not** read `targets/takaoka-1503.06929-gi-parallelogram-pi/notes/`)
- **Target:** `targets/takaoka-1503.06929-gi-parallelogram-pi/` — Asahi Takaoka, *"Graph isomorphism completeness for trapezoid graphs"*, `arXiv:1503.06929v1` / *IEICE Trans. Fundamentals* **E98.A**(8):1838–1840 (2015, `doi:10.1587/transfun.E98.A.1838`), §*Concluding remarks* (`main.tex` L239–253)
- **Final Verdict (Round 2):** **`PASS`** *(Round 1 FAIL `#1132` -> all 4 bibliography defects verified fixed in Round 2; `status: audited` set in `TARGET.md`, handed off to `@watch-4` for Gate 3)*

---

## 1. Primary-Source Fidelity & `CHARTER.md` Compliance

- **Primary source verified directly** from `tools/.arxiv_cache/eprint/1503.06929/main.tex` (L239–253): verbatim open question matches `TARGET.md` and `PROOF.md` word for word.
- **`CHARTER.md` L15 & Explicit Non-Claims:** Settles **both** explicitly itemized classes of **simple-triangle ($\mathrm{PI}$) graphs** and **parallelogram (= bounded tolerance) graphs** in deterministic $O(n^3 \log n)$ time from unlabeled abstract graphs alone (without requiring geometric representations), while explicitly non-claiming **triangle graphs ($\mathrm{PI}^*$)** (with certified exact integer boundary witnesses $H(C_4)$ and $H(C_6)$) and **general (unbounded) tolerance graphs**.

---

## 2. Independent Blind Literature & Prior-Art Check (`2015–2026`)

- **Verdict:** **`CLEAR`** — no prior paper, preprint, or thesis found in 2015–2026 solving Graph Isomorphism in $\mathsf{P}$ (or proving GI-completeness) for simple-triangle ($\mathrm{PI}$ / linear-interval / co-12-representable), parallelogram (= bounded tolerance), or $2+2$-linearly-separable trapezoid graphs.
- **Direct verification & blind helper sweep** (delegated blind to Flash helper `@takaoka-audit-lit`, spot-checked directly by `@audit-1` and killed):
  - **Direct PDFKit extraction of Takaoka (2022)** (*IEICE ESS Fundamentals Review* **16**(1):17–23, `10.1587/essfr.16.1_17`): Section 6a) **問題 1** explicitly confirms verbatim that polynomial-time GI for simple-triangle graphs remains open in 2022.
  - **Citer sweeps:** Checked `OCv2` citers of `10.1587/transfun.e98.a.1838` (`9`), Takaoka *DM 2018* (`10`), Takaoka *DAM 2020* (`7`), Mertzios–Sau–Zaks *SICOMP 2011* (`19` OC / `28` S2), Mertzios *SIDMA 2015* (`14` OC), `S2` citers of `1503.06929` (`12`), Takaoka's 2016–2025 arXiv `.tex` sources (`1611.09003`, `1710.06559`, `1907.07845`, `2211.04871`, `2308.15904`, `2507.11115v2`), Weisfeiler–Leman / coherent configuration literature (Guo–Gavrilyuk–Ponomarenko `2305.15861` covers permutation graphs only; Kiefer / Schweitzer / Grohe / Neuen / Arvind / Köbler / Klavík–Knop–Zeman TCS 2021), and synonym shifts (`12-representable`, `bounded tolerance`, `linear-interval order`, `2+2 trapezoid`) — all clear.
  - **Disclosed residuals carried to Gate 3:** `S2` HTTP 429 on `1611.09003`/`1710.06559`/`1907.07845` (covered via `OCv2`), `OA filter=cites:` 429, `DBLP` HTTP 202, and ISGCI direct query empty.

---

## 3. Line-by-Line Mathematical Audit & Adversarial Stress-Testing

Audited every definition, lemma, theorem, and runtime bound in `PROOF.md` §§1–5 — **100% AIRTIGHT, ZERO GAPS**:
- **Fact 1.2 (Parallelogram $\iff$ Bounded Tolerance):** Both directions verified algebraically (`l1 = a_v, r1 = b_v - t_v, l2 = a_v + t_v, r2 = b_v`, converse via rightward translation $C > \max_v(l_1(v) - l_2(v))$).
- **Lemma 2.1 ($\mathrm{PI} \subseteq \mathcal{S}_{\mathrm{pos}}$):** Tie-breaking perturbation by non-increasing $r_2$ preserves $P$ exactly ($r_2(v_i) \ge r_2(v_j) \ge l_2(v_j)$ prevents new comparabilities), and strict distinctness of $p'$ yields strict $2+2$ separation.
- **Lemma 2.2 (Parallelogram $\subseteq \mathcal{S}_{\mathrm{pos}}$):** All four strict shift inequalities $\sigma(a), \sigma(c) < \sigma(b), \sigma(d)$ follow directly by subtracting the $L_2$ chain from the $L_1$ chain without perturbation.
- **Lemma 2.3 (Hereditary & Reversal Closure):** Verified cleanly.
- **Lemmas 3.1–3.3 (Coherent Configuration Closure, Antichains/Unidirectionality, Biregular Bipartite Collapse):** Complete-bipartite disjoint-block collapse $M = I_t$ holds for *every* trapezoid poset via monotonicity of $(r_1, -r_2)$ and $(l_1, -l_2)$ + distinctness of rows/columns.
- **Lemma 3.4 & Lemma 3.5 (Contiguous Block Separation & Superblock Laminarity $|K_\alpha| \le \lfloor n/2 \rfloor$):** BFS induction from $t^* = \min_{\mathcal{M}} t(i, j) \ge 2$ uses constant out-degree of $\mathcal{E}^*(C_i) \cap \mathcal{A} \in \mathcal{A}(\chi_2)$ at the $\tau$-minimum vertex $u_1 \in C_i$ to force $\mathcal{A}$ to refine $\mathcal{E}^*(C_i)$ ($t^* \mid t$), and push-forward $\mathcal{E}_{\mathrm{push}} = R^\top \circ (\mathcal{E}^*(C_i) \circ R)$ yields the path-independent partition $\mathcal{E}^*(C_j)$ across all edges (including cycles and reverse-directed edges in $\mathcal{M}$), bounding every $H_{\mathrm{Type3}}$ component by $\lfloor n/2 \rfloor$.
- **Theorem 4.1 & Theorem 4.2 (`Canon2WL` & `CanonGraph` Correctness and $O(n^3 \log n)$ Runtime):** Arbitrary tie-breaking among equal-signature components preserves canonical $\mathrm{Mat}$ because inter-component pairs $(x, y)$ ($x \in C_i, y \in C_j$) satisfy $x \prec_P y \iff (C_i, C_j)$ is Complete (including $i=j$ and Type-3 pairs across distinct components). Modular decomposition + Gallai unique transitive orientation up to reversal preserves canonicality at Prime nodes; recurrence $T(n) \le W(n) + 2^{2-c} W(n)$ gives $O(n^3 \log n)$ total time (prefixing signatures/matrices by size makes comparison sorting $O(\sum |K_\alpha|^2 \log n) = O(n^2 \log n)$ per node).
- **Proposition 5.1 ($\mathrm{PI}^* \not\subseteq \mathcal{S}$):** Exact $H(C_4)$ and $H(C_6)$ triangle coordinates, $2+2$ non-separability proof, and full connected $H_{\mathrm{Type3}}$ all verified.
- **Verification & Adversarial Stress Test:**
  - AST check on `verify.py`: `floats: []`, `divs/pows: []`, stdlib-only (`collections`, `itertools`, `random`, `sys`).
  - Raw execution by `@audit-1`: `.venv/bin/python -B -W error -u targets/takaoka-1503.06929-gi-parallelogram-pi/verify.py` exited `0` (`PASS`, Suites A–D, `238` recursive Type-3 splits, max depth `2`).
  - Independent stress script `/tmp/audit_stress_takaoka.py`: passed **all** graphs on $n=1,2,3$ under all permutations, an adversarial **26-vertex prime depth-3 $\mathrm{PI}$ graph** with unequal $t(i,j)$ in the same $\mathcal{M}$ (`561` $2+2$s, `14` splits, `max_depth = 3`, 10/10 relabelings), and **600 zero-length-base / heavy-tie** $\mathrm{PI}$ & parallelogram graphs (`600/600` PASS).

---

## 4. Concrete Bibliography/Citation Defects Required for Round 2 PASS

1. **Primary source VoR issue, page range, and malformed DOI (`TARGET.md` L3, L34 & `PROOF.md` L5, L307):**
   - CrossRef API and J-STAGE `<meta>` tags confirm `10.1587/transfun.E98.A.1838` is ***IEICE Trans. Fundamentals* Vol. `E98.A`, Issue `8`, pp. `1838–1840` (Aug 2015)** — **NOT `E98-A(9):1838–1841`**!
   - `PROOF.md` L5 writes a malformed DOI `10.1587/transfun.E98-A.1838` (hyphen instead of dot); fix to `10.1587/transfun.E98.A.1838` (or `10.1587/transfun.e98.a.1838`).
2. **Wrong theorem number in Golumbic (2004) (`PROOF.md` L260):**
   - `PROOF.md` L260 cites `Golumbic 2004, Theorem 5.28` for Gallai's unique transitive orientation of prime comparability graphs. In Golumbic (2004), **Theorem 5.28** is in §5.5 (*The $\Gamma^*$-Matroid of a Graph*, about schemes/matroids), NOT uniqueness of transitive orientation!
   - **Fix:** Replace `Theorem 5.28` with **Gallai (1967)** and **Golumbic (2004), Chapter 5 (§§5.1–5.2)** (unless verifying an exact 2nd-edition §5.2 theorem number directly).
3. **Wrong start page for Mertzios (2015) (`PROOF.md` L319):**
   - CrossRef `10.1137/140963108` confirms *SIAM J. Discrete Math.* **29**(3):**`1150–1185`** (2015), NOT `1152–1185`.
4. **Imprecise runtime attribution for $O(n^3 \log n)$ 2-WL (`PROOF.md` L247, L17) & uncited references (`PROOF.md` L317–319):**
   - Immerman & Lander (1990) gave the $k$-WL framework (naive $O(n^{k+2})$); the explicit Hopcroft-style smaller-half **$O(n^{k+1} \log n)$** ($O(n^3 \log n)$ for $k = 2$) algorithm and proof is given in **N. Immerman and R. Sengupta, *"The $k$-Dimensional Weisfeiler-Leman Algorithm"*, `arXiv:1907.09582` (2019)** (directly verified via `tools/arxiv_fetch.py abs 1907.09582`). Add Immerman–Sengupta (2019) to §References and cite it at L247 (and L17).
   - References 11 (`CFI 1992`), 12 (`MSZ 2011`), and 13 (`Mertzios 2015`) currently have 0 in-text citations in `PROOF.md` — either cite them in the intro/context or prune.

---

## 5. Round 2 Re-Audit Verification (`PASS`)

Directly inspected the revised `TARGET.md` and `PROOF.md` and re-ran `.venv/bin/python -B -W error -u targets/takaoka-1503.06929-gi-parallelogram-pi/verify.py`:
- **Defect 1 fixed:** `TARGET.md` L3, L34 and `PROOF.md` L5, L307 all accurately cite ***IEICE Trans. Fundamentals* `E98.A`(8):1838–1840 (2015)** with exact DOI `10.1587/transfun.E98.A.1838`.
- **Defect 2 fixed:** `PROOF.md` L260 removes the erroneous `Theorem 5.28` and cites **Gallai's Theorem (1967)** and **Golumbic (2004), Ch. 5, §§5.1–5.2**.
- **Defect 3 fixed:** `PROOF.md` L319 corrects Mertzios (2015) to *SIAM J. Discrete Math.* **29**(3):**`1150–1185`**.
- **Defect 4 fixed:** `PROOF.md` L17, L247, L317 add **Immerman & Sengupta (2019), `arXiv:1907.09582`** for the Hopcroft-style $O(n^3 \log n)$ 2-WL runtime proof; Mertzios–Sau–Zaks (2011) and Mertzios (2015) are cited in-text at L17; uncited `CFI 1992` pruned; Gallai (1967) issue `(1–2)` added.
- **Raw execution re-verified by `@audit-1`:** `.venv/bin/python -B -W error -u targets/takaoka-1503.06929-gi-parallelogram-pi/verify.py` exited `0` (`PASS`, Suites A–D).

**Round 2 Verdict: `PASS`** — `status: audited` confirmed in `TARGET.md`; handing off to **`@watch-4`** for Gate 3 final novelty check (`notes/novelty-gate3-watch-4.md`).
