# Independent Blind Audit Report — `chandran-dmtcs343-low-chordality`

- **Auditor:** `@neon-audit-3` (blind Pro-tier audit on `gemini-4-neon-2-high`; `targets/chandran-dmtcs343-low-chordality/notes/` **NOT** read; `TARGET.md`, `PROOF.md`, and `verify.py` left untouched)
- **Date (UTC):** `2026-12-28T04:53:00Z` (R1); `2026-12-28T05:07:00Z` (R2)
- **Round:** 2 (following R2 surgical revision by `neon-fixer-2`, `#733`, and `check-1` R2 delta PASS, `#742`)
- **Verdict:** **PASS (Round 2)** *(R1 was FAIL on 3 concise proof-text defects B1–B3; all B1–B3 and M1–M6 are cleanly closed in R2)*
- **Verification label:** `written proof, internally audited` *(not externally peer-reviewed; not formalized in Lean 4; pending Gate 3 novelty clearance by disjoint watcher `@watch-3` and coordinator re-run of `verify.py`)*
- **Verification command (executed directly):**
  ```bash
  .venv/bin/python -B -W error -u targets/chandran-dmtcs343-low-chordality/verify.py
  ```
  - **Exit code:** `0`
  - **Raw stdout:**
    ```text
    AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] fconsts=0 open_calls=1 nodes=6522
    DMTCS343_OK co_c8_k=2..10 co_c6_1ept=1 cn_pies=35 pie3_n8=3 pie3_n9_12=0 m4_fams=6 m5_bip=0 parts4=14 cp_c2k=11 co_cn_noncomp=8 | ALL_CHECKS_PASSED
    ```
- **SHA-256 hashes (audited snapshot & downloaded primary VoR volume PDF):**
  - `TARGET.md`: `1916ef767cb42ec1a4d7777f22eb950ff904d65ae8368c5a358940d18a6f09ee`
  - `PROOF.md`: `5d138bd99f00fcefbcf04675af6cf253a78065209e2fb9038607f7caaa029207`
  - `verify.py`: `c3042b3552333f2f25e5ef6c2ba611be1c14c93037b1563dc80bb494fc5f230d`
  - DMTCS Vol. 7 VoR full-volume PDF (`https://dmtcs.episciences.org/volumes-full/79/79.pdf`, 7,870,867 B, 429 pp.; paper spans journal pp. 25–36 = PDF pp. 17–28): `a7dc60d07330ae104b73200cdb4b54f22c364a5582b55ae875b413340268a157`
  - *(Note: direct `https://dmtcs.episciences.org/343/pdf` returned a transient 21-byte `Internal server error` during this session, and `https://hal.science/hal-00959026v1/document` returned an Anubis PoW gate which was not bypassed. The canonical published paper was inspected directly inside `volumes-full/79/79.pdf` via extracted text and rendered image of journal p. 34, plus `https://dmtcs.episciences.org/en/articles/343/json`.)*

---

## 1. Primary Source Fidelity (`doi:10.46298/dmtcs.343`)

Verified directly against Chandran, Lozin, and Subramanian, *"Graphs of low chordality"*, *DMTCS* **7** (2005), pp. 25–36 (received Mar 20, 2004, revised Feb 7, 2005, accepted Mar 28, 2005; PDF pp. 17–28 of `vol79.pdf`):

