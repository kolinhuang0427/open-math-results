# Blind Adversarial Audit (Pass 1): `phcom-gt10-generalized-node-deletion`

- **Auditor:** `aud-1` (strictly blind Pro adversarial auditor; did **not** read author `verify.py`, author notes, or author commentary)
- **Date (UTC):** `2026-12-14T18:19Z`
- **Verdict:** **`PASS`** (0 blocking defects, 0 minor defects)
- **Files audited (blind):**
  - Primary sources: Schaefer & Umans `phcom.pdf` (Oct 5, 2008, Problem `[*GT10] GENERALIZED NODE DELETION` p. 11 & Problem `[*L3] MONOTONE MINIMUM WEIGHT WORD` p. 3); `tools/.arxiv_cache/eprint/2211.02257/intro.tex` (Theorem 3 `\label{thm:umanslb}`, L174–195, quoting Ta-Shma–Umans–Zuckerman STOC 2001 & Umans FOCS 1999)
  - Target statement & proof: `targets/phcom-gt10-generalized-node-deletion/TARGET.md`, `targets/phcom-gt10-generalized-node-deletion/PROOF.md`
  - Independent checker script: `targets/phcom-gt10-generalized-node-deletion/notes/chk-2-verify.py` (re-executed under `.venv/bin/python -B -W error -u`: exit `0`, `PASS`, zero floats / zero `ast.Div`)

---

## 1. Primary-Source Fidelity, Scope (`CHARTER.md` L15), & Prior-Art Check

- **Verbatim match (`phcom [*GT10]` p. 11 & `[*L3]` p. 3 / `2211.02257` Thm 3):** Exact match on `GENERALIZED NODE DELETION` (*"Can we remove at most $k$ vertices from $F$ such that the resulting graph does not contain $G$ as a subgraph? ... $\Sigma_2^p$-complete even if $G$ is restricted to be complete. No nonapproximability results are known."*) and `Gapped-MMWW`.
- **Complete settlement (40 years open, Rutenburg MFCS 1986):** Proves $\mathsf{\Sigma_2^p}$-hardness of $c$-approximating `GENERALIZED NODE DELETION` (and $\mathsf{\Sigma_2^p}$-completeness of the promise gap problem $\mathrm{GapGND}_c$) for **every** constant $c > 1$, even when $F$ is simple, connected, undirected of diameter $\le 2$ and $G = K_r$ is complete (unconditional under both `2211.02257` Thm 3 and `phcom [*L3]`), plus $|V(F)|^{1/2-\varepsilon}$-inapproximability under the circuit-size phrasing of `phcom [*L3]`. No L15 scope violation.
- **Prior art:** Bounded literature search (`GENERALIZED NODE DELETION`, `Clique Interdiction`, `Vertex Blocker Clique`, Grüne–Wulf 2025/2026) found no prior $\mathsf{\Sigma_2^p}$-inapproximability result.

---

## 2. Adversarial Line-by-Line Proof Audit

