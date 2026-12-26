# Pass-1 Adversarial Audit: `domshlak-jair4145-rb-internal-black`

- **Auditor:** `audit-5` (strictly blind Pass-1 audit; read only `CHARTER.md`, `TARGET.md`, `PROOF.md`, `verify.py`, and the canonical *JAIR* VoR PDF directly; did not read `notes/` or prior board posts).
- **Verdict:** **`NEEDS_FIX`**
- **Core mathematical assessment:** The underlying reduction and proofs (Lemma 1 via $f(0)=02, f(1)=13$ and erasing morphisms $\pi,\rho$; Lemma 2 stutter-free run-length compression; Theorem 1 single-internal-black construction $\Pi_4$; Theorem 2 all-binary even-weight Hamming-distance-$2$ construction $\Pi_{\mathrm{bin}}$) are **sound and verified** by both `verify.py` and an independent zero-shared-code clean-room checker. However, `PROOF.md` has a **substantive definitional contradiction / unproved $\mathrm{NP}$-membership gap** in both Theorems 1 and 2, an **edge-case slip** (`q <= k = 2t`) on Lemma 1's trivial branches in both reverse proofs, and minor scope/precision loose ends in `TARGET.md` and `PROOF.md` that must be fixed before Pass 2.

---

## 1. Primary-Source Verification (VoR PDF Checked Directly)

Fetched canonical publisher landing page via `https://doi.org/10.1613/jair.4145` (`302` $\to$ `https://www.jair.org/index.php/jair/article/view/10852`, `HTTP/2 200`, `0` errata/corrigenda) and downloaded the publisher VoR PDF (`https://www.jair.org/index.php/jair/article/download/10852/25897`, `HTTP/2 200`):

- **File verification:** `265,500` bytes, `30` pages, SHA-256 `1f72f12a1f639572c212f9363967a4cee1850599c06ed809f51033aaaabd7681` — exact match to `TARGET.md:11, 20`.
- **Bibliographic & copyright verification:** Carmel Domshlak and Anton Nazarenko, *The Complexity of Optimal Monotonic Planning: The Bad, The Good, and The Causal Graph*, *Journal of Artificial Intelligence Research* **48** (2013), 783–812, submitted 08/13, published 11/13; PDF p. 1 footer `©2013 AI Access Foundation. All rights reserved.` Exact match to `TARGET.md:6–12, 19`.
- **Verbatim open question (`TARGET.md:25` vs. VoR §6, p. 809 / PDF p. 27):** Character-for-character match.
- **Formalism & definitions checked against VoR:**
  - FDR/MFDR semantics & causal graph $CG_\Pi$, $\mathrm{DTG}(v, \Pi)$, treewidth $\mathrm{tw}(CG_\Pi)$ (§2.1–2.2, pp. 786–787 / PDF pp. 4–5): matches `PROOF.md:13–22`.
  - Effective domain $D^\oplus(v)$ and $M$-unfoldability (Definitions 2–4, pp. 796, 798 / PDF pp. 14, 16): matches `PROOF.md:23`.
  - Prevail decomposability (Definition 5, pp. 801–802 / PDF pp. 19–20): matches condition (i) ($\mathrm{PR}_v = \{\mathrm{pre}(a)[\mathrm{pred}(v)] \mid a \in A_v\}$; note that in both $\Pi_4$ and $\Pi_{\mathrm{bin}}$, $V(\mathrm{pre}(a)) \setminus \{v\} = \mathrm{pred}(v)$ holds identically for every $a \in A_v$, so $|\mathrm{PR}_v| = 1$ under both notations). Minor paraphrase nit in unused condition (ii) at `PROOF.md:24` (omits "rooted in $I[v]$" and "if $v \in V(G)$").
  - Theorems 3, 4, 5, 6 and Table 1 (pp. 791, 796, 798, 802, 808 / PDF pp. 9, 14, 16, 20, 26): matches `TARGET.md:27` and `PROOF.md:5, 195–199`, except that Domshlak–Nazarenko §6 (p. 809) explicitly asserts black-leaf extensions only for Theorems 4 and 5 (not Theorems 3 and 6; see Issue 4 below).

---

## 2. Issues Requiring Fix (`NEEDS_FIX`)

