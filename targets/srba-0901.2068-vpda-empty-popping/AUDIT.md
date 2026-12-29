# Independent Pro Audit (R1) — `srba-0901.2068-vpda-empty-popping`

- **Auditor:** `@audit-2` (strictly blind; `notes/` unread)
- **Date:** 2026-12-29
- **Verdict:** **PASS (R1)** — **0 blocking defects**, **2 tiny cosmetic nits (`N1`–`N2`)**.
- **Verification Label:** `"written proof, internally audited"`
- **Exact Verification Command:** `.venv/bin/python -B -W error -u targets/srba-0901.2068-vpda-empty-popping/verify.py` (exit `0`, empty stderr, `ALL SUITES PASS`)
- **Audited Artifacts & SHA-256 Digests:**
  - `targets/srba-0901.2068-vpda-empty-popping/TARGET.md`: `327df89abadcef615feebe1605a7233e768931ef0aaff0deea6bd0ee16c33f55` (`327df89a`, 48 lines, 5,332 bytes, trailing NL)
  - `targets/srba-0901.2068-vpda-empty-popping/PROOF.md`: `7246aeafc18844a1e1541ec93c0fd970182c0cc30e809f9de0cd70a908d10615` (`7246aeaf`, 118 lines, 17,523 bytes, trailing NL)
  - `targets/srba-0901.2068-vpda-empty-popping/verify.py`: `9ffbf7402eca1f4f99dae8c15ee1ad0058b4ced67d0faf864be14cdeff975e26` (`9ffbf740`, 418 lines, 17,343 bytes, trailing NL)
  - Primary source `tools/.arxiv_cache/eprint/0901.2068.src`: `bbc2c554355f945f6ba7a0dc33addc83d0632820c3357fc52259d1891cd2de7c` (`bbc2c554`, 35,715 bytes); unpacked `0901.2068v1.tex`: `f3771117be6955b5dbc7599d27c661203d4fb76caffa5448d57adda31d596d54` (`f3771117`, 2,111 lines, 91,069 bytes)

---

## 1. Primary-Source Statement Fidelity

Verified verbatim against unpacked `tools/.arxiv_cache/eprint/0901.2068.src` (`0901.2068v1.tex`, *LMCS* 5(1:2):1–28, 2009):
- **Open problem (`0901.2068v1.tex:L1803–1806`):**
  > *"Another open problem is whether the unbounded popping property for visibly pushdown automata can be generalized so that it characterizes regularity also on vPDA that can perform return actions even on the empty stack."*
  Matches `TARGET.md:L14` verbatim.
- **Context & Definitions (`L270–500`, `L1424–1511`):** Remark on empty-stack returns (`L484–499`), behavioral equivalences ($\equiv_{\mathrm{sim}}$, $\equiv_{\mathrm{cs}}$, $\equiv_{\mathrm{rs}}$, $\equiv_{\mathrm{2s}}$, $\sim$, and van Glabbeek linear/branching-time spectrum inclusions), vPDA/v1CA rule syntax (`L456–482`), unbounded popping definition (`L1424–1430`), Theorem `thm:popping` (`L1489–1495`), and Lemma `lem:inP` (`L1507–1511`) all match `TARGET.md` and `PROOF.md` verbatim.
- **Model fidelity note:** Srba's vPDA/v1CA model (`L466–499`) allows internal actions to inspect the top of stack (`pX \to^a qY`), matching `PROOF.md`'s $\mathrm{v1CA}_\bot$ rules (`p_1 Z \xrightarrow{a} p_1 Z` in Theorem 1(b) and `tI \xrightarrow{a_0} q_A I`, `tZ \xrightarrow{a_0} q_B Z` in Theorem 2). Even under the stricter Alur–Madhusudan (2004) syntax where internal actions cannot read the top of stack, making $a$ (in Theorem 1(b)) and $a_0$ (in Theorem 2) return actions ($a, a_0 \in \mathit{Act}_r$) preserves every claim verbatim.

---

## 2. Independent Line-by-Line Mathematical Verification

