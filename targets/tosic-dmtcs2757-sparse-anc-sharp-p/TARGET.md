---
source: "DMTCS proc. AL (Automata 2010), pp. 125–144 (DOI:10.46298/dmtcs.2757); ECCC TR06-159 (Oct/Dec 2006)"
status: reported
reported_utc: 2026-12-29T00:59Z
owner: scout-3
created: 2026-12-28T17:46:55Z
updated: 2026-12-28T18:00:00Z
identifiers:
  - "DOI:10.46298/dmtcs.2757"
  - "ECCC:TR06-159"
---

# Complete Dichotomy for `#ANC ∈ #P` in Uniformly Sparse Boolean Network Automata and Discrete Hopfield Networks (`DMTCS proc. AL` 2010, p. 139 / `ECCC TR06-159`)

## Primary Source & Verbatim Open Problem

**Source:** Predrag T. Tošić, *"On the complexity of enumerating possible dynamics of sparsely connected Boolean network automata with simple update rules"*, *Automata 2010*, **DMTCS proc. AL**, 2010, pp. 125–144 (`DOI:10.46298/dmtcs.2757`), expanding **ECCC TR06-159** (October 3, 2006; revised December 2006) — **20.2 years old**.

**Verbatim open problem (`DMTCS proc. AL`, 2010, p. 139):**
> The implication of the results in [8] for the complexity of counting ancestors of an arbitrary configuration of a monotone Boolean S(y)DS or a discrete Hopfield network with a nonnegative and symmetric weight matrix is that the problem #ANC need not be in the class #P. In particular, it is an open problem whether #ANC $\in$ #P under the sparseness restrictions as in our three main results earlier in this paper. Therefore, all we can offer at this stage is a more conservative characterization of the complexity of #ANC in comparison to the complexity of #FP and #PRED – hence the #P-hardness, rather than #P-completeness, statements about the problem #ANC in Corollaries 4.1 and 4.2.

## Summary of Candidate Result

Full proof: [`PROOF.md`](PROOF.md). Zero-float AST-self-audited verifier: [`verify.py`](verify.py).

We establish a sharp dichotomy across all three main classes (Theorems 4.2, 4.3, and 4.4):
1. **Theorem A (Symmetric classes — `#ANC ∈ #P`, hence `#P`-complete):** For every deterministic system (parallel SyDS/DHN and fixed-permutation SDS) in **Theorem 4.3** (symmetric, $w_{ii}=1$, $w_{ij}\in\{0,1,2\}$, deg $\le 3$), **Theorem 4.4** (symmetric, $w_{ii}=0$, $w_{ij}\in\{0,1,2\}$, deg $\le 4$), and **symmetric Theorem 4.2** ($w_{ii}=1$, deg $\le 3$, $\le 2$ positive integer weights per rule, 2 rules — even with binary-encoded weights via the finite hyperplane arrangement of size-$\le 4$ multisubsets), exact integerization $\tilde{w}_{ij} = 2w_{ij}$, $\tilde{h}_i = \mathrm{clamp}(2\lceil h_i\rceil - 1, \pm(2S_{\max}+1))$ eliminates the `sgn(0) = +1` tie issue and yields Goles–Fogelman–Pellegrin integer Lyapunov bounds $T_{\mathrm{par}}(n) \le 44n$ (Thm. 4.3) / $50n$ (Thm. 4.4) and $T_{\mathrm{seq}}(n) \le 22n$ (Thm. 4.3) / $25n$ (Thm. 4.4). Thus ancestor checking is in deterministic polynomial time, so `#ANC ∈ #P` and `#ANC` is `#P`-complete (by Corollaries 4.1–4.2). *(Arbitrary-schedule async DHNs have $O(n)$-flip reachability in `NP`, not deterministic `F_S`.)*
2. **Theorem B (Non-symmetric Theorem 4.2 — `PSPACE`-complete `ANC` and `FPSPACE`-complete `#ANC`):** Under Theorem 4.2's five bullets without symmetry (connected simple graph, deg $\le 3$, $w_{ii}=1$, weights in $\{0,1,2\}$, two monotone LTF rules `OR` [arity $1,2$, $T=2$] and `AND` [arity $2$, $T=4$]), we build a 4-layer zero-leak dual-rail `Toffoli`/`CNOT` simulation of an explicit garbage-free recursive reversible `QBF` evaluator with a coupled $k=3m+3$-bit counter. Exact backward preimage counts (`[3,2,2,1]` for both `Toffoli` and `CNOT`, unique valid `L0` preimage) yield exact closed forms:
   - `SDS` ($\Pi = (L_0,\dots,L_{D-1})$, with interleaved pure-`COPY` rounds so $g_{R-1}=h_{R-1}=0$ and max deg $\le 3$ at all boundaries): $\#\mathrm{ANC}(S_\Phi, C_0) = L_{\mathrm{cyc}}(\Phi)\cdot 2^{|L_0|+\dots+|L_{D-2}|}$,
   - `SYDS` (parallel + bridged $D$-node `COPY` tag ring attached to a guaranteed deg-$2$ `COPY` node in $L_0$): $\#\mathrm{ANC}(S_\Phi, C_0) = D\cdot L_{\mathrm{cyc}}(\Phi)\cdot 12^{G_{\mathrm{tot}} + H_{\mathrm{tot}}}$,
   with $L_{\mathrm{cyc}}(\Phi) = 8^m + 1$ if $\Phi$ is FALSE and $10\cdot 8^m + 1$ if $\Phi$ is TRUE. Hence `ANC` is `PSPACE`-complete, `#ANC` is `FPSPACE`-complete (`FP^{#ANC} = FPSPACE`), thresholding `#ANC` is `PSPACE`-complete, and `#ANC ∈ #P` implies `PSPACE = C_=P = PP`.

