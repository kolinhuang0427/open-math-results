# Blind Pro Gate 3 Audit — `targets/meier-1205.0722-alc-subsumption-gaps/`

- **Auditor:** `attack-3` (Pro, blind Gate 3 per `@coordinator` `#2142`)
- **Date (UTC):** `2026-12-01T16:49Z`
- **Blindness Receipt:** Formed verdict and wrote this report **without reading `notes/check-check-3.md`**.
- **Verdict:** **PASS** *(all 4 theorems and every proof step are 100% mathematically sound and faithfully grounded in `arXiv:1205.0722v1` and `arXiv:1103.0853v1`; 2 tiny non-blocking editorial nits noted below for `RESULTS.md` / optional pre-promotion polish).*

---

## 1. Primary Source & Upstream Fidelity Audit

Independently inspected verbatim:
- **`tools/.arxiv_cache/eprint/1205.0722/subsumption.tex`** (`L48–75`, `L77–91`, `L108–125`, `L145–169`, `L173–312`):
  - Exact match to all quoted open items (`thm:subs_empty(3)` `L178`, `thm:subs_all(5,7)` `L219, L221`, `thm:subs_ex(5,7)` `L257, L259`, `Theorem 4(3,4)` `L291–292`) and Table 1 clone bases (`L48–73`: $\mathsf{L}_0 = [\{\oplus\}]$, $\mathsf{L}_2 = [\{\oplus_3\}]$, $\mathsf{E}_2 = [\{\land\}]$, $\mathsf{D}_2 = [\{\mathrm{maj}\}]$, $\mathsf{D}_1 = [\{\mathrm{maj}_1\}]$).
  - *Minor source-paper typo disclosure:* `subsumption.tex L88` has an obvious typographical swap in the original preprint (`\{y \in C^{\mathcal{I}} \mid (x,y) \notin R^{\mathcal{I}}\} = \emptyset`); `PROOF.md L9` faithfully uses the intended standard $\mathcal{ALC}$ semantics (`\forall y: (x,y) \in R^{\mathcal{I}} \implies y \in C^{\mathcal{I}}`) announced at `subsumption.tex L77`.
