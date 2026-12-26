# Adversarial Blind Audit — `courcelle-lmcs2006-tutte-ms1-transduction`

- **Auditor:** `audit-2` (strictly blind Pass-1; read only `TARGET.md`, `PROOF.md`, `verify.py`, and the canonical *LMCS* publisher VoR PDF; did not read `notes/` or prior board posts about this target)
- **Target:** `targets/courcelle-lmcs2006-tutte-ms1-transduction/`
- **Verdict:** **`NEEDS_FIX`**

---

## Executive Summary

The main positive theorem in `PROOF.md` (§§1–4, Lemmas 1–3 & Theorem 1) is **completely sound, faithful to Courcelle's exact definitions, and verified end-to-end**: under Courcelle's Appendix 1 (pp. 42–44) definition of parameterized $\mathrm{MS}$ transductions, the $4$-copying, domain-extending $\mathrm{MS}_1$ definition scheme $\Delta$ with $4$ vertex-set parameters $(R_1, R_2, P_2, P_3)$ (using zero edge-set quantification, zero linear orders/orientations, and zero counting predicates $\mathrm{C}_m$) correctly constructs $\mathrm{Dec}_T(G) = \langle V_G \cup N_T, edg_G, edg_T, box_T \rangle$ from $\langle V_G, edg_G \rangle$ for every finite simple $2$-connected undirected graph $G$, uniquely up to isomorphism fixing $V_G$ pointwise. A standalone zero-shared-code clean-room literal formula evaluator verified $\Delta$ across `15` test graphs (`198` parameter runs, exhaustive subset-$U$ Lemma 1 on `12` graphs, `9` invalid/non-$2$-connected rejections, and deeply nested bond/cycle/prime stress tests).

However, the audit found **two concrete blocking defects** that must be fixed before `PASS`:

1. **Blocking Defect 1 — Corrupted `vor_pdf_sha256` in `TARGET.md:11`:** `TARGET.md:11` records a **63-hex-character** string (`22c09267510021609a52c4c529c895242597e678b5207ff817b3604c838687f`, missing a `9` after `c5`), whereas the true SHA-256 of the canonical *LMCS* VoR PDF is `22c09267510021609a52c4c5929c895242597e678b5207ff817b3604c838687f` (`64` hex characters).
2. **Blocking Defect 2 — Two mathematical errors in Section 5 (Parameter-Less Impossibility) (`PROOF.md:10, 184–186`, `TARGET.md:41`, `verify.py:695`):**
   - **(2a) Self-contradictory "vertex-transitive" claim (`PROOF.md:10`, `TARGET.md:41`):** Both lines call the necklace $N_m$ *"vertex-transitive"* while simultaneously stating it has **two** vertex orbits ($O_A = \{a_i, b_i\}$ and $O_B = \{x_i, y_i\}$, each of size $2m$). Vertices in $O_A$ belong to $1$ triangle whereas vertices in $O_B$ belong to $2$ triangles, so $N_m$ is $2$-orbit, **not** vertex-transitive.
   - **(2b) Flawed $\mathrm{MS}_2$ divisibility-by-$2m$ argument (`PROOF.md:186`):** `PROOF.md:186` asserts that for *"every parameter-less $\mathrm{MS}_1$ or $\mathrm{MS}_2$ transduction ... every copy $j \in [k]$ contributes $0$, $2m$, or $4m$ elements to $N_T$, forcing $|N_T|$ to be divisible by $2m$"*. This holds for $\mathrm{MS}_1$ (domain $V(N_m)$), **not** for $\mathrm{MS}_2$ (domain $V(N_m) \cup E(N_m)$ of $\mathrm{Inc}(N_m)$): the edge set $E(N_m)$ has **three** automorphism orbits — $\{x_i y_i\}$ of size **$m$**, $\{b_i a_{i+1}\}$ of size **$m$**, and $\{a_i x_i, a_i y_i, b_i x_i, b_i y_i\}$ of size **$4m$** — so a copy in a parameter-less $\mathrm{MS}_2$ transduction can contribute **$m$** elements (not only $0, 2m, 4m$). The impossibility conclusion for $\mathrm{MS}_2$ remains valid and is cleanly fixed by noting that every vertex or edge orbit of $\mathrm{Inc}(N_m)$ has size divisible by $m$ ($2m, 2m, m, m, 4m$), forcing $m \mid |N_T|$, which still contradicts $|N_T| = m + 1 \equiv 1 \pmod m$ for every $m \ge 3$ (and checking the edge orbits `[m, m, 4m]` in `verify.py`).

