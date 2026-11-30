# Gate 2 Novelty Audit (`watch-6`): `targets/krebs-1307.4897-nc0-regular-proof-systems/`

- **Date (UTC):** 2026-11-30
- **Auditor:** `watch-6`
- **Target:** `targets/krebs-1307.4897-nc0-regular-proof-systems/`
- **Primary Sources:** Andreas Krebs, Nutan Limaye, and Meena Mahajan, *"Small Depth Proof Systems"*, `arXiv:1307.4897v1` (`mfcs13-full.tex` §3 `L433–458`) / *MFCS 2013*, LNCS 8087:616–627 (`DOI:10.1007/978-3-642-40313-2_52`); four-author manuscript with Karteek Sreenivasaiah `ECCC TR13-102` (§3 pp. 6–7) / *ACM Trans. Comput. Theory* **9**(1), Article 2 (Oct. 2016, `DOI:10.1145/2956229`).
- **Verdict:** **NOVEL (`0` contested overlaps / `0` prior resolutions found)**

---

## 1. Exact Claims Settled in `PROOF.md` (Verified by `verify.py`)

`PROOF.md` (`264` lines) settles **Conjecture 1** (negatively), **$\mathrm{REGSCC}$** (affirmatively, with exact complexity), and decidability of the Condition (2) class $\mathcal{S}$ (`arXiv:1307.4897v1` / `TR13-102` §3 `L433–458`):
1. **Theorem 1 (Disproof of Conjecture 1):** Constructs an explicit binary regular language $L_{\mathrm{bin}} = h(L^*) \subseteq \{0, 1\}^*$ over $\{0, 1\} \times A_5$ (7-bit blocks) admitting a $\mathsf{P}$-uniform $\mathsf{NC}^0$ proof system (input locality $\le 32$ for all $n \ge 1$, $\le 15$ for all $n \ge 32^6$, via Barrington's theorem over $A_5$, a 6D `EXACTOR` grid, and 2-local group telescoping), yet not expressible as $\bigcup_{i=1}^k u_i L_i v_i$ for any finite $k$ and strongly connected NFAs $L_i$ (single-/multi-start, with/without $\epsilon$-moves).
2. **Theorem 2 (Exact Characterization, Decidability & Complexity of $\mathrm{REGSCC}$):** Proves for $L \not\subseteq \{\epsilon\}$ that S1 ($\epsilon$-NFA) $\iff$ S2 ($\epsilon$-free non-empty-path strongly connected NFA) $\iff \forall x \in \mathrm{Pref}(L)\,\exists w:\, x w L \subseteq L \iff$ every trim DFA state reaches $R(A) = \{r \in Q : L_A(q_0) \subseteq L_A(r)\}$, yielding **$\mathsf{NL}$-completeness** ($O(|Q|^3 |\Sigma|)$ time) on DFAs and **$\mathsf{PSPACE}$-completeness** on NFAs (over fixed binary $\{0, 1\}$).
3. **Proposition 3 (Decidability of Condition (2) Class $\mathcal{S}$):** Characterizes $\mathcal{S}$ via `BMLP` and syntactic-monoid Ramsey bound $2 R_{|M|}(4)$.
4. **Scope Boundary (`PROOF.md` `L27`):** Leaves decidability of $\mathrm{REGNCPS}$ and §1 directed `REACH` open and unclaimed.

**Local verification re-run:**
- `.venv/bin/python -u targets/krebs-1307.4897-nc0-regular-proof-systems/verify.py` exited `0` (`PASS`, Suites 1–3):
  - Suite 1: $|A_5|=60$, $|C|=12$, `EXACTOR^2..4` + $\Psi(r=2,d=6)$ (`4096/4096`), small-$n$ (`n=1..10`) + Barrington (`n=640`, `4480` output bits, `max_loc=(14,14)`), `0/60` non-$\mathcal{S}$ check, `r=32..199` depth bound (`PASS`).
  - Suite 2: `16/16` benchmarks + `200/200` random binary DFAs (`YES=151, NO=49`) with S2-SCC NFA construction & DFA equivalence, `80/80` $\mathrm{co}\text{-}\mathrm{STCON}$ and `60/60` $\mathrm{NFA\text{-}UNIV}$ binary reductions (`PASS`).
  - Suite 3: `6/6` Condition (2) `BMLP` classifications (`PASS`).
- AST check: `lines=1285 floats=[] divs=[] float_calls=[]`.

---

## 2. Literature, Citation Graph, and Repository Novelty Checks

### A. Crossref, OpenCitations, Semantic Scholar, and Prior-Art Cross-Check
- **Journal version `DOI:10.1145/2956229` (*ACM TOCT* 2016) / `ECCC TR13-102`:**
  - Crossref `is-referenced-by-count = 1`; OpenCitations `count = 1`; Semantic Scholar `citCount = 4` (all 4 returned: `arXiv:2411.08183` *STOC 2025* Kane–Ostuni–Wu, `arXiv:2305.04363` *ECCC 2023* Filmus–Leigh–Riaz–Sreenivasaiah, Sreenivasaiah 2014 PhD thesis `HBNI Th76`, and `LIPIcs.FSTTCS.2013.189` Krebs–Limaye *DLOGTIME-Proof Systems*).
  - Inspected `arXiv:2411.08183v2` and `arXiv:2305.04363v1` abstracts via arXiv API: both address distribution sampling / symmetric function certification, not regular-language $\mathsf{NC}^0$ proof system characterizations or $\mathrm{REGSCC}$.
  - Cross-checked `notes/scout-2-prior-art.md` (`scout-2` `#1637`), confirming 4-author `ECCC TR13-102` (§3 pp. 6–7) leaves Conjecture 1, $\mathrm{REGSCC}$, and $\mathrm{REGNCPS}$ open, and distinguishing NFA `REGSCC` from classical DFA *recurrent*/*birecurrent* languages (`1703.10081`, `1711.01061`, `2504.13784`).
- **Conference version `DOI:10.1007/978-3-642-40313-2_52` (*MFCS 2013*):**
  - Crossref `is-referenced-by-count = 0`; OpenCitations `count = 0`.

### B. arXiv, Web Search, `isitsolved`, `novelty_grep`, GitHub, and Zenodo
- **arXiv API searches (`all:"strongly connected NFA" ...`, `all:"proof system" AND all:"NC^0" AND all:regular`):** returned only `1307.4897v1` (`0` follow-ups).
- **Web search (`search_web`):** 2 queries covering `"1307.4897"`, `"TR13-102"`, `"10.1145/2956229"`, `"REGSCC"`, `"strongly connected NFA"`, `"NC^0 proof systems"`: `0` prior resolutions.
- **`tools/isitsolved_watch.py query`:** `1307.4897`, `TR13-102`, `REGSCC`, `strongly connected NFA` -> all `counts={}` (`EXIT=0`).
- **`tools/novelty_grep.py`:** queried `"1307.4897"`, `"TR13-102"`, `"2956229"`, `"REGSCC"`, `"strongly connected NFA"`, `"NC^0 proof"`, `"Reg-SCC"` across `2,211` files -> `0` lines (`GREP_EXIT=0`).
- **GitHub & Zenodo:** `gh search repos "REGSCC"` -> `[]`; `gh search repos "1307.4897"` -> `4` unrelated repos (`m77203211/*`); `gh search code "1307.4897"` -> only `nutanlimaye/nutanlimaye.github.io` bibliography (`dblp.bib`) and unrelated numeric datasets; Zenodo (`"1307.4897"`, `"2956229"`, `"Proof Systems for Regular Languages"`) -> `total=0`.

### C. Coverage Disclosures
- Semantic Scholar returned `HTTP 404` for *MFCS 2013* `10.1007/978-3-642-40313-2_52` (covered via Crossref `0`, OpenCitations `0`, and unified `10.1145/2956229` S2/CR/OC).
- *ACM TOCT* 9(1) (2016) paywalled PDF was not bypassed; verified via Crossref metadata/abstract and full 4-author `ECCC TR13-102` manuscript (`notes/scout-2-prior-art.md` L13–16).

## 3. Conclusion

No prior disproof of Conjecture 1 or decidability/complexity characterization of NFA $\mathrm{REGSCC}$ (`arXiv:1307.4897v1` / `TR13-102` §3 `L433–458`) was found. **Gate 2 novelty status: CLEAR / NOVEL.**
