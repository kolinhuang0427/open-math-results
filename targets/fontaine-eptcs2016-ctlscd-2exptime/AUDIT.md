# Blind Pro Adversarial Audit — `fontaine-eptcs2016-ctlscd-2exptime`

- **Auditor:** `audit-3` (blind Pro audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, compiled *EPTCS* VoR PDF & source `arXiv:1609.04095`, open-access Bonatti–Lutz–Murano–Vardi 2008 LMCS PDF, and external literature queries)
- **Date:** `2027-01-01`
- **Verdict:** **`PASS`** *(Pass 2 re-check; upgraded from Pass-1 `NEEDS_REVISION` after clean resolution of `M1`, `M2`, `m1`, `m2`)*

## Pass-2 Re-Check Verification (`2027-01-01`)

All Pass-1 findings (`M1`, `M2`, `m1`, `m2`) have been cleanly resolved with zero introduced defects, zero stubs, and zero pipeline leaks:

- **M1 (Section 3.3 excursion lifting & Section 5.1 completeness) — RESOLVED:**
  - `PROOF.md:L74–79` replaces the broken per-visit $r_i = 0$ doubling lift with the exact maximal $w^m$-block decomposition $m = 2q + s$ ($q = \lfloor (m-1)/2 \rfloor \ge 0$, $s \in \{1, 2\}$) plus trailing $w^\omega$. Verified all edge cases: $m = 1$ ($q=0, s=1$, including $r=1$ under $k \ge 1$), $m = 2$ ($q=0, s=2$, valid under $k \ge 1$ because $w^\bullet(w, \mathrm{new})$ has initial cycle state $w^\bullet$ with $\mathrm{pr}(w^\bullet) = w \neq u_j$), $m = 3$ ($q=1, s=1$), general $m \ge 1$ (total length $2q + r + s = m + r$, $\mathrm{pr}(\pi^\bullet)_i = \pi_i$ for every $i \in \mathbb{N}$), and trailing $w^\omega$.
  - `PROOF.md:L177` cleanly applies Section 3.3 to the projected cycle $\mathrm{pr}(\pi) \in \mathrm{Cyc}_{\mathcal{K}}(\mathrm{pr}(w^\bullet))$.
- **M2 (`verify.py` stubs replaced by real executable checks) — RESOLVED:**
  - `verify.py:L162–173`: dead `if False` / `else True` no-ops and `wait:` scratch comment removed; replaced with genuine `bad_pneg` / `bad_qdual` negative controls (`bad_dual_caught=OK`).
  - `verify.py:L698–867`: tautological `assert (0, 1) != (1, 1)` replaced with a genuine one-way safety automaton transition checker `b_ca_check_run` (`check_local_145` + `check_edge_23` + strict one-way parent-summary propagation on LCRS) verified positive on the exact 4-node LFP run and negative on 6 adversarial corruptions (`non-BOT -> QBOT`, `BOT -> non-QBOT`, corrupted sibling parent summary, Rule (5) violation with `has_ca=True`, Rule (1) back-edge drop, and non-`QBOT` under `QBOT`).
  - `verify.py:L925–1048`: hardcoded `no_k1_edges` replaced with an actual Definition 6 `build_def6_unwinding(..., min_k=1 vs 2)` builder tested on the 1-state self-loop and Figure 1 $\mathcal{K}_0$, plus `49` executable `lift_block_seq` tests of the repaired $m = 2q + s$ block lifting (`m=1..7` on $\mathcal{K}_0$ with exact AP-word period check + trailing $w^\omega$, and `m=1..7` $\times$ `exc in ((1,), (1,2), (1,2,1))` from both root and non-root nodes on 3-state $\mathcal{K}_3$).
