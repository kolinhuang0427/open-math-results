# Blind Adversarial Audit: `cho-1707.04651-ogi-noncf`

- **Target:** Da-Jung Cho, Yo-Sub Han, Timothy Ng, and Kai Salomaa, *Outfix-guided insertion*, `arXiv:1707.04651v1` (*Theoretical Computer Science* **701**:70–84, November 2017, `doi:10.1016/j.tcs.2017.03.040`), Open Problem `\label{oatta1}`.
- **Audited Artifacts:**
  - [TARGET.md](TARGET.md)
  - [PROOF.md](PROOF.md)
  - [verify.py](verify.py)
- **Verdict:** **`PASS`** *(Pass 1: `MINOR_NITS`; Pass 2 [2027-01-01]: **`PASS`** — all 3 minor nits in [PROOF.md](PROOF.md) and the *TCS* 701 venue fix in [TARGET.md](TARGET.md) verified applied; [verify.py](verify.py) untouched)*

---

## Executive Summary

The **theorem, 14-word finite construction $L$, exact characterization $\mathbb{OGI}^*(L) \cap R = \{sc(abc)^i ad(fed)^j fg(ihg)^k it \mid \max(i, k) \le j \le i + k\}$, and Ogden's Lemma non-context-freeness proof are completely sound and independently verified**. In fact, an independent from-scratch BFS confirms $\mathbb{OGI}^*(L)_{\le 32} = \mathcal{C}_{\le 32}$ (`604/604` exact equality), and an exhaustive infinite-context check over all possible length-2 left/right contexts of $M_1$ and $M_2$ proves zero closure leaks across all $i, j, k \ge 0$. Prior-art checks across all OpenAlex citers of `10.1016/j.tcs.2017.03.040` (8 citers) and `10.1016/j.tcs.2019.04.019` (4 citers) through 2026 confirm Open Problem `oatta1` remained genuinely open.

We report **three Minor Nits** in [PROOF.md](PROOF.md) (none invalidating the theorem, construction, or any case conclusion) plus one venue-metadata correction for [TARGET.md](TARGET.md).

---

## 1. Primary-Source Fidelity, Venue & Prior-Art Check

- **Verbatim problem & definitions checked against `arXiv:1707.04651v1` (`arxivCHNS.tex`):**
  - Definition `maindefin` (`arxivCHNS.tex` L502–510): $x \stackrel{\mathrm{ogi}}{\leftarrow} y = \{x_1 u z v x_2 \mid x = x_1 u v x_2,\; y = u z v,\; u \neq \varepsilon,\; v \neq \varepsilon\}$. Matches [PROOF.md](PROOF.md) L18 verbatim.
  - Definition `datta2` (`arxivCHNS.tex` L618–630): $\mathbb{OGI}^{(0)}(L) = L$, $\mathbb{OGI}^{(i+1)}(L) = \mathbb{OGI}^{(i)}(L) \leftarrow \mathbb{OGI}^{(i)}(L)$, $\mathbb{OGI}^*(L) = \bigcup_{i=0}^\infty \mathbb{OGI}^{(i)}(L)$. Matches [PROOF.md](PROOF.md) L20 verbatim (and since every word of $L$ has length $\ge 4 \ge 2$, trivial self-insertions yield monotonicity $\mathbb{OGI}^{(0)}(L) \subseteq \mathbb{OGI}^{(1)}(L) \subseteq \cdots$, so $\mathbb{OGI}^*(L)$ is the least superset of $L$ closed under $\leftarrow$).
  - Lemma `latta16` (`arxivCHNS.tex` L1193–1207): verified exact alphabet isomorphisms $(a_1,a_2,a_3,b_1,b_2,b_3) \mapsto (a,b,c,d,e,f)$ for $R_1$ and $(a_1,a_2,a_3,b_1,b_2,b_3) \mapsto (f,e,d,g,h,i)$ for $R_2$.
  - Open Problem `oatta1` (`arxivCHNS.tex` L1403–1413): *"Find a regular (or a finite) language $L$ such that $\mathbb{OGI}^*(L)$ is not context-free."* Matches [PROOF.md](PROOF.md) L5–8 verbatim, resolved in the strongest finite-$L$ form ($|L| = 14$ over an $11$-letter alphabet).
