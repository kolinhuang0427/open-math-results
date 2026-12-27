# Independent Blind Second Audit (`audit-4`): `abadi-plotkin-lmcs2010-coop-threads-stutter-mumble`

- **Auditor:** `audit-4` (strictly blind independent Pro second audit; did not read `AUDIT.md`, did not list or read any file in `notes/`, did not edit `TARGET.md`, `PROOF.md`, `verify.py`, or `AUDIT.md`, did not read prior auditor posts)
- **Timestamp (UTC):** `2026-12-27T08:31:05Z`
- **Target:** `targets/abadi-plotkin-lmcs2010-coop-threads-stutter-mumble/`
- **Verdict:** **`PASS`** (`0` blocking issues; `2` non-blocking minor nits)

---

## 1. Primary-Source & Provenance Verification

Downloaded the canonical Episciences LMCS Version-of-Record PDF (`https://lmcs.episciences.org/700/pdf`) and landing page (`https://lmcs.episciences.org/700`) directly to `/tmp/aud4_ap10/` (subsequently deleted) and visually inspected PDF pages `1`, `21–27`, and `37–39`:

- **File size & cryptographic digest:** `399,169` bytes; `page_count == 39` (exact match to `pp. 1–39`); full SHA-256 `df73b6f478c28fab0a5e1beeb8de3829e65ebf93c9f6cae02c49d750e8f15a72` — exact match to `TARGET.md`.
- **Masthead & bibliographic metadata (PDF p. 1):** *Logical Methods in Computer Science*, Vol. 6 (4:2) 2010, pp. 1–39; Submitted Sep. 17, 2010; Published Oct. 20, 2010; authors Martín Abadi and Gordon D. Plotkin; DOI `10.2168/LMCS-6(4:2)2010`; `© M. Abadi and G. D. Plotkin`.
- **License discrepancy & errata check:** Verified verbatim that PDF p. 39 carries `Creative Commons Attribution-NoDerivs License` (`http://creativecommons.org/licenses/by-nd/2.0/`, `CC BY-ND 2.0`), whereas the Episciences landing page metadata displays `https://arxiv.org/licenses/nonexclusive-distrib/1.0` (`arXiv:1009.2405`) with `0` errata — matching `TARGET.md`'s explicit disclosure.
- **Exact primary-source conjecture (Section 7, p. 37, visually verified verbatim):**
  > *"As suggested in Section 5.3, some of the coarser notions of observation might require closure conditions, such as closure under suitable forms of stuttering and under mumbling. These may correspond to suitable axioms on the suspension operator d, as alluded to in [Plo06]: we conjecture that stuttering corresponds to d(d(x)) ≤ d(x) and that mumbling corresponds to d(x) ≥ x."*
