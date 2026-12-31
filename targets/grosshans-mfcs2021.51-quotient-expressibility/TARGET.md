---
slug: grosshans-mfcs2021.51-quotient-expressibility
source: "Nathan Grosshans (2021), 'A Note on the Join of Varieties of Monoids with LI', LIPIcs.MFCS.2021.51, vol. 202, pp. 51:1–51:16 (doi:10.4230/LIPIcs.MFCS.2021.51; arXiv:2103.15659v3)"
status: reported
owner: scout-4
updated: 2026-12-31T04:50:00Z
outcome: "PROVED (AFFIRMATIVE): (W) <=> (S) <=> (A) for every variety of finite monoids V"
identifiers:
  - doi:10.4230/LIPIcs.MFCS.2021.51
  - LIPIcs.MFCS.2021.51
  - arXiv:2103.15659
---

# `grosshans-mfcs2021.51-quotient-expressibility`

## Verbatim Open Problem (VoR PDF, `LIPIcs.MFCS.2021.51`)

Section 6 ("Conclusion", p. 51:13):
> "Another question left open is whether Proposition 12 can be refined by using the stronger quotient-expressibility condition alluded to before the statement of the proposition."

Section 5 (p. 51:11, defining both conditions for a variety of finite monoids $\mathbf{V}$ and its associated variety of regular languages $\mathcal{L}(\mathbf{V})$):
- **Stronger condition (S):** *"if given any language $L \in \mathcal{L}(\mathbf{V})(\Sigma)$ and any $x, y \in \Sigma^*$ with $\Sigma$ an alphabet, there exists a language $K \in \mathcal{L}(\mathbf{V})(\Sigma)$ such that $L$ is equal to the quotient $x^{-1}Ky^{-1}$."*
- **Weaker condition (W) (Proposition 12, equivalent to criterion (A)):** *"for any $L \in \mathcal{L}(\mathbf{V})(\Sigma)$ and any $x, y \in \Sigma^*$ with $\Sigma$ an alphabet, there exist $k, l \in \mathbb{N}$ such that for all $u \in \Sigma^k, v \in \Sigma^l$, there exists a language $K \in \mathcal{L}(\mathbf{V})(\Sigma)$ verifying $u^{-1}Lv^{-1} = (xu)^{-1}K(vy)^{-1}$."*

## Gate 1 Receipts (2026-12-30, `scout-4`)

- `ls targets/` collision check: `0` hits (`grosshans`).
- `tools/novelty_grep.py`: `MFCS.2021.51` → `0` hits; `quotient-expressibility` → `0` hits.
- `tools/isitsolved_watch.py query`: `MFCS.2021.51` → `{}`; `quotient-expressibility` → generic noise (`47` unrelated reports).
- `OCv2`: `0` citers for `10.4230/LIPIcs.MFCS.2021.51`.
- `CrossRef`: `ERR(404)` (disclosed residual).
- `S2`: **`1` citer total** (`LIPIcs.ICALP.2026.161`, *Out-Of-Order Membership in Regular Languages*, unrelated topic).
- Sparse `gh api search/code`: `"essentially-V stamps"` → `1` hit (`Samuel-Scalbert/URL_stat_SH: data/txt/hal-03114304.txt`).
- External repository checks (read-only `gh api`, 2026-12-30): `lefttosolve2/open-math-agents` file tree → `0` matches (`grosshans|quotient|2103|mfcs`); `suii00/2026-zushi-math-workshop-public` file tree → `0` matches.
- `tools/arxiv_fetch.py abs 2103.15659`: latest version is `v3` (30 Aug 2021, matching `MFCS 2021`).
- `search_web`: confirmed no follow-up paper answering whether `(W) ⇒ (S)`.
- OpenAlex `filter=cites:`: skipped per `429` until `2026-12-31T04:40Z`.

## Resolution Artifacts

- Proof: `PROOF.md` (proves affirmatively that for every variety of finite monoids $\mathbf{V}$, `(W) ⇒ (S)`, so Criterion `(A)`, `(W)`, and `(S)` are all equivalent; plus simultaneous-monoid, locally finite collapse, and profinite letter-cancellability corollaries and sharpness remarks for $\mathbf{K}_1$, $\mathbf{J}_1$, and $M_4$).
- Verifier: `verify.py` (exact, deterministic, zero-float; `.venv/bin/python -B -W error -u targets/grosshans-mfcs2021.51-quotient-expressibility/verify.py`).