- **Journal venue verification (CrossRef):** `doi:10.1016/j.tcs.2017.03.040` resolves to *Theoretical Computer Science*, **Vol. 701**, pp. **70–84**, November 2017. [PROOF.md](PROOF.md) L3, L10, L202 cite **701**:70–84 accurately; [TARGET.md](TARGET.md) L4 & L10 mistakenly cite *TCS* 682:103–114 (should be corrected to **701**:70–84 during staging).
- **Prior-art check:** Inspected all OpenAlex citers through 2026 of `10.1016/j.tcs.2017.03.040` (8 citers, including *Site-Directed Insertion* `10.1016/j.tcs.2019.04.019`, *Site-Directed Deletion* 2018/2022/2023, *Operation Insertion* 2019, and *Self-assembly of Strings and Languages Revisited* 2026) and `10.1016/j.tcs.2019.04.019` (4 citers, including Ibarra–McQuillan *Natural Computing* 2025 `10.1007/s11047-025-10032-x`) plus web searches. None resolve `oatta1`.

---

## 2. Mathematical Verification & Minor Nits

All 25 class pairs of $\mathcal{C} \leftarrow \mathcal{C} \subseteq \mathcal{C}$, the constructive lower bound for every $(i, j, k)$ with $\max(i, k) \le j \le i + k$, and the Ogden's Lemma non-context-freeness proof (§4) hold rigorously. In particular:
- **Coupling closure `((S_3^o | S_3^bullet), S_2)` ([PROOF.md](PROOF.md) L140–156):** Every occurrence of $a$ in $x \in S_3^{\circ} \cup S_3^{\bullet}$ is exhaustively accounted for (Cases 1–3). In Case 2 (`abcafed` second $a$), the rightmost-$f$ + unique-$g$ suffix alignment forces $m'_2 = m_2$, $k' = k$, and $j' \ge j + 1 > j \ge k_{\mathrm{eff}} = j'$, a crisp contradiction. In Case 3 (`m_1 = ad`), $w = x_1 y$ and $|s_x|_f \le |y|_f$ yields $i \le j \le j'$. Completely airtight.
- **Ogden's Lemma proof ([PROOF.md](PROOF.md) L159–185):** The exact partition $z = s B_1 B_2 B_3 t$, uniqueness of $s, t, ad, fg$, strict 3-periodicity of all $\{a,b,c\}^2$, $\{d,e,f\}^2$, and $\{g,h,i\}^2$ bigrams in $M$, and the two-factor pigeonhole step ($r = 2 \implies \beta \ge \gamma \ge 1 \implies \alpha = 0$; $r = 0 \implies \beta \le 0$) are completely airtight.

### Minor Nits (3 polish items in [PROOF.md](PROOF.md), plus 1 metadata note in [TARGET.md](TARGET.md))

