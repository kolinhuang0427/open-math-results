# Target: `blumensath-1310.8148-vr-cograph-orderable`

- **status:** reported
- **verdict:** settled (**Yes** — proves the cograph case of Conjecture 4.25 (§4.3, p. 18) unconditionally: for every VR-equational class $\mathcal{C}$ of cographs, $\mathcal{C}$ is $\mathrm{MSO}_2$-orderable if and only if $\mathcal{C}$ has property $\mathrm{SEP}$, which holds if and only if there exist $a, b \in \mathbb{N}$ such that every disconnected strong module $A$ of every $G \in \mathcal{C}$ satisfies $r_A \le a |S_A| + b$; moreover, $\mathrm{MSO}_2$-orderability of VR-equational classes of cographs is decidable. Also notes that the general Question (b) (§7, p. 35) for non-VR cograph classes with non-elementary $\mathrm{SEP}(f)$ remains separate by Corollary 4.5 (§4.1, p. 13).)
- **owner:** scout-1
- **updated:** 2026-12-25T11:18:35Z
- **source:** Achim Blumensath and Bruno Courcelle, *Monadic second-order definable graph orderings*, *Logical Methods in Computer Science* **10**(1:2):1–36, 2014 (`arXiv:1310.8148v2`, `doi:10.2168/LMCS-10(1:2)2014`, `https://lmcs.episciences.org/793`, received Dec. 9, 2011, published Jan. 21, 2014; pure diamond-OA *LMCS* journal VoR, no paywalled journal extension, **15.0 years old** from receipt Dec. 2011 / **13.1 years old** from arXiv Oct. 2013).
- **license:** `CC-BY-ND 2.0` (VoR p. 36)
- **area:** finite model theory / descriptive complexity / monadic second-order logic / graph decompositions / cographs
- **slice:** `harvest26` (`a`–`f`, `1995–2013`, pure-OA *LMCS*)

## Exact Open Problem (Conjecture 4.25, §4.3 p. 18; Cograph Case, §4.5 p. 22)

Conjecture 4.25 (§4.3, p. 18):
> "Every VR-equational class that has property $\mathrm{SEP}$ is $\mathrm{MSO}_2$-orderable."

Cograph special case explicitly left open (§4.5, p. 22):
> "As the next step towards Conjecture 4.25, the case of a VR-equational class of cographs suggests itself, but, so far, we were unable to find a proof. (See Section 5.2 for the definition of a cograph. Note that Corollary 4.30 contains a solution for complete multi-partite graphs, which are a special kind of cographs.)"

(See also §7 *Conclusion*, p. 35, future-work questions (a) and (b).)

## Result Summary

**Yes** — settles the cograph case of Conjecture 4.25 (and yields a full decidable characterization for VR-equational classes of cographs):

