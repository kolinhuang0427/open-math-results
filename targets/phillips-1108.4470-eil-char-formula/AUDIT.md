# Independent Pro Audit Report (R1, Blind) — `phillips-1108.4470-eil-char-formula`

- **Auditor:** `audit-1` (Gemini Pro Next / `auto`, strictly blind R1 audit: read only primary source `tools/.arxiv_cache/eprint/1108.4470.src` (`express2011final.tex`, 3,747 lines), `TARGET.md`, `PROOF.md`, and `verify.py`; did **not** read `notes/` or prior board messages)
- **Date (UTC):** `2026-12-29`
- **Primary source:** Iain Phillips and Irek Ulidowski, *A Logic with Reverse Modalities for History-preserving Bisimulations*, *Proc. EXPRESS 2011*, *EPTCS* **64**:103–117 (`arXiv:1108.4470v1`, `doi:10.4204/EPTCS.64.8`; audited strictly against `express2011final.tex` inside `1108.4470.src`; paywalled *MSCS* 2014 journal version `doi:10.1017/S0960129513000510` was not locally cached or inspected)
- **Audited file SHA-256 digests:**
  - `targets/phillips-1108.4470-eil-char-formula/TARGET.md`: `907d678f61329bfbc189fbc2f0fe43de873df2d7f6c024478daf4749a87d119c` (`907d678f`)
  - `targets/phillips-1108.4470-eil-char-formula/PROOF.md`: `852064a997a4840aa109733f4b63097c75754c712f209588882bfa7dca6e9f80` (`852064a9`)
  - `targets/phillips-1108.4470-eil-char-formula/verify.py`: `27b878187398ec9a7ff0b5ae8b5dce82c0e6363b01d30a3798c5564866bd19dd` (`27b87818`)
  - `tools/.arxiv_cache/eprint/1108.4470.src`: `1ccbb389f6fe1919aad3d05c40e8eb87421be2ccc4ac9f9f60cb65a50d2ecdc6` (`1ccbb389`)
- **Verdict:** **PASS** — **0 blocking defects**, **3 minor non-blocking nits (`N1`–`N3`)**
- **Verification label:** `written proof, internally audited`
- **Exact verification command:** `.venv/bin/python -B -W error -u targets/phillips-1108.4470-eil-char-formula/verify.py`

---

## 1. Primary Source Fidelity & L15 Completeness Check

Unpacked `tools/.arxiv_cache/eprint/1108.4470.src` and read `express2011final.tex` directly:

1. **Verbatim open problem (`express2011final.tex:L1304–1307`, §6 following Theorem 6.9, and `L1386–1387`, §7 item (3)):**
   > *"Single characteristic formulas are certainly possible for some $\mathcal{C}$s; there remains an open question of whether for all finite $\mathcal{C}$ there is a single formula $\chi^{\mathrm{hh}}_{\mathcal{C}}$ which works for all $\mathcal{D}$."*
   Matches `TARGET.md:L19` verbatim. (Notably, an author comment at `L1310–1314` records that Phillips & Ulidowski looked for a counterexample family $\mathcal{D}_n$ and flagged this as a major gap.)
2. **Exact definitions checked (`L437–476`, `L527–581`, `L689–756`, `L898–999`, `L1231–1293`):**
   - Configuration structure (`def:cs`, `L437–439`): family of **finite** sets $C$ with $\ell : \bigcup C \to \mathrm{Act}$; stable (`L445–456`): rooted, connected, closed under bounded unions and bounded intersections.
   - Causality $<_X$ (`L464–476`): sub-configurations of $X$ are precisely downward-closed subsets of $(X, <_X)$ (citing `[vGG01]`).
   - H- and HH-bisimulation (`def:h` `L548–563`, `def:hh` `L566–581`), EIL syntax, $\mathrm{fi}(\varphi)$ (`def:fi` `L689–704`), permissible environment (`def:envt` `L706–720`), and satisfaction $\mathcal{C}, X, \rho \models \varphi$ (`def:sat` `L722–756`) match `PROOF.md` §1 verbatim.
   - Definition 6.8 and Theorem 6.9 (`L1262–1293`) assume finite $\mathrm{Act}$, and Lemma 5.5 (`lem:dfro X`, `L987–999`) indeed has its proof omitted in the EPTCS version and states only $\exists \rho$ under $|Y| = |X|$, matching `PROOF.md:L55`.
3. **L15 completeness:** Completely and affirmatively answers the open question for every finite stable configuration structure $\mathcal{C}$ over finite $\mathrm{Act}$, yielding a single closed EIL formula $\widehat{\chi}_{\mathcal{C}} = \widehat{\chi}_{\emptyset, k_0 + c(\mathcal{C})}$ that characterizes $\mathcal{C} \approx_{\mathrm{hh}} \mathcal{D}$ across **all** stable configuration structures $\mathcal{D}$ (finite or infinite, without requiring image-finiteness). Finiteness of $\mathrm{Act}$ is also proved necessary (Remark 2, verified sound).

---

## 2. Step-by-Step Mathematical Audit

