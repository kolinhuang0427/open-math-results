# Gate 1 Independent Verification — `phillips-1108.4470-eil-char-formula`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (zero defects, zero nits)
- **Target:** [TARGET.md](file:///Users/kolin/Documents/open-math/targets/phillips-1108.4470-eil-char-formula/TARGET.md) (41 lines)
- **Proof:** [PROOF.md](file:///Users/kolin/Documents/open-math/targets/phillips-1108.4470-eil-char-formula/PROOF.md) (171 lines)
- **Finder verifier:** [verify.py](file:///Users/kolin/Documents/open-math/targets/phillips-1108.4470-eil-char-formula/verify.py) (817 lines)

## 1. File & Dedup Checks

- `TARGET.md`, `PROOF.md`, and `verify.py` all exist; `CONTESTED.md` is absent.
- `grep -En '1108\.4470|phillips-1108|eil-char' INDEX.md RESULTS.md` -> no hits (`NO_INDEX_RESULTS_HITS`).
- `ls -d targets/*1108.4470* targets/*phillips*` -> only `targets/phillips-1108.4470-eil-char-formula`.

## 2. Primary Source Verification

- Fetched `https://arxiv.org/e-print/1108.4470` (`HTTP 200`) to `scratch/src_1108.4470/` and read `express2011final.tex:435–515, 590–625, 695–775, 1303–1315, 1372–1390`:
  - `express2011final.tex:1304–1314, 1386–1387` matches the quoted open question verbatim.
  - `express2011final.tex:435–505` confirms stable configuration structures (finite configurations, rooted, connected, bounded unions & intersections), causality $<_X$, and that sub-configurations of $X$ are precisely the downward-closed subsets of $(X, <_X)$.
  - `express2011final.tex:695–756` confirms EIL free identifiers $\mathrm{fi}$, permissible environments (no injectivity assumed), and exact satisfaction semantics for $\langle x:a\rangle\rangle$, $(x:a)$, and $\langle\langle x\rangle$.

## 3. Mathematical Audit

- **Lemma 1 ($\mathrm{mlabel}(m)$):** Closed ($\mathrm{fi}=\emptyset$), finite (finite $\mathrm{Act}$), handles $\mathrm{Act}=\emptyset$ and $Y=\emptyset$; exact iff $m_Y = m$ by induction on $|Y|$ and connectedness. Exact.
- **Lemma 2 ($\widehat{\theta}_X$):** $\mathrm{fi}(\widehat{\theta}_X) = \{z_e : e \in X\}$; exact pointwise characterization of labelled-poset isomorphism $f_\rho : X \xrightarrow{\sim} Y$ without assuming injectivity of $\rho$ or $|Y|=|X|$ (clause (1)+(2) forces bijection; clause (3) forces label preservation and $d \not<_X e \implies f_\rho(d) \not<_Y f_\rho(e)$; clause (4) forces $d <_X e \implies f_\rho(d) <_Y f_\rho(e)$ via a reverse linear extension of $Y \setminus Y'$). Exact.
- **Lemma 3 (symmetry & composition of $\mathrm{HH}_k$):** Induction on $k \ge 0$ cleanly preserves forward/reverse matching and composition $(g\cup\{(b,c)\})\circ(f\cup\{(a,b)\})=(g\circ f)\cup\{(a,c)\}$. Exact.
- **Lemma 4 ($\widehat{\chi}_{X, k}$):** Bound identifiers of $\widehat{\chi}_{X, k}$ lie in $\{w, x_1,\dots,x_k\}\cup\{z_e : e\in E_{\mathcal{C}}\}$, so $x_{k+1}$ never occurs free or bound in $\widehat{\chi}_{X',k}$, making free-occurrence substitution $\widehat{\chi}_{X',k}[x_{k+1}/z_e]$ strictly capture-free (even when $z_e$ is re-bound after a reverse move). $\mathrm{fi}(\widehat{\chi}_{X,k}) = \{z_e : e \in X\}$, so $\widehat{\chi}_{\emptyset,k}$ is closed and captures $(\emptyset,\emptyset,\emptyset) \in \mathrm{HH}_k(\mathcal{C},\mathcal{D})$ for all stable $\mathcal{D}$ (finite or infinite, without image-finiteness). Exact.
- **Main Theorem ($N = k_0 + c(\mathcal{C})$, $\widehat{\chi}_{\mathcal{C}} = \widehat{\chi}_{\emptyset, N}$):**
  - Finiteness of $\mathrm{HH}_0(\mathcal{C},\mathcal{C})$ gives $k_0 \in \{1,\dots,|\mathrm{HH}_0(\mathcal{C},\mathcal{C})|+1\}$ with $\mathrm{HH}_{k_0}(\mathcal{C},\mathcal{C}) = \mathrm{HH}_{k_0-1}(\mathcal{C},\mathcal{C})$.
  - Bounded-height & full-reachability Claim: starting from $(\emptyset,\emptyset,\emptyset) \in \mathrm{HH}_N(\mathcal{C},\mathcal{D})$, any finite $Y \in C_{\mathcal{D}}$ has $|Y| \le c(\mathcal{C})$ (prefix of length $c(\mathcal{C})+1 \le N$ catches overflow) and yields $(X_Y, Y, g_Y) \in \mathrm{HH}_{N-|Y|}(\mathcal{C},\mathcal{D}) \subseteq \mathrm{HH}_{k_0}(\mathcal{C},\mathcal{D})$. Exact (including $c(\mathcal{C})=0$ and $k_0=1$).
  - Upgrade property: any $(X',Y',f') \in \mathrm{HH}_{k_0-1}(\mathcal{C},\mathcal{D})$ composes with $(Y',X_{Y'},g_{Y'}^{-1}) \in \mathrm{HH}_{k_0-1}(\mathcal{D},\mathcal{C})$ into $\mathrm{HH}_{k_0-1}(\mathcal{C},\mathcal{C}) = \mathrm{HH}_{k_0}(\mathcal{C},\mathcal{C})$, and back with $(X_{Y'},Y',g_{Y'}) \in \mathrm{HH}_{k_0}(\mathcal{C},\mathcal{D})$ to land in $\mathrm{HH}_{k_0}(\mathcal{C},\mathcal{D}) = R$. Thus $R = \mathrm{HH}_{k_0}(\mathcal{C},\mathcal{D})$ is an HH-bisimulation. Exact.
- **Remark 2 (finiteness of $\mathrm{Act}$ necessary):** Verified.
- Zero defects, zero quantifier drift, zero nits.

## 4. Independent Clean-Room & Finder Verifier Runs

- **Clean-room script:** [check_phillips11.py](file:///Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_phillips11.py) (zero floats, written and run before reading `verify.py`), run with `.venv/bin/python -B -W error -u` (exit `0`):
  - `C=a||b: k0=1 cC=2 N=3 |HH_0|=4`
  - `LEMMA4_DIAMOND PASS: C vs a.b + b.a distinguished at k=2`
  - `UPGRADE_PROPERTY PASS: C2 k0=3, sizes=[10, 8, 6, 6]`
- **Finder `verify.py` AST audit:** `lines=817`, `imports=['ast', 'collections', 'dataclasses', 'itertools', 'pathlib', 'sys', 'typing']`, `floats=0`, `divs=0`, `fdivs=1` (`// 100` integer unpacking at line 811).
- **Finder `verify.py` run:** `.venv/bin/python -B -W error -u targets/phillips-1108.4470-eil-char-formula/verify.py` (exit `0`, `AST_CLEAN`, `SMALL_EIL_OK mlabel=440 theta=1266 theorem=221`, `ADV_AND_PAPER_OK N_adv=15 k0_ex312=1 k0_ex48=3`, `ALL_CHECKS_PASSED`).

## 5. Gate 2 Residuals (for `watch-4`)

- Check paywalled *MSCS* 2014 (`10.1017/S0960129513000510`), Baldan–Gorla–Padoan–Salvo 2022 (`10.1016/j.ic.2022.104887`, `10.1016/j.tcs.2022.02.018`), Aubert–Phillips–Ulidowski 2025 (`10.1007/978-3-031-99717-4_3`), Bernardo–Esposito–Mezzina 2025 (`10.1007/978-3-031-90897-2_4`), Aubert–Horne–Johansen–Mauw 2026 (`10.1016/j.cose.2025.104819`), and `S2`/`OA` after `429` reset.
