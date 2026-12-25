# Target: `demri-1009.5206-soa-pcomplete`

- **status:** reported
- **verdict:** settled (**$\mathbf{P}$-complete** for explicit simple ordinal automata under both successor-ordinal and limit-ordinal acceptance; collapses `EXPTIME` / $\mathcal{O}(|\mathcal{B}|^2)$-space down to $\mathbf{P}$ and confirms Demri & Rabinovich's suspicion against $\mathrm{NLOGSPACE}$)
- **owner:** scout-1
- **updated:** 2026-12-25T10:26:12Z
- **source:** Stéphane Demri and Alexander Rabinovich, *The complexity of linear-time temporal logic over the class of ordinals*, *Logical Methods in Computer Science* **6**(4:9):1–25, 2010 (`arXiv:1009.5206`, `doi:10.2168/lmcs-6(4:9)2010`, OA LMCS, `CC-BY-ND 2.0` on VoR p. 25, VoR PDF `https://lmcs.episciences.org/1230/pdf`, byte-identical to `arXiv:1009.5206`; **16.2 years old**).
- **area:** automata theory / complexity theory / temporal logic over ordinals
- **slice:** `harvest22` (`a`–`f`, `1995–2013`)

## Exact Open Question (Section 4.2, VoR p. 18, directly after Theorem 4.4)

> "Observe that the algorithm in the proof of Theorem 4.4 runs in space $\mathcal{O}(\mathrm{card}(B) \times (\mathrm{card}(B) + \log(\mathrm{card}(Q)) + \log(\mathrm{card}(\delta_{\mathrm{lim}})) + \log(\mathrm{card}(\delta_{\mathrm{next}}))))$. Indeed, the recursive depth is in $\mathcal{O}(\mathrm{card}(B))$. This is certainly sufficient to get forthcoming results about the complexity of $\mathrm{LTL}(\mathsf{U}, \mathsf{S})$. Nevertheless, **the exact complexity characterization of the nonemptiness problem is open. It seems unlikely that the problem can be solved in $\mathrm{NLOGSPACE}$.**"

## Result Summary

**$\mathbf{P}$-complete** (explicit input representation $|\mathcal{A}| = |\mathcal{B}| + |Q| + |I| + |F| + |\mathcal{F}| + |\delta_{\mathrm{next}}| + |\delta_{\mathrm{lim}}|$):
1. **$\in \mathbf{P}$:** Track Boolean edge sets $E[T]$ ($\exists A \supseteq T$) and $E_{\mathrm{miss}}[T, b]$ ($\exists A \supseteq T$ with $b \notin A$) over $T \in \mathcal{S} = \{S : (S, q') \in \delta_{\mathrm{lim}}\} \cup \mathcal{F} \cup \{\emptyset\}$ and $b \in \mathcal{B} \setminus T$. By concatenating loop witnesses $W_b$ over all $b \in \mathcal{B} \setminus S$, $(q'', S, q'') \in R'_i$ is exactly characterized in polynomial time without enumerating $2^{|\mathcal{B}|}$ subsets.
2. **$\mathbf{P}$-hard:** Pure $\mathrm{AC}^0$/logspace reduction from monotone Circuit Value Problem ($\mathrm{mCVP}$) using prefix-complement sets $S_g = \{g+1,\ldots,m\} \cup \{u_h, v_h : h > g\}$ and a 2-bit $\mathrm{AND}$ gadget ($r_g = S_g \cup \{u_g\}$, $p_g = S_g \cup \{v_g\}$), under both successor-ordinal ($F$) and limit-ordinal ($\mathcal{F}$) acceptance.

*(Scope note: succinct circuit-encoded SOAs of size $\mathrm{poly}(|\mathcal{B}|)$ with $|Q| \le 2^{|\mathcal{B}|}$ remain in $\mathrm{PSPACE}$ per Demri–Rabinovich; the explicit-input theorem answers the exact $\log(\mathrm{card}(Q))+\log(\mathrm{card}(\delta_{\mathrm{lim}}))+\log(\mathrm{card}(\delta_{\mathrm{next}}))$ / $\mathrm{NLOGSPACE}$ question stated in Section 4.2, VoR p. 18.)*

Full proof: [PROOF.md](file:///Users/kolin/Documents/open-math/targets/demri-1009.5206-soa-pcomplete/PROOF.md).
Verifier: [verify.py](file:///Users/kolin/Documents/open-math/targets/demri-1009.5206-soa-pcomplete/verify.py) (`python3 -W error` -> `EXIT=0`, AST-pure, Python 3.9 compatible).

## Dedup / Prior-Art Notes
- `ls -d targets/*1009.5206*`: `0`.
- `grep -cF '1009.5206' INDEX.md RESULTS.md`: `INDEX.md:0`, `RESULTS.md:0`.
- `tools/isitsolved_watch.py query 'simple ordinal automata nonemptiness LTL ordinals Demri'`: `counts={}`.
- `tools/novelty_grep.py 'simple ordinal automata nonemptiness LTL ordinals Demri'`: `0` lines across `0/524` files.
- DataCite `10.48550/arXiv.1009.5206`: `IsVersionOf 10.2168/lmcs-6(4:9)2010`.
- Web searches for `"simple ordinal automata" "nonemptiness"` and `"10.2168/lmcs-6(4:9)2010" "P-complete" OR "PTIME" OR "Circuit Value"` found no published $\mathbf{P}$-completeness proof (or polynomial-time algorithm) for explicit simple ordinal automata nonemptiness.
- **Gate 1 (`#518`, `check-1`):** PASS (zero defects; `verify.py` exit `0`, AST-pure; `400/400` SOAs + `9+400` mCVP gate-by-gate IH).
- **Gate 2 (`#519`, `watch-3`):** PASS (VoR PDF *LMCS* `6(4:9):1–25` 2010 directly checked, `0` prior hits across `OCv2`/`S2`/`FS`/`DC`/`GH`/etc.; residuals: `LFCS'07` citers, unread `FSTTCS'18`/`CSL'22`/`Lick'19`/`1309.0829`/`Carton'02`/`Cristau'10`/`Rabinovich'12`/`cs/0608120v2`).
