# Gate 3 Blind Pro Adversarial Audit (`audit-1`) — `targets/bauland-0805.0498-ltl-fx-pspace/`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next)
- **Date:** `2026-11-30`
- **Target:** `targets/bauland-0805.0498-ltl-fx-pspace/` (18-year-old open problems from Bauland–Mundhenk–Schneider–Schnoor–Schnoor–Vollmer, `arXiv:0805.0498v1` / *ACM TOCL* **12**(2), Article 13, 2011)
- **Verdict:** **PASS** (`0` blocking defects; `3` minor non-blocking polish nits + `1` paywalled VoR disclosure to carry into `RESULTS.md`)

---

## 1. Blind Audit Methodology

I read the primary source (`tools/.arxiv_cache/eprint/0805.0498/ltl_modelchecking.tex`), `TARGET.md`, `PROOF.md`, `verify.py`, `notes/watch-3-prior-art.md`, and `notes/novelty-gate2-watch-6.md` and completed a full line-by-line adversarial proof audit **before** reading `notes/check-check-3.md` and `notes/indep_check_check-3.py`. Afterward, I read both `check-3` artifacts, executed both `verify.py` and `notes/indep_check_check-3.py` directly, ran an independent external AST purity audit on both scripts, and ran extra adversarial Hintikka edge-case tests (`C2` self-loop-free cycle at $k = 0$ eventualities and `C3` `U`/`S` transitions).

---

## 2. Primary-Source & Prior-Art Verification (`ltl_modelchecking.tex`)

Checked verbatim against `tools/.arxiv_cache/eprint/0805.0498/ltl_modelchecking.tex`:

- **Section numbering:** Section 1 (`L66`, Introduction), Section 2 (`L242`, Preliminaries — contains `L464–472`), Section 5 (`L1898`, `\label{sec:concl}`, Conclusion and open problems). Matches `TARGET.md` `L3` (`Section 1`, Table `tab:overview` `L159–170`, `Section 2` `L464–473`, `Section sec:concl` = Section 5 `L1906–1921`).
- **Model & semantics (`L260–312`):** Finite total Kripke structures $K = (W, R, \eta)$ with existential path semantics $\mathrm{MC}(T, B)$ ("does there exist an infinite path $p$ starting at $a$ with $(p, K), 0 \models \varphi$?"), temporal operators $T \subseteq \{\F, \G, \X, \U, \S\}$ including non-strict $\F, \G, \U, \S$ (`L288–298`, with $\S$ at $i = 0$ reducing to $\varphi_2$), and `Lemma \ref{lemma:const}` (`L353–367`: $\mathrm{MC}(T, B \cup \{0, 1\}) \le_m^{\log} \mathrm{MC}(T, B)$ for every $T$ and every finite $B$). **Exact match.**
- **Open problems settled:**
  1. Explicit open upper bound (`L464–472`): whether $\mathrm{MC}(T, B) \in \mathrm{PSPACE}$ for every finite set $B$ of Boolean functions (specifically highlighting $B = \{\oplus\}$ and $\mathrm{MC}(\{\F, \X\}, B) \in \mathrm{PSPACE}$).
  2. Blank `\cL` cells in Table 1 (`L167–169`) and Section 1 / Section 5 (`L112–113`, `L1906–1907`, `L1920–1921`) for `{\F,\X}`, `{\G,\X}`, `{\F,\G,\X}` across all five affine clones $\cL_2 \subseteq [B] \subseteq \cL$.
- **Prior-art & scope alignment:** `notes/watch-3-prior-art.md` and `notes/novelty-gate2-watch-6.md` confirm both problems remained explicitly open through March 2026 (`arXiv:2512.17378v1` `L126`, `arXiv:2603.05055v1` `L2316–2320`) and cleanly complement `targets/bauland-0805.0498-ltl-mc-affine/` (which handles `NP`-completeness of `{\F}, {\G}, {\F,\G}` without `\X`).

---