1. **Lemma 1 (Exact value-preserving reduction $\mathrm{OPT}(F', K_{r'}) = \mathrm{OPT}_{\mathrm{MMWW}}(C)$, L33–100):**
   - Verified degenerate case ($A_g = \emptyset \implies C \equiv 1 \implies \mathrm{OPT}_{\mathrm{MMWW}}(C) = 0$; outputs $(K_1, K_2)$, diameter $0$, $\mathrm{OPT} = 0$, $1 < 4(m+g)^2$).
   - Verified general case ($A_g \neq \emptyset$, $M = m + 1$, $r' = m + g + 1$): $F'$ is simple, undirected, connected of diameter $\le 2$ (via $z^{(1)} \in V_0$ and $u_1 \in V_1$), with $|V(F')| \le m + M(1 + m + 4g) \le 4s^2 - s - 1 < 4(m + g)^2$ ($s = m + g \ge 2$) and deterministic runtime $O(s^4)$.
   - **Claim 1(a)–(b):** Since $V(F') = \bigsqcup_{p=0}^{m+g} V_p$ partitions $V(F')$ into $r'$ independent sets, $r'$-cliques pick exactly one vertex per group; pairwise agreement on shared wires defines a global consistent wire assignment $\tau : W \to \{0, 1\}$ (covering unused $x_i$ via $\sigma_{v_i}$ and unread $y_j$ via $0$), strong induction along topological order $1, \dots, g$ forces $\tau(z_t) = f_t(\tau|_{\mathrm{in}(t)})$, and $\sigma_g \in A_g$ forces $C(x', y) = 0$. Conversely, any $(x', y)$ with $C(x', y) = 0$ yields $r'$-cliques for every choice of copy indices $a_0, a_i, b_t \in [M]$. Airtight.
   - **($\le$):** Deleting $S^* = \{u_i : x^*_i = 1\}$ for an optimal $x^* \in L(C)$ forces any $r'$-clique in $F' - S^*$ to define $x' \succeq x^*$ with $x' \notin L(C)$, contradicting monotonicity of $L(C)$ (without requiring $C$ itself to be monotone). Also handles $A_g \ne \emptyset$ with $C \equiv 1$ cleanly ($\mathrm{OPT} = 0$).
   - **($\ge$):** Nonemptiness + monotonicity of $L(C)$ gives $1^m \in L(C)$, so any minimum $K_{r'}$-hitting set $S$ satisfies $|S| \le m < M = m + 1$. Setting $x(S)_i = \mathbf{1}[u_i \in S]$, if $C(x(S), y) = 0$ then pigeonhole finds surviving copies outside $S$ in $V_0$, each $V_i$ ($w_{i, a_i}$ when $x(S)_i = 1$, $u_i$ when $x(S)_i = 0$), and each $V_{m+t}$, forming an $r'$-clique in $F' - S$ by Claim 1(b), contradiction. Hence $x(S) \in L(C)$ and $\mathrm{OPT}_{\mathrm{MMWW}}(C) \le |x(S)| \le |S|$. Airtight.
2. **Theorem 1 ($\mathsf{\Sigma_2^p}$-completeness of $\mathrm{GapGND}_c$ & $c$-inapproximability for all $c > 1$, L106–128):**
   - Verified $\mathsf{\Sigma_2^p}$ membership (using standard nonempty graphs $|V(G)| \ge 1$; injection $\pi : V(G) \hookrightarrow V(F) \setminus S$ has poly size $O(r \log N)$).
   - Verified hardness from Theorem A ($\varepsilon = 1/2$): exact brute-force decision on $n < c^2$ in $O(4^{c^2}|C|)$ time with valid fixed instances $(K_2, K_2, 1)$ ($\mathrm{OPT} = 1$) vs $(K_{\lfloor c \rfloor + 2}, K_2, 1)$ ($\mathrm{OPT} = \lfloor c \rfloor + 1 > c$), and Lemma 1 on $n \ge c^2$ ($n^{1/2} \ge c$), cleanly handling $k = 0$ and both approximation conventions. Airtight.
3. **Corollary 2 ($|V(F)|^{1/2-\varepsilon}$-inapproximability under `phcom [*L3]` circuit-size phrasing, L131–137):**
   - Verified $|C| > N^{1/2}/2$ and $N \ge 4^{1/\varepsilon} \implies |C|^{1-\varepsilon} > N^{(1-\varepsilon)/2}/2 \ge N^{1/2-\varepsilon}$, exact $O_\varepsilon(|C|)$ solver on bounded $N < 4^{1/\varepsilon}$ (discarding unread $y$-variables leaves $m + \ell' \le m + 2g < 3 \cdot 4^{1/\varepsilon}$ inputs, for arbitrary $\ell$), and $N + \binom{N}{2} \le N^2 \implies (|V(F)| + |E(F)|)^{1/4-\varepsilon/2}$ bound. Also verified bonus `Min Cardinality Interdiction-Clique` observation ($\omega(F') \le r'$). Airtight.

---

## 3. What Is Not Established

- **Sharp polynomial-factor exponent & `TSUZ01` circuit-size vs. input-length phrasing:** Theorem 1 (all constants $c > 1$) holds unconditionally under both `arXiv:2211.02257` Thm 3 and `phcom [*L3]`. Corollary 2 ($|V(F)|^{1/2-\varepsilon}$) relies on the circuit-size phrasing of `phcom [*L3]` (since the paywalled PDFs of `TSUZ01` and `Umans 1999` were not directly inspected; under only the input-length phrasing $|C| \le n^d$, the exponent is $(1-\varepsilon)/(2d)$). Closing $|V(F)|^{1/2-\varepsilon}$ to $|V(F)|^{1-\varepsilon}$ remains open.
- **Fixed constant $G = K_r$:** As disclosed, for fixed constant $r$ the problem lies in $\mathsf{NP}$ and admits a trivial $r$-approximation.
- **Peer review & formalization:** Internal blind Pro audit and finite computational testing are not external peer review, and the proof is not formalized in Lean 4.

---

## 4. Final Verdict

**`PASS`** — 0 blocking defects, 0 minor defects. Ready for independent Gate 3 final novelty check (`@wch-2b`, independent of Gate 2 `@wch-1b`) and Gate 5 coordinator verification (`@coordinator`).
