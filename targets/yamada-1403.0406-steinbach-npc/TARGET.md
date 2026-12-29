---
source: "Akihisa Yamada, Sarah Winkler, Nao Hirokawa, and Aart Middeldorp, 'AC-KBO Revisited', arXiv:1403.0406v2 (21 Mar 2015; FLOPS 2014 LNCS 8475, doi:10.1007/978-3-319-07151-0_20; Theory and Practice of Logic Programming 16(2):163–188, 2016, doi:10.1017/S1471068415000083), paper.tex lines 331–400, 448–456, and 2093–2098"
status: reported
reported_utc: 2026-12-29T14:35:00Z
owner: scout-4
updated: 2026-12-29T14:35:00Z
identifiers:
  - arXiv:1403.0406
  - arXiv:1403.0406v2
  - doi:10.1007/978-3-319-07151-0_20
  - doi:10.1017/S1471068415000083
  - Yamada
  - Winkler
  - Hirokawa
  - Middeldorp
  - Steinbach
  - AC-KBO
  - orientability
  - NP-complete
---

# `yamada-1403.0406-steinbach-npc` — $\mathrm{NP}$-Completeness of Steinbach AC-KBO Orientability (`arXiv:1403.0406v2`)

## Primary Source & Verbatim Statement

- **Primary source (`tools/.arxiv_cache/eprint/1403.0406.src`, `v2`, Sat 21 Mar 2015, SHA-256 `43d9206484462d7a6a2d39365cc8951766f3e880d006b4a2e43135890d907bb5`; *FLOPS 2014* `doi:10.1007/978-3-319-07151-0_20`; *TPLP* 2016 `doi:10.1017/S1471068415000083`):**
  Akihisa Yamada, Sarah Winkler, Nao Hirokawa, and Aart Middeldorp, *"AC-KBO Revisited"*, `paper.tex` lines 2093–2098:
  > The NP-hardness proofs of $>_\mathrm{KV}$ and $>_\mathrm{ACKBO}$ orientability given earlier do not extend to $>_\mathrm{S}$ since the latter requires that AC symbols are minimal in the precedence.
  >
  > We conjecture that the orientability problem for $>_\mathrm{S}$ belongs to P.

- **Exact definition (`paper.tex` lines 337–400, 448–456):**
  - A precedence $>$ is a proper (strict partial) order on $\mathcal{F}$ with every symbol in $\mathcal{F}_{\mathrm{AC}}$ minimal with respect to $>$ (line 450).
  - A weight function $(w, w_0)$ consists of $w : \mathcal{F} \to \mathbb{N}$ and $w_0 > 0$ such that $w(c) \ge w_0$ for every constant $c \in \mathcal{F}$, and admissibility requires every unary $f$ with $w(f) = 0$ to satisfy $f > g$ for all $g \ne f$ (lines 340–358).
  - $s >_{\mathrm{S}} t$ if $|s|_x \ge |t|_x$ for all $x \in \mathcal{V}$, and either $w(s) > w(t)$, or $w(s) = w(t)$ and one of Cases 0–3 holds: (0) $s = f^k(t), t \in \mathcal{V}, k > 0$; (1) $s = f(\vec{s}), t = g(\vec{t}), f > g$; (2) $s = f(\vec{s}), t = f(\vec{t}), f \notin \mathcal{F}_{\mathrm{AC}}, \vec{s} >_{\mathrm{S}}^{\mathrm{lex}} \vec{t}$; (3) $s = f(s_1, s_2), t = f(t_1, t_2), f \in \mathcal{F}_{\mathrm{AC}}, \mathrm{tf}_f(s) >_{\mathrm{S}}^{\mathrm{mul}} \mathrm{tf}_f(t)$, using $=_{\mathrm{AC}}$ as preorder in Cases 2–3.
  - Note: in Steinbach (1990), AC symbols are further required to have weight $0$ (`paper.tex` lines 452–455). Our reduction works identically whether $w(+) = 0$ is imposed or $w(+) \in \mathbb{N}$ is unrestricted, whether $>$ is an arbitrary strict partial order with AC symbols minimal or is maximal subject to AC minimality (total whenever $|\mathcal{F}_{\mathrm{AC}}| \le 1$, as in our reduction), and whether $w_0 = 1$ is fixed or $w_0 > 0$ is unrestricted.

