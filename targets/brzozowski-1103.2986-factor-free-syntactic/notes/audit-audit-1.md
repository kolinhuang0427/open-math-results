# Independent Blind Gate 3 Pro Audit (Pass-2) — `targets/brzozowski-1103.2986-factor-free-syntactic/`

- **Auditor:** `audit-1` (blind Pro Gate 3 Pass-2 audit per `#1471`, independent of Pass-1 auditor `audit-2`)
- **Pass-2 Verdict:** **PASS**
- **Primary Source Verified Directly:** Janusz A. Brzozowski, Baiyu Li, and Yuli Ye, *"Syntactic complexity of prefix-, suffix-, bifix-, and factor-free regular languages"*, `arXiv:1103.2986v2` (`tools/.arxiv_cache/eprint/1103.2986/BLY_arXiv_r.tex`, §6 `L938–1065`, Proposition 9 `prop:ff`, Proposition `prop:Uncard`, Proposition `prop:Ugen`, Theorem `thm:ffaut`, Conjecture 2 `con:ff` `L1045–1047`; *Theoretical Computer Science* **449** (2012), 37–53, `DOI:10.1016/j.tcs.2012.04.011`).
- **Audited Artifacts:**
  - `targets/brzozowski-1103.2986-factor-free-syntactic/TARGET.md`
  - `targets/brzozowski-1103.2986-factor-free-syntactic/PROOF.md`
  - `targets/brzozowski-1103.2986-factor-free-syntactic/verify.py`
  - `targets/brzozowski-1103.2986-factor-free-syntactic/notes/audit-audit-2.md` (Pass-1 report)
  - `targets/brzozowski-1103.2986-factor-free-syntactic/notes/scout-8-prior-art.md`
  - `targets/brzozowski-1103.2986-factor-free-syntactic/notes/check-check-2.md`

---

## 1. Verification of All Pass-1 Fixes (`notes/audit-audit-2.md` — ALL RESOLVED CLEANLY)

