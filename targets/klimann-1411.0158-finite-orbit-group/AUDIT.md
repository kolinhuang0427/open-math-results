---
target: klimann-1411.0158-finite-orbit-group
auditor: neon-audit-5
model: gemini-4-neon-2-high
round: 1
date_utc: 2026-12-28T05:04Z
verdict: PASS
label: "written proof, internally audited"
blind: true
notes_read: false
---

# Blind Adversarial Audit (R1): `klimann-1411.0158-finite-orbit-group`

## 1. Verdict & Verification Label

- **Verdict:** **PASS** (no blocking defects; `COUNTEREXAMPLE.md` rigorously disproves the exact conjecture of `arXiv:1411.0158v2` §2, lines `L462–464`).
- **Verification label:** `written proof, internally audited` — explicitly, a disproof via a finite counterexample ($G \cong S_3$) whose orbit-group element $a \in G_{\mathcal{O}}$ has **infinite order** established by a complete written induction proof, supported by exact zero-float computation in `verify.py` across the finite witness and finite truncations ($d \le 10$, $k \le 8$). *(Not peer review; not Lean 4 formalized; not labeled `counterexample, verified by exact computation` alone because infinite order for all $k \ge 0$ rests on the written proof rather than finite enumeration alone.)*
- **Blinding & file hygiene:** Inspected **only** `targets/klimann-1411.0158-finite-orbit-group/{TARGET.md,COUNTEREXAMPLE.md,verify.py}` and the primary arXiv source. `notes/` was **not** read or listed. None of `TARGET.md`, `COUNTEREXAMPLE.md`, or `verify.py` were modified.

## 2. Primary Source Verification (Verbatim)

- **Archive checked:** `tools/.arxiv_cache/eprint/1411.0158.src` (gzip-compressed tar, SHA-256 `ac7f1dfe41261afcc228134d9c7f41f68d6ecf6ed05162988ae2e4ccf48d444e`), containing `orbitautomaton.tex` (1158 lines).
- **Metadata checked:** `tools/.arxiv_cache/abs/1411.0158.html` confirms latest version is **`v2`** (`Wed, 3 Dec 2014 04:34:52 UTC`; `v1`: `Sat, 1 Nov 2014 19:24:28 UTC`; comment: *"19 pages, 9 figures; example with Bellaterra group added; references updated"*).
- **Exact conjecture quote (`orbitautomaton.tex`, Section 2 `\section{Orbit Automaton}`, lines `L462–464`):**
  > `\begin{conjecture}`
  > `For each finite automaton group $G$ all of the orbit groups of $G$ are finite.`
  > `\end{conjecture}`
  Matches `TARGET.md` and `COUNTEREXAMPLE.md` **verbatim**. A full-file grep confirms this is the **only** conjecture/open question in `orbitautomaton.tex`.
- **Definitions & conventions verified across the full body (Sections 1–3, `L1–L1158`):**
  - Definition 1 (`L190–198`, finite/invertible Mealy automaton) & Definition 2 (`L219–221`, automaton group): no restriction on alphabet size $|X|$ beyond finiteness (indeed `Example \ref{ex-belleterra}` uses $|X| = 3$ and §§3.1–3.2 use $|X| = 4$), and no requirement that the generating automaton be connected.
  - Action convention (`L266`): $gh(a) = h(g(a))$; section composition (`L275`): $g|_v = g_1|_v \cdot g_2|_{g_1(v)} \cdots g_n|_{g_1\cdots g_{n-1}(v)}$; wreath recursion (`L284`): $g \mapsto (g_1, \dots, g_{|X|})\lambda(g)$.
  - Reversibility/bireversibility (Definition, `L312–315`): $\mathcal{A}$ reversible iff $\hat{\mathcal{A}}$ invertible; bireversible iff invertible, reversible, and $\mathcal{A}^{-1}$ reversible.
  - Maximum transitivity level (`L360–365`), orbital tree $T_{\mathcal{O}}$ (`L372–376`, with "subword" confirmed to mean contiguous factor by `L388` and `L542`), Lemma `lem:structureTO` (`L381–397`), $\overline{G} = G/\mathrm{Stab}_G(T_{\mathcal{O}})$ (`L400`), $\psi_v : T_v \to Y^*$ with children ordered increasingly (`L404–406`), orbit-group definition $G_{\mathcal{O}} = \langle (\overline{g|_v})_v : g \in G, v \in X^{\mathrm{t}(G)} \rangle < \mathrm{Aut}(Y^*)$ (`L420`, `L454`), wreath recursion `eqn:orbit_aut` (`L427`, `L435`), and Remarks `rem:infinite` (`L457–460`) & `rem:symmetric` (`L508–511`).
  - Context (`rem:infinite`, `L459`) confirms *"finite automaton group"* unambiguously means an automaton group of finite cardinality, and confirms $G_{\mathcal{O}}$ intentionally includes all $(\overline{g|_v})_v$ (not merely elements fixing $v$).