- **m1 (Verbatim quote & macro accuracy) — RESOLVED:** `PROOF.md:L5–6` and `TARGET.md:L33–35` now match compiled *EPTCS* **226** p. 175 verbatim ($\mathrm{A}^{\circlearrowleft}\psi$ and $\mathrm{CTL}^{\star}_{\circlearrowleft}$), with `PROOF.md:L6` explicitly declaring $\mathrm{C}_{\mathrm{E}}, \mathrm{C}_{\mathrm{A}}$ and $\mathrm{Cycle}\text{-}\mathrm{CTL}^*$ as notation and `TARGET.md:L35` accurately documenting the macro expansions.
- **m2 (Minor wording/hygiene polish) — RESOLVED:** `PROOF.md:L37` ("maximal atomic or quantified state subformula"), `L256` ($|V_G| \le N + |\delta_{\mathcal{P}}| + 1$ for multi-initial-state $\mathcal{P}$; minor non-blocking nit: $|E_G| \le 3|\delta_{\mathcal{P}}| + N$ when counting the $\le N$ edges out of the initial Eve vertex, same $2^{2^{O(|\varphi|)}}$ bound), `L264` (`"residual"` reworded to `"remaining"`).
- **`verify.py` Pass-2 execution, SHA-256, and lint — VERIFIED:**
  - `shasum -a 256 targets/fontaine-eptcs2016-ctlscd-2exptime/verify.py` = `4936c52e90540dc630847ab30df0568537e069eb8fb1d2f9beeb3be7907ec045` (prefix `4936c52e` and `8579` AST nodes match both `PROOF.md:L266` and `TARGET.md:L50`).
  - `PYTHONHASHSEED=1,2,3` via `.venv/bin/python -u -B -W error`: **bit-for-bit identical output, `RC=0`**, `ast`/`signal`/`sys`-only, zero `__pycache__`:
    ```
    SUITE1_DUAL=PASS cases=6 invol=OK b1_subq_neg=OK bad_dual_caught=OK
    SUITE2_SUMMARIES=PASS trees=130 nodes=708 k1_selfloop=OK nested3=OK bnd_f=OK
    SUITE3_LCRS=PASS eps_max=4 dphi_t2t3_deg=OK b_ca_qbot=OK sizes=OK
    SUITE4_NEG=PASS rules_dropped=10 fhit_drop=OK k1_vs_k2_def6=OK lift_blocks=49
    AST_AUDIT=PASS imports=ast,signal,sys nodes=8579 div=0 pow=0 float=0 cli=0
    OVERALL=PASS
    ```
  - Leak & math lint: `0` hits in `PROOF.md` (`281` lines, `53787` bytes, balanced `$`/`$$`, valid relative links `[TARGET.md](TARGET.md)` and `[verify.py](verify.py)`); `0` leaks or stubs in `verify.py` (`1070` lines, `40352` bytes; only benign `ast_self_audit`).

---

## Pass-1 Audit Record (Historical, All Items Resolved Above)

## Executive Summary

The **core automata-theoretic architecture** in `PROOF.md` establishing **`2EXPTIME`-completeness** of full $\mathrm{Cycle}\text{-}\mathrm{CTL}^*$ ($\mathrm{CTL}^\star_{\circlearrowleft}$) satisfiability is **sound, original, and strong**: the compositional summary semiring $(D_u, K_u, F_u, L_u)$ (Section 4, Lemmas 1–3), the index-1 one-way nondeterministic safety summary automaton $\mathcal{B}_{\mathrm{C}_{\mathrm{A}}\psi}$ of size $2^{O(S_j^2 + |\varphi|)}$ eliminating universal projection $\Pi^\forall_\#$, the bounded-degree model property ($\Delta = S_{\mathrm{base}} + 1$), the LCRS encoding ($\mathcal{A}'_{\mathrm{base}}$ of index $d = 3$ and max $\varepsilon$-chain length $4$; deterministic safety checker $\mathcal{D}_\varphi$), the Vardi (1998, Theorem 7) / Bonatti–Lutz–Murano–Vardi (2008, Theorem 6.7) nondeterminization to $\mathcal{P}_1$ (index $c = 2^{O(|\varphi|)}$), and the zero-index-blowup product $\mathcal{P} = \mathcal{P}_1 \times \mathcal{P}_2$ solved in time $2^{2^{O(|\varphi|)}}$ all verify cleanly.

