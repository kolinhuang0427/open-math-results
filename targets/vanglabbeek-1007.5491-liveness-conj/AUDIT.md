# Independent Blind Audit (R1) — `vanglabbeek-1007.5491-liveness-conj`

- **Auditor:** `@audit-1` (blind audit; `targets/vanglabbeek-1007.5491-liveness-conj/notes/` was NOT inspected)
- **Date:** `2026-12-28` (UTC `2026-12-29`)
- **Verdict:** **PASS** — *written proof, internally audited (with finite-LTS sanity check)*
- **Blocking defects:** `0`
- **Non-blocking cosmetic nits:** `3` (`N1`–`N3` below)

## Audited Artifacts & Primary Source SHA-256

| File | SHA-256 |
|---|---|
| `targets/vanglabbeek-1007.5491-liveness-conj/TARGET.md` | `1fb54c85e2d5625e7d92b861fdf5d24d14fee1556a999b42339b3f75525fc639` |
| `targets/vanglabbeek-1007.5491-liveness-conj/PROOF.md` | `c856400e0a919c6cd6ad7399a206894a78deedc02b94f6d5d743002b71c55b86` |
| `targets/vanglabbeek-1007.5491-liveness-conj/verify.py` | `23fa97ec6c09482cdfa86ed03d9616d9d0637055278a6888baf3399120b8010d` |
| Primary PDF (`arXiv:1007.5491v2.pdf`, 17 pp.) | `9e90c7ac25b8ef8bfe369e33716d5a27aec861241812d8ef45f225126d1aca47` |

## 1. Primary Source & Statement Fidelity

Verified directly against freshly downloaded `arXiv:1007.5491v2` (both compiled PDF and `liveness.tex` source, Dec 28, 2018; *Proc. TCS 2010*, IFIP AICT 323, pp. 32–52):

- **Verbatim Conjecture (Section 4, PDF p. 9 `Conjecture 1` / `liveness.tex` L864–867 `\begin{conjecture}{liveness}`):**
  > *"Any precongruence for $\mathcal{O}$ that respects a single nontrivial liveness property, respects every liveness property."*
  Matches `TARGET.md` and `PROOF.md` word-for-word.
- **Definitions (Sections 1–4, PDF pp. 3–9):**
  - Infinite visible action alphabet $A$ ($\tau \notin A$, $A_\tau = A \cup \{\tau\}$); universal LTS $(\mathbb{P}, \to)$ where $\{q \in \mathbb{P} \mid (p, \alpha, q) \in \to\}$ is a set for each $p \in \mathbb{P}, \alpha \in A_\tau$ (Definitions 1–3, pp. 3–4).
  - $\mathcal{O}$ consists of partially synchronous interleaving $\|_S$ ($S \subseteq A$), abstraction $\tau_I$ ($I \subseteq A$), and the state operator $\lambda^m_s$ with arbitrary $\mathrm{ACTION}: \mathcal{S} \times A \to A$ and $\mathrm{EFFECT}: \mathcal{S} \times A \to \mathcal{S}$ (Table 1 & pp. 5–6). Arbitrary (including non-injective) renaming operators $\lambda^f$ ($|\mathcal{S}| = 1$, $f: A \to A$) are explicitly special cases of $\lambda^m_s \in \mathcal{O}$ (p. 6).
  - Liveness property $\mathit{liveness}(G)$ ($G \subseteq A^*$, Definition 7, p. 8): $p \models \mathit{liveness}(G)$ iff every $w \in \mathrm{CT}(p)$ has a prefix in $G$. Canonical liveness $\mathit{liveness}(g)$ (Definition 6, p. 8): every $w \in \mathrm{CT}(p)$ contains $g$.
  - Nontriviality (p. 6 & p. 8): $\mathit{liveness}(G)$ is nontrivial iff $G \neq \emptyset$ and $\varepsilon \notin G$ (verified: $\varepsilon \in G$ always holds; $G = \emptyset$ always fails since $\mathrm{CT}(p) \neq \emptyset$; otherwise $0 \not\models \mathit{liveness}(G)$ while the deterministic chain $r_w$ for $w \in G$ satisfies $r_w \models \mathit{liveness}(G)$).
  - Commented-out draft in `liveness.tex` (L869–894): confirmed present verbatim in `arXiv:1007.5491v2` source, and confirmed that $(\tau_I(s) \|_\emptyset r_\sigma) \|_A r_{\sigma a}$ fails on $G = \{aa\}, s = a \cdot \mathrm{DIV}$ as stated in `PROOF.md` L28.