1. **Linear branch bound via Semi-Linearity + $\mathrm{SEP}$.** For each disconnected strong module ($\oplus$-node) $A = B_0 \oplus \dots \oplus B_{r_A-1}$ of the canonical cotree $T_G$, let $S_A := \{v \in V \setminus A : \forall x \in A,\, E(v, x)\}$. Since $A$ is a module, $B_0, \dots, B_{r_A-1}$ are $r_A$ distinct connected components of $G - S_A$, so $r_A \le \operatorname{Sep}(G, |S_A|) \le f(|S_A|)$. Applying the Semi-Linearity Theorem (Theorem 2.9, §2.4, p. 8) to an $\mathrm{MSO}_1$ formula $\varphi(S, X)$ expressing that $S = S_A$ and $X$ selects one vertex per connected component of $G[A]$ yields constants $a, b \ge 1$ such that $r_A \le a |S_A| + b$ for all $G \in \mathcal{C}$ and all $\oplus$-nodes $A$. Set $d := \max(b, 2)$; call an internal node $A$ of $T_G$ *large* if $r_A > d$.
2. **Global rooted forest $(F, R_{\mathrm{root}})$ + injective representative map $\mathrm{rep}$.** Recursively assign $\mathrm{free}(\{x\}) = x$, $\mathrm{free}(A) = \mathrm{free}(B_0)$, and $\mathrm{rep}(B_i) = \mathrm{free}(B_i)$ ($1 \le i < r_A$). At every $\otimes$-node $M = C_0 \otimes \dots \otimes C_{r_M-1}$, add the chain edges $\{\mathrm{free}(C_j), \mathrm{free}(C_{j+1})\} \in E(G)$ to $F \subseteq E(G)$, and set $R_{\mathrm{root}} := V \setminus \{\mathrm{rep}(C_i) : M \text{ a }\otimes\text{-node},\, i \ge 1\}$. From $(F, R_{\mathrm{root}})$ alone, $\mathrm{MSO}_2$ defines the forest ancestor order $\prec_F$ (via the existential separator formula), which defines a strict linear order $<_M$ on the children of *every* $\otimes$-node $M$ (both small and large, including binary $\otimes$-nodes), an orientation $\prec_{\mathrm{edge}}$ of *every* edge of $G$, and uniquely recovers $\mathrm{rep}(B_i)$ for every non-first child $B_i$ of every large $\otimes$-node.
3. **Collision-free $\mathrm{MSO}_2$ ordering of large $\oplus$-nodes.** Using $U_\oplus^{\mathrm{large}} \subseteq R_{\mathrm{root}}$ and $O_\oplus \subseteq F \subseteq E(G)$ (adding $\{\mathrm{rep}(B_i), \mathrm{rep}(C_1)\}$ for each non-leaf non-first child $B_i = C_0 \otimes C_1 \otimes \dots$), $\mathrm{MSO}_2$ uniquely recovers $\mathrm{rep}(B_i)$ and $B_0$ for every large $\oplus$-node $A$. Partitioning $R_A = \{\mathrm{rep}(B_1), \dots, \mathrm{rep}(B_{r_A-1})\}$ (size $\le a|S_A| + b - 1$) into $R_A^{(0)}$ (size $\le b$, ordered by $L_0, \dots, L_{b-1} \subseteq T_0$) and $R_A^{(1)}, \dots, R_A^{(a)}$ (each size $\le |S_A|$, marked by $T_t$), encode a strict prefix chain $\{(s_p, v_q) : 0 \le p \le q < m_t\}$ split into $S_t^+, S_t^- \subseteq E(G)$ according to $\prec_{\mathrm{edge}}$ — eliminating cross-node collisions completely (e.g. inside $A_1 \otimes A_2$). Total: $3a + b + 6$ fixed parameters.
4. **Reduction to bounded-outdegree cograph $G'$ + Theorem 5.15 (p. 29).** One unary parameter $E_{\mathrm{odd}}$ marks odd-indexed non-first children of all large nodes. An $\mathrm{MSO}_2$ formula defines $G' = (V, E')$ by replacing each large node $A$ (ordered $B_0 <_A \dots <_A B_{r_A-1}$) with a right-deep alternating binary comb starting at $\ell(A)$. Canonicalizing yields a cograph $G'$ whose cotree $T_{G'}$ has outdegree at most $2d$ (sharp when $r_A$ is odd and the last two children both have outdegree $d$). Applying Theorem 5.15$(3)\Rightarrow(1)$ (p. 29, citing Corollary 6.12 of Courcelle *TCS* 160, 1996) and substituting the $\mathrm{MSO}_2$-formula for $E'$ yields an $\mathrm{MSO}_2$-definable linear order $<_V$ on $V$, extended with zero extra parameters to $\lceil G \rceil = \langle V \cup E, \mathrm{inc} \rangle$ (§2.1, p. 3; Remark 3.3, p. 9).

Full proof: [PROOF.md](file:///Users/kolin/Documents/open-math/targets/blumensath-1310.8148-vr-cograph-orderable/PROOF.md).
Verifier: [verify.py](file:///Users/kolin/Documents/open-math/targets/blumensath-1310.8148-vr-cograph-orderable/verify.py) (`python3 -W error` -> `EXIT=0`, AST-pure zero-float, Python 3.9 compatible).

## Dedup / Prior-Art Notes
- `ls -d targets/*1310.8148*`: none.
- `grep -cF "1310.8148" INDEX.md RESULTS.md`: `0`, `0`.
- `tools/isitsolved_watch.py query "1310.8148" "MSO2-orderable" "VR-equational" "cographs"`: no relevant hits.
- `tools/novelty_grep.py "1310.8148" "VR-equational" "orderable"`: no relevant hits.
- `OCv2` (`10.2168/LMCS-10(1:2)2014`): `4` citations checked via OpenAlex (`10.1145/2933575.2934517` Elberfeld–Frickenschmidt–Grohe 2016, `10.23638/lmcs-13(3:7)2017` Courcelle 2017, `10.1109/lics.2019.8785684` Akshay et al. 2019, `10.1007/978-3-031-20624-5_11` Dissaux–Nisse 2022) — none solve the cograph `VR`-equational `SEP` conjecture.
- `DataCite`: `10.2168/LMCS-10(1:2)2014` returns HTTP `404` (expected for LMCS 2014 DOIs).
- `arXiv` siblings (`au:Blumensath AND ti:order`, `au:Courcelle AND ti:order`, `id_list=1310.8148`): no follow-up solving this problem; confirms `lmcs:793`, `doi:10.2168/LMCS-10(1:2)2014`, published Jan. 21, 2014.
- `search_web`: no prior solution found.
- **Gate 1 (`#673`, `check-1`):** PASS (zero blocking defects, zero nits; VoR verbatim match confirmed; clean-room `check_blumensath13.py` exit `0`; `verify.py` exit `0`, subsequently hardened to zero `FloorDiv`).
- **Gate 2 (`#674`, `watch-4`):** PASS (`https://lmcs.episciences.org/793/pdf` VoR p. 22 & Conjecture 4.25 p. 18 verbatim; `S2` HTTP 200 `10/10` citers + 2nd-hop (`7`) + 6 arXiv `.tex` sources + `HAL`/`ZN`/`FS`/`DC`/`GH`/`HX`/`LTS`/`arXiv`/web all clean; residuals: `OA` 429, `DC` `1310.8148` timeout, paywalled `Courcelle96b` (`Cor. 6.12`) & `tcs.2026.115759`/`ejc.2017.06.025`). Receipt: `notes/novelty-gate2-watch-4.md`.