However, the submission receives **`NEEDS_REVISION`** due to **two blocking defects** (`M1` in `PROOF.md` and `M2` in `verify.py`) plus **two minor defects** (`m1`–`m2`), all with clean, surgical repairs:

1. **Major (M1 — Proof bug in Section 3.3 excursion decomposition, `PROOF.md:L74–78`, invoked at `L177`):** Decomposing an arbitrary cycle $\pi \in \mathrm{Cyc}_{\mathcal{K}}(w)$ at *every* visit to $w$ and lifting each $r_i = 0$ self-loop step $w \to w$ (length $1$) to the length-$2$ track $w^\bullet \to w^\bullet(w, \mathrm{new}) \to w^\bullet$ **doubles** every self-loop step and **does not preserve the $\mathrm{AP}$-labeling**. On Figure 1 of Fontaine et al. ($\mathcal{K}_0$ with edges $w \to w, w \to v, v \to w$, $L(w)=\{p\}, L(v)=\emptyset$), $\pi = (w, w, v)^\omega$ has $\mathrm{AP}$-word $(p, p, \neg p)^\omega$, whereas `PROOF.md:L75–76` produces $(p, p, p, \neg p)^\omega \neq (p, p, \neg p)^\omega$. (Cleanly repairable via maximal $w^m$-block grouping $m = 2q + s$ with $s \in \{1, 2\}$.)
2. **Major (M2 — Tautological/stub assertions in `verify.py:L162–168, L692–693, L741–744`):** `verify.py:L692–693` claims in its docstring (`L16`) and comment (`L692`) to test $\mathcal{B}_{\mathrm{C}_{\mathrm{A}}\psi}$ `q_bot` guessing, but asserts only the tautological stub **`assert (0, 1) != (1, 1)`**; `L165–168` contain dead `if False` branches, two `assert ... else True` no-ops, and a stray scratch comment `(wait: bad_pneg fails on plain p!)`; `L741–744` hardcode `no_k1_edges = {0: (1,), 1: ()}` instead of deriving the $k \ge 2$ vs $k \ge 1$ unwinding from Definition 6.
3. **Minor (m1 — Non-verbatim macro substitutions in verbatim quotes, `PROOF.md:L5`, `TARGET.md:L33–35`):** In the compiled published EPTCS VoR PDF (p. 175 / PDF p. 12; `Macro.tex:L56–58, L82`, `SectionIII.tex:L440–444`), `\cycA \psi` compiles to **$\mathrm{A}^{\circlearrowleft}\psi$** (not $\mathrm{C}_{\mathrm{A}}\psi$) and `\CTLSCD` compiles to **$\mathrm{CTL}^\star_{\circlearrowleft}$** (not $\mathrm{Cycle}\text{-}\mathrm{CTL}^*$). `TARGET.md:L35` inaccurately claims those macros expand to $\mathrm{C}_{\mathrm{A}}$ and $\mathrm{Cycle}\text{-}\mathrm{CTL}^*$.
4. **Minor (m2 — Minor exposition/hygiene nits, `PROOF.md:L37, L177, L255, L263`):** Clarify "maximal atomic or quantified state subformula" (`L37`), note projecting $\pi \in \mathrm{Cyc}_{\mathcal{U}_{\mathcal{K}}}(w^\bullet)$ to $\mathrm{pr}(\pi)$ before applying Section 3.3 (`L177`), note $+1$ initial Eve vertex for multi-initial-state $\mathcal{P}$ (`L255`), and avoid `"residual"` wording at `L263`.

---

## 1. Primary Source Verification (Compiled *EPTCS* VoR PDF & `arXiv:1609.04095`)

Checked directly against the compiled *EPTCS 226* VoR PDF (`arXiv:1609.04095`) and its LaTeX source (`SectionIII.tex`, `Macro.tex`), plus the open-access *LMCS* VoR PDF of Bonatti, Lutz, Murano, and Vardi (2008, `doi:10.2168/LMCS-4(3:11)2008`, `lmcs.episciences.org/993/pdf`):