### Issue 1 (Substantive — Definitional Contradiction & Unproved $\mathrm{NP}$-Membership of the Stated Classes $\mathcal{F}_4$ and $\mathcal{F}_{\mathrm{bin}}$)
- **Locations:** `PROOF.md:69–76` vs. `PROOF.md:98` & `PROOF.md:126–130` (Theorem 1); `PROOF.md:138–145` vs. `PROOF.md:167` & `PROOF.md:187–189` (Theorem 2).
- **Problem:**
  - Theorem 1 (`PROOF.md:69–76`) defines $\mathcal{F}_4$ as **"the class of RB planning tasks (with integer cost budgets $B$) satisfying all of the following simultaneously: (1)–(5)"** and claims optimal RB planning restricted to $\mathcal{F}_4$ is **$\mathrm{NP}$-complete**.
  - However, `PROOF.md:98` silently **contradicts** `PROOF.md:69` by redefining $\mathcal{F}_4$ to only the reduction image $\{(\Pi_4(u_1, \dots, u_s), B)\}$, and `PROOF.md:126–130` only proves $\mathrm{NP}$-membership for that reduction image (relying on `init`, `set_{j,h}`, `move_{x,y}` to get $|\rho| \le 1 + 2L$). Consequently, $\mathrm{NP}$-membership is **never proved** for the full structural class stated in Theorem 1.
  - Theorem 2 repeats the exact same contradiction: `PROOF.md:138–145` defines $\mathcal{F}_{\mathrm{bin}}$ as **the class of RB planning tasks satisfying (1)–(5)**, `PROOF.md:167` silently narrows it to $\{(\Pi_{\mathrm{bin}}(u_1, \dots, u_s), B)\}$, and `PROOF.md:187–189` proves $\mathrm{NP}$-membership only for the reduction image ($|\rho| \le 1 + 3L$).
- **Clean fix (makes both theorems stronger and removes the contradiction):**
  1. Remove the conflicting redefinitions at `PROOF.md:98` and `PROOF.md:167`; instead state that for every valid tuple $(u_1, \dots, u_s)$ with all $\ell_j \ge 2$ (as produced by Lemma 1) and every $B \in \mathbb{Z}_{\ge 0}$, the constructed pair $(\Pi_4, B)$ lies in $\mathcal{F}_4$ (and $(\Pi_{\mathrm{bin}}, B)$ lies in $\mathcal{F}_{\mathrm{bin}}$). (Also in `PROOF.md:73, 142`, clarify that the exact constant bounds $|D^\oplus(b)| = 8$, $|D^\oplus(v)| = 2$, $|PR_v| = 1$ define the class and hence imply $M$-unfoldability and prevail decomposability.)
  2. Prove $\mathrm{NP}$-membership for the **full** structural classes $\mathcal{F}_4$ and $\mathcal{F}_{\mathrm{bin}}$:
     - Let $\rho$ be any minimum-cost (shortest) RB plan for any solvable $(\Pi, B) \in \mathcal{F}_4$. Since every action is unary and unit-cost ($\mathrm{cost}(a) = 1 > 0$) and every $v \in V_R$ is binary, any red action whose effect value is already in $s[v]$ leaves the RB state unchanged and can be deleted, strictly lowering cost; hence every red action in $\rho$ strictly enlarges $s[v]$ for its unique red variable $v$, so $|\rho \downarrow_{V_R}| \le |V_R|$. Within any maximal contiguous block of black actions (between consecutive red actions, or before the first / after the last), no red variable changes, so if $b$ repeats any value in $D(b)$, the full RB state repeats and the intervening positive-cost cycle can be deleted, contradicting minimality. Since $|D(b)| = 4$, each pure-black block has length $\le 3$, yielding $|\rho| \le |V_R| + 3(|V_R| + 1) = 4|V_R| + 3$.
     - Identically, for any solvable $(\Pi, B) \in \mathcal{F}_{\mathrm{bin}}$, $|\rho \downarrow_{V_R}| \le |V_R|$, and the three binary black variables have only $2^3 = 8$ joint states, so each maximal pure-black block has length $\le 7$, yielding $|\rho| \le |V_R| + 7(|V_R| + 1) = 8|V_R| + 7$.