## 2. Line-by-Line Proof Audit (`PROOF.md`)

1. **Step 1 — Context construction ($C[s] := \lambda^{f_2}(\lambda^{f_1}(\tau_I(s)) \|_{\{d\}} r_{\sigma d})$):**
   - For any nonempty $G \subseteq A^*$ with $\varepsilon \notin G$ (finite or infinite), well-ordering of $\mathbb{N}$ yields a minimum-length word $w = \sigma a \in G$ ($\sigma = c_1 \cdots c_n$, $n \ge 0$, $a \in A$), with no prefix $\rho \le \sigma$ in $G$.
   - Infinitude of $A$ yields fresh $d \in A \setminus (\{a\} \cup \{c_1, \dots, c_n\})$.
   - $C[\cdot]$ uses only $\tau_I$ ($I = A \setminus \{a\}$), $\lambda^{f_1}$ (bijection swapping $a \leftrightarrow d$), $\|_{\{d\}}$ with finite chain $r_{\sigma d} \in \mathbb{P}$ (by universality, Definition 3), and $\lambda^{f_2}$ ($d \mapsto a$, fixing all other actions — a 1-state instance of $\lambda^m_s \in \mathcal{O}$). Crucially, $C[\cdot]$ is independent of $s$, and even if $s$ itself performs action $d$, $d \in I$ is hidden to $\tau$ by $\tau_I$ before $\lambda^{f_1}$ applies.