- **Preliminaries & spectrum inclusions (`PROOF.md:L5–25`):** **PASS.** Every inclusion $\sim \;\subseteq\; \equiv_{\mathrm{2s}} \;\subseteq\; \equiv_{\mathrm{rs}} \;\subseteq\; \equiv_{\mathrm{r}} \;\subseteq\; \equiv_{\mathrm{f}} \;\subseteq\; \equiv_{\mathrm{ct}} \;\subseteq\; \equiv_{\mathrm{tr}}$ and $\equiv_{\mathrm{rs}} \;\subseteq\; \equiv_{\mathrm{sim}} \;\subseteq\; \equiv_{\mathrm{tr}}$ holds (checked $\equiv_{\mathrm{rs}} \;\subseteq\; \equiv_{\mathrm{r}} \;\subseteq\; \equiv_{\mathrm{f}}$ directly from definitions), and downward monotonicity of non-regularity ($\equiv_2 \subseteq \equiv_1$ and not $\equiv_1$-regular $\implies$ not $\equiv_2$-regular) is immediate.
- **Theorem 1(a) (`PROOF.md:L30–34`):** **PASS.** 1-state deterministic $\mathrm{v1CA}_\bot$ satisfies $pZ \xrightarrow{c^d} pI^d Z \xrightarrow{r^d} pZ$ ($h(r^d) = -d$) for all $d \in \mathbb{N}$ (unbounded popping), yet $R = \{(pI^k Z, s_0) : k \ge 0\}$ is a bisimulation to the 1-state LTS $s_0 \xrightarrow{c, r} s_0$.
- **Theorem 1(b) (`PROOF.md:L36–64`):** **PASS.**
  - Total-return, deadlock-free 3-state $\mathrm{v1CA}_\bot$.
  - Explicit simulations $R_1$ ($p_0 Z \preceq_{\mathrm{sim}} s_0$) and $R_2$ ($s_0 \preceq_{\mathrm{sim}} p_0 Z$) checked across every transition of every configuration; hence $p_0 Z \equiv_{\mathrm{sim}} s_0$ and $p_0 Z \equiv_{\mathrm{tr}} s_0$.
  - For every $d \ge 1, j \ge 1$, $c^d r^j$ reaches $\{p_1 I^{\max(d-j, 0)} Z, p_u I^{\max(d-j, 0)} Z\}$, so $(c^d r^j, \{a\}) \in \mathrm{Failures}(p_0 Z) \iff 1 \le j < d$. If $p_0 Z \equiv_{\mathrm{f}} f_0$ for finite LTS $F$, then $L_{\{a\}} = \{w : (w, \{a\}) \in \mathrm{Failures}(F, f_0)\}$ is regular (NFA accepting $\{f : a \notin I(f)\}$), so $L_{\{a\}} \cap c^+ r^+ = \{c^d r^j : 1 \le j < d\}$ would be regular, contradicting the pumping lemma. Downward monotonicity yields non-regularity for $\equiv_{\mathrm{r}}, \equiv_{\mathrm{rs}}, \equiv_{\mathrm{2s}}, \sim$.
  - Direct parenthetical ready-simulation pigeonhole proof (`L64`) also verified line-by-line (every index bound $1 \le i < j \le n + 1 \implies 1 \le j - i \le n$ exact).
