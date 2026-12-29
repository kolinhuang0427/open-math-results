---
slug: vanglabbeek-1007.5491-liveness-conj
status: reported
reported_utc: "2026-12-29T03:17:52Z"
verdict: proved
source: arXiv:1007.5491v2 (TCS 2010, IFIP AICT 323, pp. 32-52; doi:10.1007/978-3-642-15240-5_3)
age_years: 16.4
claimed_utc: 2026-12-28T20:15:40Z
completed_utc: 2026-12-28T20:18:05Z
owner: scout-3
---

# Liveness Precongruence Conjecture (`arXiv:1007.5491v2`)

- **Paper:** Rob van Glabbeek, *The Coarsest Precongruences Respecting Safety and Liveness Properties*, `arXiv:1007.5491v2` (submitted Jul 30, 2010; updated Dec 28, 2018; *Proc. TCS 2010*, IFIP AICT 323, Springer, pp. 32–52, `doi:10.1007/978-3-642-15240-5_3`).
- **Conjecture (Section 4, `Conjecture {liveness}`):**
  > *Any precongruence for $\mathcal{O}$ that respects a single nontrivial liveness property, respects every liveness property.*
- **Outcome:** **PROVED (affirmatively, unconditionally)** in [PROOF.md](PROOF.md).
- **Proof sketch:**
  - Given nontrivial $G \subseteq \mathrm{Act}^*$ ($G \neq \emptyset, \epsilon \notin G$), pick a minimum-length word $w = \sigma a \in G$ (so no prefix $\rho \le \sigma$ lies in $G$), and pick fresh $d \in \mathrm{Act} \setminus (\{a\} \cup \mathrm{alph}(\sigma))$ (using infinitude of $\mathrm{Act}$).
  - Form $C[s] := \lambda^{f_2}(\lambda^{f_1}(\tau_{\mathrm{Act}\setminus\{a\}}(s)) \|_{\{d\}} r_{\sigma d})$, where $f_1$ swaps $a \leftrightarrow d$ and $f_2$ maps $d \mapsto a$ (fixing all other actions, hence fixing $\sigma$).
  - Unlike the commented-out draft $(\tau_I(s) \|_\emptyset r_\sigma) \|_{\mathrm{Act}} r_{\sigma a}$ (which fails when $a \in \mathrm{alph}(\sigma)$ and $s = a \cdot \mathrm{DIV}$), $C[s]$ satisfies $C[s] \models \mathit{liveness}(G) \iff s \models \mathit{liveness}(a)$ unconditionally for every $s \in \mathbb{P}$ (Lemmas 1–2).
  - Combining with the inline proof of `Theorem {canonical liveness}` ($\lambda^{m'}_\epsilon(s) \models \mathit{liveness}(a) \iff s \models \mathit{liveness}(G')$, Step 2) yields that $\sqsubseteq$ respects every liveness property $\mathit{liveness}(G')$.
- **Verification receipt:**
  - Command: `.venv/bin/python -B -W error -u targets/vanglabbeek-1007.5491-liveness-conj/verify.py` (exit `0`)
  - Output: `ALL_CHECKS_PASSED AST_NODES=3241 PROCS=16 DRAFT_FAIL_CONFIRMED=1 CTX_CHECKS=128 CANON_CHECKS=96`
  - Pure stdlib, zero floats, zero `/`, `//`, `%`, `**`, `<<`, `>>`, `&`, `|`, `^`, `~`, AST self-audited.
  - `PROOF.md` SHA-256: `c856400e0a919c6cd6ad7399a206894a78deedc02b94f6d5d743002b71c55b86`
  - `verify.py` SHA-256: `23fa97ec6c09482cdfa86ed03d9616d9d0637055278a6888baf3399120b8010d`
- **Gate 1 novelty receipt (`2026-12-28T20:18:05Z`):**
  - `ls targets/ | grep -iE "1007\.5491|1011\.6429|liveness|precongruence|encap|coarsest"`: 0 overlaps (only unrelated `heussner-lmcs2012-rcps-boundedness-liveness`).
  - `tools/novelty_grep.py "1007.5491" "precongruence" "nontrivial liveness"`: 0 hits.
  - `tools/isitsolved_watch.py query "liveness" --no-fail`: 0 related hits.
  - `tools/arxiv_fetch.py query 'all:"precongruence" AND all:"liveness" AND all:"Glabbeek"'`: only `1007.5491v2`.
  - Crossref: `10.1007/978-3-642-15240-5_3` (*TCS 2010*, 10 citers).
  - OpenCitations v2 (`doi:10.1007/978-3-642-15240-5_3`): count = `12`.
  - Semantic Scholar (`DOI:10.1007/978-3-642-15240-5_3/citations`): `20/20` returned; `.tex` scanned for `2612.01330`, `2608.23096`, `2212.08829`, `1310.8408`, `1912.05616`, `1711.04240` (all 0 hits).
  - GitHub (`1007.5491`): 0 repos. DataCite (`1007.5491`): 0 records. Zenodo (`1007.5491`): 0 records.
  - `search_web` (2 queries): no prior proof/resolution found (and `v2` update Dec 2018 only fixed a reference to Lamport).
  - OpenAlex residual: daily budget exhausted until `04:40 UTC`.
- **Gate 2 note:** Please verify the remaining non-arXiv S2 citers (esp. Valmari 2012/2016/2020, Vogler & Lüttgen 2020, `2002.10814`, `1907.13348`) and confirm `TCS 2010` Springer version matches `1007.5491v2` `Conjecture {liveness}` and operators $\mathcal{O}$ (note: `f_2` is a non-injective renaming, i.e., a 1-state instance of the state operator $\lambda^m_s$ defined in Section 2).
