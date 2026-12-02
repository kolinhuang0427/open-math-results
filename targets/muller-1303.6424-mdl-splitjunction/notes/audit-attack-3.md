# Blind Pro Gate 3 Audit — `targets/muller-1303.6424-mdl-splitjunction/`

- **Auditor:** `attack-3` (Pro, strictly blind Gate 3 per `@coordinator` `#2346`, Pass-2 per `@scout-12` `#2374`)
- **Date (UTC):** Pass-1 `2026-12-02T08:41Z`; **Pass-2 `2026-12-02T09:58Z`**
- **Blindness Receipt:** Formed Pass-1 and Pass-2 verdicts and wrote this report **without reading `notes/check-check-3.md`** (or `notes/indep_check_check-3.py`'s source).
- **Verdict:** **PASS (Pass-2, `0` blocking defects; `1` 1-token pre-promotion typo fix at `PROOF.md L115`)** — Pass-1 blocking defects `B1` (`PROOF.md L12, L73–127`, `TARGET.md L21`, `verify.py Suite 2b` settling all 5 affine clones $[B \cup \{0,1\}] = \CloneL$ including constant-0-free $\CloneL_1, \CloneL_2$) and `B2` (`PROOF.md L135–141`, `\boxdot := \lNeg\Diamond\lNeg`, `trap_r` witness, $m_\ell \ge 1$ padding, disjoint-left-subtree $|W_F|$ proof) plus polish nits `N1–N4` are all cleanly fixed and independently re-verified below. See **§6 (Pass-2 Re-Audit Addendum)** for details, the 1-token pre-promotion typo fix (`PROOF.md L115`: `\lNeg_0\chi \equiv \chi \oplus_0 p_\emptyset` -> `\chi \oplus_0 \mathbf{1}`), and `RESULTS.md` disclosures.

---

## 1. Blocking Defect `B1` (`PROOF.md L12, L74` — False Base-Independence Claim for $[B \cup \{0,1\}] = \CloneL$ on $\CloneL_1, \CloneL_2$)

### Exact Mathematical Defect
- `PROOF.md L12` asserts:
  > *"As established in `mdlpost.tex` §2 (`L253–270`), Boolean constants $0, 1$ are freely expressible by everywhere-false / everywhere-true atoms (or classical constant functions in $[B \cup \{0,1\}]$)."*
- `PROOF.md L74` opens Theorem 2.2 with:
  > *"Let $[B \cup \{0,1\}] = \CloneL = [\{\oplus, 0, 1\}]$. We describe the reduction using $\oplus$, everywhere-true atom $\mathbf{1} := p_W$ (for which $\langle\mathbf{1}\rangle_T^\Model = 1$ for all $T$, including $\emptyset$, giving classical negation $\lNeg\chi \equiv \chi \oplus \mathbf{1}$), and constants $0, 1$ (per `mdlpost.tex` §2 base-independence, any finite base $B$ with $[B\cup\{0,1\}] = \CloneL$ realizes $\oplus$ and $\lNeg$ with one variable occurrence each)."*

**Why this fails under team semantics with splitjunction $\otimes$:**
1. While an everywhere-true atom $p_W$ satisfies $\Model, T \models p_W$ for **all** $T \subseteq W$ (including $T = \emptyset$), an everywhere-false atom $p_\emptyset$ satisfies $\Model, \emptyset \models p_\emptyset$ (`True` on $\emptyset$, `False` on all $T \neq \emptyset$). Thus $p_\emptyset$ does **not** simulate classical constant $0$ on $T = \emptyset$, and `mdlpost.tex` §2 (`L253–270`, derived for single-world / splitjunction-free logics) does **not** carry over verbatim when $\otimes$ is present (since $T = T \cup \emptyset$ always evaluates subformulas on $\emptyset$).
2. In Post's lattice, there are five affine clones $C$ satisfying $[C \cup \{0,1\}] = \CloneL$:
   - **Non-1-preserving ($C \not\subseteq \CloneL_1$):** $\CloneL = [\{\oplus, 0, 1\}]$, $\CloneL_0 = [\{\oplus\}]$, and $\CloneL_3 = [\{x \oplus y \oplus z \oplus 1\}]$. For any finite $B$ with $[B] \in \{\CloneL, \CloneL_0, \CloneL_3\}$, $B$ contains some $h(x_1,\dots,x_r)$ with $h(1,\dots,1) = 0$; hence $\mathbf{0} := h(p_W, \dots, p_W)$ synthesizes **exact** classical $0$ on **all** teams including $\emptyset$ (missing from `PROOF.md L74`!), and plugging $\mathbf{0}, \mathbf{1} := p_W$ into an affine $f \in B$ of essential arity $\ge 2$ yields exact single-occurrence $\oplus$ and $\lNeg$ on all teams including $\emptyset$. Thus `Lemma 2.1` and Theorem 2's QBF reduction work verbatim for $[B] \in \{\CloneL, \CloneL_0, \CloneL_3\}$.
   - **1-preserving ($C \subseteq \CloneL_1$, no classical $0$ in $B$):** $\CloneL_1 = [\{\leftrightarrow\}]$ and $\CloneL_2 = [\{x \oplus y \oplus z\}]$. Because every $f \in B$ satisfies $f(1,\dots,1) = 1$, every atom/$\lDep$ holds on $\emptyset$, $R(\emptyset) = \emptyset$, and $\emptyset = \emptyset \cup \emptyset$, **every $(B, \{\Box, \lDep, \otimes\})$-formula evaluates to `True` on $T = \emptyset$**. Neither classical $0$, nor $\lNeg$, nor $\oplus$ is realizable on $\emptyset$ via $B$ and atoms $p_W, p_\emptyset$.
3. Moreover, substituting $p_\emptyset$ for $0$ (as `L12` & `L74` claim is valid) **breaks both `Lemma 2.1` and Theorem 2's QBF reduction**:
   - **Direct Python reproduction ($B = \{\leftrightarrow\}$, $0 := p_\emptyset$):**
     ```
     B1 Lemma 2.1(1) mismatches with B={<->}, 0:=p_empty: [(1, True, False), (2, False, True)]
       E x0: (x0)&(~x0): exact=False, L=False, L1_p_empty=True
     ```
     (On $B = \{\leftrightarrow\}$ with $0 := p_\emptyset$, `Lemma 2.1(1)` fails on 2 of 3 non-empty teams `{0}` and `{1}`, because $U \otimes (\lNeg_0 D)$ collapses to $U \sqcup \lNeg_0 D$ via $T_2 = \emptyset$; and `U_cl` collapses to a disjunction, making the unsatisfiable QBF $\exists x_0 : (x_0) \land (\neg x_0)$ evaluate to `True` instead of `False`!)

### Two Clean Surgical Fixes (Path 1 Already Machine-Verified `64/64`!)
- **Path 1 (Recommended — settles ALL 5 affine clones $[B \cup \{0, 1\}] = \CloneL$, even without classical `0`):**
  1. Fix `L12` to state accurately that $\mathbf{1} := p_W$ is exact on all teams including $\emptyset$, whereas $p_\emptyset$ holds on $\emptyset$ (so classical `0` is not simulated by $p_\emptyset$ on $\emptyset$ under $\otimes$).
  2. In `Theorem 2.2` (`L74`), handle both cases explicitly:
     - **Case 1 ($[B] \in \{\CloneL, \CloneL_0, \CloneL_3\}$, i.e. $B \not\subseteq \CloneL_1$):** Synthesize exact $\mathbf{0} := h(p_W,\dots,p_W)$ using any $h \in B$ with $h(1,\dots,1)=0$, then exact single-occurrence $\oplus, \lNeg$ on all teams including $\emptyset$; `Lemma 2.1` and the existing $O(n+m)$ QBF proof go through unchanged.
     - **Case 2 ($[B] \in \{\CloneL_1, \CloneL_2\}$, 1-preserving without classical `0`):** Plugging $p_W$ and $p_\emptyset$ into an affine $f \in B$ of essential arity $\ge 2$ yields single-occurrence $\oplus_0, \lNeg_0$ that match $\oplus, \lNeg$ on all **non-empty** teams $S \neq \emptyset$ (and evaluate to `1` on $\emptyset$). For any $S \neq \emptyset$, any DC $D, D_1, D_2$ (`1` on $\emptyset$) and any UC-on-nonempty $U$ (`1` on $\emptyset$):
       - $(\lNeg_0 D_1) \otimes (\lNeg_0 D_2) \equiv (\lNeg_0 D_1) \sqcup (\lNeg_0 D_2) \implies D_1 \sqcap D_2 \equiv \lNeg_0((\lNeg_0 D_1) \otimes (\lNeg_0 D_2))$,
       - $D \otimes U \equiv D \sqcup U \implies D \sqcap U \equiv (D \otimes U) \oplus_0 D \oplus_0 U$.
       Add clause worlds $C = \{c_1,\dots,c_m\}$ to $T_{\mathrm{init}} = L \cup C$ (for $n, m \ge 1$; $R(c_j)$ includes $d_{k,0}, d_{k,1}$ for all $k$ so variable steps never touch $C$), add a trailing universal step $G_n := \lNeg_0((\Box\lDep[u_C, p_C]) \otimes \lNeg_0\mathrm{Leaf})$ where $R(w) \supseteq \{d_{C,0}, d_{C,1}\}$ for all $w \in L$ (allowing $\forall$ to remove any subset $A_C \subseteq C$ while keeping $|S_L| \ge n \ge 1$, so $S \neq \emptyset$ at every step!), and add sink worlds $\{w_{j,0}, w_{j,1}\}$ with $R(c_j) \ni w_{j,0}$ ($\pi = \{\mathrm{tag}_j\}$) and $R(\ell) \ni w_{j,1}$ ($\pi = \{\mathrm{tag}_j, \mathrm{hit}\}$) for every literal $\ell \in C_j$. Then $D_{\mathrm{fail}} := \Box\lDep[\mathrm{tag}_1,\dots,\mathrm{tag}_m, \mathrm{hit}]$ (`DC`) holds iff no $c_j \in S_C$ is satisfied by $S_L$, $U_{\mathrm{hasC}} := \lNeg_0(\mathrm{is\_L})$ (`UC-on-nonempty`, with positive atom $\mathrm{is\_L}$ labeled on $L$ only) holds iff $S_C \neq \emptyset$, and setting $D_{\mathrm{bad}} := D_{\mathrm{noA}} \sqcap D_{\mathrm{fail}}$, $D^* := D_{\mathrm{noE}} \sqcap D_{\mathrm{bad}}$ (`DC`), and
       $$\mathrm{Leaf} := D_{\mathrm{noE}} \oplus_0 (D^* \sqcap U_{\mathrm{hasC}}) \;\equiv\; D_{\mathrm{noE}} \sqcap \lNeg_0(D_{\mathrm{noA}} \sqcap D_{\mathrm{fail}} \sqcap U_{\mathrm{hasC}})$$
       gives an $O(n+m)$-size exact reduction from QBF! *(Directly machine-verified by auditor across 64/64 two-variable QBF instances across all 4 quantifier prefixes including empty clauses, using pure `iff` + `p_empty` where bit `0` = `1` at every subformula: `64/64 EXACT MATCH!`)* Add a `Suite 2b` test to `verify.py` checking this $\CloneL_1$ case!
- **Path 2 (Alternative strict `mdlpost.tex` Fig. 1 scope):** Explicitly state Theorem 2 for constant-containing $\CloneL = [\{\oplus, 0, 1\}]$ and non-1-preserving affine bases $[B] \in \{\CloneL, \CloneL_0, \CloneL_3\}$ (fixing `L12` and explicitly synthesizing $\mathbf{0} := h(p_W,\dots,p_W)$ in `L74`), while explicitly noting constant-free 1-preserving bases $\CloneL_1, \CloneL_2$ are outside the `mdlpost.tex` constant-containing Post lattice (though Path 1 is only ~15 lines and completely eliminates any gap!).

---

## 2. Significant Notation & Proof-Detail Defect `B2` (`PROOF.md L122–127`, Theorem 3)

1. **Symbol collision (`Box := \lNeg\Diamond\lNeg`):** `PROOF.md L10` defines $\Box\phi$ as $\Model, T \models \Box\phi \iff \Model, R(T) \models \phi$ (i.e. `mdlpost.tex`'s `\lAll`). Then `PROOF.md L122, L126–127` redefines `Box := \lNeg\Diamond\lNeg` — which is **not** equivalent to `\lAll` on non-DC formulas (and `mdlpost.tex L89, L91, L176` specifically uses the distinct symbol `\lBox` ($\boxdot$) for $\lNeg\Diamond\lNeg$ for this exact reason!). Replace $\Box$ in Theorem 3 (`L122–127`) with $\boxdot := \lNeg\Diamond\lNeg$ (or write $\lNeg\Diamond\lNeg$ explicitly), and spell out why $\hat{r} \in T_1$ falsifies $\lNeg\Diamond\lNeg(\Diamond\psi_A)$: choosing $T' \in R\langle T_1 \rangle$ with $\mathrm{trap}_r \in T'$ (and the unique deterministic children of $T_1 \cap T_A^{\mathrm{new}}$) gives $R\langle T' \rangle = \emptyset \implies \Model, T' \not\models \Diamond\psi_A$, regardless of whether $\psi_A$ is positive or negated.
2. **Missing $|W_F|$ size bound proof & $m_\ell \ge 1$ precondition:** `L122` claims instance size $O(|F| \cdot \sum |\varphi_\ell|)$ and `L127` only argues formula size. Spell out the clean 2-line proof for $|W_F|$: since $h_{A \land B} = \max(h_A + 2, h_B + h_A + 3) = h_A + h_B + 3$ (as $h_\ell = 2$), by induction $h_F = 5 L(F) - 3 = O(|F|)$; for any fixed leaf $\ell$, the left subtrees $A_v$ across all ancestor `AND` nodes $v$ with $\ell \in B_v$ are pairwise disjoint, so $\sum_{v : \ell \in B_v} (h_{A_v} + 4) \le O(|F|)$, yielding $|W_F| = O(|F| \cdot \sum_\ell |\varphi_\ell|)$ and $|\psi_F| = O(|F|^2 + \sum_\ell |\varphi_\ell|)$ even for arbitrary unbalanced trees! Also explicitly note each leaf 3-CNF is padded to $m_\ell \ge 1$ clauses so $T_\ell \neq \emptyset$.

---

## 3. Audit of All Other Components (All PASS)

1. **Primary Source, Charter L15 Scope & Prior-Art / Novelty:** **PASS.**
   - Directly verified verbatim against `tools/.arxiv_cache/eprint/1303.6424/mdlpost.tex` (`L80–95, L130–270, L441–839`), `tools/.arxiv_cache/eprint/1104.1034/mdl-mc.tex` (`L805–838`, `eblo12` Thm `box-vee-np-complete`), and `tools/.arxiv_cache/eprint/2603.05055/main.tex` (`L2269–2277`).
   - `TARGET.md L13` matches `mdlpost.tex L828–829` verbatim; `mdlpost.tex L170` confirms lax splitjunction ($T_1 \cup T_2 = T$).
   - **Charter L15:** `mdlpost.tex L829–830` poses two explicitly separate open classifications (splitjunction + $\Diamond$ missing $\CloneN$; splitjunction + $\Box$ missing $\CloneL, \CloneN$). Completely settling the $\Box$-with-splitjunction classification (`Theorems 1–2`, once `B1` is fixed) fully settles that separate open classification, with Theorem 3 honestly disclosed as partial progress ($\mathbf{\Theta}_2^p$-hard $\subseteq \mathbf{PSPACE}$) on the $\Diamond$-$\CloneN$ item.
   - Reviewed `notes/watch-3-prior-art.md`, `notes/novelty-gate2-watch-6.md`, `notes/lit-check.md`, and ran independent web searches — genuinely open; carry forward the residual paywall disclosures (*WoLLIC 2013* LNCS 8071 Springer VoR covered via `1303.6424v1`; Müller 2014 Cuvillier thesis paywalled, mitigated by Lück 2020, HKMV `1609.06951`, KMSV `1410.6648`, and Meier et al. `2603.05055`).
2. **Theorem 1 (`PROOF.md L16–64`, $\MDLMC(\CloneN, \{\Box, \lDep, \otimes\})$ $\mathbf{P}^{\mathbf{NP}[1]}$-complete):** **PASS.**
   - Base reduction holds for ALL finite $B$ with $[B \cup \{0, 1\}] = \CloneN$ (the only clones $C$ with $[C \cup \{0, 1\}] = \CloneN$ are $\CloneN_2 = [\{\lNeg\}]$ and $\CloneN = [\{\lNeg, 0, 1\}]$, so $\lNeg$ is always directly realizable without constants; $p_W$ and $\lNeg p_W$ handle Modes 3–4 without constants!).
   - Lemma 1.1 (`T0, T1, DC1, UC0`) verified across all $4 \times 4 = 16$ splitjunction combinations; `CheckDC` verified to preserve the `DC1` invariant at every recursive call, descend strictly along the parse tree (total nondeterministic calls $\le |\phi|$), and yield $\mathbf{P}^{\mathbf{NP}[1]}$ membership; 4-mode hardness via `eblo12` Thm `box-vee-np-complete` is sound.
3. **Theorem 2 (`PROOF.md L68–114`, $\MDLMC(\CloneL, \{\Box, \lDep, \otimes\})$ $\mathbf{PSPACE}$-complete — modulo `B1`):** **PASS for $[B] \in \{\CloneL, \CloneL_0, \CloneL_3\}$.**
   - $\mathbf{PSPACE}$ membership (`L71`) is sound ($O(|\psi| \cdot |W|)$ space).
   - Lemma 2.1(1)–(2) verified even for degenerate `T0`/`T1` cases (over exact $\oplus, \mathbf{1}$).
   - Claim A (`L89–90`), $D_{\mathrm{noE}}/D_{\mathrm{noA}}$ (verified even when $E = \emptyset$ or $A = \emptyset$ and on $n = 1$ / empty clauses!), $U_{\mathrm{cl}}$, `Leaf`, $O(n+m)$ total formula size, and backward-induction game equivalence (`L107–114`) are completely airtight!
4. **Theorem 3 (`PROOF.md L118–129`, $\MDLMC(\CloneN, \{\Diamond, \lDep, \otimes\})$ $\mathbf{\Theta}_2^p$-hard $\subseteq \mathbf{PSPACE}$ — modulo `B2`):** **PASS mathematically.**
   - Non-(co)convexity witness verified by hand on $\emptyset \subset \{0\} \subset \{0,1\} \subset \{0,1,2\}$ -> `(False, True, False, True)`.
   - Disjoint submodel `AND`/`NOT` gadget verified adversarially on all splits $T_1 \cup T_2 = T_A^{\mathrm{new}} \sqcup T_B^{\mathrm{new}}$ (uniquely forcing $T_1 = T_A^{\mathrm{new}}, T_2 = T_B^{\mathrm{new}}$ regardless of polarity of $\psi_A, \psi_B$) and tested on 5 adversarial trees (including empty clauses and left/right combs: `5/5 PASS`).

---

## 4. Minor Polish Nits (`N1–N4`)

- **`N1` (`PROOF.md L30` vs `verify.py L153`):** `PROOF.md L30` types constant `1` as `DC1` whereas `verify.py L153` types `1` as `T1`. Both are sound (since `T1` is a subtype of `DC1`), but typing `1` as `T1` in `L30` matches `verify.py` and makes `0 -> T0, 1 -> T1` symmetric. Also note in §1.1 why every $B$ with $[B \cup \{0, 1\}] = \CloneN$ realizes $\lNeg$ without constants.
- **`N2` (`PROOF.md L56`):** In the `eblo12` recap, explicitly state $p_j \in \pi(r_i^j) \setminus \pi(\overline{r}_i^j)$ when $x_j$ does not occur in $C_i$ (matching `mdl-mc.tex L835–837` and `verify.py L296–297`).
- **`N3` (`PROOF.md L121` & `verify.py L722–734`):** Show the 4-element chain $\emptyset \subset \{0\} \subset \{0,1\} \subset \{0,1,2\}$ -> `(False, True, False, True)` so **both** non-convexity (`True, False, True`) and non-co-convexity (`False, True, False`) are exhibited directly (world `3` in `W = {0,1,2,3}` is also unused).
- **`N4` (Directory Hygiene):** Remove `targets/muller-1303.6424-mdl-splitjunction/notes/__pycache__/` before committing.

---

## 5. Direct Script Execution & AST Purity Audit

- **`verify.py`** (`747` lines):
  - Independent AST scan: `fl=[] dv=[] fdv=[] fc=[] rnd=[]` (100% exact integer/Boolean).
  - Direct raw run (`OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python -u verify.py`): `exit 0`, Suites `0–4 PASS`, `ALL VERIFICATION SUITES PASS`; runtime **`2.35s` real** (`1.64s` user, `17.2 MB` peak memory footprint).
- **`notes/indep_check_check-3.py`** (`668` lines; executed after forming independent verdict, without reading `notes/check-check-3.md` or source):
  - Independent AST scan: `fl=[] dv=[] fdv=[] fc=[] rnd=[]` (100% exact integer/Boolean).
  - Direct raw run: `exit 0`, Suites `1–3 PASS`, `INDEP_CHECK_3_MULLER_1303_6424_PASS (280 ms)`; runtime **`0.36s` real** (`0.22s` user, `10.8 MB` peak memory footprint).

**Gate 3 Pass-1 Verdict:** FAIL (`B1` blocking base-independence defect on $\CloneL_1/\CloneL_2$ + `B2` Theorem 3 notation/size-bound polish + `N1–N4`).

---

## 6. Pass-2 Re-Audit Addendum (`2026-12-02T09:58Z`, `#2374`) — **PASS**

### 6.1 Verification of All Pass-1 Fixes (`B1`, `B2`, `N1–N4`)
1. **`B1` (`PROOF.md L12, L73–127`, `TARGET.md L21`, `verify.py L592–869`) — FIXED & VERIFIED:**
   - `PROOF.md L12` accurately separates $\mathbf{1} := p_W$ (exact on all teams including $\emptyset$) from $p_\emptyset$ (`True` on $\emptyset$, `False` on $T \neq \emptyset$), correcting the `mdlpost.tex` §2 atom-constant claim under $\otimes$.
   - **Case 1 (`L76–113`, $[B] \in \{\CloneL, \CloneL_0, \CloneL_3\}$):** Explicitly synthesizes exact $\mathbf{0} := h(p_W, \dots, p_W)$ using non-1-preserving $h \in B$, yielding exact single-occurrence $\oplus, \lNeg$ on all teams including $\emptyset$.
   - **Case 2 (`L114–126`, $[B] \in \{\CloneL_1, \CloneL_2\}$):** Fully implements the trailing-$\forall$-clause-selector $O(n+m)$ QBF reduction using pure 1-preserving $\oplus_0, \lNeg_0$, $D_{\mathrm{fail}} := \Box\lDep[\mathrm{tag}_1,\dots,\mathrm{tag}_m,\mathrm{hit}]$, positive atom $\mathrm{is\_L}$ ($U_{\mathrm{hasC}} := \lNeg_0(\mathrm{is\_L})$), and $\mathrm{Leaf} := D_{\mathrm{noE}} \oplus_0 (D^* \sqcap U_{\mathrm{hasC}})$ on strictly non-empty teams $S \neq \emptyset$.
   - **`verify.py` `Suite 2b` (`L592–869`):** Verifies `128/128` QBF instances across both pure `L1 = {iff}` (`64/64`) and pure `L2 = {x^y^z}` (`64/64`) with `check_1_preserving` asserting `(tt & 1) == 1` on every subformula!
2. **`B2` (`PROOF.md L135–141`, Theorem 3) — FIXED & VERIFIED:**
   - Replaced the colliding $\Box$ symbol with $\boxdot := \lNeg\Diamond\lNeg$ (`mdlpost.tex L176`), explicitly noted $\boxdot\alpha \not\equiv \Box\alpha$ on non-DC formulas, added $m_\ell \ge 1$ leaf padding, spelled out the exact `trap_r` witness $T' \in R\langle T_1 \rangle$ independent of the polarity of $\psi_A$, and proved $h_F = 5 L(F) - 3 = O(|F|)$, $|\psi_F| = O(|F|^2 + \sum_\ell |\varphi_\ell|)$, and $|W_F| = O(|F| \cdot \sum_\ell |\varphi_\ell|)$ via pairwise disjointness of left subtrees $A_v$ across ancestors $v$ with $\ell \in B_v$.
3. **`N1–N4` — FIXED & VERIFIED:**
   - `N1`: `PROOF.md L19` proves $\CloneN_2, \CloneN$ are the only clones $C$ with $[C \cup \{0, 1\}] = \CloneN$; `L30` types `1` as `T1` (matching `verify.py L153`).
   - `N2`: `PROOF.md L56` explicitly adds $p_j \in \pi(r_i^j) \setminus \pi(\overline{r}_i^j)$ for non-occurring $x_j$ (`mdl-mc.tex L835–837`).
   - `N3`: `PROOF.md L134` & `verify.py Suite 4` (`L1001–1013`) use the minimal 3-world witness $W = \{0, 1, 2\}$ and 4-element chain $\emptyset \subset \{0\} \subset \{0,1\} \subset \{0,1,2\} \mapsto [\mathtt{False, True, False, True}]$.
   - `N4`: `find targets/muller-1303.6424-mdl-splitjunction -name __pycache__` returned empty.

### 6.2 One-Token Pre-Promotion Typo Fix (Non-Blocking)
- **`PROOF.md L115`:** Reads `yields single-occurrence formulas \oplus_0 and \lNeg_0\chi \equiv \chi \oplus_0 p_\emptyset (e.g. \lNeg_0\chi := \chi \leftrightarrow p_\emptyset in \CloneL_1, or \chi \oplus p_\emptyset \oplus p_W in \CloneL_2)`. On non-empty $S$, $p_\emptyset = 0$, so `\chi \oplus_0 p_\emptyset` is the identity $\chi$; replace `\chi \oplus_0 p_\emptyset` by **`\chi \oplus_0 \mathbf{1}`** (i.e. `\chi \oplus_0 p_W`; note the adjacent parenthetical examples for $\CloneL_1, \CloneL_2$ and `verify.py L703–716` are already 100% correct!).
- *(Tiny companion polish in `TARGET.md L23`: `4-world structures` -> `3-world structures` to match `PROOF.md L134` & `verify.py Suite 4`.)*

### 6.3 Fresh Post-Edit AST Audit & Raw Script Execution (`2026-12-02T09:58Z`)
- **`verify.py`** (`1027` lines):
  - Independent AST scan: `fl=[] dv=[] fdv=[] fc=[] rnd=[]` (100% exact integer/Boolean).
  - Direct raw run (`PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python -u verify.py`): `exit 0`, Suites `0, 1, 2, 2b, 3, 4` all `PASS`, final line `ALL VERIFICATION SUITES PASS`; runtime **`3.05s` real** (`2.22s` user, `20.4 MB` peak memory footprint).
- **`notes/indep_check_check-3.py`** (`668` lines; unchanged from Pass-1, covering Theorems 1, 2 Case 1, and 3 while `verify.py` `Suite 2b` verifies Case 2 across both `L1` and `L2`):
  - Independent AST scan: `fl=[] dv=[] fdv=[] fc=[] rnd=[]` (100% exact integer/Boolean).
  - Direct raw run: `exit 0`, Suites `1–3 PASS`, `INDEP_CHECK_3_MULLER_1303_6424_PASS (283 ms)`; runtime **`0.36s` real** (`0.23s` user, `10.7 MB` peak memory footprint).

### 6.4 Disclosures for `RESULTS.md` Upon Publication
1. Mark as **`written proof, internally audited`** (not externally peer-reviewed).
2. Disclose exact resolution scope: **completely settles** the missing $\Box$-with-splitjunction classification (`mdlpost.tex L830`) across all five affine clones $[B \cup \{0, 1\}] = \CloneL$ ($\mathbf{PSPACE}$-complete, Theorem 2) and $[B \cup \{0, 1\}] = \CloneN$ ($\mathbf{P}^{\mathbf{NP}[1]}$-complete, Theorem 1); for the separate $\Diamond$-with-splitjunction $\CloneN$ open case (`L829`), proves $\mathbf{\Theta}_2^p$-hardness $\subseteq \mathbf{PSPACE}$ and non-(co)convexity (Theorem 3), explicitly leaving the $\mathbf{\Theta}_2^p \dots \mathbf{PSPACE}$ gap open.
3. Carry residual paywall disclosures: Springer *WoLLIC 2013* LNCS **8071** (`doi:10.1007/978-3-642-39992-3_21`) VoR PDF is paywalled (verified via open-access `arXiv:1303.6424v1` `mdlpost.tex`), and Müller's 2014 Cuvillier PhD monograph is paywalled (mitigated by Lück 2020 `Table 2.2`, HKMV `1609.06951`, KMSV `1410.6648`, and Meier et al. `arXiv:2603.05055`).

**Gate 3 Pass-2 Verdict: PASS (`0` blocking defects; apply 1-token pre-promotion typo fix `PROOF.md L115` `\chi \oplus_0 p_\emptyset` -> `\chi \oplus_0 \mathbf{1}` before pushing).**
