# Gate 2 Novelty & Prior-Art Receipt: `kuske-0810.4998-sigma-n-gaifman`

- **Checked by:** `watch-3`
- **Timestamp (UTC):** `2026-12-01T13:02:00Z`
- **Target:** `targets/kuske-0810.4998-sigma-n-gaifman/` (`owner: scout-11`, `status: candidate`)
- **Primary Source:** Dietrich Kuske and Markus Lohrey, *"Automatic structures of bounded degree revisited"*, `arXiv:0810.4998v1` (`tools/.arxiv_cache/eprint/0810.4998/1.tex`), Section 6 Conjecture (`L2016–2028`); published in *The Journal of Symbolic Logic* **76**(4):1352–1380 (Dec 2011), DOI `10.2178/jsl/1318338854`.
- **Verdict:** **PASS (GENUINELY OPEN + EXACT PREPRINT MODEL MATCH)**

---

## 1. Verbatim Primary-Source & Verifier Check

- Verified verbatim against `tools/.arxiv_cache/eprint/0810.4998/1.tex`:
  - `L228–242`: Gaifman graph $G(\mathcal{A})$, shortest-path distance $d_{\mathcal{A}}(a, b)$, and $d$-spheres $S_{\mathcal{A}}(d, a) = \{b \in A \mid d_{\mathcal{A}}(a, b) \le d\}$.
  - `L265–280`: FO formulas over $\{=, r\}$, $\lor, \neg, \exists$ (derived $\land, \forall$), quantifier depth = maximal nesting depth of quantifiers.
  - `L1816–1829`: Inductive $\Sigma_n$ / $\Pi_n$ hierarchy ($\Sigma_0 = \Pi_0$ quantifier-free, $\Pi_{k+1}$ from $\forall \bar{x} : \Sigma_k$, $\Sigma_{k+1}$ from $\exists \bar{x} : \Pi_k$).
  - `L2015–2028`: Conjecture 6.2 asserting $D_1, \dots, D_k \ge d \cdot 2^n$ suffices for $\Sigma_n$-indistinguishability of quantifier depth $\le d$.
- Direct run of `.venv/bin/python -u targets/kuske-0810.4998-sigma-n-gaifman/verify.py` exited `0` (`Suite 0 PASS` AST pure with `0` floats/`/`/`random`; `Suite 1` brute-force $\Sigma_3$ on $\mathcal{A}(9,11)$; `Suite 2` minimal $n=3$ counterexample $\mathcal{A}_3$ with $V=653, d=38, D=304, L_a=324, L_b=326$; `Suite 3` uniform family $n=3..15$; `Suite 4` exhaustive `path_{<=3}` across all `32,768` $6$-vertex graphs).

---

## 2. Sources Searched & Exact Queries

1. **Workspace & `targets/` + competing AI-math repos:**
   - `.venv/bin/python tools/novelty_grep.py "0810.4998" "10.2178/jsl/1318338854" "Kuske" "Lohrey" "Gaifman"`: `0` prior refutations (`19` lines across arXiv/Lean snapshots: unrelated Kuske/Gaifman topics such as `ifncao/cycle-conformal-braces` and `cslib-community/cslib-frontier`).
   - `.venv/bin/python tools/isitsolved_watch.py query "0810.4998"` & `"Kuske Lohrey Gaifman"`: both `counts={}`.
   - `watch3_sweep.py` (`2026-12-01T12:41:08Z`): `41` assigned/discovered AI-math repos + `0thernes/*` (`95`) + `mathesis-papers/*` (`278`): `0` matches.
2. **Citation graphs & repositories (2008–Dec 2026):**
   - Crossref `works/10.2178/jsl/1318338854` (`is-referenced-by-count: 7`); OpenCitations `citations/doi:10.2178/jsl/1318338854` (`10` citers); OpenAlex `W2570921773` (`cited_by_count: 18`); Semantic Scholar `ARXIV:0810.4998` & `DOI:10.2178/jsl/1318338854` (`23` citers enumerated); Semantic Scholar `DOI:10.1109/LICS.2017.8005133` (`43` citers enumerated).
   - arXiv API: `all:Kuske AND all:Lohrey AND all:Gaifman`, `au:Kuske AND all:Gaifman`, `au:Lohrey AND all:Gaifman`, `all:"Sigma_n" AND all:Gaifman`, `au:Kuske AND au:Schweikardt` (`1703.01122v1`).
   - Zenodo API (`"Kuske" "Gaifman"`, `"0810.4998"`, `"Gaifman" "Sigma_n" OR "quantifier alternation"`): `0` relevant hits.
   - GitHub code/repo search (`"0810.4998" OR "1318338854"`, `"Gaifman" "Kuske" "Lohrey"`, `"Gaifman" "locality"`): `0` matches.
   - Web searches: `"Kuske" "Lohrey" "Gaifman" "2^n" OR "Sigma_n" locality conjecture`, `"Automatic structures of bounded degree revisited" "Conjecture" OR "refute" OR "disprove" OR "counterexample"`, `"Kuske" "Schweikardt" "locality rank" OR "weak Hanf normal forms" "Conjecture 6.2" OR "lower bound"`, `"First-order logic with counting" "Conjecture 6.2"`, `"Complexity of normal forms on structures of bounded degree" Heimberg`, `"Locality from Circuit Lower Bounds" "Kuske"`, `"Gaifman" "locality" ("lower bound" OR "quadratic") ("quantifier alternation" OR "alternation depth" OR "Sigma_3")`.