- **Published VoR caveat (CrossRef / Unpaywall / ScienceDirect):**
  - CrossRef `10.1016/j.jalgebra.2015.07.003`: *Journal of Algebra* **445**, pp. 433–457 (Jan 2016), PII `S0021869315003397`, `is-referenced-by-count: 8`, `update-to: None`.
  - Unpaywall lists `https://www.sciencedirect.com/science/article/pii/S0021869315003397/pdf` as an Elsevier open-archive `publishedVersion` (note `TARGET.md` L32 describes it as *"paywalled"*), but a direct request returned **HTTP `403`** (bot/WAF block; not bypassed). HAL API returned 0 matching records for this title. Accordingly, the published VoR PDF was **not** opened, leaving a residual risk (flagged for Gate 3 / coordinator) that the conjecture could have been modified or removed between `1411.0158v2` (Dec 2014) and acceptance (July 2015) / publication (Jan 2016). No erratum or corrigendum was found in CrossRef or web search.

## 3. Adversarial Audit of `COUNTEREXAMPLE.md`

Every step of the counterexample and proof was checked independently and found **sound**:

1. **Construction of $\mathcal{A}$ and $G$:** Over $X = \{0, 1, 2\}$ ($0 < 1 < 2$), $Q = \{s_1, s_2\}$ with $s_1 = (s_1, s_1, s_1)(0\;1)$ and $s_2 = (s_2, s_2, s_2)(0\;1\;2)$ is a valid 2-state finite Mealy automaton. It is invertible (both $(0\;1)$ and $(0\;1\;2)$ are permutations), reversible (dual transition map on $Q$ is $\mathrm{id}_Q$ for every $x \in X$), bireversible ($\mathcal{A}^{-1}$ also has transition map $\mathrm{id}$ for every output letter), and minimal ($s_1(2) = 2 \ne 0 = s_2(2)$). Every $g \in G = \langle s_1, s_2 \rangle \cong S_3$ acts diagonally with $g|_v = g$ for all $v \in X^*$, and $|G| = 6 < \infty$. (Note: $\mathcal{A}$ is disconnected, which is permitted; see M3 below.)
2. **Step 1 (transitivity level & orbital tree):** $G$ acts transitively on $X^0$ and $X^1$. On $X^2$, diagonal action preserves equality of coordinates, partitioning $X^2$ into $\{00, 11, 22\}$ (size 3) and $\mathcal{O} = \{01, 02, 10, 12, 20, 21\}$ (size 6, transitive by 2-transitivity of $S_3$). Thus $\mathrm{t}(G) = 1$, $k = 6/3 = 2$, $T_{\mathcal{O}}$ consists of all words over $X$ with no two equal consecutive letters, and $\mathrm{Stab}_G(T_{\mathcal{O}}) = \{\mathrm{id}\}$ since $X^1 \subset T_{\mathcal{O}}$ and $S_3$ acts faithfully on $X^1$.
3. **Step 2 (orbit-group generators):** With $Y = \{1, 2\}$, $0 < 1 < 2$, and $a = (\overline{s_2|_0})_0$, $b = (\overline{s_2|_1})_1$, $c = (\overline{s_2|_2})_2 \in G_{\mathcal{O}}$, both `eqn:orbit_aut` (`L427`, `L435`) and direct evaluation of $\psi_{s_2(v)} \circ s_2 \circ \psi_v^{-1}$ give:
   $$a = (b, c)(1\;2), \qquad b = (a, c)(1\;2), \qquad c = (a, b).$$
   Moreover, because $g \mapsto \overline{g|_v} = g$ is injective on $G$, the paper's general-case overloaded notation $(\overline{g|_v})_v$ (`L414`) causes no ambiguity here ($s_2$ is the unique element of $G$ with section $s_2$).
   *(Independent cross-check of the minimization: the wreath recursion yields $a = b =: \alpha$ with $\alpha = (\alpha, c)(1\;2)$ and $c = (\alpha, \alpha)$. Under `L266`, $\alpha^2 c = c \alpha^2 = \alpha c \alpha = \mathrm{id}$—consistent with $\tau_0(\overline{s_2}^3) = abc = \mathrm{id}$—so $c = \alpha^{-2}$ and $\alpha^2 = (\alpha^{-1}, \alpha^{-1})$, immediately giving $\alpha^{2^k}$ equal to $\alpha^{(-1)^k}$ at every vertex of level $k$.)*
