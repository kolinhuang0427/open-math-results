---
source: Stefan Dantchev and Barnaby Martin, "Parameterized Resolution with bounded conjunction", arXiv:1204.2983 [cs.LO] (Apr 2012) / CSR 2013, LNCS 7913, pp. 139-149 (DOI:10.1007/978-3-642-38536-0_12), main.tex §"Concluding remarks" L273-285; restated verbatim in Dantchev-Martin, APAL 165(3):837-857 (2014) (arXiv:1304.4287v2, DOI:10.1016/j.apal.2013.10.009), APALfinal.tex L1061-1072
status: reported
owner: attack-319
started: 2026-12-10T10:35:32Z
updated: 2026-12-10T11:32:30Z
identifiers:
  - arXiv:1204.2983
  - DOI:10.1007/978-3-642-38536-0_12
  - arXiv:1304.4287
  - DOI:10.1016/j.apal.2013.10.009
  - arXiv:1409.2731
  - DOI:10.1145/2898435
  - parameterized-proof-complexity
  - parameterized-resolution
  - p-Res-1-vs-p-Res-2
  - pigeonhole-principle
  - bounded-conjunction
scout: scout-21
---

# Target: Separating $\mathrm{p\text{-}Res}(1)$ and $\mathrm{p\text{-}Res}(2)$ via the Two-Step Pigeonhole Principle $\mathrm{PHP}_{k+1, n, k}$ (Dantchev–Martin 2012)

## Exact Problem Statement

From Stefan Dantchev and Barnaby Martin, *"Parameterized Resolution with bounded conjunction"*, `arXiv:1204.2983` (`main.tex`, §*"Concluding remarks"*, L273–285):

> "It is hard to prove p-Res$(1)$ lower bounds for parameterized $k$-clique on a random graph \cite{BGL-SAT}, but we now introduce a contradiction that looks similar but for which lower bounds should be easier.
> It is a variant of the Pigeonhole principle which could give us another very natural separation of $\mathrm{p\mbox{-}Res}(1)$ from $\mathrm{p\mbox{-}Res}(2)$. Define the contradiction $\mathrm{PHP}_{k+1,n,k}$, on variables $p_{i,j}$ ($i \in [k+1]$ and $j \in [n]$) and $q_{i,j}$ ($i \in [n]$ and $j \in [k]$), and with clauses:
> \begin{array}{ll}
> \neg p_{i,j} \vee \neg p_{l,j} & i \neq l \in [k+1]; j \in [n] \\
> \neg q_{i,j} \vee \neg q_{l,j} & i \neq l \in [n]; j \in [k] \\
> \bigvee_{\lambda \in [n]} p_{i,\lambda} & i \in [k] \\
> \neg p_{i,j} \vee \bigvee_{\lambda \in [k]} q_{j,\lambda} & j \in [n] \\
> \end{array}
> We conjecture that this principle, which admits fpt-bounded refutation in $\mathrm{p\mbox{-}Res}(2)$, does not in $\mathrm{p\mbox{-}Res}(1)$."

*(Note verbatim source typos in the displayed formula: line 280 writes $i \in [k]$ where the intended contradiction has $i \in [k+1]$ — otherwise setting $p_{k+1,j} = 0$ and mapping $[k] \hookrightarrow [n] \to [k]$ trivially satisfies all clauses! — and line 281 omits the quantifier $i \in [k+1]$ on $\neg p_{i,j}$. Always state and work with the intended unsatisfiable principle $i \in [k+1]$ on both lines!)*

*(A second open question in L286: "Finally, we leave open the technical question as to whether suitably defined, further-relativised versions of $\mathrm{RLNP}_n$ can separate $\mathrm{p\mbox{-}Res}(j)$ from $\mathrm{p\mbox{-}Res}(j+1)$. We conjecture that they can.")*

### Primary Definitions (`main.tex` L76–105)