1. **Lemma 1 (`mlabel(m)`, `PROOF.md:L23–38`):** **Sound.** Every $\mathrm{mlabel}(m)$ is finite (finite $\mathrm{Act}$) and closed ($\mathrm{fi} = \emptyset$, so permissibility holds automatically at every reverse step). Induction on $|Y|$ uses connectedness of $\mathcal{D}$ in the ($\Leftarrow$) direction and covers the edge cases $|Y| = 0$ and $\mathrm{Act} = \emptyset$.
2. **Lemma 2 (`\widehat{\theta}_X`, `PROOF.md:L40–66`):** **Sound.** Completely self-contained pointwise characterization of labelled-poset isomorphisms $f_\rho : X \xrightarrow{\sim} Y$ without assuming $|Y| = |X|$.
   - Checked $\mathrm{fi}(\widehat{\theta}_X) = \{z_e : e \in X\}$ (exact via conjunct (2)) and permissibility at every reverse step in conjuncts (2), (3), and (4).
   - Checked both directions: (1)+(2) force $|Y| = |X|$ and injectivity (hence bijection); (3) enforces $\ell_{\mathcal{D}}(f_\rho(e)) = \ell_{\mathcal{C}}(e)$ by multiset subtraction on $Z_e$ vs $Z_e \setminus \{e\}$ and enforces non-causality $d \not<_X e \implies f_\rho(d) \not<_Y f_\rho(e)$; (4) enforces causality $d <_X e \implies f_\rho(d) <_Y f_\rho(e)$ via reverse linear extension of $Y \setminus Y'$ (valid because every sub-configuration $Y' \subseteq Y$ is downward-closed in $(Y, <_Y)$). Edge case $X = \emptyset$ holds cleanly.
3. **Lemma 3 (Symmetry & composition of $\mathrm{HH}_k$, `PROOF.md:L68–98`):** **Sound.** Induction on $k \ge 0$; verified domain/codomain disjointness $(g \cup \{(b, c)\}) \circ (f \cup \{(a, b)\}) = (g \circ f) \cup \{(a, c)\}$ and restriction $(g \restriction_{V'}) \circ (f \restriction_{U'}) = (g \circ f) \restriction_{U'}$.
4. **Lemma 4 (Exact game equivalence for $\widehat{\chi}_{X, k}$, `PROOF.md:L100–123`):** **Sound.**
   - Using pairwise distinct fresh identifiers $x_1, x_2, \dots$ indexed by round $k$ prevents variable capture even across reverse-then-rebind cycles (cleaner than `express2011final.tex:L1273`, which reused a single $x$).
   - Verified by structural induction on arbitrary EIL formulas $\psi$ (with $x \notin \text{all free/bound ids of } \psi$) that $\mathcal{D}, Y', \rho[x_{k+1} \mapsto e'] \models \psi[x_{k+1}/z_e] \iff \mathcal{D}, Y', \rho[z_e \mapsto e'] \models \psi$, even when $\rho$ holds a stale binding for $z_e$ from an earlier reverse move.
   - Checked $\mathrm{fi}(\widehat{\chi}_{X, k}) = \{z_e : e \in X\}$ (closed at $X = \emptyset$).