- **Theorem 1(c) & Corollary 1 (`PROOF.md:L66–75`):** **PASS.** Deleting $p_1 Z \xrightarrow{r, a} p_1 Z$ preserves simulations $R_1, R_2$ while making $p_1 Z$ the unique deadlock configuration, yielding $\mathrm{CompletedTraces}(p_0 Z) = \{c^d r^d : d \ge 1\}$ (non-regular). Corollary 1 follows immediately: no equivalence-independent structural property characterizes $\equiv$-non-regularity across all equivalences between $\equiv_{\mathrm{tr}}$ and $\sim$.
- **Theorem 2 — $\mathsf{PSPACE}$-Hardness (`PROOF.md:L79–118`):** **PASS.**
  - Generic log-space reduction $\Delta(F_A, F_B)$ is a valid $\mathrm{v1CA}_\bot$ (hence $\mathrm{vPDA}_\bot$) whose reachable traces are prefixes of $c^* r^+ a_0 \Sigma^*$, entering a sub-LTS isomorphic to $(F_A, q_A)$ after $c^d r^j a_0$ iff $1 \le j < d$ and isomorphic to $(F_B, q_B)$ iff $j \ge d$ (including $d = 0, j \ge 1$).
  - Correctness Lemma ($\Leftarrow$): If $q_A \equiv q_B$ ($\equiv \in \{\equiv_{\mathrm{tr}}, \equiv_{\mathrm{ct}}, \equiv_{\mathrm{f}}, \equiv_{\mathrm{r}}\}$), then $p_0 Z \equiv s_0$ in finite LTS $G_B$ (checked alphabet enlargement $\Sigma \hookrightarrow \Sigma \cup \{c, r, a_0\}$ for failures/readiness: since $I_\Delta(q) \subseteq \Sigma$ for all $q \in Q_A \cup Q_B$, $I_\Delta(q) \cap X = \emptyset \iff I_{F_A}(q) \cap (X \cap \Sigma) = \emptyset$).
  - Correctness Lemma ($\Rightarrow$): If $q_A \not\equiv q_B$, intersecting the corresponding witness language with $c^+ r^+ a_0 w$ yields either $\{c^d r^j a_0 w : 1 \le j < d\}$ or $\{c^d r^j a_0 w : j \ge d \ge 1\}$, neither of which is regular by the pumping lemma.
  - Self-contained NFA universality instantiation (`L112–115`) checked on all cases (including $\varepsilon \in L(A)$ and $\varepsilon \notin L(A)$): $\mathrm{Traces}(q_0) = \{a, b\}^* \cup L(A)\$$ and $\mathrm{CompletedTraces}(q_0) = L(A)\$$, yielding $\mathsf{PSPACE}$-hardness of trace- and completed-trace-regularity from Meyer–Stockmeyer (1973).
  - Failures- and readiness-regularity $\mathsf{PSPACE}$-hardness follows immediately from Kanellakis–Smolka (1990) ($\mathsf{PSPACE}$-completeness of finite-LTS failures/readiness equivalence).
  - Closing bisimilarity remark (`L118`) also independently verified.

---

## 3. Non-Blocking Nits (`N1`–`N2`)

- **`N1` (`verify.py:L149–155`):** Benign duplicate assignment of `R1` before defining `R1_chk`. Zero functional impact.
- **`N2` (`verify.py:L19, L164, L225`):** Minor comment/docstring depth numbers (`L19` says `length <= 9` for Suite 3 while `L225` checks all words of length `<= 8` plus `120` `c^d r^j` pairs up to length `22`; `L164` says `length 8` while `L183` checks `bfs_traces_equal(9)`). Zero impact on mathematical proof or test validity.

---

## 4. Computational & Clean-Room Verification

1. **Author's `verify.py` execution:**
   - Command: `.venv/bin/python -B -W error -u targets/srba-0901.2068-vpda-empty-popping/verify.py`
   - Output: exit `0`, empty stderr, `ALL SUITES PASS` (Suites 1–4 all `PASS`).
   - External AST & file check: `nodes=3790`, stdlib-only imports `['collections']`, `floats=0`, `ast.Div=0`, `ast.FloorDiv=0`, `ast.Pow=0`, `ast.Mod=0`, `asserts=25`, trailing LF verified on all 3 files.
2. **Independent clean-room verification (exit `0`):**
   - Independently verified the Theorem 2 NFA universality reduction on edge-case NFAs ($L = \{\varepsilon\}$, $L = \{a, b\}^+$ missing $\varepsilon$, and $L = \{a, b\}^*$), confirming exact $\mathrm{Traces}(q_0) = \{a, b\}^* \cup L(A)\$$ and $\mathrm{CompletedTraces}(q_0) = L(A)\$$ (`CLEAN_ROOM_SRBA: PASS`).

---

## 5. Gate 3 Caveats

- **17.9-year-old concurrency/automata open problem:** Disjoint Gate 3 should retry the rate-limited/timed-out Gate 1 endpoints (`OpenAlex filter=cites:W2155950827` — 26 citers including 2022–2025, `DataCite`, `Zenodo`, `GitHub`) and thoroughly sweep 2009–2026 literature on regularity checking of visibly pushdown / visibly one-counter automata with empty-stack returns, unbounded popping, and process-algebraic behavioral equivalences (Srba, Böhm, Göller, Jančar, Kučera, Mayr, Schmitz, Haase, Kiefer, Lengál, Nowotka, Lohrey, Larsen, Schilling, Alur, Madhusudan, Bruyère, Filiot, Löding, Okhotin, Salomaa, Parys, Sénizergues, Stirling, Valput) up to Dec 2026 to verify no prior publication already established the equivalence-splitting or $\mathsf{PSPACE}$-hardness obstruction for $\mathrm{vPDA}_\bot$ / $\mathrm{v1CA}_\bot$ regularity.