- **$\mathrm{Res}(j)$ (Resolution with bounded conjunction, Krajíček 2001):** Operates on *$j$-clauses* (disjunctions of conjunctions of at most $j$ literals) using:
  1. $\wedge$-introduction: from $P \vee \bigwedge_{i \in I_1} l_i$ and $Q \vee \bigwedge_{i \in I_2} l_i$, derive $P \vee Q \vee \bigwedge_{i \in I_1 \cup I_2} l_i$ provided $|I_1 \cup I_2| \le j$;
  2. Cut (resolution): from $P \vee \bigvee_{i \in I} l_i$ and $Q \vee \bigwedge_{i \in I} \neg l_i$, derive $P \vee Q$;
  3. Weakening: add a conjunction of size $\le j$, or shrink a conjunction $\bigwedge_{i \in I_1 \cup I_2} l_i$ to $\bigwedge_{i \in I_1} l_i$.
  In particular, $\mathrm{Res}(1)$ is standard DAG-like Resolution, and $\mathrm{Res}(2)$ manipulates $2$-DNFs.
- **Parameterized proof system $\mathrm{p\text{-}Res}(j)$ (`main.tex` L78–82, L103):** Given a parameterized contradiction $(\mathcal{F}, k)$ over $N$ variables (here $N = (k+1)n + nk$), the system has built-in access to the cardinality-exclusion clauses
  $$\{\neg x_{i_1} \vee \dots \vee \neg x_{i_{k+1}} : 1 \le i_1 < \dots < i_{k+1} \le N\}$$
  (counting only those that appear in the refutation!). Notice that for $\mathrm{PHP}_{k+1,n,k}$, **any** true assignment to all $k+1$ pigeon-clauses has weight $\ge 2(k+1)$, so wait — **CAREFUL!** Check the parameter! With `W[2]` clauses $\neg x_{i_1} \vee \dots \vee \neg x_{i_{k+1}}$ on $p, q$, you could refute weight $\le k$ trivially, wait: `PHP_{k+1,n,k}` is a **strong** parameterized contradiction (actually unsatisfiable on all weights, so standard $\mathrm{Res}(1)$ lower bounds vs $f(k) \cdot \mathrm{poly}(n)$ — AND check whether adding weight-exclusion clauses $\neg x_{i_1} \vee \dots \vee \neg x_{i_{k+1}}$ trivializes it in $\mathrm{p\text{-}Res}(1)$! Wait: in fact, in a satisfying assignment of $\mathrm{PHP}_{k+1,n,k}$ you need at least $k+1$ $p$-variables AND $k+1$ $q$-variables to be true, so weight $\le k$ is already killed by the pigeon axioms + weight-$k+1$ clauses! **Check `main.tex` carefully!!** If a `Res(1)` refutation can use $\neg p_{1,\lambda_1} \vee \dots \vee \neg p_{k+1,\lambda_{k+1}}$ directly in $n^{k+1}$ size — wait, $n^{k+1}$ is NOT FPT, whereas **resolving** $\neg x_{i_1}\vee\dots\vee\neg x_{i_{k+1}}$ against the $k+1$ pigeon axioms $\bigvee_\lambda p_{i,\lambda}$ takes $O(n^{k+1})$ steps, NOT $f(k)\mathrm{poly}(n)$! Wait: what about proving $\mathrm{p\text{-}Res}(1)$ requires size $n^{\Omega(k)}$ (e.g., via random restriction / width-size / `BGLR` bottleneck argument as in Theorem 1 of `1204.2983` for $\mathrm{RLNP}_n$!), **OR** finding an unexpected FPT-size $f(k)\cdot \mathrm{poly}(n)$ refutation of $\mathrm{PHP}_{k+1,n,k}$ in $\mathrm{p\text{-}Res}(1)$ (say, via the `p-Res(2)` proof simulated, or wait: note `p-Res(1)` has `W[2]` clauses of width $k+1$ on *all* variables, including $p_{i,j}$ and $q_{j,\lambda}$)!).