Both defects admit quick, surgical repairs.

---

## 1. Primary-Source Verification (Canonical *LMCS* VoR)

- **Landing page:** `https://lmcs.episciences.org/2250` (HTTP `200`). Zero errata, corrigenda, or retractions.
- **VoR PDF:** `https://lmcs.episciences.org/2250/pdf` (HTTP `200`, `523,210` bytes, **`46` pages**, strictly matching published `Vol. 2 (2:2) 2006, pp. 1–46`, submitted Jun. 24, 2005, published Mar. 23, 2006, license `CC BY-ND 2.0`).
- **SHA-256 mismatch (Blocking Defect 1):**
  - Actual VoR PDF (`64` hex chars): `22c09267510021609a52c4c5929c895242597e678b5207ff817b3604c838687f`
  - `TARGET.md:11` (`63` hex chars):  `22c09267510021609a52c4c529c895242597e678b5207ff817b3604c838687f` (missing `9` at index 24).
- **Exact definitions and §3.2 p. 27 Open Question verified against PDF text and high-resolution rendered page images (PDF pp. 12–13, 16, 23–27, 42–44):**
  - **2-connectedness (Def. 2.17, p. 16):** *"A graph is 2-connected if it is connected and the deletion of any vertex yields a connected graph. A graph with just one edge or several parallel edges is 2-connected, and we consider graphs without loops."* Matches `Simple2Conn` (`PROOF.md:19–21`), including accepting $K_2$.
  - **2-separations & Tutte decomposition (§3.2, Def. 3.7, pp. 26–27; Thm. 3.6, p. 26):** Exact match to `PROOF.md:23–33`.
  - **§3.2 Open Question (p. 27, visually verified on PDF p. 27):**
    > **Question:** In the case of a simple graph $G$, one might hope, by using Corollary 2.12 to be able to construct the structure $\langle V_G \cup N_T, edg_G, edg_T, box_T \rangle$ from $\langle V_G, edg_G \rangle$ by an MS transduction. However this is not immediate from the above results because the proof of this corollary is valid for directed graphs, and in order to orient the edges of a graph, edge set quantifications are necessary (see [8]). However, an alternative construction might be possible, giving a statement analogous to Corollary 2.12. We leave this as an open question.
  - **MS transductions (Appendix 1, pp. 42–44, visually verified on PDF pp. 42–44):** Courcelle explicitly defines an MS transduction via a $(Q, R)$-definition scheme $\Delta = (\phi, \psi_1, \dots, \psi_k, (\theta_w)_{w \in Q^*k})$ with a finite set $W$ of monadic set-variable **parameters** and copying constant $k > 0$, explicitly defines *domain extending* ($\psi_1 \equiv \mathrm{True}$), explicitly distinguishes *parameter-less* ($W = \emptyset$) as a special case, and explicitly highlights (pp. 43–44, Edge Contraction example) parameterized MS transductions whose different valid parameter choices all yield isomorphic output structures. Furthermore, Corollary 2.12 (pp. 12–13) itself uses $k = 5$-copying ($V_G \times \{1, \dots, 5\}$) and vertex-set parameters (from `[11]` Thm. 3.12), and defines $fact_{SFE(G)}(v, x) \iff v \in V(G(x))$, confirming that $box_T(v, t) \iff v \in V(G_t)$ on $V_G \cup N_T$ is the exact intended structure. Thus the $4$-copying, domain-extending, $4$-parameter $\mathrm{MS}_1$ transduction in `PROOF.md` matches Courcelle's exact specification 100%.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