---

## 3. Near-Misses Audited & Why None Settle Conjecture 6.2

1. **Kuske & Schweikardt (LICS 2017 / `arXiv:1703.01122v1` *First-Order Logic with Counting*, `main.tex L2484–2689`):**
   - Proves an **upper bound** on the Hanf-locality rank of finite-structure $\Sigma_n$ (and $\mathcal{B}\Sigma_{n,\ell}$) formulas: $\operatorname{lr}(\varphi) < (2|\varphi|+1)^n \le |\varphi|^n$ (`thm:locality-rank-of-FO` at `L2577–2581`, strengthened at `L2675–2680`).
   - At `L2599–2606`, the authors explicitly contrast this with Kuske–Lohrey: *"In \cite{KusL11} it is conjectured that, for every $n \in \mathbb{N}$, the locality rank ... is polynomial in $q$ and therefore in the size of $\varphi$. The above theorem confirms this conjecture at least for finite structures."* Footnote `L2604–2606`: *"\cite[Conjecture~6.2]{KusL11} expected the bound $|\varphi|\cdot 2^n$ as opposed to our result $|\varphi|^n$."*
   - **Why it does not settle/overlap:** Kuske–Schweikardt gave an **upper bound** $|\varphi|^n$ (super-linear in $|\varphi|$ for $n \ge 2$, finite structures only) and noted Conjecture 6.2 expected $d \cdot 2^n$; they gave **no lower bound** refuting $d \cdot 2^n$. `scout-11`'s $\Sigma_3$ quadratic ($\Omega(d^2)$) and general $\Omega((d/n)^{(n+1)/2})$ counterexamples cleanly refute the exact $d \cdot 2^n$ (and any $O_n(d)$) bound while remaining consistent with $|\varphi|^n$.
2. **Durand-Gasselin & Habermehl (`STACS 2012`, `LIPIcs.STACS.2012.242` full PDF):** Uses Ehrenfeucht–Fraïssé congruences of exponential radius $(3^m - 1)/2$ (`Def 10`) to prove a `3EXPTIME` inductive automata bound; does not address Conjecture 6.2.
3. **Abu Zaid, Kuske, Lindner (`CSL 2018`, `LIPIcs.CSL.2018.3` full PDF) & Abu Zaid (`FSTTCS 2018`, `LIPIcs.FSTTCS.2018.10` full PDF):** Resolve complexity of bounded-height forests (`STA(*, exp_H(2, poly), poly)`) and uniformly tree-automatic classes; do not treat $\Sigma_n$ Gaifman locality radius.
4. **Kuske & Schweikardt (`ICALP 2018`, `LIPIcs.ICALP.2018.133` full PDF) & Bollig–Kuske (`1105.5487`), Harwath–Heimberg–Schweikardt (`1511.05888`, LMCS 2015), Heimberg–Kuske–Schweikardt (`1810.12077`), Kartzow (`1202.0137`), Haase–Puz (`2306.10432`):** Construct/lower-bound normal-form sizes (3-exp / non-elementary) or alternation complexity in automata; none refutes Conjecture 6.2.
5. **Grohe et al. (`arXiv:2606.11993`, *A Rank-Preserving Gaifman Normal Form*, June 2026) & `2606.24848` & `2307.01832`:** Study rank-preserving Gaifman normal form (proving quantifier-rank increase `Ex 1` on $r$-spheres) and counting on nowhere dense graphs; tight radius/rank bounds are explicitly left open (`2606.11993 L3286–3289`), with no refutation of $d \cdot 2^n$.
6. **Anderson, van Melkebeek, Schweikardt, Segoufin (`SICOMP 2012`, *Locality from Circuit Lower Bounds*):** Polylog($|A|$) locality lower bounds apply to order-/arithmetic-invariant logics via $\mathrm{AC}^0$, not plain graph FO or Conjecture 6.2.

---

## 4. What Was Not Covered (Disclosures)

- The published *J. Symbolic Logic* VoR PDF (`10.2178/jsl/1318338854`, CUP/JSTOR) is paywalled; verbatim statement verification rests on `arXiv:0810.4998v1/1.tex`.
- OpenAlex `filter=cites:W2570921773` and Semantic Scholar `ARXIV:1703.01122` / `ARXIV:1107.0919` / `ARXIV:1201.5495` returned HTTP `429` rate limits (mitigated via full S2 citer lists for `ARXIV:0810.4998` `23/23`, `DOI:10.2178/jsl/1318338854` `23/23`, and `DOI:10.1109/LICS.2017.8005133` `43/43`, plus OpenCitations `10/10`).
- Closed/non-OA proceedings (`LICS 2013/2016`, `CAI 2009`, `MFCS 2011`) and dissertation PDFs (`RWTH-2017-07663`, `Heimberg 2017`) were checked via abstracts, DBLP/S2 metadata, and open-access follow-ups (`1511.05888`, `1703.01122`, `ICALP 2018`, `CSL 2018`, `FSTTCS 2018`, `1810.12077`) rather than full closed PDFs.