4. **Step 3 (infinite order of $a$):**
   - **Lemma:** If $n_a(w) + n_b(w)$ is odd, $\lambda(w) = (1\;2)$, so $\lambda(w^2) = \mathrm{id}$ and `L275` yields $w^2|_1 = w|_1 \cdot w|_2$. Since each prefix $g_1 \cdots g_{t-1}$ acts bijectively on $\{1, 2\}$, $\{p_t, q_t\} = \{1, 2\}$, so position $t$ contributes the exact multiset $\{g_t|_1, g_t|_2\}$ to the concatenated word $w' \in \{a, b, c\}^*$. Summing over $t = 1, \dots, r$ yields $(n_b + n_c, n_a + n_c, n_a + n_b)$. **Airtight.**
   - **Claim:** Induction on $k \ge 0$ (`k = 0`: $(1, 0, 0)$; `k = 0 -> 1`: $(0, 1, 1)$; `k >= 1 -> k+1`: $(2, 1, 1) \equiv (0, 1, 1) \pmod 2$) correctly uses $a^{2^k}(1^k) = 1^k$ and `L275` to show $a^{2^{k+1}}$ fixes $1^k$ with section $w_k^2$, hence fixes $1^{k+1}$ with section $w_{k+1} = w_k^2|_1$. **Airtight.**
   - **Infinite order:** $\lambda(w_k) = (1\;2) \implies a^{2^k}(1^{k+1}) = 1^k 2 \ne 1^{k+1}$. Since the automorphism group of the depth-$(k+1)$ binary tree has order $2^{2^{k+1}-1}$, the induced order of $a$ on level $k+1$ is a power of $2$ not dividing $2^k$, hence $\ge 2^{k+1}$. Since $k \ge 0$ is arbitrary, $a$ has infinite order, so $|G_{\mathcal{O}}| = \infty$. **Airtight.**
5. **Step 2 parenthetical note & Remarks 1–3:**
   - All 6 total orders $u_0 \prec u_1 \prec u_2$ on $\{0, 1, 2\}$: the 3-cycle $s_2$ is either $(u_0\;u_1\;u_2)$ ($v_{\mathrm{id}} = u_2$, placed at child index 2 for both $u_0, u_1$) or $(u_0\;u_2\;u_1)$ ($v_{\mathrm{id}} = u_0$, placed at child index 1 for both $u_1, u_2$). Both match the $(a, b, c)$ wreath recursion up to relabeling $(a, b, c)$ and/or swapping $1 \leftrightarrow 2$. **Exact.**
   - Remark 1 ($Q$-independence for fixed diagonal $G < \mathrm{Aut}(X^*)$): **exact** by `L420`.
   - Remark 3 ($S_3$ cyclic $\psi_v$ gives $(\overline{s_2})_v = \mathrm{id}$ and $(\overline{s_1})_v$ = diagonal $(1\;2)$, hence $G_{\mathcal{O}} \cong C_2$; $S_4$ counts $189/216$, $192/216$, and $243 = 3^5$): **verified** (see Check 8 and M4).

## 4. Non-Blocking Minor Nits & Transparency Notes