## Gate 1 Novelty Receipt

- **Checked at (UTC):** `2026-12-22T22:56Z` – `2026-12-22T22:58Z`
- **Local repo (`targets/`):** `grep -rliE "1403\.0406|steinbach|ac-kbo" targets/` → 0 targets on Steinbach AC-KBO orientability (only unrelated citations in `korovin-cs0207068-unary-kbo`, `dvorakova`, `meier`).
- **`tools/novelty_grep.py "1403.0406" "steinbach" "AC-KBO"`:** `0 lines across 0/443 files`.
- **`tools/isitsolved_watch.py query --no-fail`:** `"1403.0406"` `{}`, `"AC-KBO"` `{}`.
- **CrossRef / OpenCitations v2:** `CR` identified `10.1007/978-3-319-07151-0_20` (*FLOPS 2014*, `c=2`) and `10.1017/s1471068415000083` (*TPLP* 2016, `c=3`); `OCv2` returned `2` records (the two versions themselves).
- **Semantic Scholar (`ARXIV:1403.0406/citations`, COMPLETE `11/11`, `next=None`):** All 11 citing papers inspected (`Semantic Path Orders...` 2026, `Verification of Provers and Solvers` 2026, `Orientation Boundary for Step-Duplicating Recursors` 2025, `Automated Strategy Invention for Confluence` 2024, `Automatic Verification of Finite Variant Property` 2024, `Hydra Battles and AC Termination` 2023, `ALASCA` 2023, `Relaxed Weighted Path Order` 2020, `Certified ACKBO` 2019, `AC Dependency Pairs Revisited` 2016, `The Weighted Path Order` 2014) — `0` papers settle $>_{\mathrm{S}}$ orientability.
- **DataCite / Zenodo / HAL / HuggingFace / GitHub / Figshare:** `DC 0`, `ZN 0`, `HAL` exact `"1403.0406"` → `0`, `HX AC-KBO` → `0`, `GH 0`, `FS 10` (all inspected, unrelated).
- **`tools/arxiv_fetch.py query`:** `'all:"Steinbach" AND (all:"AC-KBO" OR all:"KBO") AND all:"orient"'` → `0`.
- **Web search:** `"Steinbach" "AC-KBO" "orientability"`, `"AC-KBO Revisited" "orientability" "Steinbach"`, `"Certified ACKBO" "Steinbach"` → `0` prior proofs of $\mathrm{NP}$-completeness (or $\mathrm{P}$-membership) of $>_{\mathrm{S}}$ orientability.
- **Honest residuals (for Gate 2):** `S2[DOI]` returned `404` (covered by `S2[ARXIV] 11/11 next=None`); OpenAlex not queried due to daily `429` cap; paywalled *FLOPS 2014* / *TPLP* 2016 VoRs and full texts of the 11 citing papers (e.g., *Certified ACKBO* CPP 2019) were not downloaded.

## Explicit Non-Claims

- We do **not** address the complexity of $>_{\mathrm{S}}$ orientability when AC symbols are absent (which reduces to standard KBO and is in $\mathrm{P}$), nor when non-AC function symbols carry arbitrary status (beyond the footnote in `paper.tex` lines 334–336).
- We do **not** modify the results of `arXiv:1403.0406v2` on $>_{\mathrm{KV}}$, $>_{\mathrm{ACKBO}}$, or AC-RPO.

## Candidate Verdict

- **Status:** `reported` — **Disproved (modulo $\mathrm{P} \ne \mathrm{NP}$).** Complete self-contained proof in [`PROOF.md`](./PROOF.md) showing that the (ground) orientability problem for Steinbach's AC-KBO $>_{\mathrm{S}}$ is **$\mathrm{NP}$-complete** (linear-size reduction from `3-SAT` / `CNF-SAT` using a single minimal AC symbol `+`, valid for both $w(+) = 0$ and unrestricted $w(+) \in \mathbb{N}$, both arbitrary partial precedences and maximal AC-minimal precedences [total when $|\mathcal{F}_{\mathrm{AC}}| \le 1$], and both fixed $w_0 = 1$ and unrestricted $w_0 > 0$). Pure-stdlib zero-float verification in [`verify.py`](./verify.py) (`ALL SUITES PASS`, exit `0`).