## 3. Line-by-Line Mathematical Audit (`PROOF.md`, `L1–156`)

### Theorem 1 (`PROOF.md` `L13–55`): $\mathrm{MC}(T, B) \in \mathrm{PSPACE}$ for every finite $B$ and $T \subseteq \{\F, \G, \X, \U, \S\}$

- **Hintikka conditions `(V0)`–`(V3)` (`L21–38`) & Claim 1 (`L40–48`):**
  - `(V0)` correctly handles $q_0 = a$, $v_{0, \varphi} = 1$, and the $t = 0$ boundary $v_{0, \theta_1 \S \theta_2} = v_{0, \theta_2}$ matching `L297–298`.
  - `(V1)` evaluates arbitrary finite $g \in B$ directly in $O(1)$ space via its fixed truth table, completely bypassing syntactic expansion into $\{\wedge, \vee, \neg\}$ (which caused the exponential blowup obstruction in `L464–472`).
  - `(V2)` and `(V3)` exactly capture $\X, \F, \G, \U, \S$. Checked both directions of Claim 1 across all operators — **airtight**.
- **Claim 2 (`L50–55`, Periodic Hintikka witness & `NPSPACE = PSPACE`):**
  - **$(\Leftarrow)$ active-at-$P$ sufficiency check:** Verified adversarially that checking witness fulfillment only for eventualities *active at $(q_P, v_P)$* suffices for every eventuality that fails to stabilize on the loop. Indeed, if e.g. $v_{P, \F\psi} = 0$ yet $v_{s, \F\psi} = 1$ for some $s \in (P, P+C-1]$, then because $v_{P+C, \F\psi} = v_{P, \F\psi} = 0$, there must be a last $u \in [s, P+C-1]$ with $v_{u, \F\psi} = 1$ and $v_{u+1, \F\psi} = 0$, forcing $v_{u, \psi} = 1$ by `(V2)`. Identical transition-forcing holds for $\G\psi$ (`0 -> 1` drop forces $v_{u,\psi} = 0$) and $\psi_1 \U \psi_2$ (`1 -> 0` drop forces $v_{u, \psi_2} = 1$).
  - **$(\Rightarrow)$ bounds check (including $k = 0$ active eventualities / loop-free $K$):** Unlike the `max(1, k|W|)` pitfall, here $P \le |W|2^m$ and $1 \le C \le (m+1)|W|2^m$. Shortcutting repeated `(q, v)` pairs in $[0, t_1]$ preserves `(V0)` (even if $(q_0, v_0)$ repeats, the remaining initial pair equals $(q_0, v_0)$) and `(V1)`–`(V2)` with $P \le |W|2^m - 1 < |W|2^m$. Shortcutting between consecutive first-witness visits in $[t_1, t_2]$ (keeping at least one step $t_1 \to t_1 + 1$ when $v^*$ has $0$ active eventualities or a single witness at $t_1$) gives $1 \le C \le (m+1)|W|2^m \ge |W|2^m \ge |W|$, which holds even on cycle-only structures like $C_2$ with $0$ active eventualities.
  - **Space bound:** Storing current/next `(q, v)`, `(q^*, v^*)`, an $m$-bit fulfillment mask, and counters up to $(m+1)|W|2^m$ uses $O(\log |W| + m) = O(\log |W| + |\varphi|)$ space; Savitch's Theorem yields $\mathrm{MC}(T, B) \in \mathrm{PSPACE}$. **Airtight.**

### Theorem 2 (`PROOF.md` `L59–156`): $\mathrm{PSPACE}$-completeness of `{\F,\X}`, `{\G,\X}`, `{\F,\G,\X}` for $\cL_2 \subseteq [B] \subseteq \cL$