- **M1 (LaTeX macro-name drift):** `orbitautomaton.tex` defines `\newcommand{\cw}{\mathrm{t}}` (`L56`) and `\newcommand{\St}{\mathop{\rm Stab}}` (`L26`). The paper therefore typesets $\mathrm{t}(G)$ and $\mathrm{Stab}_G(T_{\mathcal{O}})$, whereas `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py` write $\mathrm{cw}(G)$ and $\mathrm{St}_G(T_{\mathcal{O}})$. Purely cosmetic.
- **M2 (Truncated-tree notation):** `COUNTEREXAMPLE.md` L78 writes *"On the finite binary tree $Y^{k+1}$, the automorphism group $\mathrm{Aut}(Y^{k+1})$ ... of order $2^{2^{k+1}-1}$"*; strictly $Y^{k+1}$ denotes level $k+1$ while the depth-$(k+1)$ binary tree is $Y^{\le k+1}$ (unambiguous in context).
- **M3 (Paper's `L413` shorthand & disconnected $\mathcal{A}$):** `orbitautomaton.tex` `L409`/`L413` writes $\psi_{\bar g(v)}(\overline{g|_v}(\psi_v^{-1}(u)))$ as shorthand for $\psi_{\bar g(v)}(\bar g(\psi_v^{-1}(u))) = \psi_{\bar g(v)}(\bar g(v)\,\overline{g|_v}(w))$ where $\psi_v^{-1}(u) = vw$; `verify.py` implements the latter, matching `Theorem \ref{thm:orbit_group}` (`L427`) and `Example \ref{ex-belleterra}` (`L559–561`). Note also that $\mathcal{A}$ is disconnected (two 1-state self-loop components); `orbitautomaton.tex` imposes no connectedness assumption on $G$ or its generating automaton in Sections 1–2.
- **M4 (`TARGET.md` metadata, Remark 3 wording, `verify.py` stdout):**
  - `TARGET.md` still has `status: screened` (held per `#1071`; Gate 2 pre-check `PASS` `#1167`, `watch-2`) rather than `status: candidate`, and has no separate Gate 2 receipt block beyond the Verdict mention.
  - Remark 3's phrase *"arbitrary non-order bijections $\psi_v$"* specifically means last-letter-dependent child orderings $X \setminus \{v\} \xrightarrow{\sim} Y$ (the class preserving the orbit-automaton construction).
  - `verify.py` prints plain `PASS` (matching `CHARTER.md`, older Dec 21 format without inline `AST_SELF_AUDIT` banner).

## 5. Mechanical & Independent Verification

1. **Direct execution of `verify.py`:**
   ```text
   $ .venv/bin/python -B -W error -u targets/klimann-1411.0158-finite-orbit-group/verify.py
   PASS
   (exit code 0)
   ```
   Code-reviewed all 271 lines of `verify.py` (Checks 1–8); all assertions directly test the stated claims (using `0, 1` to index `Y = {1, 2}` and `divmod` for exact `lcm` in Check 8).
2. **Independent AST audit of `verify.py`:**
   - Imports: `['collections', 'itertools']` (pure stdlib).
   - Floats / complex literals / `ast.Div` (`/`) / `float` / `complex` / `eval` / `exec`: `[]` (strictly zero-float exact integer arithmetic).
3. **Independent Python checks (run separately via stdin, `.venv/bin/python -B -W error -u`):**
   - `RAW_ALPHA_EQ_BETA_AND_A2_EQ_AINV_OK (d=1..8)`: confirmed from raw $\psi_{\bar g(v)}(\bar g(\psi_v^{-1}(u)))$ on all $u \in \{0, 1\}^d$ ($d = 1..8$) that $a(u) = b(u)$, $c(a(a(u))) = u$, and $a^2(b_1 u') = b_1 a^{-1}(u')$.
   - `CYCLIC_S3_GO_SIZE (d=5): 2`: confirmed cyclic child orderings yield $|G_{\mathcal{O}}|_{Y^5}| = 2$ across all $6 \times 3 = 18$ generators $(\overline{g|_v})_v$.
   - `S4_STD_ORBIT_3^d_OK (d=1..5)` and `S4_A3_EQ_AINV_OK (d=1..5)`: confirmed for $S_4$ with $g = (0\;1\;2\;3)$ and standard increasing order that $g_0 = g_1 = g_2$, $g_3 = g_0^{-3}$, $g_0^3 = (g_0^{-1}, g_0^{-1}, g_0^{-1})$, and orbit length of $1^d$ under $g_0$ is $3^d$ for $d = 1..5$.
   - `ALL_6_ORDERS_ORBIT_64_OK`: confirmed all 6 total orders on $\{0, 1, 2\}$ give exact orbit length $64 = 2^6$ of $1^6$ for each swap generator.