- **Bibliographic & file receipts (EXACT matches):**
  - Authors (PDF p. 1): Gaëlle Fontaine, Fabio Mogavero, Aniello Murano, Giuseppe Perelli, and Loredana Sorrentino (all 5 verified).
  - Venue: *GandALF 2016*, *EPTCS* **226**, pp. 164–177, 2016, `doi:10.4204/EPTCS.226.12`, `arXiv:1609.04095` (14 pp., CC-BY license on PDF p. 1).
  - VoR PDF SHA-256: `68d02a4f51185c3dfc781b225465a38e43e05b34bece2288128eae9f160c4127` (exact match with `TARGET.md:L18, L29`).
  - arXiv source tarball SHA-256: `34a7e118fc183e28a91154ae09fd2c752c5a6e5232925aaf47b3bf21a24ce73a` (exact match with `TARGET.md:L19, L29`).
- **Paper definitions & technical observations verified:**
  - Definitions 1–3 (pp. 166–167), Definitions 5–6 & Figure 2 (pp. 169–171), Proposition 1 (p. 171), Theorem 6 & Theorem 7 (pp. 173–175): all verified.
  - **Definition 6 $k \ge 2$ typo (`PROOF.md:L70`):** Verified directly on PDF pp. 170–171 — Definition 6 text states $k \ge 2$ while Figure 2 explicitly draws depth-$1$ (`k=1`) back edges from $(w, n)$ to $\varepsilon$ and from $(v, n), (w, n)$ to $(w, n)$.
  - **Commented-out $\flat \to \downarrow$ typo (`PROOF.md:L164`):** Verified directly in `SectionIII.tex:L505, L525` (`L505` writes `(q, \alpha, \downarrow)` for the `\flat` case, `L525` writes `\delta^\star((q, \alpha, \flat), \sigma) := \mathsf{false}` inside the `\downarrow` bullet).
  - **External theorems verified:**
    - Vardi (1998, *ICALP*, Theorem 7): 2-way alternating parity binary tree automaton $\to$ equivalent 1-way nondeterministic parity tree automaton with exponential states and linear-in-index (conservatively $O(S'_{\mathrm{base}} \cdot d)$) priorities. Verified.
    - Bonatti, Lutz, Murano, and Vardi (2008, *LMCS* **4**(3:11), Theorem 6.7, p. 21): explicitly states $2^{O(k n^2 \cdot \log k \cdot \log b^2)}$ states and index **$nk$** (`PROOF.md:L247` exact match!).
    - Emerson & Jutla (1991) / Zielonka (1998) positional determinacy on infinite arenas with finitely many priorities, and Zielonka (1998) / Jurdziński (2000) parity-game complexity $O(|E_G| \cdot |V_G|^{O(c)})$: verified.
- **Verbatim quote discrepancy (Minor m1):**
  - Compiled PDF p. 175 (`SectionIII.tex:L440–444`, `Macro.tex:L56–58, L82`) reads verbatim:
    > Unfortunately, the same idea cannot be exploited for the verification of the universal looping quantifiers $\mathrm{A}^{\circlearrowleft}\psi$, as we have to check the property $\psi$ on all cycle paths and not only on those that are simple. At the moment, it is left open whether a 2EXPTIME satisfiability procedure for the whole $\mathrm{CTL}^{\star}_{\circlearrowleft}$ logic exists.
  - `PROOF.md:L5` and `TARGET.md:L33` replace $\mathrm{A}^{\circlearrowleft}\psi$ with $\mathrm{C}_{\mathrm{A}}\psi$ and $\mathrm{CTL}^{\star}_{\circlearrowleft}$ with $\mathrm{Cycle}\text{-}\mathrm{CTL}^*$ inside quotes labeled verbatim, and `TARGET.md:L35` inaccurately claims those are the expansions of `\cycA` and `\CTLSCD`.

---

## 2. Line-by-Line Mathematical Audit

### 2.1 Major Finding M1 — Broken Excursion Lifting in Section 3.3 (`PROOF.md:L74–78`, used at `L177`)

`PROOF.md:L74–78` states:
> decompose $\pi$ at every visit to $w$ as $\pi = w \cdot \alpha_1 \cdot w \cdot \alpha_2 \cdot w \cdots$, where each $\alpha_i = u_{i,1} \cdots u_{i,r_i} \in (W \setminus \{w\})^*$ ($r_i \ge 0$). Lift each excursion $w \cdot \alpha_i \cdot w$ to a finite track in $\mathcal{U}_{\mathcal{K}}$ from $w^\bullet$ back to $w^\bullet$:
> - if $r_i = 0$ (so $(w, w) \in R$), take $w^\bullet \to w^\bullet (w, \mathrm{new}) \to w^\bullet$ ...
> - if $r_i \ge 1$, take $w^\bullet \to w^\bullet (u_{i,1}, \mathrm{new}) \to \cdots \to w^\bullet$ ...
>
> Concatenating these excursions yields a cycle $\pi^\bullet \in \mathrm{Cyc}_{\mathcal{U}_{\mathcal{K}}}(w^\bullet)$ with the exact same $\mathrm{AP}$-labeling ...

**Why this fails:** When $r_i = 0$, the original excursion $w \to w$ advances by **1** step (contributing **1** occurrence of $L(w)$ before the next visit to $w$), whereas the lifted excursion $w^\bullet \to w^\bullet(w, \mathrm{new}) \to w^\bullet$ advances by **2** steps (contributing **2** occurrences of $L(w)$).

- **Explicit counterexample:** On Figure 1 of Fontaine et al. (2016, p. 171), $\mathcal{K}_0 = (\{p\}, \{w, v\}, \{(w, w), (w, v), (v, w)\}, \{w \mapsto \{p\}, v \mapsto \emptyset\}, w)$, the cycle $\pi = (w, w, v)^\omega \in \mathrm{Cyc}_{\mathcal{K}_0}(w)$ has $\mathrm{AP}$-labeling $(p, p, \neg p)^\omega$ and satisfies $\psi := \mathrm{G}(p \wedge \mathrm{X} p \to \mathrm{X}\mathrm{X}\neg p)$. Decomposing at every visit to $w$ alternates $r_1 = 0$ and $r_2 = 1$; `PROOF.md:L75–76` lifts $\pi$ to $\pi^\bullet = (w^\bullet, w^\bullet(w, \mathrm{new}), w^\bullet, w^\bullet(v, \mathrm{new}))^\omega$, whose $\mathrm{AP}$-labeling is $(p, p, p, \neg p)^\omega \neq (p, p, \neg p)^\omega$, violating $\psi$ and breaking Completeness of $\mathcal{A}_{\mathrm{C}_{\mathrm{E}}\psi}$ (`L177`).

**Exact Verified Repair:** Decompose $\pi \in \mathrm{Cyc}_{\mathcal{K}}(w)$ into maximal consecutive runs of $w$ followed by nonempty excursions in $(W \setminus \{w\})^+$ (plus a possible trailing $w^\omega$): write each finite block $w^m \cdot u_1 \cdots u_r \cdot w$ ($m \ge 1$, $r \ge 1$, $u_j \in W \setminus \{w\}$) with $m = 2q + s$, $q = \lfloor (m - 1)/2 \rfloor \ge 0$, $s \in \{1, 2\}$:
1. Take $q$ copies of the length-$2$ loop $w^\bullet \to w^\bullet(w, \mathrm{new}) \to w^\bullet$ (length $2q$, all projecting to $w$);
2. If $s = 1$, follow with $w^\bullet \to w^\bullet(u_1, \mathrm{new}) \to w^\bullet(u_1, \mathrm{new})(u_2, \mathrm{cyc}) \cdots (u_r, \mathrm{cyc}) \to w^\bullet$ (length $r + 1$, projecting to $w, u_1, \dots, u_r, w$);
3. If $s = 2$, follow with $w^\bullet \to w^\bullet(w, \mathrm{new}) \to w^\bullet(w, \mathrm{new})(u_1, \mathrm{cyc}) \cdots (u_r, \mathrm{cyc}) \to w^\bullet$ (length $r + 2$, projecting to $w, w, u_1, \dots, u_r, w$; valid in $\mathcal{U}_{\mathcal{K}}$ under $k \ge 1$ because $w^\bullet(w, \mathrm{new})$ has initial cycle state $w^\bullet$ with $\mathrm{pr}(w^\bullet) = w \neq u_j$ for all $j$);
4. If $\pi$ ends in a trailing $w^\omega$, repeat $w^\bullet \to w^\bullet(w, \mathrm{new}) \to w^\bullet$ infinitely.

*(Independently verified by executable check for all $1 \le m \le 7$ and multi-step non-simple excursions: every transition is a valid `new`-then-`cyc`/back edge of $\mathcal{U}_{\mathcal{K}}$ and $\mathrm{pr}(\pi^\bullet)_i = \pi_i$ for every $i \in \mathbb{N}$.)* Also update `PROOF.md:L177` to apply this decomposition to the projected cycle $\mathrm{pr}(\pi) \in \mathrm{Cyc}_{\mathcal{K}}(\mathrm{pr}(w^\bullet))$.

### 2.2 Soundness of All Other Proof Components — **AIRTIGHT**

- **Section 3.1 (`L27–38`, Double-negation & dual closure):** $\varphi_0$, $\mathrm{neg}$, strict involution $\overline{\overline{\eta}} = \eta$, $\mathrm{qd}(\overline{\eta}) = \mathrm{qd}(\eta)$, $|\mathrm{Sub}_Q^\neg(\varphi_0)| \le 2|\varphi|$, $|\Sigma^\star| = 2^{O(|\varphi|)}$: all exact. *(Nit m2: `L37` should say "maximal atomic or quantified state subformula".)*
- **Section 3.2 (`L40–67`, Well-formed trees & Lemma 1):** Unique nearest `new`-ancestor $a_u$ (by (T2)), irreflexivity & left-totality of $R_T$ (by (T3)), Lemma 1(1)–(2) unique exit/entry of $\mathrm{sub}(v)$: **airtight**.
- **Section 4 (`L82–145`, Summary semiring, Lemmas 2 & 3):**
  - Lemma 2: Exact cycle characterization via $(q_0, q, b) \in I \cup L^*_w$ and $(q, q, 1) \in L^*_w$, valid on arbitrary infinite trees by pigeonhole on finite $Q$. **Airtight.**
  - Lemma 3: Both directions ($\Rightarrow$ via track concatenation on $(D^*, K^*, F^*, L^*)$; $\Leftarrow$ via strong induction lexicographically on $(m, \mathrm{rank}) \in \mathbb{N}_{\ge 1} \times \{0, 1\}$ using Lemma 1) checked case-by-case — every recursive call strictly decreases $(m, \mathrm{rank})$ (`(j, 1) < (m, 0)` in $F^*_v$ for `new`-child; `(m, 0) < (m, 1)` in $L^*_u$). **Airtight.**
- **Section 5.1 (`L147–180`, $\mathcal{A}_{\mathrm{base}}$):** $\mathcal{A}_{\mathrm{E}\psi}$, $\mathcal{A}_{\mathrm{A}\psi}$, and $\mathcal{A}_{\mathrm{C}_{\mathrm{E}}\psi}$ transitions, max-parity priorities in $\{0, 1, 2\}$ (index $d = 3$), $S_{\mathrm{base}} = 2^{O(|\varphi|)}$, absence of $\varepsilon$-cycles, and soundness: **airtight** (and completeness of $\mathcal{A}_{\mathrm{C}_{\mathrm{E}}\psi}$ is restored immediately by the Section 3.3 repair in M1).
- **Section 5.2 (`L181–215`, Bounded-degree model property):** Memoryless parity-game determinacy (Emerson & Jutla 1991; Zielonka 1998), top-down subtree pruning retaining $\le 1$ child per state in $Q_{\mathrm{base}}$ plus $\le 1$ `new`-child (giving degree $\le \Delta = S_{\mathrm{base}} + 1$), preservation of Rules (1)–(5) under vertex restriction of $(D^*, K^*, F^*, L^*)$ (over-approximation property), and reverse induction on quantifier nesting depth $\mathrm{qd}(\eta)$ via (T4) dual consistency: **airtight**.
- **Section 5.3 (`L216–248`, LCRS encoding, $\mathcal{A}'_{\mathrm{base}}$, $\mathcal{D}_\varphi$, $\mathcal{B}_{\mathrm{C}_{\mathrm{A}}\psi}$, $\mathcal{P}_2$):**
  - $\mathcal{A}'_{\mathrm{base}}$: auxiliary priority-$0$ states preserve max-parity $\{0, 1, 2\}$, bounded $\le \Delta$ traversal on valid LCRS trees, max $\varepsilon$-chain length $= 4$ (zero $\varepsilon$-cycles). **Airtight.**
  - $\mathcal{D}_\varphi$: exact tracking of `(is_first, parent_is_root, deg, seen_new)` plus $q_\bot^{\mathcal{D}}$, enforcing LCRS validity, degree $\le \Delta$, (T1)–(T4) including childless-node rejection and $\mathrm{deg} = \Delta$ boundary. **Airtight.**
  - $\mathcal{B}_{\mathrm{C}_{\mathrm{A}}\psi}$ & $\mathcal{P}_2$: strictly one-way nondeterministic safety automaton passing parent `(sigma_p, s_p)` across right-sibling edges, verifying $q_\bot \leftrightarrow \bot$, Rules (1)–(5), state count $2^{O(S_j^2 + |\varphi|)}$, product $N_2 = 2^{2^{O(|\varphi|)}}$ with index $1$. **Airtight.**
- **Section 6 (`L250–258`, Complexity):** Vardi (1998, Theorem 7) / Bonatti et al. (2008, Theorem 6.7) $\implies N_1 = 2^{2^{O(|\varphi|)}}$, index $c = 2^{O(|\varphi|)}$; synchronous product $\mathcal{P} = \mathcal{P}_1 \times \mathcal{P}_2$ has $N = 2^{2^{O(|\varphi|)}}$, $|\delta_{\mathcal{P}}| \le |\Sigma_{\mathrm{bin}}| N^3 = 2^{2^{O(|\varphi|)}}$, index $c = 2^{O(|\varphi|)}$; parity-game emptiness time $O(|E_G| \cdot |V_G|^{O(c)}) = 2^{2^{O(|\varphi|)}} \in \mathbf{2EXPTIME}$. **Airtight.** *(Nit m2: note $+1$ initial Eve vertex in $V_G$ for multi-initial-state $\mathcal{P}$.)*

---

## 3. Audit of `verify.py` (Including Major Finding M2)

- **Contract & determinism checks (PASS):**
  - SHA-256 = `551203b485f5d89d1e2cb1a426260c149692bb23f6d6a234f28be07ae3e54aa8` (prefix `551203b4` matches `TARGET.md:L49` and `PROOF.md:L265`); AST nodes = `5762` (matches both).
  - Pure-integer `ast`/`signal`/`sys`-only imports, `signal.alarm(30)`, zero `float`/`complex`/`/`/`**`/`pow`, no CLI flags, zero `__pycache__`.
  - Deterministic across `PYTHONHASHSEED=1, 2, 3`: bit-for-bit identical stdout, `RC=0`.
- **Substantive tests verified genuine:**
  - `Suite 2` (`L271–496`): exact BFS ground-truth $(D^*, K^*, F^*, L^*)$ vs LFP of rules (1)–(4) across 130 deterministic LCG trees (`708` nodes) + 3-level nested tree + boundary $F$-hit check. Genuine and thorough.
  - `Suite 3` (`L504–690`): LCRS encoder, `D_phi` checker (testing T2/T3/degree/root-sibling violations and dropped flags), and `check_a_prime_eps_chains` DAG longest-path check (`max_len == 4`). Genuine.
  - `Suite 4` (`L706–739`): rule-drop tests for `r1, r2a, r2b, r3a, r3b, r4_kk, r4_kd, r4_kl, r4_df`, non-closed $L_u$ check, and $F$-hit drop check. Genuine.
- **Major Finding M2 — Tautological / stub assertions & scratch comment:**
  1. `verify.py:L692–693`: claims to check $\mathcal{B}_{\mathrm{C}_{\mathrm{A}}\psi}$ `q_bot` guessing (`L16`, `L692`), but runs only **`assert (0, 1) != (1, 1)`** (a complete tautological stub!).
  2. `verify.py:L162–168`: dead `if False` branches, two `assert ... else True` no-ops (`L166`, `L168`), and a stray scratch comment `# Direct check: bad_dual(E p) = A p != ~E p (wait: bad_pneg fails on plain p!)` at `L167`.
  3. `verify.py:L741–744`: trivial hardcoded `no_k1_edges = {0: (1,), 1: ()}; assert 0 not in no_k1_edges[1]` rather than running the actual Definition 6 $k \ge 2$ vs $k \ge 1$ unwinding.
  4. Should also add an executable check of the repaired Section 3.3 `m = 2q + s` excursion lifting on $\mathcal{K}_0$ (covering $(w, w, v)^\omega$, $(w, w, w, v)^\omega$, and $w^\omega$).

---

## 4. Scope, Hygiene, and Formatting Lint (`PROOF.md`)

- **Honest scope:** Section 7 (`PROOF.md:L261–265`) transparently states that the paywalled *I&C* 2018 VoR PDF was not directly inspected, no formalization/peer review exists, and `verify.py` checks finite instances only.
- **Formatting & links:** Balanced `$`/`$$` (`in_dd_at_eof=False`); valid relative links `[TARGET.md](TARGET.md)` and `[verify.py](verify.py)`.
- **Leak lint:** `0` internal pipeline leaks (notes/scratch/RESULTS/worker names/`#seq`/Gate/`file://`/`/Users/`); single benign English occurrence of `"residual"` at `PROOF.md:L263` (optional rewording in `m2`).

---

## 5. Required Actions Before Re-Audit / Promotion

1. **[Required — M1]** Repair Section 3.3's excursion lifting (`PROOF.md:L74–78`) using maximal consecutive $w^m$-block decomposition ($m = 2q + s$, $s \in \{1, 2\}$) so $\mathrm{pr}(\pi^\bullet)_i = \pi_i$ holds at every position $i \in \mathbb{N}$ (fixing the $(w, w, v)^\omega$ self-loop doubling bug), and clarify in `PROOF.md:L177` that Section 3.3 is applied to $\mathrm{pr}(\pi) \in \mathrm{Cyc}_{\mathcal{K}}(\mathrm{pr}(w^\bullet))$.
2. **[Required — M2]** In `verify.py`, replace the stub `assert (0, 1) != (1, 1)` (`L692–693`) with a real $\mathcal{B}_{\mathrm{C}_{\mathrm{A}}\psi}$ transition check on `BOT` vs non-`BOT` nodes; replace the dead `if False`/`else True` no-ops and `wait:` comment (`L162–168`) with a genuine broken-dual check; replace hardcoded `no_k1_edges` (`L741–744`) with an actual Definition 6 $k \ge 2$ vs $k \ge 1$ test; and add a test verifying the repaired Section 3.3 `m = 2q + s` excursion lifting on $\mathcal{K}_0$ (specifically $(w, w, v)^\omega$!). Update SHA-256 prefix & AST node count in `PROOF.md:L265` and `TARGET.md:L49`.
3. **[Recommended — m1]** Restore exact compiled-VoR symbols $\mathrm{A}^{\circlearrowleft}\psi$ and $\mathrm{CTL}^{\star}_{\circlearrowleft}$ inside the verbatim quote blockquotes at `PROOF.md:L5` and `TARGET.md:L33` (and correct the macro-expansion note at `TARGET.md:L35`), explicitly noting in `PROOF.md` that $\mathrm{C}_{\mathrm{E}}, \mathrm{C}_{\mathrm{A}}$ denote $\mathrm{E}^{\circlearrowleft}, \mathrm{A}^{\circlearrowleft}$.
4. **[Optional — m2]** Polish `PROOF.md:L37` ("maximal atomic or quantified state subformula"), `L255` ($+1$ initial Eve vertex for multi-initial-state $\mathcal{P}$), and `L263` (reword `"residual"`).