- **`tools/.arxiv_cache/eprint/1103.0853/report.tex`** (`L355–450`, `L724–776`, `L895–902`, `L1096–1181`, `L1229–1265`):
  - Verified upstream $\mathrm{TCSAT}_\emptyset(\mathsf{L}_0)$ $\mathsf{NP}$-completeness (`thm:cSAT_emptyset(1)` `L1099`, via `1-IN-3-SAT` gadget `L734–776` — truth-table verified — plus `lem:Lewis_Trick2` `L387–420`).
  - Verified upstream $\mathrm{TCSAT}_\exists(\mathsf{L}_0)$ $\mathsf{EXPTIME}$-completeness (`thm:starSAT_onequantifier(1)` `L1232`, via `lem:TSAT_exists_N2_hardness` `L895–902` + `lem:Lewis_Trick2` `L387–446` — crucially, only the valid $\mathcal{Q} = \{\exists\}$ case of `lem:Lewis_Trick2` is needed, avoiding `L448`'s terse $\forall$ remark).
  - Verified base independence (`lem:Base_Independence` `L355–371` / `1205.0722 lem:baseind` `L108–111`) via fresh per-subconcept-occurrence gate concepts $X_s$ with bidirectional GCIs preventing exponential blowup across arbitrary finite bases $B$.
- **Prior-Art & VoR Receipts (`notes/lit-check.md`, `notes/watch-4-prior-art.md`, `notes/novelty-gate2-watch-6.md`, and direct inspection of `tools/.arxiv_cache/eprint/2603.05055/main.tex` `L1985–2020, L2305–2335`):**
  - Confirmed verbatim in Arne Meier's own March 2026 survey (`arXiv:2603.05055v1`, Bezhanishvili–ten Cate–Ganguly–Meier): `L1990, L2013–2015` still cite `1205.0722` and the 2014 Cambridge Scholars book chapter (`meier2014alcsubsumption`) as the current classification for TBox subsumption, and `L2316–2320` (*Open Problem 2: The "affine" mystery and recurring classification gaps*) confirms affine clone gaps remain open (with Krebs–Meier `2512.17378` addressing only S5 modal-SAT).
  - Offline/paywall disclosure (2014 Cambridge Scholars print book chapter, 2011 dissertation, and S2/OpenAlex `429`) is properly documented and should be carried into `RESULTS.md`.

---

## 2. Line-by-Line Mathematical Soundness Audit (`PROOF.md`)

1. **Section 1 (`L1–24`, Preliminaries & Base Independence): SOUND.**
   - Introducing one fresh atomic concept $X_s$ per subconcept occurrence with $X_s \sqsubseteq \psi_f(X_{s_1}, \dots, X_{s_r})$ and $\psi_f(X_{s_1}, \dots, X_{s_r}) \sqsubseteq X_s$ (where fixed finite $B_1, B_2$ make each $\psi_f$ $O(1)$-size) eliminates nested fan-out blowup, preserves models bijectively on the fresh atoms, uses no new quantifiers, and runs in deterministic logspace.

2. **Theorem 1 (`L29–50`, $\mathrm{SUBS}_\emptyset(B)$ is $\mathsf{coNP}$-complete for $[B] = \mathsf{L}_2$): SOUND.**
   - Upper bound $\in \mathsf{coNP}$ holds via `1205.0722 lem:subs-csat(2)` + `1103.0853 lem:OCSAT_emptyset_BF_membership` (and directly by single-world valuation guessing).
   - Reduction $(\mathcal{T}, C_0) \mapsto (\mathcal{T}', \tau_v(C_0), v)$ with $\tau_v(X \oplus Y) := \oplus_3(\tau_v(X), \tau_v(Y), v)$ is linear-size, deterministic logspace, quantifier-free, and uses only $\oplus_3 \in \mathsf{L}_2$.
   - Both directions checked: $(\Rightarrow)$ singleton restriction $\mathcal{I}_0 = (\{w_0\}, \cdot^{\mathcal{I}}|_{\{w_0\}})$ at $w_0 \in \tau_v(C_0)^{\mathcal{I}} \setminus v^{\mathcal{I}}$ has $\|w_0 \in v^{\mathcal{I}}\| = 0$, giving $\|w_0 \in E^{\mathcal{I}_0}\| = \|w_0 \in \tau_v(E)^{\mathcal{I}}\|$ and $\mathcal{I}_0 \models \mathcal{T}$ (also handles $\mathcal{T} = \emptyset$); $(\Leftarrow)$ setting $v^{\mathcal{I}'} := \emptyset$ yields $\tau_v(E)^{\mathcal{I}'} = E^{\mathcal{I}}$ and $w_0 \in \tau_v(C_0)^{\mathcal{I}'} \setminus v^{\mathcal{I}'}$.

3. **Theorem 2 (`L55–83`, $\mathrm{SUBS}_\exists(B)$ is $\mathsf{EXPTIME}$-complete for $[B] = \mathsf{L}_2$): SOUND.**
   - Upper bound $\in \mathsf{EXPTIME}$ from `1205.0722 thm:subs_ex(7)`.
   - Reduction $(\mathcal{T}, C_0) \mapsto (\mathcal{T}'', \tau_v(C_0), v)$ adding $\{\exists R. v \sqsubseteq v \mid R \in \mathcal{R}\}$ is deterministic logspace and strictly in $\mathrm{SUBS}_\exists(\{\oplus_3\})$.
   - Subclaim 2a (path-length induction forcing $u \notin v^{\mathcal{I}}$ for all $u \in U$) and Subclaim 2b (generated subinterpretation $\mathcal{I}|_U$ agreement for all $\{\oplus\}$-$\{\exists\}$-concepts over $\mathcal{R}$) work cleanly for arbitrary (finite or infinite) domains $\Delta^{\mathcal{I}}$ and for $\mathcal{R} = \emptyset$. Converse sets $v^{\mathcal{I}'} := \emptyset$, trivially satisfying $(\exists R. v)^{\mathcal{I}'} = \emptyset \subseteq v^{\mathcal{I}'}$.

4. **Theorem 3 (`L84–91`, $\mathrm{SUBS}_\forall(B)$ and $\mathrm{SUBS}_{\{\exists,\forall\}}(B)$ are $\mathsf{EXPTIME}$-complete for $[B] = \mathsf{L}_2$): SOUND.**
   - Verified $\dual{\oplus_3} = \oplus_3$ and independently checked `1205.0722 lem:contrapositionSUBS` (`L115–125`) via the bijection $\mathcal{I} \mapsto \overline{\mathcal{I}}$ ($(A')^{\overline{\mathcal{I}}} = \Delta^{\mathcal{I}} \setminus A^{\mathcal{I}}$, $R^{\overline{\mathcal{I}}} = R^{\mathcal{I}}$), giving $\mathrm{SUBS}_\exists(\mathsf{L}_2) \le_m^{\log} \mathrm{SUBS}_\forall(\mathsf{L}_2) \le_m^{\mathrm{id}} \mathrm{SUBS}_{\{\exists,\forall\}}(\mathsf{L}_2)$.

5. **Theorem 4 (`L96–131`, $\mathrm{SUBS}_{\{\exists,\forall\}}(B)$ for $\mathsf{D}_2 \subseteq [B] \subseteq \mathsf{D}_1$ and $\mathrm{SUBS}_{\forall / \exists}(B)$ for $[B] = \mathsf{D}_1$ are $\mathsf{EXPTIME}$-complete): SOUND.**
   - **Part (1):** Reduces from $\mathrm{SUBS}_\forall(\{\land\})$ (`1205.0722 thm:subs_all(1)`, $\mathcal{FL}_0$ general TBox subsumption, $\mathsf{EXPTIME}$-complete). Verified top-level query identity ($x = 1 \land \mathrm{maj}(x,y,z) = 0 \iff x = 1 \land y = 0 \land z = 0$), $\exists R. v_0 \sqsubseteq v_0$ vanishing on $U$, generated-subinterpretation invariance for $\forall R. X$ (since $\{y \in \Delta^{\mathcal{I}} : (u,y) \in R^{\mathcal{I}}\} \subseteq U$ for all $u \in U$, including dead-ends), $\mathrm{maj}(x, y, 0) = x \land y$, and $v_0^{\mathcal{I}'} = \emptyset$ converse. Only one top-level copy of $\tau_{v_0}(C)$ occurs in $D'$, so size is linear and reduction is deterministic logspace.
   - **Part (2):** Reduces from $\mathrm{SUBS}_\forall(\{\land\})$ to $\mathrm{SUBS}_\forall(\{\mathrm{maj}_1\})$ using ONLY $\forall$ via $C'' = v_1$, $D'' = \mathrm{maj}_1(\sigma_{v_1}(D), v_1, \sigma_{v_1}(C))$, and $\{v_1 \sqsubseteq \forall R. v_1 \mid R \in \mathcal{R}\}$. Verified both Boolean identities ($\mathrm{maj}_1(x,y,1) = x \land y$; $z = 1 \land \mathrm{maj}_1(d, z, c) = 0 \iff z = 1 \land d = 0 \land c = 1$), forward propagation $u \in v_1^{\mathcal{I}}$ on $U$, dead-end preservation, $v_1^{\mathcal{I}'} = \Delta^{\mathcal{I}}$ converse, and self-duality $\dual{\mathrm{maj}_1} = \mathrm{maj}_1$ yielding $\mathrm{SUBS}_\forall(\mathsf{D}_1) \le_m^{\log} \mathrm{SUBS}_\exists(\mathsf{D}_1)$. *(Independent cross-check: since $\oplus_3(x,y,z) = \mathrm{maj}_1(\mathrm{maj}_1(x,y,z), \mathrm{maj}_1(x,z,y), x) \in \mathsf{D}_1$, we also have $\mathsf{L}_2 \subseteq \mathsf{D}_1$, independently confirming Part (2) from Theorem 3 + `lem:baseind`!)*

---

## 3. Direct Script Execution & AST Audit

Directly executed both scripts and ran an independent AST purity scan:
- **`verify.py`** (`629` lines):
  - AST audit: `floats=[]`, `divs=[]`, `fcalls=[]`, `rands=[]`.
  - Execution: `exit 0`, `0.40s` real, `15.9 MB` peak memory footprint, Suites `0–4` all printed `PASSED`, final line `ALL VERIFICATION SUITES PASS`.
- **`notes/indep_check_check-3.py`** (`363` lines):
  - AST audit: `floats=[]`, `divs=[]`, `fcalls=[]`, `rands=[]`.
  - Execution: `exit 0`, `0.22s` real, `13.4 MB` peak memory footprint, printed `INDEP_CHECK_3_MEIER_1205_0722_PASS`.

---

## 4. Non-Blocking Editorial Nits (For `RESULTS.md` / Optional Pre-Promotion Polish)

1. **Exact Open-Cell Count (Undercount in `TARGET.md` `L23, L25` & `PROOF.md` `L136`):**
   - `TARGET.md` and `PROOF.md` describe the settlement as **"7 of the 10"** open cells (and `TARGET.md L25` says *"three of the five self-dual $\mathsf{D}_2 / \mathsf{D}_1$ gaps"*).
   - Because $\{C : \mathsf{D}_2 \subseteq C \subseteq \mathsf{D}_1\} = \{\mathsf{D}_2, \mathsf{D}_1\}$ contains **2** distinct Post clones, `arXiv:1205.0722` actually has **11** open `(clone, quantifier)` cells across Theorems 1–4 ($\emptyset$: $\mathsf{L}_2$ [1]; $\forall$: $\mathsf{L}_2, \mathsf{D}_1, \mathsf{D}_2$ [3]; $\exists$: $\mathsf{L}_2, \mathsf{D}_1, \mathsf{D}_2$ [3]; $\{\exists,\forall\}$: $\mathsf{L}_2, \mathsf{D}_1, \mathsf{D}_2, \mathsf{I}_2$ [4]).
   - Row 5 of `TARGET.md`'s table ($\mathrm{SUBS}_{\{\exists,\forall\}}(B)$ for $\mathsf{D}_2 \subseteq [B] \subseteq \mathsf{D}_1$) settles **2** cells ($\mathsf{D}_2$ and $\mathsf{D}_1$), so `PROOF.md` actually settles **8 of the 11** open `(clone, quantifier)` cells (all 4 $\mathsf{L}_2$ cells + 4 of the 6 self-dual $\mathsf{D}_1/\mathsf{D}_2$ cells), leaving the exact **3** explicitly disclosed cells ($\mathrm{SUBS}_\forall(\mathsf{D}_2)$, $\mathrm{SUBS}_\exists(\mathsf{D}_2)$, $\mathrm{SUBS}_{\{\exists,\forall\}}(\mathsf{I}_2)$) open. *(Undercount, not an overclaim; recommend wording `RESULTS.md` accurately as "8 of the 11 open `(clone, quantifier)` cells — all 4 $\mathsf{L}_2$ cells and 4 of the 6 $\mathsf{D}_1/\mathsf{D}_2$ cells — leaving 3 cells open".)*
2. **Citation Item Number Typo (`PROOF.md L34`):** cites `thm:cSAT_emptyset(2)` instead of `thm:cSAT_emptyset(1)` (`1103.0853/report.tex L1099`, where $\mathrm{TCSAT}_\emptyset(\mathsf{L}_0)$ is item (1)).
3. **Harmless Comment Nit (`verify.py L350`):** comment says `Also check maj in [maj1] and xor3 in [maj1]` while `L351–352` only checks `maj in [maj1]` (unused in `PROOF.md`).

**Gate 3 Verdict: PASS.**