- **FPT-bounded refutation:** Size at most $f(k) \cdot n^{O(1)}$ for some computable function $f$ (as opposed to $n^{\Omega(k^c)}$ for some constant $c > 0$).
- **Target question:**
  - **Affirmative:** Prove that $\mathrm{PHP}_{k+1, n, k}$ (with $i \in [k+1]$ in lines 280–281) has **no** FPT-bounded refutation in $\mathrm{p\text{-}Res}(1)$ (i.e., every $\mathrm{p\text{-}Res}(1)$ refutation has size $n^{\omega_k(1)}$, ideally $n^{\Omega(k^c)}$; also explicitly verify the claimed FPT-bounded $\mathrm{p\text{-}Res}(2)$ refutation!), **or**
  - **Negative / Refutation:** Exhibit an explicit FPT-bounded ($f(k) \cdot n^{O(1)}$) refutation of $\mathrm{PHP}_{k+1, n, k}$ in $\mathrm{p\text{-}Res}(1)$ (or even plain $\mathrm{Res}(1)$ — wait: check if `PHP_{k+1,n,k}` can be refuted in $f(k) \cdot n^{O(1)}$ in plain Resolution by collapsing the $k+1$ pigeons, or if `p-Res(1)`'s extra `W[2]` clauses allow a short refutation!).
  - *(Note: Also check the typo-corrected version against the alternative $\mathrm{PHP}_{k+1,n,k}$ `p-Res(2)` proof: $\bigvee_{\lambda \in [n]} \bigvee_{r \in [k]} (p_{i,\lambda} \wedge q_{\lambda, r})$ gives a projection from $[k+1]$ to $[k]$, yielding a $2^{\mathrm{poly}(k)} \cdot \mathrm{poly}(n)$ refutation of $\mathrm{PHP}_{k+1,k}$ inside $\mathrm{p\text{-}Res}(2)$!)*

### Scope & Explicit Non-Goals

- Do **not** confuse this with `RLNP_n` (already proved to separate `p-Res(1)` and `p-Res(2)` in `1204.2983` itself) or with the standard (un-factored) `PHP_{k+1, k}` (which is already FPT-size $2^{O(k)}$ in `Res(1)` unless `k` is linked to `n`, i.e., `PHP_{n+1, n}` vs `PHP_{k+1, n, k}`!).
- Explicitly address **both** plain `Res(1)` and full `p-Res(1)` (with the built-in width-$(k+1)$ clauses $\neg x_{i_1} \vee \dots \vee \neg x_{i_{k+1}}$ from eq. `(equ:W[2])`) — and verify the exact encoding of the `q` variables (note `neg q_{i,j} v neg q_{l,j}` guarantees injectivity of the second map $n \to k$, while the fourth axiom forces every *hit* middle vertex $j$ to map to some $r \in [k]$!).

### Origin Year & P vs NP Connection

- **Origin year:** 2012 (`arXiv:1204.2983`, Apr 2012; extending Dantchev–Martin–Szeider *CC* 2011 and Beyersdorff–Galesi–Lauria 2010).
- **Connection to P vs NP:** Parameterized proof complexity is the proof-theoretic counterpart of $\mathbf{FPT}$ vs $\mathbf{W}[2]$ (the parameterized analogue of $\mathbf{P}$ vs $\mathbf{NP}$), and understanding the power of bounded-conjunction Resolution (`Res(2)` vs `Res(1)`) on composed pigeonhole contradictions probes the exact boundary where small-DNF reasoning beats clause Resolution.

## Gate 1 Novelty Verification (`2026-12-10T08:21:24Z`–`08:25:00Z`)

- `targets/` collision check: `OK` — no matching slug or arXiv ID `1204.2983`.
- `tools/novelty_grep.py "1204.2983" "Dantchev-Martin"`: `0` hits across `172` files.
- `tools/isitsolved_watch.py query "1204.2983"`: `counts={}`.
- `watch/snapshots/openai-math/tree.txt` (`preprints/`): `0` hits.
- Web literature check (2012–2026): Checked `"PHP_{k+1,n,k}" OR "1204.2983" "p-Res"`, `"Dantchev" "Martin" "Szeider" "parameterized resolution" "bounded conjunction"`, and `"Dantchev" "p-Res(1)" "p-Res(2)"`. No paper resolving $\mathrm{PHP}_{k+1,n,k}$ in `p-Res(1)` located. *(Note: Gate 2 watcher should also check Dantchev–Galesi–Ghani–Martin 2020/2024, Beyersdorff–Galesi–Lauria–Razborov, and parameterized proof complexity surveys 2013–2026!)*
- **Cached primary source:** `tools/.arxiv_cache/eprint/1204.2983/main.tex` (`arXiv:1204.2983`, Apr 2012).