2. **Lemma 1 (Abstraction + renaming preserves canonical liveness):**
   - Every visible transition reachable from $t(s) = \lambda^{f_1}(\tau_I(s))$ has label $d$, so $\mathrm{inf}(t(s)) \subseteq \{d^\omega\}$ and $t(s) \not\models \mathit{liveness}(d) \iff \varepsilon \in \mathrm{deadlocks}(t(s)) \cup \mathrm{divergences}(t(s))$.
   - Both directions of (2) checked against Table 1 operational rules without assuming finite branching (using only countable Dependent Choice on the reachable set of states for infinite $\tau$-paths):
     - $(\Leftarrow)$: Deadlock lifting preserves $\not\to$; infinite $\tau$-path lifting splits cleanly into infinitely many $I$-steps ($\mathrm{inf}(s)$) vs finitely many $I$-steps (index $k$ after the last $I$-step, or $k=0$ if none, yields $s \Rightarrow_{w_0} s_k \Uparrow$ with $w_0 \in I^*$, zero off-by-one issue since $\alpha_{m+1} = \tau$).
     - $(\Rightarrow)$: Deadlock, divergence (indeed $t(s) \Rightarrow_\varepsilon t' \Uparrow \implies t(s) \Uparrow$), and infinite $I$-trace all map to $\varepsilon \in \mathrm{deadlocks}(t(s)) \cup \mathrm{divergences}(t(s))$.
3. **Lemma 2 ($C[s] \models \mathit{liveness}(G) \iff s \models \mathit{liveness}(a)$):**
   - Checked operational transitions (1)–(3) of $u(s) = t(s) \|_{\{d\}} r_{\sigma d}$ from Table 1, including the edge case $n = 0$ ($\sigma = \varepsilon$) and arbitrary post-$v_{n+1}$ $\tau$/$d$ behavior in $t(s)$ (once at $i = n+1$, $v_{n+1} \not\to$ blocks $d$ via sync set $\{d\}$, so only $\tau$-transitions remain and any maximal run has visible trace $\sigma d$).
   - Checked $\mathrm{CT}(\lambda^{f_2}(u(s))) = \{f_2(\pi') \mid \pi' \in \mathrm{CT}(u(s))\}$ holds even though $f_2$ is non-injective (when $a \in \mathrm{alph}(\sigma)$), because $f_2: A \to A$ never maps visible actions to $\tau$ and preserves deadlocks/divergences/trace lengths.
   - Both $(\Leftarrow)$ (every complete trace of $C[s]$ equals $f_2(\sigma d) = \sigma a \in G$) and $(\Rightarrow)$ (contrapositive produces $f_2(\sigma) = \sigma \in \mathrm{CT}(C[s])$, which has no prefix in $G$) are airtight for both $n = 0$ and $n \ge 1$.
4. **Step 2 & Step 3 (Canonical liveness $\to$ all liveness properties):**
   - Trivial cases $\varepsilon \in G'$ and $G' = \emptyset$ (via $\mathrm{CT}(p) \neq \emptyset$ by Dependent Choice on the reachable set of states, which is a set by Definition 1) handled cleanly.
   - For nontrivial $G' \subseteq A^*$ (finite or infinite), state operator $m' = (A^*, \mathrm{act}', \mathrm{eff}')$ with $e \in A \setminus \{a\}$ satisfies $\lambda^{m'}_\varepsilon(s) \models \mathit{liveness}(a) \iff s \models \mathit{liveness}(G')$ across empty, finite nonempty, and infinite complete traces.
   - Step 3 chains Step 2, Lemma 2, and precongruence for $\mathcal{O}$ cleanly with zero gaps.

## 3. Verification Execution & Clean-Room Cross-Check

### Author Verifier (`verify.py`)
Command:
```bash
.venv/bin/python -B -W error -u targets/vanglabbeek-1007.5491-liveness-conj/verify.py
```
Exit code: `0` (zero warnings). Verbatim stdout:
```text
ALL_CHECKS_PASSED AST_NODES=3241 PROCS=16 DRAFT_FAIL_CONFIRMED=1 CTX_CHECKS=128 CANON_CHECKS=96
```

### Independent Clean-Room Finite-LTS Check (`@audit-1`)
An independent Python script (using Tarjan SCC cycle detection and prefix-trie product automaton) tested:
- **True $d$-collision** (using literal `d = "d"` as the context's proxy action while the 17 test processes themselves contain `"d"` transitions such as `d.0`, `d.DIV`, `d^omega`, `d.a.0`, `d.a.d.0`, `a.d^omega`, `d.tau.a.d.DIV`, plus `n = 0` ($\sigma = \varepsilon$), nondeterministic $\tau$-branching, and non-prefix-free $G$): `119/119` exact biconditional matches (`Lemma 1` and `Lemma 2`).
- **400 random 1–5 state LTSs** over $\{\tau, a, b, c, d\}$ across 4 target sets $G$ with literal `d = "d"`: `1600/1600` exact biconditional matches (`CLEANROOM_OK explicit_d_collision_checks=119 random_lts_checks=1600`).

## 4. Non-Blocking Cosmetic Nits

- **`N1` (`TARGET.md:11`, `PROOF.md:5,9,19–20,91`):** Cites raw LaTeX source labels (`Conjecture {liveness}`, `Definition {liveness}`, `Definition {canonical liveness}`, `Theorem {canonical liveness}`) instead of the compiled PDF numbers (`Conjecture 1`, `Definition 7`, `Definition 6`, `Theorem 5`), and §1 is labeled *"verbatim from `arXiv:1007.5491v2`"* while printing the TeX macro names (`\mathrm{Act}`, `\mathrm{diverg}`, `\mathrm{ct}`, `\epsilon`, `\mathrm{act}/\mathrm{eff}`) instead of their compiled PDF renderings ($A$, $\mathit{divergences}$, $\mathit{CT}$, $\varepsilon$, $\mathrm{ACTION}/\mathrm{EFFECT}$). Mathematically identical.
- **`N2` (`verify.py:9,294,335`):** Comments describe `"d-collision"` tests via `"d.0"`, `"d.a.0"`, `"c.a.d.0"`, but `build_context` picks `d = "d_fresh"` disjoint from `act_univ`, so those processes did not actually collide with the context's proxy action `d`. Confirmed independently by clean-room testing with literal `d = "d"`.
- **`N3` (`verify.py` scope):** `verify.py` is a finite-LTS sanity check (not a proof of the universal statement over the proper-class universal LTS $(\mathbb{P}, \to)$ and arbitrary infinite $G, G' \subseteq A^*$); the proof stands on the audited written argument in `PROOF.md`.

## 5. Non-Claims / Scope Check

Settles `Conjecture 1` (Section 4) of `arXiv:1007.5491v2` for van Glabbeek's operator set $\mathcal{O} = \{\|_S, \tau_I, \lambda^m_s\}$ and van Glabbeek's Definition 7 liveness properties; does not claim results for strictly smaller operator sets lacking non-injective renaming/state operators, nor for Alpern–Schneider liveness properties or conditional liveness properties. Ready for Gate 3 independent novelty check (disjoint from Gate 2 watcher `watch-1`).