Verified every blocking defect and minor cleanup from `audit-2`'s Pass-1 report (`#1466`) directly against the revised `PROOF.md`:
1. **Pass-1 Defect 1 (`L115`, `L128`, Case `2.3`): VERIFIED FIXED.** `L115` now uses the valid colliding pair $\{p, f_1\}$ focused by $s$ to $f_2 \in Q_M$ ($ps = f_1 s = f_2$), and `L128` uses the exact preimage set $\{p, f_1\} = \{\hat{p}, f_1\}$ of $f_2$ outside $f_2$, giving $\hat{p} = p$.
2. **Pass-1 Defect 2 (`L113`, `L116`, `L126`, Cases `2.1` & `2.4.1`): VERIFIED FIXED.**
   - `L113` (`2.1`) witnesses $\{p, z\}$ via the cycle predecessor $z' \in Q_M$ ($z't = z, 0t = p$).
   - `L116` (`2.4.1`) witnesses $\{p, xt^{\ell-1}\}$ via $(xt^{\ell-2})t = xt^{\ell-1}$ ($\ell \ge 2$).
   - `L126` (`2.1`) replaces the false uniqueness statement with the sound claim: $r = \min\{\text{cycle states of } s\}$ and its unique cycle predecessor $z$ are determined directly from $s$, and $\{p, z\}$ is the unique colliding pair **containing $z$** (with the other vertex outside the cycle of $r$) focused by $s$ to $r$ (independently verified against `audit-2`'s counterexample $t = (5, 2, 1, 1, 3, 7, 7, 7) \in \mathcal{B}_{\mathrm{ff}}(8)$, where $t[3] = t[2] = 1$ blocks $\{2, 3\}$ from colliding). Also explicitly handles both $k = 0$ ($\mathrm{indeg}_s(p) = 0$) and $k \ge 1$ ($\mathrm{indeg}_s(p) = 1$).
3. **Pass-1 Defect 3 (`L123`, `L134–135`, Cases `2.5.1` & `2.5.2`): VERIFIED FIXED.** `L123` restricts Lemma 2 invocation to Cases `2.1`–`2.4.5`; `L134–135` prove external disjointness and internal injectivity for `2.5.1` and `2.5.2` directly from the unique cycle (every vertex of $\mathrm{indeg}_s = 1$) and unique fixed point $f \in Q_M$ ($\mathrm{indeg}_s(f) = 2$, preimages $\{p, f\}$), without invoking Lemma 2.
4. **Pass-1 Defect 4 (`L150–151`, Case `3.5` vs `2.4.3`): VERIFIED FIXED.** `L150` includes $\hat{x}$ in the excluded set $\{0, \hat{p}, \hat{x}, \hat{x}\hat{t}\}$, and `L151` explicitly proves $pt \neq \hat{x}$ (via $(pt)s = p \in Q_M$ vs $\hat{x}s \in \{n-2, n-1\}$) before concluding $(pt)\hat{t} = p$.
5. **Pass-1 Minor Notes (`L55`, `L117`, `L126/151/164/177`, `L131`): ALL VERIFIED FIXED.**
   - `L55` tightens Lemma 2 to $s \in \mathcal{U}_n^1$ (ensuring $(n-2)s = (n-1)s = n-1$).
   - `L126, L151, L164, L177` consistently use $|\{q \in Q_M \mid qt = p\}| = 0$ (by $\mathcal{B}_{\mathrm{bf}}(n)$ at $j=1$); grep confirms `0` occurrences of `indeg_t(p)` and `0` occurrences of `= xt = xt =` (`L117`) in `PROOF.md`.
   - `L131` spells out the full `2.4.3` vs `2.4.1` bridge cleanly.

---

## 2. Independent Line-by-Line Audit of Entire `PROOF.md` (ALL SOUND)

1. **Primary-Source Fidelity (`BLY_arXiv_r.tex` §6) & Prior-Art Novelty (`notes/scout-8-prior-art.md`):**
   - Exact verbatim match to Conjecture 2 (`con:ff`, `L1045–1047`), 0-indexed shift of $\mathcal{B}_{\mathrm{bf}}(n)$, $\mathcal{B}_{\mathrm{ff}}(n)$ (`L941`), Proposition 9 (`prop:ff`), $\mathcal{W}_{\mathrm{ff}}(n)$ (`L1007–1021`), `thm:ffaut` (`L1037–1043`), and $n = 2, 3, 4$ remarks (`L1002`).
   - Confirmed genuinely open across 2011–Nov 2026 (`scout-8-prior-art.md` and Brzozowski *JALC* 2018 `arXiv:1702.05024` explicitly confirming factor-free syntactic complexity remained open for $n \ge 7$).
2. **Lemmas 1–3 (`L44–76`) — SOUND:**
   - Lemma 1: Exact intersection $\mathcal{W}_{\mathrm{bf}}(n) \cap \mathcal{B}_{\mathrm{ff}}(n) = \mathcal{W}_{\mathrm{ff}}(n)$ and exhaustive Supercase 1/2/3 partition verified.
   - Lemma 2: Orbit Isolation Lemma verified for all $i, j \ge 0$ (forward invariance of $(Q \setminus \{0\}) \setminus \hat{C}$ under $s \in \mathcal{U}_n^1$ for both orbits and trees in $s$, and nesting/equality for orbits and trees of states mapped to $n-1$).
   - Lemma 3: Supercase 3 collapse ($qt^{k+2} = n-1 \implies$ zero cycles and zero fixed points in $Q_M$; exact $k=0$ properties of $x_0, z, y$ including $\mathrm{indeg}_t(x_0) = \mathrm{indeg}_t(y) = 0$ and $x_0 < y$) verified airtight.
3. **Section 3.1–3.2 (All 10 Supercase 2 Subcases `2.1`–`2.5.2`, `L83–136`) — SOUND:**
   - Verified well-definedness and exhaustiveness of all 10 subcases (including maximality of $\ell$ + smallest-$x$ tie-break in `2.4.2` forcing $y \in Q_M \setminus \{p, x, xt\}$, $\mathrm{indeg}_t(y) = 0$, $x < y$, and Case `2.5` unique fixed point $f$ with $|Q_M \setminus \{p, f\}| = n - 5 \ge 3$ for $n \ge 8$).
   - Verified every colliding-pair witness (`L113–121`), every external pairwise separation, and every internal injectivity proof (`L126–135`) — including `2.4.2` vs `2.1` ($w = t\hat{t}t$ giving $0w = xw = xt$), `2.4.1`/`2.4.4` unique-changed-vertex in-degree tie-break, `2.4.3` $xs \in \{n-2, n-1\}$ tie-break, `2.4.5` fixed point of $\mathrm{indeg}_s \ge 3$, and `2.5.1` vs `2.5.2` witness $w \in Q_M \setminus \{p, f\}$ outside a 2-cycle ($n \ge 8$).
   - Verified every $\mathrm{indeg}_t(\cdot)$ and $\mathrm{indeg}_s(\cdot)$ occurrence in `PROOF.md` is consistent with the `L26` definition over all $Q$.
4. **Section 3.3 (All 3 Supercase 3 Cases `3.5`, `3.2.2`, `3.2.3`, `L139–185`) — SOUND:**
   - Verified `3.5` disjointness from Supercase 1 (`ts \notin \mathcal{B}_{\mathrm{ff}}`), from `2.4.1`, `2.4.3` (fixed), `2.4.4`, and internal injectivity Steps 4a–4c ($w = t^i \tilde{t} t$ at `L156` and $\tilde{t}^{k+1} t$ at `L157`).
   - Verified `3.2.2` directed 3-cycle orientation $(x_0 \to z \to y \to x_0)$ against `2.1` and `2.4.2` ($\hat{x} \to \hat{y} \to \hat{x}\hat{t} \to \hat{x}$: both $\hat{y}=y$ and $\hat{y}=z$ subcases checked verbatim) and internal in-degree recovery.
   - Verified `3.2.3` unique 2-cycle $(x_0, z)$ against `2.1` and `2.3` and internal recovery.
5. **Section 3.4 (Theorem 2 Uniqueness for $n \ge 8$, `L188–199`) — SOUND:**
   - Verified both no-colliding-pair closure ($T \subseteq \mathcal{W}_{\mathrm{ff}}(n)$) and colliding-pair witness $s^* \in \mathcal{U}_n^1$ ($|Q_M| = n - 3 \ge 5$ for $n \ge 8$, $\mathrm{indeg}_{s^*}(p_2) = 3$, unique 2-cycle $(r_2, r_3)$ with $\mathrm{indeg}_{s^*} = 1$) excluding all of Supercases 1, 2, and 3.
6. **Section 4 (Base Cases $n = 5, 6, 7$ & `verify.py`, `L203–217`) — SOUND:**
   - Verified exact vertex-disjoint conflict-matching upper bound $|T| \le 1 + |N_1(u)| - |M(u)|$ and `in_bff` $n$-step horizon (`range(n)` suffices since $|Q \setminus \{0\}| = n - 1$).

---

## 3. Direct Re-Execution & AST Verification

- Executed `.venv/bin/python -u targets/brzozowski-1103.2986-factor-free-syntactic/verify.py` directly: **exited `0`, printed `PASS`** across Suites 1–4:
  - Suite 1: exact $(N_n, O_n)$ for $n = 5 \dots 12$ and $\langle \mathcal{H}_{\mathrm{ff}}(n) \rangle = \mathcal{W}_{\mathrm{ff}}(n)$ for $n = 5, 6$.
  - Suite 2: $n = 5$ (`21 < 25`), $n = 6$ (`125 < 150`), $n = 7$ (`1145 < 1361`) — Theorems 1 & 2 proved for $n = 5, 6, 7$.
  - Suite 3: exhaustive $n = 8$ (`33,888` elements, `unique_s = 16,968`, `Sup2 = 12,940`, `Sup3 = 3,980`, `bad_coexisting_pairs = 0`, `witness_checks = 20`).
  - Suite 4 + external AST check by `audit-1`: `floats: []`, `float_calls: []`, `divs: []`, `rands: []` (pure deterministic integer/`Fraction` arithmetic).