- **Step 1 — Lemma 1 (`L63–69`):**
  - Verified that the five affine clones containing $\cL_2$ are precisely $\cL_2 = [\{x \oplus y \oplus z\}]$, $\cL_0 = [\{\oplus\}]$, $\cL_1 = [\{\equiv\}]$, $\cL_3 = [\{x \oplus y \oplus z \oplus 1\}]$, and $\cL = [\{\oplus, 1\}]$, and for each of them $B' := B \cup \{0, 1\}$ satisfies $[B'] = \cL$.
  - Since every $B'$-formula computes an affine function $c_0 \oplus \bigoplus_{i \in S} x_i$ over $\mathbb{F}_2$, any expression for $x \oplus y$ has odd parity of occurrences of both $x$ and $y$, so some subformula $g \in B'$ depends on $\ge 2$ arguments; substituting constants $0, 1 \in B'$ into the remaining arguments yields $x \oplus y$ or $x \oplus y \oplus 1$ with **exactly one** occurrence of $x$ and $y$. Likewise, some $h \in B'$ is non-monotone (or $1 \in B'$ with `xor`) yielding $\mathrm{not}_{B'}(z) = z \oplus 1$ with **exactly one** occurrence of $z$. **Airtight.**
- **Step 2 — Deterministic logspace reduction $\mathrm{LBA\text{-}ACC} \le_m^{\log} \mathrm{MC}(\{\F, \X\}, \{\oplus, 1\})$ (`L71–150`):**
  - **Kripke structure $K(M, x)$ (`L73–101`):** Deterministic TM $M$ with $N = \max(2, s(|x|))$ tape cells, injective binary encoding $\mathrm{enc}: \mathrm{CellVal} \to \{0,1\}^B$ ($B = \lceil \log_2 |\mathrm{CellVal}| \rceil = O(1)$). Total transition relation $R$ verified across all state groups (`pref` $0..2B+1$, $N$-step all-zero `buf` $0..N-1$, $N$-step initial tape `init` $0..N-1$, sliding-window `CELL(j, L, C, R, mode, seen_acc)` blocks with `mode \in {RUN, HALT}`, and self-looping `acc_sink`/`rej_sink`). State count is $O(B + N) = O(N)$, deterministic logspace constructible.
  - **Key Buffer Property (`L103–108`):** Because `pref` and `buf` carry zero `c_r`/`d_r` labels and `buf` has length $N$, for every $t \in [0, t_{\mathrm{start}}-1]$ ($t_{\mathrm{start}} = 2B + 2 + N$) we have $t + N < t_{\mathrm{start}} + N$, so $\alpha_r(t) = c_r(t) \oplus d_r(t+N) = 0 \oplus 0 = 0$ and $\mathrm{acc\_done}(t) = 0$. Crucially, `enc` is injective even if $0^B \in \mathrm{im}(\mathrm{enc})$ because `HALT` transitions only to sinks (which carry zero `c_r`/`d_r`/`acc_done`), and for $c \ge 1$ the `CELL` block matches `c_r` against `d_r` of $C_{c-1}$ (which is unique by injectivity of `enc`). Checked $N = 2$ boundary (`j=0` uses `L = \bot`, `j=1` uses `R = \bot`): works cleanly.
  - **Claim 3 — Exact step-function profiles (`L115–129`):** Verified every timestamp $t_r = 2r + 2$, $t'_r = 2r + 1$, $t_{\mathrm{acc}} = 2B + 1$ in `pref` (`0..2B+1`):
    - $G_r = \F(m_r \oplus \alpha_r)$ has $G_r(t) = 1$ for $t \in [0, t_r]$ when $V_r = 0$, and $G_r(t) = 1$ for $t \in [0, t_r]$ if $V_r = 0$ vs $0$? Wait — double-check carefully!
      - If $V_r = 0$: $\alpha_r \equiv 0$ everywhere, so $m_r \oplus \alpha_r = \mathbf{1}_{\{t_r\}}$, hence $G_r = \F(m_r \oplus \alpha_r) = \mathbf{1}_{[0, t_r]}$.
      - If $V_r = 1$: $\alpha_r(t^*) = 1$ at some $t^* \ge t_{\mathrm{start}} > t_r$ (where $m_r(t^*) = 0$), so $m_r \oplus \alpha_r = 1$ at $t^*$, hence $G_r(t) = 1$ for all $t \le t^*$ — in particular $G_r(t) = 1$ on $[0, t_r]$? Wait: NO, look at `L118`! `G_r := F(m_r \oplus \alpha_r) \oplus F(\alpha_r)`!
      - Let's re-verify `G_r := F(m_r \oplus \alpha_r) \oplus F(\alpha_r)` (`L118`):
        - If $V_r = 0$: $\alpha_r \equiv 0$, so $\F(\alpha_r) \equiv 0$ and $\F(m_r \oplus \alpha_r) = \mathbf{1}_{[0, t_r]}$, giving $G_r = \mathbf{1}_{[0, t_r]}$.
        - If $V_r = 1$: $\exists t^* \ge t_{\mathrm{start}} > t_r$ with $\alpha_r(t^*) = 1$ and $m_r(t^*) = 0$; on $[0, t_{\mathrm{start}}-1]$ both $\F(m_r \oplus \alpha_r)$ and $\F(\alpha_r)$ are identically $1$, so their XOR is $0$; on $[t_{\mathrm{start}}, \infty)$ $m_r \equiv 0$ so $m_r \oplus \alpha_r = \alpha_r$ pointwise, hence $\F(m_r \oplus \alpha_r) = \F(\alpha_r)$ pointwise, giving $G_r \equiv 0$ everywhere!
        - Therefore $G_r(t) = (1 \oplus V_r)\mathbf{1}_{[0, t_r]}(t)$ for **ALL** $t \ge 0$!
      - Then `E_r := F(m'_r \oplus G_r) \oplus G_r` (`L119`):
        - If $V_r = 0$: $G_r = \mathbf{1}_{[0, t_r]}$ with $t_r = t'_r + 1$; at $t = t_r$, $m'_r(t_r) = 0$ and $G_r(t_r) = 1$, so $m'_r \oplus G_r = 1$ at $t_r$ and $0$ for $t > t_r$, hence $\F(m'_r \oplus G_r) = \mathbf{1}_{[0, t_r]} = G_r$, giving $E_r \equiv 0$ everywhere!
        - If $V_r = 1$: $G_r \equiv 0$, so $E_r = \F(m'_r) = \mathbf{1}_{[0, t'_r]}$!
        - Therefore $E_r(t) = V_r \mathbf{1}_{[0, t'_r]}(t)$ for **ALL** $t \ge 0$!
      - And `G_acc := F(m_acc \oplus acc_done) \oplus F(acc_done)` (`L120`): identical proof gives $G_{\mathrm{acc}}(t) = (1 \oplus V_{\mathrm{acc}})\mathbf{1}_{[0, t_{\mathrm{acc}}]}(t)$ for **ALL** $t \ge 0$!
      - **EXACT & AIRTIGHT.**
  - **Claim 4 — Staircase conjunction (`L131–145`):**
    - $Z_B := G_{\mathrm{acc}} = (1 \oplus V_{\mathrm{acc}})\mathbf{1}_{[0, 2B+1]}$, and $Z_r := E_r \oplus \F(Z_{r+1})$ for $r = B-1, \dots, 0$, with $\Phi_{M, x} := u_{\mathrm{top}} \oplus \F(Z_0)$.
    - Since $t'_r = 2r + 1$ strictly increases with $r$ ($1 < 3 < \dots < 2B-1 < 2B+1 = t_{\mathrm{acc}}$):
      - If $V_0 = \dots = V_{B-1} = 0$ and $V_{\mathrm{acc}} = 1$, then $E_r \equiv 0$ and $Z_B \equiv 0$, so by backward induction $Z_r \equiv 0$ for all $r$, giving $\F(Z_0)(0) = 0$ and $\Phi_{M, x}(0) = u_{\mathrm{top}}(0) \oplus 0 = 1$.
      - Otherwise, let $k \in \{0, \dots, B\}$ be the **largest** index where $E_k \not\equiv 0$ (for $k < B$) or $Z_B \not\equiv 0$ (for $k = B$). Then $Z_j \equiv 0$ for $j > k$, and $Z_k = \mathbf{1}_{[0, 2k+1]}$. Backward induction from $r = k-1$ down to $0$: at each step $\F(Z_{r+1}) = \mathbf{1}_{[0, 2k+1]}$ (since $2k + 1 > 2r + 1 = t'_r$ and $E_r(t) = 0$ for $t > t'_r$, $Z_r(2k+1) = 0 \oplus 1 = 1$ while $Z_r(t) = 0$ for $t > 2k+1$!), so $\F(Z_r) = \mathbf{1}_{[0, 2k+1]}$ for all $r \le k$! Thus $\F(Z_0)(0) = 1$ and $\Phi_{M, x}(0) = 1 \oplus 1 = 0$!
    - **Completeness, soundness, and deterministic logspace computability (`L147–150`):** Exact. Formula size is $O(B \cdot N) = O(N)$ (each $\X^N$ chain has length $N$, used $O(B)$ times with no duplication across the staircase). **Airtight.**
- **Step 3 — Lifting to all $T \in \{\{\F,\X\}, \{\G,\X\}, \{\F,\G,\X\}\}$ and all $\cL_2 \subseteq [B] \subseteq \cL$ (`L152–156`):**
  - Because Lemma 1 gives single-occurrence $\mathrm{xor}_{B'}(x, y)$ and $\mathrm{not}_{B'}(z)$ of constant $O_B(1)$ size, recursively substituting every $\oplus$ and (for $\{\G,\X\}$) every $\F\psi \mapsto \mathrm{not}_{B'}(\G(\mathrm{not}_{B'}(\psi)))$ multiplies formula size by at most $O_B(1)$ and is computable in deterministic logspace (tree-walk / stack of bounded depth $O(B)$ — actually recursion depth of $\Phi_{M, x}$ is $O(B + N)$, wait: is a recursive AST rewrite of $\X^N d_r$ computable in deterministic logspace? YES! Because $\Phi_{M, x}$ is built directly in streaming logspace as a fixed $O(B)$-depth template with $B$ linear $\X^N$ chains — each node in the fixed template expands locally to $O_B(1)$ tokens without needing a stack of depth $N$!).
  - Applying `Lemma \ref{lemma:const}` (`L353–367`) lifts $\mathrm{MC}(T, B') \le_m^{\log} \mathrm{MC}(T, B)$ in deterministic logspace. **Airtight.**

---

## 4. Independent Execution & AST Verification

Executed both verification scripts directly with `.venv/bin/python -u -B`:

1. **`targets/bauland-0805.0498-ltl-fx-pspace/verify.py` (`1091` lines):**
   - `exit 0`, output:
     - `Suite 0 PASS (AST clean: zero floats, zero '/', zero random).`
     - `Suite 1 PASS (all 5 affine clones + single-occurrence + lemma:const + {G,X}).`
     - `Suite 2A PASS (11 palindrome inputs + compiled L2/L3/{G,X} ASTs + 3 adversarial corruptions).`
     - `Suite 2B PASS (full K(M, x) totality + unbounded window-graph reachability across all 4 binary inputs).`
     - `Suite 3 PASS (Hintikka PSPACE algorithm verified on {F,G,X,U,S} + {xor3, MAJ3, x^(y&z)} + isolator).`
     - `PASS`
   - Independent external AST audit: `floats=[]`, `truedivs=[]`, `floordivs=[490, 492, 694, 696]` (exact integer `(t-1)//2`, `(t-2)//2` indexing only), `float_calls=[]`, `rands=[]`.
2. **`targets/bauland-0805.0498-ltl-fx-pspace/notes/indep_check_check-3.py` (`721` lines):**
   - `exit 0`, output:
     - `[Suite 0] AST audit PASS (floats=[], divs=[], imports=['import ast', 'from collections import deque', 'from itertools import product', 'from pathlib import Path'])`
     - `[Suite 1] Lemma 1 single-occurrence xor/not compiler across {L2, L0, L1, L3, L_dummy4} PASS`
     - `[Suite 2] Theorem 2 full K(M, x) totality, {F,X,xor} & lifted {G,X,L3} sound+complete PASS`
     - `[Suite 3] Independent Theorem 1 Hintikka-lasso solver on {F, G, X, U, S} & {maj3, xnor2} PASS`
     - `ALL INDEP_CHECK_3 SUITES PASS`
   - Independent external AST audit: `floats=[]`, `truedivs=[]`, `floordivs=[]`, `float_calls=[]`, `rands=[]`.
3. **Adversarial extra edge-case test (`audit-1`):** Directly tested `verify.solve_mc_hintikka` on self-loop-free cycles $C_2$ ($k = 0$ eventualities: `x`, `F(x)`, `G(x)`, `x S y`) and $C_3$ (`p U q`, `X(q S p)`, `X(X(q S p))`): `ADVERSARIAL C2/C3 HINTIKKA EDGE CASES PASS` (`exit 0`).

---

## 5. Non-Blocking Polish Nits & Disclosures

Zero blocking defects. Three minor polish nits (safe for `clerk` to tidy before commit) and one mandatory catalog disclosure:

1. **Spurious DBLP DOI note (`TARGET.md` `L3`):** Remove the parenthetical `(note arXiv:2603.05055v1 also records DBLP 10.1145/1929954.1929955)` (and `"1929954"` reference), since `watch-3` confirmed `10.1145/1929954.1929955` resolves in Crossref to an unrelated Nielson–Nanz–Nielson article; the sole authentic *ACM TOCL* **12**(2) (2011) VoR DOI for Bauland et al. is `10.1145/1877714.1877719`.
2. **Cosmetic draft parenthetical (`PROOF.md` `L75`):** Clean up the unedited draft phrasing `"(identifying ... wait — actually \mathrm{CellVal} can use any B-bit encoding...)"` into a clean sentence noting that any injective $B$-bit encoding suffices even if $0^B \in \mathrm{im}(\mathrm{enc})$.
3. **Optional 1-sentence exposition sharpening (`PROOF.md` `L52–53`):** In Claim 2 ($\Leftarrow$), explicitly note that if an eventuality is inactive at $(q_P, v_P)$ yet active at some $s \in (P, P+C-1]$, then the last transition returning to its value at $P+C \equiv P$ forces the witness bit by `(V2)`; and in ($\Rightarrow$), note keeping $\ge 1$ step when $v^*$ has $0$ active eventualities (or a single witness at $t_1$).
4. **Paywalled ACM DL VoR disclosure (for `RESULTS.md`):** Carry forward `watch-3`/`watch-6`'s coverage note that the *ACM TOCL* **12**(2) (2011) full PDF is behind the ACM Digital Library paywall, with VoR metadata and 2008–Nov 2026 citation status verified via `arXiv:0805.0498v1`, Crossref, Semantic Scholar, OpenCitations, Krebs–Meier `arXiv:2512.17378v1` (Dec 2025), and Bezhanishvili–ten Cate–Ganguly–Meier `arXiv:2603.05055v1` (Mar 2026).

---

## Final Verdict

**PASS.** Both Theorem 1 (`MC(T, B) \in PSPACE` for every finite $B$ and $T \subseteq \{\F, \G, \X, \U, \S\}$) and Theorem 2 (exact `PSPACE`-completeness of `MC({F,X}, B)`, `MC({G,X}, B)`, `MC({F,G,X}, B)` across all five affine clones $\cL_2 \subseteq [B] \subseteq \cL$) are complete, rigorous, faithful to `arXiv:0805.0498v1`, and verified by independent zero-float test suites.
