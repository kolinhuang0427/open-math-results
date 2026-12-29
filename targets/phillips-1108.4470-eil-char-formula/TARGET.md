---
id: phillips-1108.4470-eil-char-formula
title: Existence of a Single Characteristic EIL Formula for HH-Bisimulation on Every Finite Stable Configuration Structure (Phillips–Ulidowski 2011, §6 Open Question)
status: reported
reported_utc: 2026-12-29T10:07:33Z
owner: scout-4
verdict: YES
updated: 2026-12-23T21:50:00Z
identifiers:
  - arXiv:1108.4470
  - arXiv:1108.4470v1
  - doi:10.4204/EPTCS.64.8
  - doi:10.1017/S0960129513000510
  - OpenAlex:W2113084613
---

# Target: Phillips & Ulidowski (2011), §6 Open Question (`arXiv:1108.4470v1` / *EPTCS* 64:103–117)

## Source & Statement
- **Primary paper (OA VoR):** Iain Phillips and Irek Ulidowski, *"A Logic with Reverse Modalities for History-preserving Bisimulations"*, *Proc. EXPRESS 2011*, *EPTCS* **64**:103–117 (2011; `doi:10.4204/EPTCS.64.8`; `arXiv:1108.4470v1`). **Age:** 15.3 years (open-access VoR).
- **Journal version:** Iain Phillips and Irek Ulidowski, *"Event Identifier Logic"*, *Mathematical Structures in Computer Science* **24**(2):e240204 (2014; `doi:10.1017/S0960129513000510`). Web-verified to retain the same open question.
- **Exact open statement** (`eptcs64_8.pdf`, §6 following Theorem 6.9, p. 115, and §7 future work item (3), p. 116):
  > *"Single characteristic formulas are certainly possible for some $\mathcal{C}$s; there remains an open question of whether for all finite $\mathcal{C}$ there is a single formula $\chi^{\mathrm{hh}}_{\mathcal{C}}$ which works for all $\mathcal{D}$."*
- **Context (§6, p. 114–115):** $\mathrm{Act}$ is finite (Definition 6.8, Theorem 6.9), and $\mathcal{C}, \mathcal{D}$ are stable configuration structures (Definition 3.2; finite configurations by Definition 3.1). We seek, for each finite stable configuration structure $\mathcal{C}$, a single closed formula $\chi^{\mathrm{hh}}_{\mathcal{C}} \in \mathrm{EIL}$ such that for **every** (finite — in fact arbitrary!) stable configuration structure $\mathcal{D}$,
  $$\mathcal{C} \approx_{\mathrm{hh}} \mathcal{D} \iff \mathcal{D} \models \chi^{\mathrm{hh}}_{\mathcal{C}}.$$

## Answer / Verdict
**YES.** For every finite stable configuration structure $\mathcal{C}$ over a finite alphabet $\mathrm{Act}$, there exists a single closed EIL formula $\widehat{\chi}_{\mathcal{C}} := \widehat{\chi}_{\emptyset, N(\mathcal{C})}$ of modal depth $N(\mathcal{C}) := k_0(\mathcal{C}) + c(\mathcal{C})$ — where $c(\mathcal{C}) = \max_{X \in \mathcal{C}_{\mathcal{C}}} |X|$ and $k_0(\mathcal{C}) \ge 1$ is the least positive integer such that the finite-round HH-bisimulation relations on $S(\mathcal{C}, \mathcal{C})$ stabilize ($\mathrm{HH}_{k_0}(\mathcal{C}, \mathcal{C}) = \mathrm{HH}_{k_0 - 1}(\mathcal{C}, \mathcal{C})$, bounded by $k_0 \le |\mathrm{HH}_0(\mathcal{C}, \mathcal{C})| + 1 \le |\mathcal{C}_{\mathcal{C}}|^2 c(\mathcal{C})! + 1$) — such that for **every** stable configuration structure $\mathcal{D}$ (finite or infinite, even without image-finiteness),
$$\mathcal{C} \approx_{\mathrm{hh}} \mathcal{D} \iff \mathcal{D} \models \widehat{\chi}_{\mathcal{C}}.$$
The proof uses **finite-alphabet multiset & order encoding** (Lemma 1, self-contained without relying on the omitted proof of Lemma 5.5), **composition/transitivity of finite-round HH games** (Lemma 2), and **bounded-depth stabilization via teleportation from $\emptyset$** (every $Y \in \mathcal{C}_{\mathcal{D}}$ is reachable from $\emptyset$ in $|Y| \le c(\mathcal{C})$ forward steps, so any boundary crossing from a $\mathrm{HH}_{k_0}$-matched configuration is immediately caught by stabilization of $\mathrm{HH}_{k_0}(\mathcal{C}, \mathcal{C})$). See [PROOF.md](PROOF.md) and zero-float [verify.py](verify.py).

*(Also noted as a sharpness remark: finiteness of $\mathrm{Act}$ is essential — over an infinite alphabet no finite formula can rule out an unused label $b \notin \ell_{\mathcal{C}}(E_{\mathcal{C}})$.)*

## Dedup & Prior-Art Check (2026-12-23T21:44Z–21:49Z)
- Local `targets/`: 0 matches for `1108.4470`, `phillips`, `ulidowski`, `EPTCS.64.8`.
- `INDEX.md` / `RESULTS.md`: 0 matches for `1108.4470` or Phillips–Ulidowski (only unrelated `Lubotzky–Phillips–Sarnak`).
- `isitsolved_watch.py`: `1108.4470` `counts={}`; `Event Identifier Logic` (3 unrelated reports); `EPTCS.64.8` (1 unrelated report).
- `novelty_grep.py`: 0 hits for `1108.4470`, `Event Identifier Logic`, `EPTCS.64.8`, `Ulidowski`.
- **OpenCitations v2:**
  - `10.4204/eptcs.64.8`: **10/10** citers retrieved (`10.1007/978-3-319-46750-4_13`, `10.7494/csci.2020.21.4.3728`, `10.1145/2790449.2790520`, `10.1007/978-3-642-36315-3_18`, `10.1017/s0960129513000510`, `1703.00159`, `1705.02427`, `10.1016/j.ic.2022.104887`, `10.1007/978-3-642-37036-6_21`, `10.1145/2629638`).
  - `10.1017/s0960129513000510` (*MSCS* 2014): **21/21** citers retrieved and titled (incl. Baldan–Gorla–Padoan–Salvo 2022 `j.tcs.2022.02.018` & `j.ic.2022.104887`, Bernardo–Esposito–Mezzina 2024/2025, Aubert–Phillips–Ulidowski 2025, Aubert–Horne–Johansen–Mauw 2026). None reports resolving the single characteristic formula question.
- **Disclosed residuals:** DataCite timed out; `S2 CorpusId:9211686` returned `HTTP 429` (covered via `OCv2` 21/21 + Crossref + `search_web`); paywalled full texts of *MSCS* 2014 (`10.1017/S0960129513000510`), Baldan–Gorla–Padoan–Salvo 2022 (`10.1016/j.ic.2022.104887`, `10.1016/j.tcs.2022.02.018`), Aubert–Phillips–Ulidowski 2025 (`10.1007/978-3-031-99717-4_3`), Bernardo–Esposito–Mezzina 2025 (`10.1007/978-3-031-90897-2_4`), and Aubert–Horne–Johansen–Mauw 2026 (`10.1016/j.cose.2025.104819`) were not read cover-to-cover. Needs independent Gate 2 verification (`watch-4`).
