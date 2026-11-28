# Independent Blind Audit — `targets/korten-2611.33356-lossycode-local-apx1/`

- **Auditor:** `audit-2` (independent blind Pro audit)
- **Target:** `arXiv:2611.33356v1` (Oliver Korten, Jiatu Li, Igor C. Oliveira, and Hanlin Ren, *"Approximate Counting and the Provability of Combinatorial Principles"*, submitted Tue, 24 Nov 2026 `19:45:07 UTC`; sole version `[v1]`; arXiv subjects `Logic in Computer Science (cs.LO); Computational Complexity (cs.CC)`), Section 1 (`intro.tex` L155–158) and Section 4.2 (`TFNP-APX1.tex`, Definition 4.5 / `\label{def: IAG APX}`, L96–100).
- **Verdict:** **PASS** — Charter label: **`written proof, internally audited`**.

## Blindness & File Fingerprints

Audit was performed strictly blind to author `verify.py` and non-`check-check-3.*` scratch notes. Only the following files, primary TeX source (`tools/.arxiv_cache/eprint/2611.33356/`), live arXiv abstract metadata (`tools/arxiv_fetch.py abs 2611.33356 --no-cache`), and existence of Gate 2 receipts (`notes/novelty-gate2-watch-{1,5,6}.md`) were inspected:

| File | MD5 |
| --- | --- |
| `targets/korten-2611.33356-lossycode-local-apx1/TARGET.md` | `060b9a5dfb7238f84f367426f6be5e72` |
| `targets/korten-2611.33356-lossycode-local-apx1/PROOF.md` | `0605edc130d4fe58d68f69c9bf7c974c` |
| `targets/korten-2611.33356-lossycode-local-apx1/notes/check-check-3.md` | `43a3def64441685f21c0c53665489ed8` |
| `targets/korten-2611.33356-lossycode-local-apx1/notes/check-check-3.py` | `85de0a782fb6c9132b17a7e12ef131a4` |

## 1. Primary Source, Live Metadata, Compiled Numbering & Honest Scoping

- **Live arXiv metadata (`tools/arxiv_fetch.py abs 2611.33356 --no-cache`):** Confirmed title *"Approximate Counting and the Provability of Combinatorial Principles"*, authors Oliver Korten, Jiatu Li, Igor C. Oliveira, Hanlin Ren, sole version `[v1]` (`Tue, 24 Nov 2026 19:45:07 UTC`), subjects `Logic in Computer Science (cs.LO); Computational Complexity (cs.CC)`.
- **Verbatim quotes:** Both quotes in `TARGET.md` (L17–23) and `PROOF.md` (L7–11) match `intro.tex` L155–158 and `TFNP-APX1.tex` L96–100 verbatim.
- **Compiled shared-counter numbering (`main.tex` `\input` expansion + `header.tex` L52–76):** Verified exact match for every cited item: `Theorem 1.5` (`thm:intro_retraction`), `Theorem 1.9` (`thm:intro-riis`), `Proposition 3.1` (`prop: mAPX extension`), `Definition 4.5` (`def: IAG APX`), `Lemma 4.6` (`lmm: witnessing TFNP`), `Theorem 5.14` (`thm: ub WPHP`), `Definition 6.2` (`def:game`), and `Theorem 6.3` (`thm:riis:main` / `eq:riis:main-bound`).
- **Honest scoping:** `TARGET.md` (L9–13, L27) and `PROOF.md` (L12–21) cleanly distinguish:
  1. The authors' bounded-arithmetic unprovability $\mathsf{APX}_1(f, g) \nvdash \mathrm{rwPHP}(f, g)$ (Theorem 1.5, and any separate bounded-arithmetic unprovability work such as `joshlf/pnp`), which only rules out reductions provable inside $\mathsf{APX}_1(f, g)$;
  2. What is proved here unconditionally: relativized $\mathrm{Local}(\mathsf{APX}_1)^O \le_p^m \mathrm{LossyCode}^O$ (Theorem 1), exponential black-box lower bounds $2^{n/9}$ / $2^{n/11}$ (Theorems 2–3), and a fixed Type-1 oracle $O = (f, g)$ separating $\mathrm{LossyCode}^O, \mathrm{WeakPigeon}^O, \mathrm{Local}(\mathsf{APX}_1^*)^O \not\le_p^T \mathrm{Local}(\mathsf{APX}_1)^O$ (Theorem 4 & Corollary 5);
  3. What remains open: unrelativized $\mathsf{APX}_1 \vdash^? \mathrm{rwPHP}$ and unrelativized (non-relativizing / white-box) $\mathrm{LossyCode} \le_p^? \mathrm{Local}(\mathsf{APX}_1)$.