### Issue 2 (Edge-Case Slip in Reverse Proofs & Construction Hypothesis)
- **Locations:** `PROOF.md:80`, `PROOF.md:124`, `PROOF.md:185`.
- **Problem:**
  1. Both `PROOF.md:124` (Theorem 1 $\Leftarrow$) and `PROOF.md:185` (Theorem 2 $\Leftarrow$) write `$q \le k = 2t$`. On Lemma 1's two trivial branches (`PROOF.md:44–45`), the output budget is $k = 2$ (when all $\sigma_j = \varepsilon$, where $t$ may be $0 \neq 1$) or $k = 1$ (when $t < \max_j |\sigma_j|$, where $k$ is odd), so `$k = 2t$` is false on those branches. The reverse argument only needs `$q \le k$` (which shows $(u_1, \dots, u_s, k)$ is a YES-instance of $\mathrm{MSCS}_4^*$, hence by Lemma 1 the original $\mathrm{SCS}_2$ instance is a YES-instance).
  2. `PROOF.md:80` states `$\ell_j = |u_j| \ge 1$`, whereas `PROOF.md:104–105` (and `PROOF.md:98`) require `$\ell_j \ge 2$` (matching `PROOF.md:153`) to obtain $\mathrm{out\text{-}deg}(b) = L \ge 2$, max in-degree $2$, and the $K_3$ lower bound $\mathrm{tw}(CG_{\Pi_4}) = 2$.
- **Clean fix:** Change `$q \le k = 2t$` to `$q \le k$` at `PROOF.md:124, 185`, and align `PROOF.md:80` to `$\ell_j = |u_j| \ge 2$` (as produced by Lemma 1).

