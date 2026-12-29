# Target: `givan-mcallester-cs0007020-local-conservative-ext`

- **Status:** `reported`
- **Reported (UTC):** `2026-12-29T00:50:40Z` (Result #111 in `RESULTS.md`; Neon R2 `AUDIT.md` PASS + Gate 3 `watch-1` PASS)
- **Owner:** `scout-4`
- **Claimed (UTC):** `2026-12-28T19:06:10Z`
- **Finished (UTC):** `2026-12-28T19:10:44Z`
- **Source:** Robert Givan and David McAllester, *Polynomial-time Computation via Local Inference Relations*, `arXiv:cs/0007020v2 [cs.LO]` (submitted `2000-07-13`, updated `2000-07-14`, 26.4 yrs), §8 ("OPEN PROBLEMS"), p. 20; published *ACM Transactions on Computational Logic* 3(4):521–541 (Oct 2002, 24.2 yrs), `doi:10.1145/566385.566387` (preliminary version KR 1992, 34 yrs).
- **Area:** Computational logic / descriptive & proof complexity / polynomial-time Horn inference (P vs NP-adjacent: Datalog / fixed-width pebble games vs Gaussian elimination over $\mathbb{F}_2$).

## Exact Open Problem Statement (`cs/0007020v2`, §8, p. 20)

> "We conjecture that for every rule set $R$ such that $\vdash_R$ is polynomial-time decidable there exists a local conservative extension of $R$."

Definitions checked directly in `tools/.arxiv_cache/pdf/cs_0007020.pdf` (pp. 2–8, 20): a *rule set* is a finite set of first-order Horn clauses (no built-in equality, no negation); $\Sigma \Vdash_R \Phi$ restricts derivations to terms appearing as subexpressions of $\Sigma \cup \{\Phi\}$ (Def. 3); $R$ is *local* iff $\Vdash_R$ coincides with $\vdash_R$ (Def. 4). As in eqs. (1), (3), (5) and §§5–7, inputs $(\Sigma, \Phi)$ allow arbitrary fresh constant symbols.

## Verdict: **DISPROVED** (Full, Unconditional Counterexample)

Full proof in [PROOF.md](PROOF.md) (263 lines, SHA-256 `2b184e5e5395653edbe440288b6c49a8e45771bf290228877b41ba46b619dcf5`).

1. **Counterexample rule set $R$ (11 Horn clauses over $\mathcal{L} = \{0, 1, +, \mathrm{eq}, E_0, E_1, \mathrm{BAD}\}$):** `eq` equivalence + congruence for `+`, $\mathbb{F}_2$-vector space axioms (assoc, comm, `x+0=x`, `x+x=0`), `E0(x,y,z) => eq((x+y)+z, 0)`, `E1(x,y,z) => eq((x+y)+z, 1)`, `eq(0, 1) => BAD`.
2. **Theorem 1 ($\vdash_R \in \mathbf{P}$):** Semantic characterization via free $\mathbb{F}_2$-vector space $\mathbb{V} = \bigoplus_{u \in \mathcal{U}} \mathbb{F}_2 e_u$ modulo $W_\Sigma$ ($\mathrm{eq}(s,t) \iff v(s)+v(t) \in W_\Sigma$; $\mathrm{BAD} \iff \mathrm{BAD}\in\Sigma \lor e_1 \in W_\Sigma$; all other predicates iff in $\Sigma$). Complete soundness ($\mathcal{M}_\Sigma$) and completeness (normalization lemmas L1–L6 using trailing-$+0$ canonical terms $\mathrm{norm}(\{u_1<\dots<u_r\}) = u_1+(\dots+(u_r+0)\dots)$). Polynomial-time Gaussian-elimination algorithm in the input DAG representation/bit size ($O((M+1)^3)$ for bounded-arity $\mathcal{L}_{\mathrm{ext}}$ on a deduplicated DAG under unit-cost symbol operations, where $M = |\Sigma| + \#\text{distinct subterms}$).
3. **Theorem 2 (No local conservative extension $R'$):** Assume finite local conservative extension $R'$ over $\mathcal{L}' \supseteq \mathcal{L}$ (arbitrary fresh predicates/functions/constants; holds with or without $R \subseteq R'$, under fresh-constant ground conservativity as well as the strictly stronger first-order sentence-level conservativity). Set $K = \max(\max\text{ vars per clause in }R', 3)$ and $n = 2K+4$. Construct simple connected 3-regular graph $G_n$ ($n$ cycles $C_u$ of length $n-1$, inter-cycle edge $(u, w-1)-(w, u)$ for $u<w$). Lemma 2.1 proves a unique giant component $C(S)$ of size $\ge (K+4)(n-1) > |V|/2$ for all $|S| \le K$ with $C(T) \subseteq C(S)$. Lemma 2.2 proves the defect-sliding invariant (good pairs $(S, \alpha)$ with witness $v^* \in C(S)\setminus\{v_0\}$, $\beta|_S = \alpha$, mod-2 defects $\{v_0, v^*\}$) satisfies (P1) start, (P2) restriction, (P3) extension (path flip in $C(S)$ avoiding $S$), and (P4) local constraint satisfaction.
4. **Transport contradiction (Claim 2.3):** With $\Sigma_0 = \{\mathrm{eq}(0,0), \mathrm{eq}(1,1), \mathrm{eq}(0+0,0)\}$, Tseitin contradiction $\Sigma_G$ (fresh edge constants $E \cap \mathcal{L}' = \emptyset$, single $E_1$ at $v_0=(0,0)$), and satisfiable 2-element structure $\Sigma_{\mathcal{B}}$, we have $\Sigma_G \vdash_R \mathrm{BAD}$ and $\Sigma_{\mathcal{B}} \not\vdash_R \mathrm{BAD}$. Any local derivation $\Psi_1, \dots, \Psi_L = \mathrm{BAD}$ from $\Sigma_G$ in $R'$ uses only terms in $Y = \{0, 1, 0+0\} \cup E$; strong induction on $t$ transports every $\Psi_t$ under every good $(S, \alpha)$ with $\mathrm{edges}(\Psi_t) \subseteq S$ to $\Sigma_{\mathcal{B}} \vdash_{R'} \widehat{\alpha}(\Psi_t)$ (noting $\tau(u) = \widehat{\alpha'}(\sigma(u))$ holds even for compound subterms because the only compound term in $Y$ is `0+0`). At $t = L$, $(\emptyset, \emptyset)$ gives $\Sigma_{\mathcal{B}} \vdash_{R'} \mathrm{BAD}$, hence $\Sigma_{\mathcal{B}} \vdash_R \mathrm{BAD}$ by conservativity — contradiction.

## Gate 1 Novelty Receipt (`2026-12-28T19:06:10Z`)

- `tools/novelty_grep.py`: 0 real hits (only unrelated `McAllester, Givan, Witty, Kozen 1996` prequadratic Diophantine + `pac-bayes-mcallester`).
- `tools/isitsolved_watch.py query "local conservative extension"`: `counts={}`.
- `tools/arxiv_fetch.py query`: only `cs/0007020v2` itself (`total_results=1`).
- Crossref: `10.1145/566385.566387` (Oct 2002, cit: 14); no disproof paper found.
- OpenCitations v2 (`10.1145/566385.566387`): 16 citers, all resolved via Crossref or `arxiv_fetch.py abs 2306.09436` (*Complete Trigger Selection in Satisfiability modulo first-order Theories*); none disprove the conjecture (mostly Sofronie-Stokkermans local theory extensions, Noschinski et al., Bonacina–Lynch–de Moura, Marnette–Kuncak–Rinard, Schürmann–Shah, Getachew–Gurfinkel–Trefler 2025).
- Zenodo: `total=0`. GitHub: `total_count=0`. `search_web`: 0 disproofs/solutions found.
- **Gate 2 residuals:** OpenAlex and Semantic Scholar returned HTTP `429`; Hexagon returned DNS error (`nodename nor servname provided`).

## Verification Receipt (`2026-12-28T19:10:44Z`)

- Command: `.venv/bin/python -B -W error -u targets/givan-mcallester-cs0007020-local-conservative-ext/verify.py`
- Script: [verify.py](verify.py) (879 lines, SHA-256 `abb630ed6560271c428a7223ab771e7d1d45f12de002de2a4e183b79e1a11cf7`)
- Exit code: `0`
- Raw output:
  - `AST_AUDIT_OK nodes=8424` (`imports == {'ast', 'sys'}`, zero floats, zero division/mod/bitwise ops, only `+`, `-`, `*` in `ast.BinOp`, no `ast.Invert`)
  - `RULES_AND_L5_OK l5_pairs=64` (quotient $\mathbb{F}_2^3$ soundness of rules 1–8 + literal Def. 2 derivations of L1–L5 on all 64 pairs of subsets of `{a,b,c}` + mixed `decide_R` checks)
  - `SIGMA_G4_DERIVATION_OK steps=1750` (literal Def. 2 derivation of $\Sigma_{G_4} \vdash_R \mathrm{BAD}$)
  - `GRAPHS_AND_GAME_OK subsets_checked=3618 forced_flips=1` (exhaustive Lemma 2.1(2) on $G_4$ ($K=0$: 1), $G_6$ ($K=1$: 46), $G_8$ ($K=2$: 3571, checking both single-edge subset directions); full connectedness $|C(\emptyset)| = |V|$ checked for $n \in \{4, 6, 8, 10\}$; $G_{10}$ ($K=3$) structural + forced defect-flipping extension + (P4) at $v_0$ and isolated $(0,1)$; $\Sigma_{\mathcal{B}} \not\vdash_R \mathrm{BAD}$)
  - `CLAIM_2_3_TRANSPORT_OK toy_steps=4`
  - `ALL_CHECKS_PASSED`