- **Gate 2 receipts on disk:** Confirmed `notes/novelty-gate2-watch-{1,5,6}.md` all exist (`PASS` x3).

## 2. Adversarial Proof Verification

### Theorem 1 ($\mathrm{Local}(\mathsf{APX}_1)^O \le_p^m \mathrm{LossyCode}^O$, `PROOF.md` §2)
- **Relativized definition fidelity:** `PROOF.md` L32–38 faithfully matches `TFNP-APX1.tex` Def 4.5 and `APX.tex` §3.2 (L94–106): $M_1, \dots, M_{k+1}$ and $C_1, \dots, C_k$ are $O$-oracle Boolean circuits with no $\mathsf{P}$-gates.
- **Empirical simulation & dyadic rounding:** For $r_j = \lceil \log_2 \max(1, \|\Delta_j\|) \rceil$, $|q - \mathrm{round}_{r_j}(q)| \le \frac{1}{2\|\Delta_j\|}$ (for $\|\Delta_j\| \ge 1$), $\mathrm{round}_{r_j}$ preserves $\{0, 1\}$, and encoding length satisfies Basic Axiom $\|p_j\| \le \|C_j\| + 2\|\Delta_j\|$ across all $\|\Delta_j\| \ge 0$. Repeated-query agreement, Basic, Boundary, and Precision Consistency always hold (leaving only Local Consistency violations, which are vacuous for $S = 2$ since $2\delta + 1/\|B\| > 1$, so every $\mathcal{D}$ is good at $S = 2$).
- **Bias identity, Hoeffding bound, and explicit circuits $(E^O, D^O)$:** Verified the bias identity across all $8$ triples in $\{0, 1\}^3$, both sign cases $\sigma \in \{0, 1\}$ yielding $\|e\|_1 < m_0/2 - m/S$ and $m_0 > 2m/S = S R_{\mathrm{save}} \ge 2 R_{\mathrm{save}}$, Hoeffding cardinality bound $|\mathcal{B}(m_0, W)| \le 2^{m_0} \exp(-2m/S^2) < 2^{m_0 - R_{\mathrm{save}}}$, exact Pascal-triangle ranking/unranking in $\mathrm{poly}(m)$ size, exact payload length $H + m(\ell_u - 1) + m(S - \ell_u) + (m - m_0) + (m_0 - R_{\mathrm{save}}) = L - H - 2 \le L - 1$, and $\mathrm{poly}(S)$ universal $O$-oracle evaluation (since $\|C_u\| \le S$ bounds all oracle-gate input lengths by $S$). Every bad $\mathcal{D}$ satisfies $D^O(E^O(\mathcal{D})) = \mathcal{D}$, so any $\mathrm{LossyCode}^O(E^O, D^O)$ solution is good. **Sound.**

### Theorems 2–3 (Exponential Black-Box Lower Bounds, `PROOF.md` §§3–4)
- **Canonical DAG-to-RDT translation (`§3.1`):** Pruning to $V_{\mathrm{reach}}(C)$ in canonical topological order simultaneously guarantees: (1) height $\le \|C\| \le S$ ($\le 2S$ under $(f_{\rho'}, g_{\rho'})$ in Theorem 3); (2) input-independence when no input node reaches the output gate (eliminating dead input-dependent oracle gates so $\mathcal{T}_C$ is a singleton deterministic tree for the Boundary Axiom); and (3) exact distributional mixture $\mathcal{T}_{C_u} = \frac{1}{2}\mathcal{T}_{\mathrm{Fix}_0(C_u)} + \frac{1}{2}\mathcal{T}_{\mathrm{Fix}_1(C_u)}$ because replacing the rightmost input node by $0$/$1$ leaves $V_{\mathrm{reach}}$ and its topological order identical.
- **Inspector $\mathcal{I}_A$ & global cache (`§§3.2–3.3`):** Global caching $\mathsf{Cache}[C]$ guarantees repeated-query agreement, Precision Consistency, and **functional (stateless)** oracle answers across repeated calls $Q^{(\alpha)} = Q^{(\beta)}$. For Local Consistency, Mixture Consistency (Definition 6.2(3)) with $\epsilon = 2^{-\lceil \log_2(2S) \rceil} \le \frac{1}{2S} \le \frac{\delta}{2}$ gives $|p_u - \frac{1}{2}(p_v + p_w)| \le \frac{3\delta}{2} < 2\delta + \frac{1}{\|B\|}$. Because no valid witness can exist on the final $\rho_n \supseteq \rho$, omitting simulation of $M_{k+1}$ is completely sound.
- **Lemma 1 & 3-symbol encoding (`§4`):** Matches `wphp-dwphp.tex` §5.1 verbatim; the single height-$4$ verification tree $T_{\phi_{\mathrm{rw}}, u^*}$ defines $f_0^\rho(u^*), h^\rho(f_0^\rho(u^*)), f_1^\rho(u^*), h^\rho(f_1^\rho(u^*))$, forcing $g_{\rho'}(f_{\rho'}(x^*)) = x^*$ for every total extension $\rho' \supseteq \rho$ in both cases $x^* < N$ and $N \le x^* < 2N$.
- **Exact quantitative bounds (Theorem 3):** Independently verified in exact integer arithmetic (zero floats) all base cases, strict monotonicity inequalities, and direct `eq:riis:main-bound` satisfaction:
  - Model 1 ($T_{\mathrm{dir}} + T_M + K \le S \le 2^{n/9}$): $n = 566$ is the exact threshold (`565` fails, `566` passes, strictly increasing for all $n \ge 566$).
  - Model 2 ($T_{\mathrm{dir}} \le S, T_M, K \le S^2, S \le 2^{n/11}$): $n = 737$ is the exact threshold (`736` fails, `737` passes, strictly increasing for all $n \ge 737$). **Sound.**