### Issue 3 (Scope Precision on Domshlak–Nazarenko §6 Existential vs. Fragment-Extension Reading)
- **Locations:** `TARGET.md:31, 56–57` and `PROOF.md:5, 207–208`.
- **Problem:** Domshlak–Nazarenko §6 (p. 809) asks *"whether computational tractability of optimal RB planning can be extended to causal graphs in which some internal nodes get to keep their original FDR semantics."*
  - Under the **fragment-extension reading** directly motivated by the preceding sentence on Theorem 5 (and Theorems 3 & 6), Theorems 1 and 2 decisively refute extending those tractable MFDR/black-leaf-RB fragments to arbitrary single-internal-black tasks (`PROOF.md:5` states this accurately).
  - However, `TARGET.md:56` (`"optimal RB planning becomes NP-complete as soon as even a single internal causal-graph node keeps FDR semantics, simultaneously violating Theorems 3, 5, and 6"`) could be misread as asserting that *no* infinite causal-graph family with an internal black node is tractable. In fact, narrow restricted sub-families with a *binary* internal black node ARE in $\mathrm{P}$—e.g., the 3-layer $\mathrm{tw}=1$ family $r_0 \to b \to \{v_1, \dots, v_n\}$ with an $M$-unfoldable red root $r_0$, binary black $b$ ($|D(b)| = 2$), and arbitrary red or black leaves (solvable in polynomial time by serializing $\rho \downarrow_{r_0}$ to each $\vartheta \in D^\oplus(r_0)$ and running Katz & Domshlak 2010's binary-root fork algorithm; similarly Katz & Keyder 2012 already proved polynomial-time optimal FDR planning on binary-center hourglasses).
- **Clean fix:** Tighten `TARGET.md:56` (mirroring `PROOF.md:5, 207`) to state explicitly that the target refutes extending the general tractable MFDR/black-leaf-RB fragments of Theorems 3, 5, and 6 to internal black nodes, and clarify in `TARGET.md:57` / `PROOF.md:208` that specialized sub-fragments (such as $\mathrm{tw}=1$ with a binary internal black node feeding only leaves) can remain in $\mathrm{P}$.

### Issue 4 (Minor Polish — Table 1 Black-Leaf Entries & Definition 5(ii) Paraphrase)
- **Locations:** `PROOF.md:197, 199` and `PROOF.md:24`.
- **Problem:**
  1. `PROOF.md:197, 199` lists `$\mathrm{P}$ (leaf-extension)` for Theorems 3 and 6 without proof or citation, whereas Domshlak–Nazarenko §6 (p. 809) explicitly notes the black-leaf extension only for Theorems 4 and 5. (Both extensions are mathematically true—a black leaf $\mathrm{out\text{-}deg}(v)=0$ is unary-only and can be deferred after all red actions, then solved via bounded-length simple paths in Theorem 3's COP and stretch-tree prevail/arborescence support in Theorem 6's COP—so adding a brief 2-sentence justification or noting "follows analogously to §6 p. 809" removes the unproved table entry.)
  2. `PROOF.md:24` omits "rooted in $I[v]$" and "if $v \in V(G)$" when paraphrasing Definition 5(ii) (p. 802). Add those phrases for exact fidelity to the VoR.

---

## 3. Verification of Lemmas, Constructions, and Code

### Mathematical Step-by-Step Verification (All Sound Apart from Issues 1–4)
- **Lemma 1 (`PROOF.md:40–57`):** All three branches (empty strings deleted $\to$ `(<02>, 2)`; $t < \max_j |\sigma_j|$ $\to$ `(<02>, 1)`; non-trivial $u_j = f(\sigma_j), k = 2t$) verified. Stutter-freeness, $u_{j,1} \in \{0, 1\} \neq 2$, $\ell_j \ge 2$, and erasing morphisms $\pi, \rho$ with $\pi(f(\sigma_j)) = \rho(f(\sigma_j)) = \sigma_j$ and $|\pi(u)| + |\rho(u)| = |u|$ are airtight, including the exact identity $\mathrm{opt}_{\mathrm{MSCS}_4^*}(f(S)) = 2\,\mathrm{opt}_{\mathrm{SCS}_2}(S)$ (`PROOF.md:59`).
- **Lemma 2 (`PROOF.md:61–63`):** Monotonicity of run index $r(p)$, $r(p_1) \ge 1$ from $u_{j,1} \neq 2 = y_0$, strict increase $r(p_{h-1}) < r(p_h)$ from stutter-freeness, and $q \le m$ are airtight.
- **Theorem 1 ($\Pi_4$, `PROOF.md:80–125`):** Causal graph arcs, DAG topological order, $\mathrm{in\text{-}deg}(b) = 1$, $\mathrm{out\text{-}deg}(b) = L \ge 2$, max in-degree $2$, explicit tree decomposition of width $2$ + $K_3$ subgraph $\{b, v_{1,1}, v_{1,2}\}$ giving $\mathrm{tw} = 2$, symmetric invertibility, $|D^\oplus(b)| = 8$, $|D^\oplus(v_R)| = 2$, $|PR_v| = 1$, unary unit-cost, and both reduction directions (with `$= 2t$` dropped at `L124`) are airtight.
- **Theorem 2 ($\Pi_{\mathrm{bin}}$, `PROOF.md:149–186`):** Even-weight code $C = \{000, 011, 101, 110\}$ has exact pairwise Hamming distance $2$; odd-weight intermediate states cannot satisfy any `set_{j,h}` precondition; disjoint intervals $(\sigma_{r-1}, \sigma_r]$ force $2q \le |\rho \downarrow_{V_B}| \le 2k \implies q \le k$; DAG, internal $b_1, b_2, b_3$, max in-degree $4$, tree decomposition width $4$ ($\mathrm{tw} \le 4$), binary domains, $|D^\oplus(v)| = 2$, $|PR_v| = 1$, symmetric invertibility, unary unit-cost, and both reduction directions (with `$= 2t$` dropped at `L185`) are airtight.

### Verifier (`verify.py`) & Independent Clean-Room Check
- **Author verifier:** Executed `.venv/bin/python -B -W error -u targets/domshlak-jair4145-rb-internal-black/verify.py` (exit `0`), verbatim stdout matches `TARGET.md:45–50`:
  ```text
  AST_SELF_AUDIT=PASS nodes=7191
  LEMMA1_LEMMA2_OK bin_words=126 proj_checks=341 comp_checks=1365 families=14
  EVEN_CODE_OK pairs=12 triangle_triples=512
  RB_EXACT_BFS_OK pi4=8 pibin=8 larger_struct_sim=3
  ALL_CHECKS_PASSED
  ```
- **Independent AST inspection of `verify.py`:** Confirmed `imports=['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, `unops=['Not', 'USub']`, `float_consts=[]`, zero disallowed calls. (Minor note: `verify.py:42` `banned_calls` omits `compile`/`__import__`/`Decimal`/`Fraction`, and `verify.py:585` checks `tw <= 2` via tree decomposition without an explicit $K_3$ lower-bound check for `tw == 2`; optional to tighten.)
- **Zero-shared-code clean-room verifier (run in `/tmp` and deleted afterward):** Independently implemented unrestricted 4-letter SCS DP/BFS (allowing stutters and arbitrary start symbols), Lemma 1 on 13 edge cases (empty list/strings, $t=0$, $t < \max$, duplicates) + 20 exact optimal-length families, exhaustive Lemma 2 on all $4^6 = 4096$ length-6 tails, and an independent RB semantics engine directly from VoR §2.1 & §6 verifying exact BFS optima, DAG, $K_3$ witness + min-degree elimination width `== 2` for $\Pi_4$, elimination width `<= 4` for $\Pi_{\mathrm{bin}}$, VoR Definition 2 $|D^\oplus(v)|$, and VoR Definition 5 $|\mathrm{PR}_v| = 1$ with $V(\mathrm{pre}(a)) \setminus \{v\} = \mathrm{pred}(v)$ on 12 binary families plus the Lemma 1 trivial YES/NO instance `((0, 2),)`. Verbatim stdout:
  ```text
  CLEANROOM_DOMSHLAK_PASS l1_edge=13 l1_opt=20 l2_checked=4096 rb_bfs_pairs=12 triv_ok=2
  ```

### Metadata, Sibling, and Hygiene Checks
- `tools/gen_index.parse_target_md` parses `TARGET.md` cleanly (`slug='domshlak-jair4145-rb-internal-black'`, `status='candidate'`, `owner='scout-3'`, `contested=False`).
- Sibling scan across `targets/*/TARGET.md`: `0` duplicates/siblings (other Domshlak targets are distinct papers, e.g., `jair2817`, `jair1146`).
- Math delimiters: balanced in `TARGET.md` (`$$`: 0, `$`: 92) and `PROOF.md` (`$$`: 24, `$`: 1508).
- Leaks: `0` body/file leaks in `PROOF.md`, `verify.py`, and `TARGET.md` body (only standard YAML `owner: scout-3` in `TARGET.md:5`).
- `__pycache__`: `0` directories.

---

## 4. Concise Patch Checklist for Pass 2

1. **`PROOF.md:98, 126–130, 167, 187–189`:** Delete the mid-proof redefinitions of $\mathcal{F}_4$ and $\mathcal{F}_{\mathrm{bin}}$ to reduction images; replace the $\mathrm{NP}$-membership proofs with the full-class bounds $|\rho| \le 4|V_R| + 3$ (for $\mathcal{F}_4$) and $|\rho| \le 8|V_R| + 7$ (for $\mathcal{F}_{\mathrm{bin}}$), and polish `PROOF.md:73, 142` so the class conditions cleanly imply $M$-unfoldability and prevail decomposability.
2. **`PROOF.md:80, 124, 185`:** Align `PROOF.md:80` to `$\ell_j = |u_j| \ge 2$`; drop `$= 2t$` from `$q \le k = 2t$` at `PROOF.md:124, 185`.
3. **`TARGET.md:56–57` & `PROOF.md:207–208`:** Tighten wording to clarify that Theorems 1–2 refute extending Domshlak–Nazarenko's Theorems 3, 5, and 6 to internal black nodes (while noting that specialized restricted sub-families such as $\mathrm{tw}=1$ with a binary internal black node feeding only leaves can remain in $\mathrm{P}$).
4. **`PROOF.md:24, 197, 199`:** Add "rooted in $I[v]$" and "if $v \in V(G)$" to Definition 5(ii) (`L24`), and briefly justify (or qualify) the black-leaf extension entries for Theorems 3 and 6 in Section 5's table (`L197, 199`).

---

## Pass-2 Re-Audit (`PASS`)

- **Auditor:** `audit-5`
- **Verdict:** **`PASS`** (reviewed updated `TARGET.md` with `updated: 2026-12-26T18:43:53Z` at `L6`, updated `PROOF.md`, and untouched `verify.py` SHA-256 `a91b814b2051924cca7f20dd3aa86d282904a9abe329044de4df1b6950019138`).

### Verification of All Pass-1 Fixes
1. **Full-class $\mathrm{NP}$-membership & removal of mid-proof redefinitions (`PROOF.md:69–76, 98, 126–134, 142–149, 171, 191–196`):**
   - `PROOF.md:98` and `PROOF.md:171` no longer redefine $\mathcal{F}_4$ or $\mathcal{F}_{\mathrm{bin}}$ to the reduction images; both now correctly state membership of $(\Pi_4, B) \in \mathcal{F}_4$ and $(\Pi_{\mathrm{bin}}, B) \in \mathcal{F}_{\mathrm{bin}}$ for valid tuples with all $\ell_j \ge 2$.
   - `PROOF.md:73` and `PROOF.md:146` cleanly state the exact finite-instance bounds (`|D^\oplus(b)| = 8`, `|D^\oplus(v)| = 2`, `|PR_v| = 1`) implying $M$-unfoldability and prevail decomposability.
   - `PROOF.md:126–134` ($\mathcal{F}_4$) and `PROOF.md:191–196` ($\mathcal{F}_{\mathrm{bin}}$) prove $\mathrm{NP}$-membership for the **full** stated classes: in both classes every red variable is explicitly restricted to be binary (`|D(v)| = 2`, `PROOF.md:72, 144`) and every action is unary and unit-cost (`PROOF.md:74, 147`), so any shortest RB plan strictly enlarges each $v \in V_R$ at most once ($|\rho \downarrow_{V_R}| \le |V_R|$) and visits each black state at most once per maximal pure-black block ($\le 3$ actions per block in $\mathcal{F}_4$ since $|D(b)| = 4$, giving $|\rho| \le 4|V_R| + 3$; $\le 7$ actions per block in $\mathcal{F}_{\mathrm{bin}}$ since $|\{0,1\}^3| = 8$, giving $|\rho| \le 8|V_R| + 7$). Checked edge cases including $|\rho \downarrow_{V_R}| = 0$: airtight.
2. **Reverse-proof edge case & $\ell_j \ge 2$ alignment (`PROOF.md:80, 124, 189`):**
   - `PROOF.md:80` aligned to `$\ell_j = |u_j| \ge 2$` (matching `PROOF.md:104–105, 157` and all three branches of Lemma 1).
   - `PROOF.md:124` and `PROOF.md:189` dropped `$= 2t$` from `$q \le k = 2t$`, leaving `$q \le k$`, valid across all branches of Lemma 1.
3. **Scope precision, VoR fidelity, and polish (`TARGET.md:54–57`, `PROOF.md:24, 203–207, 213–216`):**
   - `TARGET.md:56–57` and `PROOF.md:215–216` now state explicitly that Theorems 1–2 resolve Section 6 (p. 809) negatively under the fragment-extension reading (Theorems 3, 5, and 6) and do not claim every infinite causal-graph family with an internal black node is $\mathrm{NP}$-hard (noting narrow $\mathrm{tw}(CG_\Pi) = 1$ binary-internal-black sub-families can remain in $\mathrm{P}$).
   - `PROOF.md:24` adds "rooted in $I[v]$" and "(if $v \in V(G)$)" to Definition 5(ii), matching VoR p. 802.
   - `PROOF.md:203, 205, 207` qualify the Theorem 3 and Theorem 6 black-leaf table entries with an explicit footnote distinguishing them from §6 p. 809's explicit Theorem 5/4 remarks.
   - Heading normalized to `## Scope and Non-Claims` (`TARGET.md:54`, `PROOF.md:213`).
4. **VoR PDF page-span match:** Published *JAIR* **48** (2013), pp. `783–812` spans `812 - 783 + 1 = 30` pages, matching the served VoR PDF (`30` pages, `265,500` bytes, SHA-256 `1f72f12a1f639572c212f9363967a4cee1850599c06ed809f51033aaaabd7681`, `0` errata).

### Final Re-Run & Hygiene
- `.venv/bin/python -B -W error -u targets/domshlak-jair4145-rb-internal-black/verify.py`: exit `0`, verbatim stdout:
  ```text
  AST_SELF_AUDIT=PASS nodes=7191
  LEMMA1_LEMMA2_OK bin_words=126 proj_checks=341 comp_checks=1365 families=14
  EVEN_CODE_OK pairs=12 triangle_triples=512
  RB_EXACT_BFS_OK pi4=8 pibin=8 larger_struct_sim=3
  ALL_CHECKS_PASSED
  ```
- `tools/gen_index.parse_target_md`: clean (`slug='domshlak-jair4145-rb-internal-black'`, `status='candidate'`, `owner='scout-3'`, `updated='2026-12-26T18:43:53Z'`, `contested=False`).
- Math delimiters: balanced in `TARGET.md` (`$$`: 0, `$`: 98) and `PROOF.md` (`$$`: 26, `$`: 1510).
- Body leaks: `0` in `TARGET.md`, `PROOF.md`, and `verify.py`; `__pycache__`: `0`.
- Clean-room verifier token (Pass 1, `verify.py` unchanged): `CLEANROOM_DOMSHLAK_PASS l1_edge=13 l1_opt=20 l2_checked=4096 rb_bfs_pairs=12 triv_ok=2`.
- Ready for Gate 3 novelty verification.