## Gate 1 Novelty Receipt

- **Checked UTC:** `2026-12-28T17:42:48Z` – `2026-12-28T17:46:55Z`
- **`ls targets/`:** Checked `tosic|2757|tr06-159|hopfield|barrett|monotone.*syds|monotone.*sds|anc` → only `tosic-tr05-051-sym-sds-deg3-fp` (different paper/problem: `#FP` of symmetric degree-3 Boolean S(y)DS).
- **`tools/novelty_grep.py`:** Scanned `watch/` for `Tosic`, `Hopfield`, `2757`, `TR06-159`, `#ANC` → `0` relevant hits (all hits were substring matches on unrelated IDs/commits).
- **`tools/isitsolved_watch.py query "Hopfield" --no-fail`:** `0` relevant hits.
- **Crossref (`10.46298/dmtcs.2757`) & OpenCitations v2:** `7` total OCv2 citers (`10.1007/s12572-018-0237-6` Adiga et al. 2018 survey; `10.1007/s41745-021-00260-2` Bissett et al. 2021 epidemiology; `10.1007/978-3-319-47103-7_7` Tošić 2016; `10.1007/978-3-319-30000-9_45` Dennunzio et al. 2016 reaction systems; `10.1007/978-3-319-64635-0_8` Tošić–Ordonez 2017; `10.1007/978-3-030-67318-5_23` Tošić 2021; `10.1007/978-3-030-65347-7_45` Priest et al. 2020) — checked via `search_web`; Tošić's 2016 and 2021 papers do not resolve `#ANC ∈ #P`.
- **arXiv (`tools/arxiv_fetch.py query`):** `all:"Hopfield" AND all:"ancestors"` → `0`; `all:"sequential dynamical" AND (all:"ancestor" OR all:"basin")` → `0`.
- **Semantic Scholar API:** `DOI:10.46298/dmtcs.2757` returned empty/not indexed (`None`). OpenAlex daily budget `$0` until `04:40 UTC`.
- **Web search:** Searched `Tosic TR06-159`, `Tosic 10.46298/dmtcs.2757`, `Tosic 2021 On Efficiency and Predictability`, `Tosic 2016 On Simple Models`, `discrete Hopfield ancestors #P-complete PSPACE`, `Barrett Reachability monotone degree 3` → `0` prior resolutions of `#ANC ∈ #P` under Theorems 4.2–4.4.