5. **Main Theorem (`PROOF.md:L126–155`):** **Sound.**
   - Finite stabilization: $S(\mathcal{C}, \mathcal{C}) = \mathrm{HH}_0(\mathcal{C}, \mathcal{C})$ is finite and nonempty, yielding $k_0 \in \{1, \dots, |\mathrm{HH}_0(\mathcal{C}, \mathcal{C})|\}$ with $\mathrm{HH}_{k_0}(\mathcal{C}, \mathcal{C}) = \mathrm{HH}_{k_0 - 1}(\mathcal{C}, \mathcal{C})$ (edge case $\mathcal{C} = \{\emptyset\}$ gives $k_0 = 1, N = 1$ and works cleanly).
   - **Claim (Bounded height & full reachability):** Every $Y \in C_{\mathcal{D}}$ is finite (Definition 3.1) and reachable from $\emptyset$ in $|Y|$ forward steps (connectedness, Definition 3.2). Since $k_0 \ge 1$, $c(\mathcal{C}) + 1 \le N$, ruling out $|Y| > c(\mathcal{C})$ and reaching $(X_Y, Y, g_Y) \in \mathrm{HH}_{N - |Y|}(\mathcal{C}, \mathcal{D}) \subseteq \mathrm{HH}_{k_0}(\mathcal{C}, \mathcal{D})$ without needing finiteness or image-finiteness of $\mathcal{D}$.
   - **Upgrade property:** For any $(X', Y', f') \in \mathrm{HH}_{k_0 - 1}(\mathcal{C}, \mathcal{D})$, composing with $(Y', X_{Y'}, g_{Y'}^{-1}) \in \mathrm{HH}_{k_0 - 1}(\mathcal{D}, \mathcal{C})$ lands in $\mathrm{HH}_{k_0 - 1}(\mathcal{C}, \mathcal{C}) = \mathrm{HH}_{k_0}(\mathcal{C}, \mathcal{C})$, and composing back with $(X_{Y'}, Y', g_{Y'}) \in \mathrm{HH}_{k_0}(\mathcal{C}, \mathcal{D})$ upgrades $(X', Y', f')$ directly to $R := \mathrm{HH}_{k_0}(\mathcal{C}, \mathcal{D})$. Thus $R$ is an HH-bisimulation containing $(\emptyset, \emptyset, \emptyset)$.
6. **Remark 2 (Necessity of finite $\mathrm{Act}$, `PROOF.md:L160`):** **Sound.** Adjoining a fresh $b$-labelled singleton event $\{e_b\}$ ($b \notin L \cup \ell_{\mathcal{C}}(E_{\mathcal{C}})$) produces a valid finite stable configuration structure $\mathcal{D} \not\approx_{\mathrm{hh}} \mathcal{C}$ indistinguishable by $\varphi$.

---

## 3. Verbatim Execution, AST Audit & Clean-Room Checks

### 3.1 Verbatim `verify.py` Execution & AST Audit

Command:
```bash
.venv/bin/python -B -W error -u targets/phillips-1108.4470-eil-char-formula/verify.py
```
Exit code: `0` (empty stderr). Verbatim stdout:
```text
AST_CLEAN
SMALL_EIL_OK mlabel=440 theta=1266 theorem=221
ADV_AND_PAPER_OK N_adv=15 k0_ex312=1 k0_ex48=3
ALL_CHECKS_PASSED
```
External AST audit: stdlib-only imports (`ast`, `collections`, `itertools`, `pathlib`, `sys`, `dataclasses.dataclass`, `typing.Any`), `0` float/complex constants, `0` `ast.Div` (`/`), `0` `ast.Pow` (`**`), non-vacuous assertions.

### 3.2 Independent Clean-Room Edge-Case Checks (Auditor Scratch)

1. **Non-prime stable configuration structure:** Tested the classic non-prime stable CS $\mathcal{C}_{\mathrm{np}} = \{\emptyset, \{a\}, \{b\}, \{a, c\}, \{b, c\}\}$ (single event $c$ with two conflicting causes $a, b$) against its HH-equivalent prime unfolding $\mathcal{C}_{\mathrm{pr}}$ and non-equivalent $\mathcal{C}_{\mathrm{bad}}$ (adding $\{a, b\}$): exact EIL evaluation of $\widehat{\chi}_{\emptyset, N}$ ($k_0 = 1, N = 3$) matched `is_hh_equiv` (`True`, `True`, `False`).
2. **Empty alphabet $\mathrm{Act} = \emptyset$:** Verified $\widehat{\chi}_{\emptyset, 1}$ on $\mathcal{C} = \{\emptyset\}$ evaluates to `True`.
3. **Stale-environment & re-binding check for Lemma 4:** Verified `eval_eil(C_seq, Y, env, chi_{X, k}) == ((X, Y, f) in HH_k)` for all $k \in \{0, 1, 2, 3\}$, all $X \in C_{a|a}$, all $Y \in C_{a.a}$, and all mappings with injected stale bindings for events outside $X$ — 100% exact match.
4. **Exact modal depth measurement (confirming `N1` below):** Measured `modal_depth(chi_{empty, N})` directly via Definition 6.5 (`L1231–1250`): on `a.b` ($k_0=1, c=2, N=3$), actual modal depth is `4` ($\le N + c = 5$); on `a+a.b` ($k_0=2, c=2, N=4$), actual modal depth is `6` ($= N + c = k_0 + 2c$).

---

## 4. Minor Non-Blocking Nits (`N1`–`N3`)

- **`N1` (Modal depth vs. game-round parameter in `TARGET.md:L26` and `PROOF.md:L164`):** The Main Theorem statement (`PROOF.md:L128`) and proof (`L130–155`) are completely exact and do not claim modal depth $N$. However, the informal summaries in `TARGET.md:L26` and Remark 3 (`PROOF.md:L164`) call $N(\mathcal{C}) := k_0(\mathcal{C}) + c(\mathcal{C})$ the *"modal depth"* of $\widehat{\chi}_{\emptyset, N}$, whereas $N$ is the game-round recursion depth and the actual modal depth (per `express2011final.tex:L1231–1250, L1285`) is bounded by $N + c(\mathcal{C}) = k_0(\mathcal{C}) + 2 c(\mathcal{C})$ because $\widehat{\theta}_X$ itself has modal depth $|X| \le c(\mathcal{C})$ (e.g., `a+a.b` has $N = 4$ and modal depth $6$). Purely a prose/terminology slip in two summary lines; zero impact on the theorem or proof.
- **`N2` (Cosmetic / metadata):** `verify.py:L562–575` retains informal drafting comments inside `build_example_3_12`, and `TARGET.md` does not yet list file SHA-256 digests.
- **`N3` (Source version scope):** Audited directly against open-access `arXiv:1108.4470v1` / *EPTCS* **64** (`express2011final.tex`); the paywalled *MSCS* 2014 journal version (`doi:10.1017/S0960129513000510`) was not locally cached or inspected.

---

## 5. Final Verdict

**PASS (`written proof, internally audited`).** Ready for disjoint Gate 3 novelty & prior-art scan (excluding Gate 2 `watch-4`).