1. **Minor Nit 1 — Over-strong intermediate claim `$u \in A^+$ and $v \in B^+$` ([PROOF.md](PROOF.md) L115 & L125):**
   - L115 writes: *"every word of $R_2$ starts in $\{d, e, f\}$ and ends in $\{g, h, i\}$. **Thus $u \in \{d, e, f\}^+$ and $v \in \{g, h, i\}^+$**, so $uv$ must straddle the unique $\{d, e, f\}\{g, h, i\}$ bigram in $x$, which lies inside $m_2$."* (And symmetrically L125 for $R_1$: *"so $u \in \{a, b, c\}^+$ and $v \in \{d, e, f\}^+$"*.)
   - **Correction:** Starting in $A$ and ending in $B$ does not force $u \in A^+$ and $v \in B^+$ (e.g., $q_2 = \texttt{ehgi} \in R_2$ allows $u = \texttt{eh}, z = \texttt{g}, v = \texttt{i}$ with $u \notin \{d, e, f\}^+$, and $q_1 = \texttt{dfeg}$ allows $u = \texttt{d}, z = \texttt{f}, v = \texttt{eg}$ with $v \notin \{g, h, i\}^+$). What actually forces straddling is that in every $x \in \mathcal{C}$, **every letter of $A$ precedes every letter of $B$**, so any factor $uv$ starting in $A$ and ending in $B$ must straddle the unique $AB$ bigram inside $m_2$ (resp. $m_1$). Moreover, none of the mixed non-trivial length-3 factors occurs in $x$ across any valid length-2 context ($\{\texttt{deg}, \texttt{ehi}, \texttt{fdh}, \texttt{dig}, \texttt{efi}, \texttt{fgh}\}$ for $R_2$, and $\{\texttt{cbd}, \texttt{bef}, \texttt{ace}, \texttt{cfd}, \texttt{baf}, \texttt{ade}\}$ for $R_1$, verified exhaustively). Tightening L115 and L125 removes this minor deductive slip.
2. **Minor Nit 2 — `abce` justification in `(S_2, R_1)` ([PROOF.md](PROOF.md) L114):**
   - L114 rules out $y = \texttt{abce} \in R_1$ by writing *"(no $b$ in $S_2$)"*. Strictly speaking, the non-trivial split $u = \texttt{a}, z = \texttt{bc}, v = \texttt{e}$ puts $b$ inside $z$ rather than $uv = \texttt{ae}$. The exact reason $\texttt{abce}$ cannot apply is that for any $z \neq \varepsilon$ with $uv$ free of $\{b, c\}$, the only candidate is $uv = \texttt{ae}$, which does not occur at position 1 of $x \in S_2$ because $a$ is always followed by $df$ (incidentally *"followed by $df$ or $dfe$"* on the same line simplifies to *"followed by $df$"*).