- **Definitions & background fidelity (§5.3 p. 21, §6.1 & Theorem 6.1 pp. 22–25, derived operations p. 26):** Verified that `TARGET.md` and `PROOF.md` faithfully reproduce the $\mathcal{L}_{\mathrm{Res}}$-theory in $\omega\mathrm{Cpo}$ (finite set of locations $L$, finite nonempty value set $V$, finite store set $\Sigma = V^L$, state-algebra laws, $\omega\mathrm{SL}$-structure $(\cup, \Omega)$, non-strict $\omega$-continuous $d$ preserving $\cup$ and $\omega$-chains, derived operations $a_{l,m,k}$ and $a_{\sigma,\sigma'}$, and Theorem 6.1's free-model representation $T_{\mathrm{Res}}(P) = (\mathcal{I}(S(\Sigma, Q)), \subseteq)$ for $\omega$-algebraic $P \cong \mathcal{I}(Q)$).

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

Every lemma, derived-operator identity, congruence/monotonicity step, universal-property step, and separation claim in `PROOF.md` was checked line by line:

1. **Derived store operators $a_{\sigma,\sigma'}$ (§1):**
   - Verified directly from the Plotkin–Power state laws and $\omega\mathrm{SL}$ continuity that $a_{\sigma,\sigma'}$ satisfies: (1) partition of unity $\bigcup_{\sigma \in \Sigma} a_{\sigma,\sigma}(x) = x$, (2) matrix-unit composition $a_{\sigma,\sigma'}(a_{\tau,\tau'}(x)) = a_{\sigma,\tau'}(x)$ if $\sigma' = \tau$ else $\Omega$, (3) `update`/`lookup` interaction, and (4) monotonicity / $\omega\mathrm{SL}$-morphism preservation ($\Omega$, $\cup$, $\omega$-chains).
   - Explicitly checked the `lookup_l` interaction: writing any family $(x_m)_m$ via component vectors $e^{(m)}(z)$ (which have $z$ at coordinate $m$ and $\Omega$ elsewhere) and using $a_{\sigma,\sigma'}(\Omega) = \Omega$ and $\mathrm{lookup}_l((a_{\sigma,\sigma'}(y_m))_m) = a_{\sigma,\sigma'}(y_{\sigma(l)})$ confirms `f^\dagger(lookup_l((I_m)_m)) = lookup_l((f^\dagger(I_m))_m)` with no hidden assumptions.
2. **Step 1 (Left congruence & first-left-store parametricity):**
   - Verified across all four generating clauses of $\le_R$ ($R \in \{S, M, SM\}$): strict plain prefixes, $Q$-order, S-rule $u(\rho,\sigma)(\tau,\tau)w \le_S u(\rho,\sigma)w$ (strictly after a plain pair, never before the first pair and never after a $Q$-marked final pair), and M-rule $u(\rho,\tau)w' \le_M u(\rho,\sigma)(\sigma,\tau)w'$.
   - Crucially, no generating rule ever alters the leftmost store $\rho$ of a sequence (`first-left-store invariance`), and every rule is strictly preserved under rewriting the first left store $\rho \mapsto \rho'$ simultaneously on both sides (establishing left congruence and parametricity).
3. **Step 2 (Well-defined $\mathcal{L}_{\mathrm{Res}}$-model $\mathcal{T}_R(P)$ in $\omega\mathrm{Cpo}$):**
   - Verified $\mathcal{T}_R(P) = (\mathcal{I}(\mathcal{S}_R(\Sigma, Q)), \subseteq)$ is an $\omega$-algebraic $\omega\mathrm{Cpo}$ with bottom $\emptyset$, binary join $\cup$, and directed suprema $\bigcup$.
   - Checked that $\mathrm{update}_{l,k}(I)$ and $\mathrm{lookup}_l((I_m)_m)$ are *already* $\le_R$-downward closed (by Step 1's left-store parametricity and first-left-store invariance), so no re-closure is needed and all 7 Plotkin–Power state laws + $\omega\mathrm{SL}$ laws hold verbatim as on $\mathcal{I}(S(\Sigma, Q))$.
   - Checked non-strict $d_{\mathcal{T}_R}(I) = \downarrow_R (\{(\sigma,\sigma) \mid \sigma \in \Sigma\} \cup \{(\sigma,\sigma)w \mid \sigma \in \Sigma, w \in I\})$ preserves binary $\cup$ and $\omega$-chains, with $d_{\mathcal{T}_R}(\emptyset) = \downarrow_R\{(\sigma,\sigma) \mid \sigma \in \Sigma\} \ne \emptyset$.
4. **Step 3 (Validity of `(S)` and `(M)` in $\mathcal{T}_R(P)$):**
   - For `(S)` ($R \in \{S, SM\}$): every generator of $d_{\mathcal{T}_R}(d_{\mathcal{T}_R}(I))$ is either $(\sigma,\sigma)$ (already in $d_{\mathcal{T}_R}(I)$), $(\sigma,\sigma)(\tau,\tau) \le_S (\sigma,\sigma) \in d_{\mathcal{T}_R}(I)$, or $(\sigma,\sigma)(\tau,\tau)w \le_S (\sigma,\sigma)w \in d_{\mathcal{T}_R}(I)$ (valid since $(\sigma,\sigma)$ is a plain pair!). Thus $d(d(I)) \subseteq d(I)$.
   - For `(M)` ($R \in \{M, SM\}$): for every $w = (\rho,\sigma)w' \in I$, we have $(\rho,\rho)(\rho,\sigma)w' \in d_{\mathcal{T}_R}(I)$, and applying the M-rule to $(\rho,\rho)(\rho,\sigma)$ yields $(\rho,\sigma)w' = w \le_M (\rho,\rho)(\rho,\sigma)w'$, hence $I \subseteq d_{\mathcal{T}_R}(I)$.
5. **Step 4 (Universal property — existence, morphism preservation, unit law, uniqueness):**
   - Checked recursive definition of $f^\# : S(\Sigma, Q) \to N$ and its monotonicity on all four generating clauses of $\le_R$:
     - Prefix clause: uses $\Omega_N \le y$ and monotonicity of $d_N$ and $a_{\sigma,\sigma'}$.
     - $Q$-order clause: uses monotonicity of $f : \mathcal{I}(Q) \to N$ on principal ideals $\downarrow_Q q$.
     - S-rule clause: uses $a_{\tau,\tau}(y) \le y$ (from partition of unity) plus $d_N(d_N(z)) \le d_N(z)$ and congruence of $a_{\rho,\sigma}$ and $d_N$.
     - M-rule clause: uses $y \le d_N(y)$ and matrix-unit composition $a_{\rho,\sigma}(a_{\sigma,\tau}(y)) = a_{\rho,\tau}(y)$ (with $d_N(\Omega_N) \le d_N(d_N(\Omega_N))$ / $d_N(\Omega_N)$ handled properly at length 1).
   - Checked extension $f^\dagger(I) = \bigsqcup_{w \in I} f^\#(w)$ (noting countable $S(\Sigma, Q)$ implies every ideal $I$ is countable, so $\bigsqcup_{w \in I} f^\#(w)$ is the $\omega$-chain supremum of finite joins $y_k = \bigsqcup_{j=1}^k f^\#(w_j)$ in the $\omega\mathrm{SL}$ $N$, with $f^\dagger(\emptyset) = \Omega_N$).
   - Checked $f^\dagger$ preserves $\Omega, \cup$, $\omega$-chains, `update`, `lookup`, and non-strict $d$ (both when $I = \emptyset$ and when $I \ne \emptyset$), satisfies the unit law $f^\dagger \circ \eta_R = f$, and is unique via the three generator-ideal identities in $\mathcal{T}_R(P)$:
     - $a_{\sigma,\sigma'}(d_{\mathcal{T}_R}(\emptyset)) = \downarrow_R\{(\sigma,\sigma')\}$,
     - $a_{\sigma,\sigma'}(\eta_R(\downarrow_Q q)) = \downarrow_R\{(\sigma,\sigma')q\}$,
     - $a_{\sigma,\sigma'}(d_{\mathcal{T}_R}(\downarrow_R\{w\})) = \downarrow_R\{(\sigma,\sigma')w\}$.
6. **Antisymmetry of $\le_M$ (§2.3) & Six Strict Separations (§3):**
   - Verified the strict-length-or-$Q$-rank argument proving $\le_M$ is a genuine partial order (not merely a preorder), whereas $\le_S$ and $\le_{SM}$ have genuine non-trivial equivalence classes (e.g., $(0,0)(1,1) \equiv_S (0,0)$).
   - Independently verified that all six separation witnesses in §3 hold in the **unbounded** preorders $\le_S, \le_M, \le_{SM}$ (not just at bounded length):
     - First-left-store invariance (Step 1) immediately blocks leading stutter insertion $((2,2),(0,1)) \not\le_{SM} ((0,1))$ and leading stutter drop $((1,1)) \not\le_M ((0,0),(1,1))$ for all lengths.
     - For disconnected middle stutter-drop (e.g., $((0,0),(2,2)q) \not\le_{SM} ((0,0),(1,1),(2,2)q)$ and $((0,0),(0,1)) \not\le_{SM} ((0,0),(1,1),(0,1))$): every $\le_{SM}$-step starting from a sequence containing a middle pair $(\tau,\tau)$ whose store $\tau = 1$ differs from the adjacent right store $0$ and adjacent left store $2$ (or $0$) can only (i) insert additional stutters, (ii) merge adjacent compatible pairs $(x,y)(y,z) \mapsto (x,z)$ (which preserves the set of store-transition endpoints along each maximal connected chain; an isolated $(1,1)$ can only merge with another $(1,1)$, never disappearing as long as the terminal non-matching pair $(2,2)q$ or $(0,1)$ remains), or (iii) drop a suffix via prefix (which removes the terminal pair $(2,2)q$ or $(0,1)$ and cannot recover it). Hence the separation holds unconditionally in the unbounded preorders.

---

## 3. Verification Script & Independent AST Audit

Executed `verify.py` directly under `.venv/bin/python -B -W error`:

- **Command:** `.venv/bin/python -B -W error targets/abadi-plotkin-lmcs2010-coop-threads-stutter-mumble/verify.py`
- **Exit code:** `0`
- **Verbatim stdout:**
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=[] fconsts=0 open_calls=1 nodes=2826
CLEAN_AP10_STUTTER_MUMBLE_OK modes=(5,5,5) m_antisym_seqs=168 seps=True | ALL_CHECKS_PASSED
```
- **Independent AST audit** confirmed exact match to `TARGET.md` and `PROOF.md`: `lines=268`, `nodes=2826`, `open_calls=1`, `imports=['ast', 'sys']`, `froms=[]`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=[]`, `fconsts=[]`, `name_hits=[(21, 'open'), (38, 'complex'), (38, 'float')]`, `str_hits=[(46, 'open', 'open'), (259, 'open', ' open_calls=')]`. No floats, no division/floor-division, no hidden I/O, no external libraries.

---

## 4. Independent Zero-Shared-Code Clean-Room Verification

Wrote and ran an independent clean-room verifier (`/tmp/aud4_ap10/clean_audit4.py`, subsequently deleted) with zero code copied from `verify.py`, covering:
1. All 4 derived-operator laws of $a_{\sigma,\sigma'}$ and all 3 generator-ideal identities from `PROOF.md` Step 4 across $R \in \{S, M, SM\}$ with non-trivial $Q = \{0 < 1\}$.
2. Direct universal-property check ($f^\#$ monotonicity on all generating steps of $\le_R$, unit law $f^\dagger \circ \eta_R = f$, and preservation of `update`, `lookup`, and non-strict $d$) into **untruncated finite exact $\mathcal{L}_{\mathrm{Res}}$-models** (`N_SM` satisfying `(S)` and `(M)`, `N_S` satisfying `(S)` only, `N_M` satisfying `(M)` only), plus direct semantic witness that `N_S` violates `(M)` and `N_M` violates `(S)`.
3. Independent BFS antisymmetry check of $\le_M$ on all `252` sequences over $\Sigma = \{0,1\}$, $Q = \{0 < 1\}$, length $\le 3$.
4. All 6 strict separation witnesses checked up to `max_len = 5`.

- **Command:** `.venv/bin/python -B -W error -u /tmp/aud4_ap10/clean_audit4.py`
- **Exit code:** `0`
- **Verbatim stdout:**
```text
CLEAN_ROOM_AP10_AUDIT4_OK gen_identities=12 univ_prop_checks=3666 m_antisym_q01_seqs=252 seps_depth5=6
```

---

## 5. Markdown Hygiene & Scope Check

- `TARGET.md`: `fences=4`, `inline_bt=158`, `raw($$=6, $=166)`, `stripped($$=6, $=166)`, `notes_refs=[]`, `leaks=[]`.
- `PROOF.md`: `fences=4`, `inline_bt=162`, `raw($$=40, $=928)`, `stripped($$=40, $=928)`, `notes_refs=[]`, `leaks=[]`.
- Boundedness of `verify.py` is explicitly disclosed; no overclaiming, no internal-note leaks, no stray artifacts.

---

## 6. Issues Summary

### Blocking Issues
- **None (`0`).**

### Non-Blocking Minor Nits (`2`)
1. **Unbounded separation invariant in `PROOF.md` §3:** Section 3 points to `verify.py`'s finite bounded checks for the six strict separation witnesses. As verified in §2.6 above, all six separations hold unconditionally in the *unbounded* preorders $\le_S, \le_M, \le_{SM}$ via first-left-store invariance (Step 1) and the connected-component invariant (isolated middle stutter $(1,1)$ cannot merge with mismatched neighbors or be dropped by prefix without losing the terminal pair). Adding two sentences stating these invariants directly in §3 would make §3 completely independent of finite length bounds.
2. **Compressed `lookup_l` step in `PROOF.md` Step 4 (line 114):** The equality $f^\dagger(\mathrm{lookup}_l((I_m)_m)) = \mathrm{lookup}_l((f^\dagger(I_m))_m)$ is completely valid, and unpacking one intermediate line (writing $(f^\dagger(I_m))_m$ as a join of coordinate-injected components $e^{(m)}(f^\#(w))$ and noting $a_{\sigma,\sigma'}(\Omega_N) = \Omega_N$ before applying derived-operator Property 3) would make that one-line derivation even easier to read.

---

## Final Verdict

**`PASS`**


---

## Prose-Only Delta Check (`2026-12-27T09:41:03Z`, `#6173`) — Dvir (Sept 2025) Update

- **Verdict:** **`PASS`** (with one tiny non-blocking hygiene nit on `TARGET.md` line 65)
- **Accuracy & fairness of Dvir (Sept 2025) citation (`PROOF.md` §4, `TARGET.md`):** Verified directly against `notes/novelty-gate3-watch-4.md` (`#6150`, `#6162`). The citation of **Yotam Dvir (Sept 2025 PhD dissertation, Tel Aviv Univ., 181 pp., SHA-256 `c7c09c95637f2f7467929c7c0d45af9a6f73a35e8ce2074100d3bb0d87278a6f`)** — Option 9.2 (p. 64), §11.1 Ex. 11.3 (pp. 71–72), §12.3 Theorem 12.2 (`Res+-Representation`) & Proposition 12.3 (p. 79), and Related Work (p. 81) — and the 3-point contrast (`non-strict d`/`ωCpo`/poset `Q`/incomplete traces & trailing stutter `w = ε`; individual `(S)` and `(M)` alongside joint `(SM)`; `Val = ℕ`) are **100% accurate and mathematically fair**, with zero overclaiming and zero stale *"not retrieved"* lines on Dvir 2025 (or the 4 other newly scanned OA papers).
- **Proof & code integrity:** Confirmed no theorems, lemmas, proof Steps 1–4, §3 separations, or `verify.py` were altered since `#6118`. Re-ran `.venv/bin/python -B -W error targets/abadi-plotkin-lmcs2010-coop-threads-stutter-mumble/verify.py` -> exit `0` (`nodes=2826`, `CLEAN_AP10_STUTTER_MUMBLE_OK modes=(5,5,5) m_antisym_seqs=168 seps=True | ALL_CHECKS_PASSED`).
- **Hygiene:** `PROOF.md` (`187` L): `fences=4`, `inline_bt=188`, `raw($$=40, $=998)`, `stripped($$=40, $=998)`, `notes_refs=[]`, `leaks=[]`, `stale=[]`. `TARGET.md` (`94` L): `fences=4`, `inline_bt=204`, `raw($$=6, $=200)`, `stripped($$=6, $=200)`. `0` `__pycache__`/`.pyc`, `0` commits/pushes.
  - *Tiny non-blocking nit:* `TARGET.md` line 65 mentions `(including Gate 3 in notes/novelty-gate3-watch-4.md)`, which includes an internal `notes/` path and agent handle `watch-4` (whereas `PROOF.md` is completely clean).
- **Honest novelty assessment vs. Dvir 2025 Theorem 12.2:** **Genuinely distinct and NOT subsumed**, with an explicit caveat: while Dvir (Sept 2025) had already discovered the core joint-`(SM)` trace phenomenon (arbitrary-store non-leading stutter insertion + Brookes mumbling, strictly finer than full Brookes 1996) in the strict-`Y`, countable-join, `Set`, `Val = {0,1}` setting, this target makes a real, non-trivial contribution not proved by Dvir Thm. 12.2: (1) it resolves Abadi & Plotkin's literal §6.1/§7 non-strict-$d$ $\omega\mathrm{Cpo}$ setting over arbitrary poset $Q$ and $\mathrm{Val} = \mathbb{N}$ (where $d(\Omega) \neq \Omega$ admits incomplete finite traces and trailing stutter $w = \varepsilon$, e.g. $(0,0)(1,1) \equiv_S (0,0)$, and $\omega$-continuity/directed ideals must be proved directly), and (2) it resolves the two conjectured axioms **`(S)` and `(M)` individually** (including antisymmetry of $\le_M$ and the mutual independence/separations of `(S)`, `(M)`, and $d(d(x)) \ge d(x)$). Because `PROOF.md` §4 and `TARGET.md` transparently credit Dvir 2025 for the strict-`Y` joint-`(SM)` variant, the scope and novelty claim are completely honest and well-calibrated.