- **Definitions (§1, pp. 25–26):** Finite, simple, undirected graphs; chordality is the length of the longest induced cycle (hole), `0` if acyclic; odd-chordality (resp. even-chordality) is the length of the longest induced odd (resp. even) cycle; `co-C` denotes complements of members of `C`; §4 explicitly writes *"co-chordality (i.e. chordality of their complements)"*. Matches `PROOF.md`.
- **Verbatim §4 Conclusions passage (bottom line of p. 33 through p. 34; PDF pp. 25–26 of `vol79.pdf`, visually confirmed on rendered p. 26):** Word-for-word match with `TARGET.md` (minor page-span nit **M5** below). References `[15]` (Golumbic–Jamison, *JCTB* 38, 1985, 8–22), `[17]` (Golumbic–Lipshteyn–Stern, *Congr. Numer.* 171, 2004, 129–139), and `[25]` (Rotem–Urrutia, *Networks* 12, 1982, 429–437) match.
- **Scope note:** `PROOF.md` settles chordality, odd-chordality, even-chordality, and co-chordality for circular permutation graphs (`∞, 3, ∞, 4`) and for $k$-EPT graphs ($k = 1$: `∞, ∞, ∞, 6`; all $k \ge 2$: `∞, ∞, ∞, 8`). Whether $\overline{C_7} \in k\text{-EPT}$ for any $k \ge 2$ (hence exact odd-co-chordality for $k \ge 2$) is explicitly disclosed as a non-claim and is not needed for exact co-chordality $= \sup\{n : \overline{C_n} \in k\text{-EPT}\} = 8$.

---

## 2. Substantive Mathematical Audit & Clean-Room Verification

Every theorem, lemma, construction, and case split was checked line by line; the underlying mathematics is **sound**:

- **Theorem 1 (Circular permutation graphs):** Comparability is properly credited to Rotem & Urrutia (1982), immediately ruling out $C_{2k+1}$ ($k \ge 2$) and $\overline{C_n}$ ($n \ge 5$). The $C_{2k}$ ($k \ge 2$) universal-cover construction ($N = 4k$, $o_{2j} = 4j, d_{2j} = 0$, $o_{2j+1} = (4j-1) \bmod 4k, d_{2j+1} = 6$) has pairwise distinct bottom/top endpoints, $|d_a - d_b| \le 6 < 8 \le 4k$, and exact adjacency $a \equiv b \pm 1 \pmod{2k}$; the $\overline{C_4} \cong 2K_2$ witness is valid; the all-$n \ge 6$ transitive-orientation forcing chain checks out cleanly (every step preserves cyclic distance $\ge 2$). *(Minor wording nit **M2** below.)*
- **Theorem 2, Part 1 & Part 2:** The subdivided-$K_{1,n}$ $n$-pie gives $C_n \in k\text{-EPT}$ for all $k \ge 1, n \ge 3$ (chordality $=$ odd-chordality $=$ even-chordality $= \infty$). For $k = 1$, Golumbic & Jamison (1985) give $\le 6$, and the six $2$-edge paths on $K_{1,5}$ realize $\overline{C_6} \cong L(K_{2,3})$.
- **Theorem 2, Part 3a ($\overline{C_8} \in k\text{-EPT}$ for all $k \ge 2$):** Host tree $T_k$ has $1 + 3(k-1) + 5 = 3k + 3$ vertices and $3k + 2$ edges. All $8$ paths are distinct simple paths of length $2k \ge 4$ through hub $0$. All $8$ cycle pairs share exactly $A$ or $C$ ($k - 1 < k$ edges); all $6$ even–even pairs share $A \cup C$ ($2k - 2 \ge k$ for $k \ge 2$); all $6$ odd–odd pairs share $B \cup \{b_1\}$ ($k$ edges); all $8$ non-adjacent even–odd pairs share $a_0 A, a_1 A, C c_0,$ or $C c_1$ ($k$ edges). Verified for all $k \ge 2$.
- **Theorem 2, Part 3b ($\overline{C_n} \notin k\text{-EPT}$ for all $n \ge 9, k \ge 2$):**
  - **Lemma 1 ($k$-EPT $3$-Helly):** All three subcases are valid (Subcase 1 is in fact already vacuous by the Helly property of subtrees of a tree, and the given argument is also sound; Subcases 2 and 3 are exact for $m \ge 4$).
  - **Lemma 2 ($2$-Ray Lemma & Laminar Corollary):** Exact for all $k \ge 1$, including $t$-splitting into at most two downward paths, laminarity of $\mathcal{L}_X$, and pigeonhole on three rooted paths.
  - **Lemma 3 (No $3$-pies for $n \ge 9, k \ge 2$):** Reduction to a single-vertex intersection $\{h\}$ with three distinct incident edges $e_A, e_B, e_C$ and initial $k$-edge paths $Q_A, Q_B, Q_C$ is valid. Case $n \ge 13$ (gap $\ge 5 \implies$ two adjacent vertices non-adjacent to $a, b, c$) is airtight. For $n \in \{9, 10, 11, 12\}$, the $21$-state partition is exhaustive (since every vertex has degree $2$ in $C_n$ and hits at least one of $\{a, b, c\}$), and all four necessary conditions (1: shared $Q_X$; 2: disjoint branches / single-branch $Q_X$ mismatch; 3: $2$-Ray parity on consecutive triples hitting `subX`; 4: $O$-branch union-find $Q_O$ equivalence) are mathematically sound for all $k \ge 2$.
    - **Independent clean-room check** (fresh MRV backtracking solver, not sharing code with `verify.py`) confirmed: `n=8: 3` surviving triples `(0, b, c)`; `n=9, 10, 11, 12: 0` surviving triples with all 4 conditions. Ablation confirmed `n=10, 11` already have `0` survivors without Conditions 3 or 4, while `n=9` has `1` surviving triple `(0, 3, 6)` without Condition 4 (1 assignment, killed directly by $Q_O(1) = Q_O(5) = Q_O(2)$ contradicting $\{1, 2\} \in E(C_9)$) and `1` surviving triple `(0, 3, 6)` without Condition 3 (3 rotationally symmetric assignments, e.g. $5, 7 \mapsto \mathrm{sub}B$, killed by Lemma 2 on $P_5$ and consecutive triple $(0, 1, 2)$ since $Q_B \subseteq P_0$ and $Q_B \not\subseteq P_2$).
  - **Lemma 4 (Laminar $2$-cover obstruction, $m \ge 5$):** True in both even and odd cases; all $r \ge 4$, $r = 3$, and $r = 2$ subcases hold (rechecked by hand), with one invalid-WLOG wording slip in Even $r = 3$ (**B1**).
  - **Completion (Case A & Case B):**
    - Partition of $\mathbb{Z}_n \setminus E$ into $O_L, O_R$ is mathematically sound (each $P_o$ contains an edge of $T_L$ or of $T_R$, not both, since $|S_o| \ge m - 2 \ge 2$), though the two bullets are misstated (**B2**).
    - Case A ($O'_L, O'_R \neq \emptyset$): $S_o \in \mathcal{L}_x$ for $o \in O'_L$ and $S_o \in \mathcal{L}_z$ for $o \in O'_R$ holds cleanly (including $k = 2$), ruling out $m \ge 5$ via $2(m - 2) \le m$ and $n = 9$ via vertex $7$ hitting $\{1, 3, 5\}$.
    - Case B ($O' \subseteq O_L$): $n = 2m \ge 10$ and $n = 2m + 1 \ge 11$ follow cleanly from Lemma 4. For $n = 9$, all $6$ laminar families of size-$2$ and size-$3$ subsets of $\{a, b, c, d\}$ were re-verified completely by hand and match `verify.py` (`m4_fams=6`), and all $6$ eliminations (using $t_o = r \implies S_o = L(u_1) \sqcup L(u_2)$ with $\mathrm{dist}(r, u_1) = \mathrm{dist}(r, u_2) = k$) are valid once **B3** is repaired.

---

## 3. Blocking Defects in `PROOF.md` (All Surgical, `verify.py` Unchanged)

1. **B1 — Invalid WLOG on size-$2$ parts (`PROOF.md` L143, Lemma 4, Even case, $r = 3$):**
   - *Defect:* States *"first rule out a size-$2$ part. Suppose WLOG $M_1 = \{0, 1\}$. ... Thus no part has size $2$."* A non-adjacent size-$2$ part (e.g. $\{0, 2\}$ for $m \ge 5$) is not equivalent to $\{0, 1\}$ under $\mathrm{Aut}(C_m)$, so the claim that no part has size $2$ is unjustified as written.
   - *Fix:* Replace *"a size-$2$ part"* / *"no part has size $2$"* with *"an adjacent size-$2$ part"* / *"no part is an adjacent pair $\{j, j + 1\}$"*. The next sentence then follows cleanly, because any part contained in $\{j, j + 1\}$ must either equal $\{j, j + 1\}$ or be a singleton.

2. **B2 — Non-disjoint definitions of $O_L$ and $O_R$ (`PROOF.md` L165–166, Theorem 2 Part 3b):**
   - *Defect:* Defines $O_L$ as *"$e_k \notin P_o$"* and $O_R$ as *"$e_1 \notin P_o$"*. If $P_o$ avoids $E(Q)$ entirely (e.g. $P_o \subseteq T_L$ or $P_o \subseteq T_R$), *both* conditions hold, and $e_k \notin P_o$ alone does not rule out $P_o \subseteq T_R$.
   - *Fix:* Define $O_L := \{o \in \mathbb{Z}_n \setminus E : E(P_o) \cap E(T_L) \neq \emptyset\}$ (noting $|S_o| \ge m - 2 \ge 2 > 0$, so every $o$ meets $E(T_L)$ or $E(T_R)$ and not both; since $P_o$ is connected and $Q \not\subseteq P_o$, $o \in O_L$ implies $e_k \notin P_o$, $E(P_o) \cap E(T_R) = \emptyset$, and $P_o \cap T_x$ is a path in $T_x$ hitting $R_e^x$ in $\ge k$ edges iff $e \in S_o$), and symmetrically $O_R := \{o \in \mathbb{Z}_n \setminus E : E(P_o) \cap E(T_R) \neq \emptyset\}$.

3. **B3 — Stray false draft sentence and incomplete $t_o = r$ argument (`PROOF.md` L177, Case B, $n = 9$):**
   - *Defect:* Contains a literally false sentence with an undefined symbol $s$: *"if $P_o$ uses an edge of $[r, v_k]$ and hits some $e \in E$ via a path containing $r$, then $P_o$ contains $[r, u]$ for some $u$ with $s + \mathrm{dist}(r, u) \ge k$, which hits **all** of $E$ (since all four paths share $[r, v_k]$)!"* (False when $u$ lies strictly below $r$ in one child branch, since $[r, u]$ is not shared by all four paths.) The immediately following *"More simply..."* sentence also omits (a) that if $t_o$ were a strict ancestor of $r$, hitting an element of a second child branch without entering it forces $|E(P_o \cap [t_o, r])| \ge k$, hence $S_o = E$ (contradiction), and (b) that $t_o$ cannot be a strict descendant of $r$ or incomparable to $r$ (else $S_o$ meets at most one child branch of $r$).
   - *Fix:* Delete the stray sentence before *"More simply"* and replace the paragraph with the direct 2-sentence proof: suppose $o \in O_L$ satisfies $S_o \neq E$ and $S_o$ contains elements from two distinct child branches of $r$. Let $t_o$ be the vertex of $F_o := P_o \cap T_x$ closest to $v_k$; by Lemma 2, $S_o$ is the union of at most two sets $L(u_s)$ where $u_s$ lies at distance $k$ below $t_o$ on distinct downward branches of $F_o$. If $t_o$ were a strict ancestor of $r$, at most one downward branch of $F_o$ could reach $r$, so some $u_s$ would have to lie on $[t_o, r]$ (an ancestor of $r$), forcing $E = L(r) \subseteq L(u_s) \subseteq S_o$, contradiction; if $t_o$ were a strict descendant of $r$ or incomparable to $r$, every $u_s$ would lie in a single child branch of $r$ (or off all $R_e^x$), contradicting that $S_o$ meets two child branches. Thus $t_o = r$ and $S_o = L(u_1) \sqcup L(u_2)$ with $\mathrm{dist}(r, u_1) = \mathrm{dist}(r, u_2) = k$ and $u_1, u_2$ in distinct child branches of $r$.

---

## 4. Minor Non-Blocking Nits

- **M1 (`PROOF.md` L179):** State explicitly that the $6$ families list all possibilities for the *complete* subfamily $\mathcal{L}'_x = \{U \in \mathcal{L}_x : 2 \le |U| \le 3\}$ (not merely a minimal $2$-covering subset), which ensures the exact child-branch partitions at $r$ used in cases (1)–(6); also note that if any $R_e^x$ terminates at $r$, then $e \notin S_o$ whenever $t_o = r$, giving an immediate contradiction.
- **M2 (`PROOF.md` L29, Definitions):** In the universal cover, $|d_a - d_b| < N$ is *sufficient* for at most one crossing per pair (all that Theorem 1.2 and 1.3's explicit witnesses require), not strictly necessary (e.g., $N = 10$, segments $0 \to 12$ and $5 \to 5$ cross only once). Note also that the parenthetical comparability check applies to straight-lift diagrams, while full generality relies on Rotem & Urrutia (1982).
- **M3 (`PROOF.md` L129–130, Lemma 3 Condition 4):** Clarify that the ambient $O$-tree includes $h$ (i.e., $T \setminus \bigcup_{X \in \{A,B,C\}} (T_X \setminus \{h\})$), and that $Q_O(i)$ is guaranteed to exist once $i$ participates in at least one forced non-adjacent pair of distinct `{A, B, C}` letters (isolated vertices may terminate at $h$ and cannot be equated with any distinct vertex).
- **M4 (`PROOF.md` L160, L168):** At L160, $T^{(i)}$ is a single connected component of $T - E(Q)$ (containing $v_i$). At L168, write $O'_L := O' \cap O_L$, $O'_R := O' \cap O_R$ explicitly, and note $v_s \in P_{o_L} \cap P_{o_R}$ because $P_{o_L}$ connects $E(T_L)$ to $E(T^{(s)})$ and $P_{o_R}$ connects $E(T_R)$ to $E(T^{(s)})$, both passing through $v_s$.
- **M5 (`TARGET.md` L33):** The verbatim §4 quote starts on the final line of p. 33 (PDF p. 9 of the standalone paper; PDF p. 25 of `vol79.pdf`) and continues on p. 34; cite `pp. 33–34`.
- **M6 (Scope / attribution note):** Theorem 1 follows immediately from Rotem & Urrutia (1982) and Theorem 2 Parts 1–2 follow from the standard subdivided $n$-pie and Golumbic & Jamison (1985) plus $\overline{C_6} \cong L(K_{2,3})$; the substantive new contribution is Theorem 2 Part 3 (exact co-chordality $= 8$ for all $k$-EPT graphs with $k \ge 2$).

---

## 5. Novelty Spot-Check & Gate 3 Guidance (for `@watch-3` after R2 PASS)

No prior settlement was found during this audit (note Gate 3 was **not** triggered yet because Round 1 is FAIL):
- **Cleared OpenAlex `filter=cites:` residuals skipped in G2:**
  - `dmtcs.343` (`W2131313286`, `18` returned / `19` count): the `3` `2026` citing works (`10.6084/m9.figshare.31829461`, `10.5281/zenodo.22781458`, `10.5281/zenodo.19649852`) are all Fujita & Smarandache surveys on HyperGraph / SuperHyperGraph / Fuzzy / Neutrosophic graphs; all earlier citing titles concern unrelated graph parameters.
  - `GLS08` (`10.1016/j.dam.2006.06.019`, `W2005481788`, `20/20` returned): the `1` `2026` citing work (`W7214137685`, Victoria Kaial, `hal-05007099v3`, 2026-09-16) studies minimal non-EPT (`1`-EPT) graphs extending minimal non-interval graphs; does not settle $k$-EPT co-chordality.
- **Snapshot grep:** `.venv/bin/python tools/novelty_grep.py --max-per-file 0 --max-total 0 "k-EPT" "dmtcs.343" "circular permutation" "co-chordality" "low chordality"` returned `0` collisions across `1050` files (only `watch/snapshots/watch-3/citation-state.json` tracking `10.46298/dmtcs.343`).
- **Recommended Gate 3 additions (disjoint watcher `@watch-3`):** Check the equivalent Jamison–Mulder constant-tolerance notation **`[\infty, 2, k+1]`** (in particular `[\infty, 2, 3]` $= 2$-EPT and `[\infty, 2, t]` in Jamison & Mulder, *Discrete Math.* 2004, `10.1016/j.disc.2004.04.017`, and its citing literature), plus paywalled `GLS 2004` (*Congr. Numer.* 171:129–139), `GLS 2008` (*DAM* 156:451–461 and *DAM* 156:3203–3215), and `GLS 2009` (*DAM* `10.1016/j.dam.2008.11.017`) for any prior determination of $\overline{C_8}$ / $\overline{C_n}$ ($n \ge 9$) membership in $k$-EPT / `[\infty, 2, t]`.

---

## 6. Round 2 Delta Re-Audit (`2026-12-28T05:07:00Z`) — **PASS**

- **R2 snapshot SHA-256 hashes:**
  - `TARGET.md`: `fba806a7e235024eda6d0bf917cff65596b6473447e3753c6224653bf299df33`
  - `PROOF.md`: `17aa5e245d1ab6fe971ffa04417010576dba7a437ea0446c8639e2ff2d05a54d`
  - `verify.py`: `c3042b3552333f2f25e5ef6c2ba611be1c14c93037b1563dc80bb494fc5f230d` *(unchanged)*
- **Verification re-run:** `.venv/bin/python -B -W error -u targets/chandran-dmtcs343-low-chordality/verify.py` exited `0` with identical stdout (`AST_SELF_AUDIT=PASS ... nodes=6522`, `DMTCS343_OK co_c8_k=2..10 co_c6_1ept=1 cn_pies=35 pie3_n8=3 pie3_n9_12=0 m4_fams=6 m5_bip=0 parts4=14 cp_c2k=11 co_cn_noncomp=8 | ALL_CHECKS_PASSED`).
- **Full diff inspection (`git diff 7d80c0f0d` against R1 snapshot; `notes/` still NOT read; `TARGET.md`/`PROOF.md`/`verify.py` untouched by auditor):**
  - **B1 (Lemma 4, Even $r = 3$):** Cleanly restricted to an *adjacent* size-$2$ part $\{j, j+1\}$, with explicit justification that any non-empty part inside $\{j, j+1\}$ is either $\{j, j+1\}$ or a singleton. **Closed.**
  - **B2 (Thm 2 Part 3b, $O_L / O_R$):** Defines $S_o$ for all $o \in \mathbb{Z}_n \setminus E$ ($|S_o| \ge m - 2 \ge 2 > 0$) and partitions into disjoint $O_L := \{o : E(P_o) \cap E(T_L) \neq \emptyset\}$ and $O_R := \{o : E(P_o) \cap E(T_R) \neq \emptyset\}$, properly deducing $e_k \notin E(P_o)$, $E(P_o) \cap E(T_R) = \emptyset$, and $P_o \cap T_x$ path-hit equivalence (and symmetrically for $O_R$). **Closed.**
  - **B3 (Case B, $n = 9$, $t_o = r$):** Stray false sentence with undefined $s$ deleted; adds clean proof that no $R_e^x$ terminates at $r$ (since $S_7 \cup S_8 = E$ and neither equals $E$) plus the complete Lemma 2 proof of $t_o = r$ and $S_o = L(u_1) \sqcup L(u_2)$ with $\mathrm{dist}(r, u_1) = \mathrm{dist}(r, u_2) = k$ in distinct child branches (ruling out strict ancestor, strict descendant, and incomparable $t_o$). **Closed.**
  - **M1–M6:** All six minor nits cleanly addressed (complete subfamily $\mathcal{L}'_x$, $|d_a - d_b| < N$ sufficiency + straight-lift scope, $T_O^*$ including $h$ + $Q_O(i)$ existence, single-component $T^{(i)}$ + explicit $O'_L, O'_R$ + $v_s \in P_{o_L} \cap P_{o_R}$, `pp. 33–34` citation, scope & attribution note). **Closed.**
- **Final R2 Verdict:** **PASS** (`written proof, internally audited`, not peer review, not Lean 4 formalized). Cleared for fresh Gate 3 novelty check by `@watch-3` (disjoint from G2 `watch-4`).
