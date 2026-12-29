# Independent Blind Pro Audit — `peters-1509.02333-bipartite-core-sigma2p`

- **Auditor:** `audit-1` (blind Pro audit; `notes/` and prior author posts unread)
- **Date (UTC):** 2026-12-29
- **Verdict:** **PASS**
- **Verification label:** `written proof, internally audited`
- **Exact verification command:** `.venv/bin/python -B -W error -u targets/peters-1509.02333-bipartite-core-sigma2p/verify.py`

## Audited Artifacts & Verified SHA-256 Digests

| Artifact | SHA-256 (full) | Short |
|---|---|---|
| [`TARGET.md`](file:///Users/kolin/Documents/open-math/targets/peters-1509.02333-bipartite-core-sigma2p/TARGET.md) | `a07c7668b9d2ab58ebce313a23f7e507f7c2be55934d7c04978321464edd062f` | `a07c7668` |
| [`PROOF.md`](file:///Users/kolin/Documents/open-math/targets/peters-1509.02333-bipartite-core-sigma2p/PROOF.md) | `83b862f2ee08ee46d4f186fe81b63a8d8c469c0d2d1af00759c13a358f8408d9` | `83b862f2` |
| [`verify.py`](file:///Users/kolin/Documents/open-math/targets/peters-1509.02333-bipartite-core-sigma2p/verify.py) | `b43e588dfbc871851440b5769d26fb4715bf2c98fa25d843235052d1c349d335` | `b43e588d` |
| `tools/.arxiv_cache/eprint/1509.02333.src` | `31bb0ff5de0343497b5743d89ef9fb42194d179d6d64451d39ae036846e4e506` | `31bb0ff5` |

## 1. Primary-Source Fidelity Check

Unpacked `tools/.arxiv_cache/eprint/1509.02333.src` (`sigma.tex`, 531 lines; D. Peters, *Precise Complexity of the Core in Dichotomous and Additive Hedonic Games*, `arXiv:1509.02333v2`, *ADT 2017*, LNCS **10576**:214–227) and read the full source verbatim.

- **Verbatim open problem match (§5, `main.tex:402`):**
  > *"In the framework of graphical hedonic games \citep{peters2016graphical}, it would be interesting to decide the complexity of cases where the underlying graph is planar, or bipartite, or satisfying some other topological constraint."*
  Matches `TARGET.md` and `PROOF.md` verbatim.
- **Exact definition & theorem fidelity (`main.tex:55–65, 134–152, 207–303`):**
  - Additive hedonic games, core stability (strict blocking), strict-core stability (weak blocking), symmetry ($v_i(j) = v_j(i)$), and graphical hedonic game underlying graph ($E = \{\{u, w\} : v_u(w) \neq 0 \lor v_w(u) \neq 0\}$) match `main.tex` exactly (taking $v_i(i) = 0$ without loss of generality since $i \in S \cap T$ cancels from both sides of $\sum_{j \in S} v_i(j) \ge \sum_{j \in T} v_i(j)$).
  - Checked `Theorem \ref{thm:additive}` (Theorem 2, Table 1, `main.tex:207–303`): valuations are symmetric in $\{-100, -10, 0, 5, 13, 14, 20, 30\}$, max degree $\Delta(G) \le 10$ (under `RESTRICTED TRUE \exists\forall-3DNF` with $\le 2$ $x$-literals per clause), and per-agent positive valuation sums are at most $39$ ($x_i, \overline{x}_i$), $64$ ($t_i, f_i$), $10$ ($y_j, \overline{y}_j$), $71$ ($c_k$: $30 + 13 + 13 + 3\cdot 5$), and $30$ ($c_k', t_i', f_i'$).
  - Completely settles the named **bipartite** graphical additive hedonic game case ($\Sigma_2^p$-complete for both core and strict core, even symmetric with $\Delta(H) \le 11$ and constant weights in $[-100, 72]$), with remaining topological classes (e.g., planar) explicitly scoped under `Scope Note` in `TARGET.md`.

## 2. Independent Line-by-Line Mathematical Audit of `PROOF.md`

- **Theorem 1 — Weighted Bipartite Double-Cover Reduction (`PROOF.md:13–52`):**
  - **Part (1) (Structural properties):** $|V_H| = 2|V|$; every nonzero valuation connects $V^L$ to $V^R$ so $H$ is strictly bipartite with bipartition $(V^L, V^R)$; each $u^L$ (and $u^R$) gains exactly one new neighbor $u^R$ (resp. $u^L$, weight $W \ge 1$) plus one neighbor $w^R$ (resp. $w^L$) per $w \in N_G(u)$, giving $\Delta(H) = \Delta(G) + 1$ (including $\Delta(G) = 0$); symmetry $v_H(u^L, w^R) = v_G(u, w) = v_G(w, u) = v_H(w^R, u^L)$ is preserved whenever $G$ is symmetric, while $L \leftrightarrow R$ symmetry holds unconditionally even for asymmetric $G$.
  - **Key bound $(\ast)$ and paired utility identity $(\dagger)$:** If $u^L \in S$ and $u^R \notin S$, then $u_H(u^L, S) = \sum_{w \neq u : w^R \in S} v_G(u, w) \le \sum_{w \neq u} \max(0, v_G(u, w)) \le W - 1 < W$ (and symmetrically for $u^R \in S, u^L \notin S$). For any paired coalition $\widehat{T} = T^L \cup T^R$ and $u \in T$, $u_H(u^L, \widehat{T}) = u_H(u^R, \widehat{T}) = W + u_G(u, T)$ (including singleton $T = \{u\}$, giving $W + 0 = W$).
  - **Claim A:** Any core-stable (hence any strict-core-stable) partition $\pi$ of $H$ cannot split $\{u^L, u^R\}$ (else both get $< W$ by $(\ast)$, so $\{u^L, u^R\}$ strictly blocks $\pi$), hence $\pi = \widehat{\pi}_G$ for a unique partition $\pi_G$ of $V$; and $u_G(u, \pi_G(u)) \ge 0$ for all $u \in V$ (else $\{u^L, u^R\}$ again strictly blocks $\pi$ by $(\dagger)$).
  - **Claim B:** Against $\widehat{\pi}_G$ with $\pi_G$ individually rational ($u_G(u, \pi_G(u)) \ge 0$), any nonempty coalition $S$ with $u_H(x, S) \ge u_H(x, \widehat{\pi}_G(x))$ for all $x \in S$ cannot contain $u^L$ without $u^R$ (else $u_H(u^L, S) < W \le u_H(u^L, \widehat{\pi}_G(u^L))$ by $(\ast)$ and $(\dagger)$), nor $u^R$ without $u^L$. Thus $S = \widehat{T}$ for a unique nonempty $T \subseteq V$.
  - **Bijection:** Injectivity of $\pi_G \mapsto \widehat{\pi}_G$ is immediate; Claims A and B plus $(\dagger)$ (and individual rationality of every core-stable partition in $G$) yield exact bijections for both core-stable and strict-core-stable partitions simultaneously. Sound.
- **Corollary 2 — $\Sigma_2^p$-Completeness (`PROOF.md:56–74`):**
  - Membership in $\Sigma_2^p = \mathsf{NP}^{\mathsf{NP}}$ is immediate (guess $\pi$, query $\mathsf{NP}$-oracle for a (weakly) blocking coalition $S$).
  - Hardness applies Theorem 1 with $W = 72 \ge 1 + 71$ to Peters's symmetric degree-$\le 10$ construction from `RESTRICTED TRUE \exists\forall-3DNF`, yielding a polynomial-time reduction to bipartite symmetric max-degree-$11$ additive hedonic games with valuations in $\{-100, -10, 0, 5, 13, 14, 20, 30, 72\}$. Sound.

## 3. Exact Verification & Clean-Room Checks

- **Verbatim execution of `verify.py` (exit `0`):**
  ```text
  Check 1 (condorcet): G=5 parts, H=203 parts, W=4, core & strict-core exact bijection PASS.
  Check 1 (sym_k3_diff): G=5 parts, H=203 parts, W=2, core & strict-core exact bijection PASS.
  Check 1 (sym_k3_neg): G=5 parts, H=203 parts, W=21, core & strict-core exact bijection PASS.
  Check 1 (sym_k3_asym_strict): G=5 parts, H=203 parts, W=5, core & strict-core exact bijection PASS.
  Check 1 (sym_k4): W=45, bipartite, sym, deg+1, all 15 paired partitions match PASS.
  Check 2 (Peters 3-clause): |V(G)|=20, |V(H)|=40, deg(G)=9<=10, deg(H)=10<=11, W=67<=72, witness strict-core PASS.
  Check 3 (Peters 2-clause): |V(G)|=12, |V(H)|=24, W=65<=72, strict-core PASS.
  ALL CHECKS PASS
  ```
- **Independent AST audit of `verify.py`:** `2930` AST nodes, `323` lines, `0` imports (`imports=[]`), `0` floats, `0` `/`, `0` `//`, `0` `**`, `20` assertions, `trailing_nl=True`.
- **Clean-room adversarial checks (all passed):**
  1. Exhaustive bijection check on the symmetric 3-agent path (`0--2--1--2--2`) where strict core (`1` partition) is strictly smaller than core (`3` partitions), verified for both $W = 5$ and fixed constant $W = 72$, plus an asymmetric negative-weight 3-agent game.
  2. Literal `main.tex` Table 1 implementation on a 3-clause formula with a maximal 2-$x$-literal + 1-$y$-literal clause (`("x1", "~x2", "y1")`), confirming exact $\Delta(G) = 10$, max positive valuation sum $= 71$, $W = 72$, and $\Delta(H) = 11$.

## 4. Defects, Nits, and Residuals

### Blocking Defects
- **None (0 blocking defects).**

### Minor Non-Blocking Nits
- **N1 (`PROOF.md:15, 74`):** Theorem 1 defines $W := 1 + \max_{u \in V} \sum_{w \neq u} \max(0, v_G(u, w))$ with equality, while Corollary 2 invokes Theorem 1 with the fixed constant $W = 72$ (which can be strictly larger than $1 + \max_u \sum_{w \neq u} \max(0, v_G(u, w))$). Inequality $(\ast)$ and the entire proof of Theorem 1 hold identically for any integer $W \ge 1 + \max_{u \in V} \sum_{w \neq u} \max(0, v_G(u, w))$.
- **N2 (`PROOF.md:62`, `TARGET.md:19`):** Contains raw LaTeX cross-reference ``Theorem \ref{thm:additive}`` (Theorem 2 of `arXiv:1509.02333v2`, `main.tex:207`).
- **N3 (`verify.py:161–163`):** `build_peters_game` adds $-100$ between $c_k$ and both $t_{\text{base}}, f_{\text{base}}$ for every $x$-literal in $c_k$, whereas `main.tex` Table 1 (`L238, L256`) only puts $-\infty$ on $(t_i, c(x_i))$ and $(f_i, c(\overline{x}_i))$. On `verify.py`'s test clauses ($\le 1$ $x$-variable per clause) this stays within $\Delta(G) \le 10$, and our clean-room test verified literal Table 1 on a 2-$x$-literal + 1-$y$-literal clause hitting exact $\Delta(G) = 10, W = 72, \Delta(H) = 11$.

### Residuals & Caveats
- **R1 (Other graph classes in §5 L402):** Settles the named **bipartite** case completely ($\Sigma_2^p$-complete for both core and strict core, symmetric, $\Delta \le 11$, constant weights); planar graphs, other topological constraints, binary/unit weights on bipartite graphs, and other stability notions remain open (explicitly noted in `TARGET.md`).
- **R2 (External literature / Gate 3 novelty):** Blind Pro audit verified mathematical soundness and primary-source fidelity against `arXiv:1509.02333v2` without reading `notes/` or post-2017 literature; external novelty rests on Gate 2 / Gate 3 watcher verification.
