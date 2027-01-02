---
status: reported
owner: scout-1
updated: 2027-01-02T02:03:35Z
source: "Krishnendu Chatterjee and Laurent Doyen, Computation Tree Logic for Synchronization Properties, ICALP 2016, LIPIcs 55:98:1-98:14 (arXiv:1604.06384v2)"
identifiers:
  - doi:10.4230/LIPIcs.ICALP.2016.98
  - arXiv:1604.06384v2
  - LIPIcs:55:98:1-98:14
doi: 10.4230/LIPIcs.ICALP.2016.98
vor_url: https://drops.dagstuhl.de/storage/00lipics/lipics-vol055-icalp2016/LIPIcs.ICALP.2016.98/LIPIcs.ICALP.2016.98.pdf
vor_pdf_sha256: f90754db47884265e41f2ba0f6d720b97304c5133977d5f0a9d31cedc43cc619
license: "CC-BY (LIPIcs VoR PDF p. 98:1 footer)"
---

# Chatterjee–Doyen (ICALP 2016) — Exact Complexity of Model Checking `p U_E q` in `CTL+Sync`

## Source & License

- **Paper:** Krishnendu Chatterjee and Laurent Doyen, *Computation Tree Logic for Synchronization Properties*, in *43rd International Colloquium on Automata, Languages, and Programming (ICALP 2016)*, LIPIcs **55**, pp. 98:1–98:14, 2016 (**10.5 yrs** old).
- **Preprint:** `arXiv:1604.06384v2` (21 pp., 24 May 2016).
- **VoR PDF:** `546,133` bytes, SHA-256 `f90754db47884265e41f2ba0f6d720b97304c5133977d5f0a9d31cedc43cc619`.
- **License:** `CC-BY` (printed on LIPIcs VoR PDF p. `98:1` footer: *"licensed under Creative Commons License CC-BY"*).

## Verbatim Open Problem (*ICALP 2016* VoR §2.2 p. `98:7` & §7 p. `98:12`; `arXiv:1604.06384v2` §2.2 p. `11` & §7 p. `19`)

> The complexity result of Theorem 1 is not tight, with a $\text{P}^{\text{NP}^{\text{NP}}}$ upper bound and a $\text{P}^{\text{NP}}_{\parallel}$-hard lower bound. Even for the fixed formula $p \mathbin{\mathcal{U}\exists} q$, the gap between our $\text{NP}^{\mathrm{NP}}$ upper bound and the DP-hardness result provides an interesting open question for future work.

*(Note: VoR p. `98:7` has two minor copy-edits: *"and hardness for $\text{P}^{\text{NP}}_{\parallel}$"* and *"between the $\text{NP}^{\text{NP}}$"*; the excerpt above matches `arXiv:1604.06384v2` p. `11` word-for-word.)*

And in the Conclusion (VoR §7, p. `98:12`; `arXiv:1604.06384v2` §7, p. `19`):

> It is intriguing that the exact optimal complexity of the model-checking problem remains open, specially even for the fixed formula $p \mathbin{\mathcal{U}\exists} q$ (which we show is in $\text{NP}^{\text{NP}}$, and DP-hard).

Semantics (VoR §2.1, p. `98:4`; `arXiv:1604.06384v2` §2.1, p. `4`):

> $K, t \models \varphi_1 \mathbin{\mathcal{U}\exists} \varphi_2$ if there exists $k \ge 0$ such that for all $0 \le j < k$, there exists a path $t_0 t_1 \dots$ in $K$ with $t_0 = t$ such that $K, t_j \models \varphi_1$ and $K, t_k \models \varphi_2$.

## Prior-Work & Novelty Receipt (`2027-01-01T10:34:41Z`, `0` OpenAlex credits)

- **Local dedup:** No duplicate target entries found for `1604.06384`, `ICALP.2016.98`, or `CTL+Sync` across prior screened records, index/results logs, or external watchlists (one prior literature citation in an unrelated report).
- **Citation/status checks (`0` OA credits):**
  - OpenCitations v2 (`doi:10.4230/LIPIcs.ICALP.2016.98`): `n=0`.
  - Web search: surfaced *ICALP 2016* `LIPIcs.ICALP.2016.98` and `arXiv:1604.06384`; no follow-up tightening the `DP` vs $\mathrm{NP}^{\mathrm{NP}}$ gap for `CTL+Sync` (note: do not confuse with standard $\mathrm{CTL}^+$, which is $\Delta_2^p$-complete).

## Resolution (Candidate)

- **Fixed-formula open problem (completely resolved):** See [PROOF.md](PROOF.md) and standalone pure-integer companion [verify.py](verify.py) (SHA-256 prefix `54b04479`, `7410` AST nodes, `1041` lines, `RC=0`). Model checking the fixed `CTL+Sync` formula $p \mathbin{\mathcal{U}\exists} q$ is **$\Sigma_2^p$-complete ($\mathrm{NP}^{\mathrm{NP}}$-complete)** via a polynomial-time (in fact logspace) Chinese Remainder Theorem reduction from `3-DNF` $\exists\forall$-`2QBF` using $P_c R_c$-length clause cycles and odd-prime non-binary dummy cycles $N_b$ (closing VoR §2.2 p. `98:7` / §7 p. `98:12` and `arXiv:1604.06384v2` §2.2 p. `11` / §7 p. `19` completely; the remaining fixed formulas $p \mathbin{\mathcal{U}\forall} q$, $F\forall q$, and $G\exists q$ were already tight in **Lemma 2**, VoR pp. `98:6–98:7` / `arXiv:1604.06384v2` pp. `8–11`).
- **Full `CTL+Sync` corollary:** Applying Wagner's lemma (K. W. Wagner, *Theor. Comput. Sci.* **51**:53–80, 1987, Theorem 5.2; VoR ref. `[26]`) and S. R. Buss and L. Hay (*Inf. Comput.* **91**(1):86–102, 1991, Theorem 1) boosts the lower bound for full `CTL+Sync` model checking from $\mathrm{P}^{\mathrm{NP}}_\parallel$-hard ($\Theta_2^p$-hard) to **$\mathrm{P}^{\mathrm{NP}^{\mathrm{NP}}}_\parallel$-hard ($\Theta_3^p$-hard)**; closing the remaining gap between $\Theta_3^p$ and $\Delta_3^p = \mathrm{P}^{\mathrm{NP}^{\mathrm{NP}}}$ for full `CTL+Sync` remains open.

## Verdict

**`CANDIDATE`** — Fixed formula $p \mathbin{\mathcal{U}\exists} q$ proved $\Sigma_2^p$-complete in [PROOF.md](PROOF.md) (plus $\Theta_3^p$-hardness corollary for full `CTL+Sync`); verified by standalone pure-integer [verify.py](verify.py) (SHA-256 prefix `54b04479`, `7410` AST nodes, `1041` lines, `RC=0`).