### Theorem 4 & Corollary 5 (Type-1 Oracle Separations, `PROOF.md` §5)
- **Diagonalization clock & stage isolation (`Theorem 4`):** $S_c(n) = c \cdot 2^{\lfloor n/10 \rfloor}$ ($c \ge 1$) uniformly dominates every $T(n) = 2^{o(n)}$ across all $n \ge 1$, satisfies $S_c(n) < 2^{\lfloor n/9 \rfloor} \le 2^{n/9}$ for all $n \ge 90(\lfloor \log_2 c \rfloor + 1) + 80$, and produces strictly increasing stages $n_{r+1} > S_{c_r}(n_r) > n_r \ge 566$. At stage $r$, every oracle query made directly by $A_{e_r}$ or inside any $M_j$ ($j \le k + 1$) or $C_j$ has input length $\le S_{c_r}(n_r) < n_{r+1}$, so subsequent stages $r' > r$ never alter $A_{e_r}$'s execution or the validity of any returned transcript (including Boundary Axiom evaluations); global caching ensures each stage's transcripts extend to a valid total deterministic oracle for $\mathrm{Local}(\mathsf{APX}_1)^O$.
- **Reduction chain & separations (`Corollary 5`):**
  - $\mathrm{LossyCode}^O \le_p^m \mathrm{WeakPigeon}^O$ via zero-padding $C^O$ to $L - 1$ bits: verified exact.
  - $\mathrm{WeakPigeon}^O \le_p^m \mathrm{Local}(\mathsf{APX}_1^*)^O$: directly inspected `wphp-dwphp.tex` Theorem 5.14 (`L452–485`) and `app-missing.tex` (`L41–156`, Lemmas 5.7–5.9) and confirmed every step relativizes verbatim to arbitrary $O$-oracle circuits $C^O$ in $\mathsf{APX}_1^*(O)$, yielding the single-query mapping reduction via Thapen's witnessing lemma (`Lemma 4.6`).
  - Direct $\mathrm{Local}(\mathsf{APX}_1)^O \le_p^m \mathrm{Local}(\mathsf{APX}_1^*)^O$ via $B' := 1^{3\|B\|}$ (`\beta' = \beta/3`): verified algebraically via `APX.tex` Proposition 3.1 (`L43–56`) for all $p_i \in [0, 1]$ (with $\|B'\| = 3\|B\| \le 3\|Q\|$, polynomial size).
  - Composing with Theorem 4 immediately yields $\mathrm{WeakPigeon}^O \not\le_p^T \mathrm{Local}(\mathsf{APX}_1)^O$ and $\mathrm{Local}(\mathsf{APX}_1^*)^O \not\le_p^T \mathrm{Local}(\mathsf{APX}_1)^O$. **Sound.**

## 3. Verifier Execution (`notes/check-check-3.py`)

- **Command:** `.venv/bin/python -u targets/korten-2611.33356-lossycode-local-apx1/notes/check-check-3.py`
- **Independent AST check:** `AST_CHECK floats=[] divs=[] float_calls=[]` (zero floating-point operations and zero `/` numeric divisions).
- **Exit code:** `0` (`PASS`), with raw output:
```text
DYADIC_AND_APX1_STAR_GRID: OK
THEOREM1_REDUCTION: OK
CANONICAL_DT_MIXTURE: OK
LEMMA1_PHI_RW: OK
THEOREM3_EXACT_INTEGER_BOUNDS: OK (exact thresholds 566 and 737)
THEOREM4_DIAGONALIZATION: OK (patched 2^{o(n)} schedule verified)
PASS
```

## 4. Final Verdict

**PASS** — Charter label: **`written proof, internally audited`**. Ready for fresh `<1h` Gate 3 novelty checks (including `airr.science`).