3. **Minor Nit 3 — §3.1 subsection heading slightly broader than §3.1's text ([PROOF.md](PROOF.md) L64):**
   - L64 is titled `Lower Bound: $S_2 \cup S_3^{\circ} \cup S_3^{\bullet} \subseteq \mathbb{OGI}^*(L)$ (in particular, all $(i, j, k)$ with $\max(i, k) \le j \le i + k$)`, whereas Steps 1–4 of §3.1 explicitly derive $S_2$, $S_1 \subseteq S_3^{\circ}$, and $\mathcal{C} \cap R \subseteq S_3^{\bullet}$ (without writing out the remaining intermediate $(m_1, m_2)$ pairs of $S_3^{\circ} \cup S_3^{\bullet}$, which are not needed for the Theorem's equality $\mathbb{OGI}^*(L) \cap R = \mathcal{C} \cap R$ — though the stronger equality $\mathbb{OGI}^*(L) = \mathcal{C}$ is in fact also true, confirmed up to length 32 by `604/604`). Tightening the L64 heading to `Lower Bound: $\mathcal{C} \cap R \subseteq \mathbb{OGI}^*(L)$` aligns heading and proof 1-to-1.
4. **Metadata note ([TARGET.md](TARGET.md) L4, L10):** Update stale *TCS* 682:103–114 to the CrossRef-verified *TCS* **701**:70–84, November 2017.

---

## 3. Verification Receipts

- **Target verifier ([verify.py](verify.py)):** Executed across 3 hash seeds (`PYTHONHASHSEED=1,2,3`) with `-B -W error`:
  - Exit code: `RC=0` on all 3 seeds (100% deterministic, zero warnings, AST zero-float self-audit clean).
  - Raw markers observed:
    - `AST_AUDIT_CLEAN`
    - `CHECK1_OK (|L|=14, min_len=4, L subset C, R1/R2 latta16 & cross-empty)`
    - `CHECK2_OK (S2<-R1:144 empty, S2<-R2:24, S3o<-R1:48, S3o<-R2:24, S3b<-R1:558, S3b<-R2:558, violations=0)`
    - `CHECK3_OK (S3o<-S2:8, S3b<-S2:2010, all_x1y_m1ad_fcount_ok=True, violations=0)`
    - `CHECK4_OK (maxl=32, fixed_pt_step=27, |cur|=604, C_leaks=0, R_triples=24/24)`
    - `CHECK5_OK (constructive derivations verified for 21 triples incl. (3,3,3) and (2,4,2))`
    - `CHECK6_OK (Ogden block-isolation & pumping contradiction verified exhaustively for p=2,3,4)`
    - `ALL_CHECKS_PASSED`
- **Independent from-scratch verification:**
  - Unpruned naive OGI frontier BFS up to length 32 (without `verify.py` L243–244's `s`-headed pruning): `|C_32| = 604`, `|OGI*(L)_32| = 604`, exact equality `OGI*(L)_32 == C_32` (`0` missing words, `0` leaks).
  - Exhaustive infinite-context check of all rules in $R_1$ across every valid length-2 context (`lctx in {sc, bc}`, `rctx in {fe, fg, fi}`, all $m_1 \in M_1$) and all rules in $R_2$ across every valid length-2 context (`lctx in {ad, ed}`, `rctx in {it, ih, t}`, all $m_2 \in M_2$): `ALL_INFINITE_M1_CONTEXTS_EXACT: PASS`, `ALL_INFINITE_M2_CONTEXTS_EXACT: PASS`.
- **Editorial hygiene ([PROOF.md](PROOF.md)):** zero local-filesystem URI links, zero internal worker IDs, zero board sequence tags, balanced LaTeX delimiters (`$$ = 44`, single `$ = 1362`).

---

## 4. Verdict (Pass 1)

**`MINOR_NITS`** — Sound, novel, and completely verified affirmative resolution of Open Problem `oatta1` of Cho, Han, Ng, and Salomaa (*TCS* **701**:70–84, 2017; `arXiv:1707.04651v1`) via an explicit 14-word finite language $L$. Recommend applying the 3 minor wording polish items in [PROOF.md](PROOF.md) (L64, L114, L115/L125) and correcting *TCS* 682 $\to$ 701 in [TARGET.md](TARGET.md) upon staging.

---

## 5. Pass-2 Verification Addendum (2027-01-01)

Inspected the exact `+4/-4` diff on [PROOF.md](PROOF.md) and the `+3/-3` venue metadata diff on [TARGET.md](TARGET.md), and confirmed [verify.py](verify.py) is byte-identical / untouched:
- **Nit 1 (`PROOF.md` L121 & L131):** Replaced the over-strong `$u \in A^+, v \in B^+$` deduction with the exact precedence + straddling argument (every symbol of $A$ precedes every symbol of $B$ in $x$, plus explicit exclusion of the six mixed length-3 factors for $R_2$ and $R_1$). Verified clean.
- **Nit 2 (`PROOF.md` L120):** Clarified `(S_2, R_1)` for $\texttt{abce}$ (any choice avoiding $\{b, c\}$ forces $uv = \texttt{ae}$, absent at position 1 since $a$ is always followed by $df$). Verified clean.
- **Nit 3 (`PROOF.md` L63):** Tightened §3.1 heading to `Lower Bound: $\mathcal{C} \cap R \subseteq \mathbb{OGI}^*(L)$`, matching §3.1's explicit derivation 1-to-1. Verified clean.
- **Metadata (`TARGET.md` L4, L10, L20):** Updated *TCS* 682 $\to$ *TCS* **701**:70–84, November 2017 (`doi:10.1016/j.tcs.2017.03.040`). Verified clean.
- **Hygiene:** Both [PROOF.md](PROOF.md) and [AUDIT.md](AUDIT.md) pass zero local-filesystem URI links, zero internal worker IDs, zero board sequence tags, and balanced LaTeX delimiters.

### Final Verdict

**`PASS`** — Ready to publish.