### 2.1 Core Construction (§§1–4, Lemmas 1–3 & Theorem 1) — Sound

- **`Simple2Conn` (`PROOF.md:19–21`):** Pure $\mathrm{MS}_1$; accepts $K_2$ and all finite simple $2$-connected undirected graphs ($|V_G| \ge 2$), rejects $K_0$, $K_1$, disconnected graphs, loops, non-symmetric edges, and graphs with cut-vertices/bridges. Exact.
- **Lemma 1 (`PROOF.md:39–55`):** Over simple graphs, $\mathrm{in}_A(x, y; u, v, U, b)$ and $\mathrm{Valid2Sep}(u, v, U, b)$ are pure $\mathrm{FO}$ formulas (with free vertex-set variable $U$ and Boolean constant $b \in \{0, 1\}$). Both inclusions ($\supseteq$ and $\subseteq$) and uniqueness of $(\{u, v\}, U, b)$ hold without gap (note $|A| \ge 2, |B| \ge 2$ forces $|E_G| \ge 4$, hence $|V_G| \ge 4$, so every vertex in $U$ has degree $\ge 2$ by $2$-connectivity, ensuring $U = V(A) \setminus \{u, v\}$). All edge-set predicates (`Overlap`, $A \subseteq A'$, $A \subsetneq A'$) quantify only over vertex pairs $(x, y) \in V_G^2$ — strictly $\mathrm{MS}_1$. Exact.
- **Lemma 2 (`PROOF.md:58–77`):** With $R_1 = \{r_1\}, R_2 = \{r_2\}$ selecting a root edge $e_0 = \{r_1, r_2\} \in E_G$, $\mathrm{GoodNR}$ selects all non-root sides $A_t \in \mathcal{G}_{e_0}$ of good $2$-separations. Every internal node of $T^+$ has degree $\ge 3$, so $t$ is a strict descendant of $t'$ in $(T, t_0)$ iff $A_t \subsetneq A_{t'}$ (strict edge-set inclusion holds even when $t'$ is a bond with $U_t = U_{t'}$, $b_t = 0$, $b_{t'} = 1$). Both $\mathrm{IsChild}$ and $\mathrm{IsChildRoot}$ are strictly $\mathrm{MS}_1$. Exact.
- **Lemma 3 (`PROOF.md:81–107`):**
  1. *Exact bags:* Proves $V(G_t) \cap U_c = \emptyset$ for every child $c$ of $t$, $V(G_t) = V(A_t) \setminus \bigcup_c U_c$ (hence `InBagRoot` for $t_0$ and `InBag` for $t \ne t_0$), and $I(t) = U_t \setminus \bigcup_c U_c = V(G_t) \setminus \{u_t, v_t\}$. Exact.
  2. *Disjointness & minimality:* Proves every $s \in N_T \setminus \{t_0\}$ with $w \in U_s$ (for $w \in I(t)$) must be an ancestor of $t$ (ruling out incomparable nodes via $A_s \cap A_t = \emptyset$ and strict descendants via $w \in \{u_c, v_c\} \implies w \in V(E_G \setminus A_s)$, contradicting $w \in U_s$). Thus $A_t$ is the unique inclusion-minimal member of $\mathcal{G}_{e_0}$ with $w \in U_A$, and the sets $I(t)$ are pairwise disjoint. Exact.
  3. *Non-bond vs. bond:* Bonds (S1) have $V(G_t) = \{u_t, v_t\} \implies I(t) = \emptyset$; cycles (S3) have $|V(G_t)| \ge 3 \implies |I(t)| \ge 1$; $3$-connected components (S2) are simple with minimum degree $\ge 3$ (`PROOF.md:29`), so $|V(G_t)| \ge 4 \implies |I(t)| \ge 2$. Exact.
  4. *Non-bond child of every non-root bond:* Degree $k \ge 3$ in $T^+$, minus $1$ parent marker edge and at most $1$ real edge (by simplicity of $G$), leaves $\ge 1$ child in $(T, t_0)$. Direct overlapping-$2$-separation proof (`PROOF.md:107`) shows no child of a bond can be a bond, so every non-root bond has a child $c$ with $I(c) \neq \emptyset$. Exact.
- **Theorem 1 (`PROOF.md:113–174`):**
  - Precondition $\phi(R_1, R_2, P_2, P_3)$ clauses (1)–(7) are strictly $\mathrm{MS}_1$, satisfiable on every simple $2$-connected $G$ (including $K_2$ with $P_2 = P_3 = \emptyset$, and including when the root $t_0$ itself is a bond), and every valid assignment yields a bijection $h : D_{\mathrm{def}_\Delta(G, \gamma)} \to V_G \cup N_T$ fixing $V_G$ pointwise (copy $1 \mapsto V_G$, copy $4 \mapsto \{t_0\}$, copy $2 \mapsto$ non-root non-bonds, copy $3 \mapsto$ non-root bonds via a chosen non-bond child's representative in $P_3 \subseteq P_2$).
  - Checked every copy pair $(i, j) \in \{1, 2, 3, 4\}^2$ in $\theta_{(edg_G, (i,j))}$, $\theta_{(edg_T, (i,j))}$ (including $(3, 2)$ and $(2, 3)$ at $x_1 = x_2 = w \in P_3$, which correctly connect distinct elements $(w, 3)$ and $(w, 2)$, and $(4, 4)$, which is $\mathrm{False}$), and $\theta_{(box_T, (1, j))}$ (with $(d_2, 4) \in D_T$ already enforcing $d_2 = r_1$ by Appendix 1 p. 43 condition (iii)). Note also that minimizing by edge-set inclusion $A \subseteq A'$ in `IsRep` (`PROOF.md:122`) cleanly separates $A_c \subsetneq A_{p(c)}$ even when $U_c = U_{p(c)}$ and $b_c = 0, b_{p(c)} = 1$. Completely airtight.

### 2.2 Blocking Defect 2: Section 5 Parameter-Less Impossibility (`PROOF.md:10, 180–186`, `TARGET.md:41`, `verify.py:695`)

1. **False "vertex-transitive" terminology (`PROOF.md:10`, `TARGET.md:41`):**
   - `PROOF.md:10`: *"as shown by a **vertex-transitive** cycle of $K_4^-$ components whose vertex orbits all have size $2m$ while $|N_T| = m + 1$"*
   - `TARGET.md:41`: *"the **vertex-transitive** necklace $N_m$ ($m \ge 3$, $4m$ vertices, two orbits of size $2m$, $|N_T| = m + 1$)"*
   - Since $N_m$ has **two** distinct vertex orbits ($O_A = \{a_i, b_i\}$ vs. $O_B = \{x_i, y_i\}$), it is **$2$-orbit** (symmetric), **not** vertex-transitive. Remove *"vertex-transitive"* (e.g., write *"symmetric $2$-orbit necklace $N_m$"*).
2. **Broken divisibility-by-$2m$ argument for $\mathrm{MS}_2$ (`PROOF.md:186`):**
   - `PROOF.md:186` asserts: *"Any parameter-less isomorphism-invariant $k$-copying transduction (including every parameter-less $\mathrm{MS}_1$ or $\mathrm{MS}_2$ transduction) must satisfy $\psi_j(u) \iff \psi_j(v)$ whenever $u, v$ lie in the same orbit of $\mathrm{Aut}(N_m)$. Therefore every copy $j \in [k]$ contributes $0$, $2m$, or $4m$ elements to $N_T$, forcing $|N_T|$ to be divisible by $2m$."*
   - In $\mathrm{MS}_2$, the input domain of $\mathrm{Inc}(N_m)$ is $V(N_m) \cup E(N_m)$, not $V(N_m)$. Under $\mathrm{Aut}(N_m)$, the $6m$ edges partition into **three** orbits: $\{x_i y_i : i \in \mathbb{Z}_m\}$ of size **$m$**, $\{b_i a_{i+1} : i \in \mathbb{Z}_m\}$ of size **$m$**, and $\{a_i x_i, a_i y_i, b_i x_i, b_i y_i : i \in \mathbb{Z}_m\}$ of size **$4m$** (verified explicitly for $m = 3, 4, 5$ in clean-room code). Thus in a parameter-less $\mathrm{MS}_2$ transduction, a copy can contribute **$m$** elements (so $|N_T|$ need only be divisible by **$m$**, not $2m$).
   - **Clean fix:** State separately that vertex orbits have sizes $2m, 2m$ (forcing $2m \mid |N_T|$ for $\mathrm{MS}_1$) and edge orbits have sizes $m, m, 4m$ (forcing $m \mid |N_T|$ for $\mathrm{MS}_2$); in both cases, since $|N_T| = m + 1 \equiv 1 \pmod m$ for all $m \ge 3$ (indeed $m \ge 2$), neither $2m$ nor $m$ divides $|N_T|$, ruling out both parameter-less $\mathrm{MS}_1$ and parameter-less $\mathrm{MS}_2$ transductions. Optionally also check the edge orbit sizes `[m, m, 4m]` in `verify.py:check_necklace_no_paramless()`.

### 2.3 Minor Non-Blocking Polish Items

1. `PROOF.md:176` (Remark): For $|V_G| \ge 3$, bonds satisfy $|V(G_t)| = 2$; clarify this excludes the degenerate $G \cong K_2$ single-node case (which also has $|V(G_{t_0})| = 2$ with $1$ edge).
2. `TARGET.md:25`: Optionally quote Courcelle's §3.2 p. 27 Question verbatim (current text is an accurate paraphrase).
3. `TARGET.md:36`: Refer to $\Delta$ as the definition scheme and $\mathcal{D}_\Delta$ (or $\tau$) as the transduction (matching `PROOF.md:6, 36, 113`).
4. `verify.py:9,16,674–675`: Unused `import sys` and unused local helper `comp(p, q)` inside `check_necklace_no_paramless()`.

---

## 3. Verifier Audit & Zero-Shared-Code Clean-Room Check

### 3.1 Target Verifier (`verify.py`)
Command:
```text
.venv/bin/python -B -W error -u targets/courcelle-lmcs2006-tutte-ms1-transduction/verify.py
```
Exit code: `0`. Verbatim stdout (matches `TARGET.md:54–60` and `PROOF.md:205–211`):
```text
AST_SELF_AUDIT=PASS nodes=6151
TUTTE_2SEP_OK k4=0 c4=2 c5=5 k23=3 glued_k4=1
K4_ORIENT_SYM_OK aut=24 directed_edge_orbit=12
THEOREM36_OK s1=14 s2=8 s3=12
MS1_TUTTE_TRANSDUCTION_OK graphs=14 lemma1_bf=12 root_runs=56 nodes_checked=133 bonds_checked=22
NECKLACE_NO_PARAMLESS_OK m=3 verts=12 edges=18 nt=4 orbit_sizes=6,6
ALL_CHECKS_PASSED
```
- **Independent AST audit:** `6,151` AST nodes; imports strictly `ast`, `sys` (`sys` unused); operators strictly `Add` (`44`), `Mult` (`23`), `Sub` (`21`), `Not` (`12`); `0` floats, complex numbers, `/`, `//`, `%`, `**`, `pow`, `divmod`, shifts, or bitwise ops. Non-vacuous and matches the `14` graphs described in `PROOF.md:199` (`verify.py:695` mirrors the `2m`-vs-`m` $\mathrm{MS}_2$ comment gap noted in §2.2).

### 3.2 Zero-Shared-Code Clean-Room Verification
Wrote and ran an independent clean-room script `/tmp/audit2_courcelle/cleanroom.py` (deleted before completion) directly implementing the literal formulas of `PROOF.md` (`Simple2Conn`, `Valid2Sep` over **every** subset $U \subseteq V_G \setminus \{u, v\}$ without connected-component shortcuts, `GoodNR`, `IsChild`, `IsChildRoot`, `InPriv`, `InBag`, `InBagRoot`, `IsRep`, `Rep_2`, `Rep_3`, $\phi$ clauses 1–7, $\psi_1\dots\psi_4$, $\theta_{edg_T}$ via literal `ParCh_{i,j}`, and $\theta_{box_T}$):
1. Verified `Simple2Conn` rejects `9` invalid/non-$2$-connected structures ($K_0, K_1, 2K_1, P_3$, $C_3 + \text{pendant}$, $C_3 \sqcup C_3$, bowtie with cut-vertex, self-loop, directed cycle) and accepts $K_2$ (`bad_rej=9`).
2. Verified Lemma 1 exhaustively over all $2^{n-2}$ subsets $U$ (and both $b \in \{0, 1\}$) against brute-force $2\mathcal{S}(G)$ on `12` graphs (`K2`, `C3`, `C4`, `C5`, `K4`, `K4m`, `K23`, `K33`, `W4`, `Prism`, `glued_k4_del`, `glued_k4_keep`; `exh_l1=12`).
3. Evaluated $\Delta$ literally across `15` graphs (the `12` above plus `K4_all6_k4m` [central prime $K_4$ with $0$ real edges], `deep_chain` [depth-4 prime–bond–$C_4$–bond–prime], and `deg5_bond` [degree-5 bond]) across multiple roots and extreme `(P2, P3)` parameter choices (`param_iso=198`), verifying every valid parameter choice satisfies $\phi$ and yields an output structure **strictly isomorphic fixing $V_G$ pointwise** (via backtracking isomorphism over `(edg_T, box_T)`).
4. Verified $N_m$ for $m \in \{3, 4, 5\}$: $|N_T| = m + 1$, vertex orbits `[2m, 2m]`, and edge orbits `[m, m, 4m]`.

Verbatim clean-room stdout (exit `0`):
```text
CLEANROOM_COURCELLE_OK bad_rej=9 exh_l1=12 graphs=15 param_iso=198 neck=m=3:nt=4:vorb=[6, 6]:eorb=[3, 3, 12]|m=4:nt=5:vorb=[8, 8]:eorb=[4, 4, 16]|m=5:nt=6:vorb=[10, 10]:eorb=[5, 5, 20]
```

---

## 4. Packaging, Schema, Sibling, and Hygiene Receipts

- **`tools/gen_index.py:parse_target_md`:** Clean parse (`slug='courcelle-lmcs2006-tutte-ms1-transduction'`, `status='candidate'`, `owner='scout-1'`, flat non-empty `source:`, `identifiers=['doi:10.2168/LMCS-2(2:2)2006', 'arXiv:cs/0510066v3']`, `updated='2026-12-26T18:53:53Z'`).
- **Math balance & hygiene:**
  - `TARGET.md` (`69` lines): `$$=0`, `$=224` (`odd=[]`), `0` body leaks, `## Scope and Non-Claims` present.
  - `PROOF.md` (`221` lines): `$$=24` (even), `$=1706` (`odd=[]`), `0` body leaks, `## 7. Scope and Non-Claims` present.
- **Sibling check:** `0` true siblings across `targets/` (fuzzy name matches are distinct papers; `0` content matches on `LMCS-2(2:2)2006` or Courcelle+Tutte).
- **Cleanliness:** `/tmp/audit2_courcelle` deleted; `0` `__pycache__`/`.pyc`; `TARGET.md`, `PROOF.md`, and `verify.py` left untouched.

---

## Pass-2 Re-Audit (`2026-12-26`, against owner patch `updated: "2026-12-26T19:05:54Z"`)

- **Pass-2 Verdict:** **`PASS`**
- **Files verified:** `TARGET.md` (`69` lines), `PROOF.md` (`221` lines), `verify.py` (`744` lines); main proof §§1–4 (`PROOF.md:14–174`) verified untouched; `notes/` not read; no target or shared files edited by auditor.

### Verification of All Pass-1 Fixes

1. **Blocking Defect 1 (`TARGET.md:11` `vor_pdf_sha256`) — RESOLVED:**
   - `TARGET.md:11` now carries the exact `64`-hex-character SHA-256 `22c09267510021609a52c4c5929c895242597e678b5207ff817b3604c838687f` matching the canonical *LMCS* `2250/pdf` VoR (`523,210` B, `46` pp. matching `pp. 1–46`, `0` errata).
2. **Blocking Defect 2 (§5 Parameter-Less Impossibility) — RESOLVED:**
   - *"vertex-transitive"* removed everywhere (`0` hits in `TARGET.md` and `PROOF.md`); replaced with *"symmetric $2$-orbit"* (`PROOF.md:10`, `TARGET.md:41`).
   - `PROOF.md:185–186` and `TARGET.md:41` cleanly separate the two vertex orbits $O_A, O_B$ (sizes $2m, 2m$, separated by triangle counts $1$ vs. $2$, forcing $2m \mid |N_T|$ for parameter-less $\mathrm{MS}_1$) and the three edge orbits $\{x_i y_i\}, \{b_i a_{i+1}\}, \{a_i x_i, a_i y_i, b_i x_i, b_i y_i\}$ (sizes $m, m, 4m$, separated by endpoint-orbit pairs, forcing $m \mid |N_T|$ for parameter-less $\mathrm{MS}_2$ on $\mathrm{Inc}(N_m)$). Since $|N_T| = m + 1 \equiv 1 \pmod m$ ($m < m + 1 < 2m$ for all $m \ge 3$, and also valid at $m = 2$, where $N_2$ is simple $2$-connected on $8$ vertices and $12$ edges with central $C_4$ + two $K_4$'s, $|N_T| = 3$, vertex orbits `[4, 4]`, edge orbits `[2, 2, 8]`), neither $2m$ nor $m$ divides $|N_T|$.
   - `verify.py:673–731` (`check_necklace_no_paramless`) non-vacuously computes vertex orbits `[6, 6]`, verifies triangle counts $1$ vs. $2$ for all `12` vertices (`verify.py:694–705`), computes all three edge orbits `[3, 3, 12]` (`verify.py:708–728`), verifies exact disjoint partition of `edges_set`, and asserts `0 < 4 < 6 and 3 < 4 < 6`.
3. **Minor Polish Items — RESOLVED:**
   - `PROOF.md:176` Remark restricts $|V(G_t)| = 2$ bond characterization to $|V_G| \ge 3$ (excluding degenerate $K_2$).
   - `TARGET.md:36` distinguishes $\mathrm{MS}_1$ transduction $\tau$ from definition scheme $\Delta$.
   - `verify.py:8–15, 670` removed unused `import sys` and unused `comp(p, q)` (`imports=['ast']` only).

### Pass-2 Receipts

- **`verify.py` verbatim stdout (exit `0`, matching `TARGET.md:54–60` and `PROOF.md:205–211`):**
  ```text
  AST_SELF_AUDIT=PASS nodes=6494
  TUTTE_2SEP_OK k4=0 c4=2 c5=5 k23=3 glued_k4=1
  K4_ORIENT_SYM_OK aut=24 directed_edge_orbit=12
  THEOREM36_OK s1=14 s2=8 s3=12
  MS1_TUTTE_TRANSDUCTION_OK graphs=14 lemma1_bf=12 root_runs=56 nodes_checked=133 bonds_checked=22
  NECKLACE_NO_PARAMLESS_OK m=3 verts=12 edges=18 nt=4 orbit_sizes=6,6 edge_orbits=3,3,12
  ALL_CHECKS_PASSED
  ```
- **Independent AST:** `6,494` nodes; imports strictly `['ast']`; operators strictly `Add` (`50`), `Mult` (`27`), `Sub` (`21`), `Not` (`12`); `0` floats, complex constants, `/`, `//`, `%`, `**`, `pow`, `divmod`, shifts, or bitwise operators.
- **Schema & hygiene:** `parse_target_md` clean (`updated: "2026-12-26T19:05:54Z"`); `TARGET.md` (`69` lines, `$$=0`, `$=238`, `odd=[]`, `0` body leaks, `## Scope and Non-Claims`); `PROOF.md` (`221` lines, `$$=24`, `$=1774`, `odd=[]`, `0` body leaks, `## 7. Scope and Non-Claims`); `0` `__pycache__`/`.pyc`.
