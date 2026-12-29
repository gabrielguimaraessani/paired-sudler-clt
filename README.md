# A temporal central limit theorem for paired reciprocal Sudler products

**Gabriel Magalhães Nunes Guimarães** · [ORCID 0000-0001-6289-2233](https://orcid.org/0000-0001-6289-2233) · Preprint, version 1.0.0 · 29 December 2026 · [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/)

[Read the preprint](paired-sudler-clt.pdf) · [LaTeX source](paired-sudler-clt.tex)

[Zenodo record](https://zenodo.org/records/25769393) · Version DOI (v1.0.0): [10.5281/zenodo.25769393](https://doi.org/10.5281/zenodo.25769393) · Concept DOI (all versions): [10.5281/zenodo.25769392](https://doi.org/10.5281/zenodo.25769392)

## Result

Fix an integer $m \ge 1$ and let $\alpha = [0; \overline{m,2}]$, with convergent denominators $q_i$. Define the Sudler products and the convolution of their reciprocals by

$$
P_j = \prod_{\ell=1}^{j} 2|\sin(\pi \ell \alpha)|, \qquad P_0 = 1, \qquad
W_N = \sum_{j=0}^{N} (P_j P_{N-j})^{-1}, \qquad F(N) = \log W_N.
$$

For positive even $N$, let $B_N$ be the minimax error in estimating the highest harmonic coefficient of a real trigonometric polynomial of degree at most $N/2$. An exact value $T(0)=0$ and $N$ readings at $2\pi j\alpha$, $1 \le j \le N$, are given, with real errors bounded in absolute value by $1$.

**Theorem 1.1.** There exist constants $\mu_m > 0$ and $\sigma_m^2 > 0$ such that, for $N$ chosen uniformly among the positive even integers below $q_{2h}$,

$$
\mathbb{E}\log B_N = \mu_m h + O_m(1), \qquad
\operatorname{Var}(\log B_N) = \sigma_m^2 h + O_m(\sqrt h), \qquad
\frac{\log B_N-\mu_m h}{\sigma_m\sqrt h}\Longrightarrow\mathcal{N}(0,1)
\quad(h\to\infty).
$$

The same constants apply to $F(N)$ on this sample and on all integers in $[0,q_{2h})$. The Kolmogorov distance to the standard normal law is $O_{m,\varepsilon}(h^{-1/4+\varepsilon})$ for every $\varepsilon>0$. A further corollary extends the result to arbitrary cutoffs and fixed residue classes.

The proof controls the error caused by cutting a continued-fraction digit word in every fixed moment, uniformly in the cut location. Long runs of zero digits give a linear lower bound on the variance.

## Relation to arithmetic sampling

Gabriel Magalhães Nunes Guimarães, [*Arithmetic Sampling and Noise Amplification along Quadratic Irrational Orbits*](https://doi.org/10.5281/zenodo.25765169), Preprint, version 1.0.0, December 29, 2026, DOI: [10.5281/zenodo.25765169](https://doi.org/10.5281/zenodo.25765169), studies the same period-two family. That work obtains a convolution law for fixed $h$ as $m$ grows and a Gaussian limit when $h$ also grows with $\sqrt h\log(2m)=o(m)$. The present theorem fixes each integer $m\ge1$ and lets only $h$ tend to infinity.

## Files

| File | Contents |
| --- | --- |
| `paired-sudler-clt.pdf` | Published manuscript |
| `paired-sudler-clt.tex`, `layout.tex`, `temporal.tex`, `references.tex` | LaTeX source, theorem, proofs and bibliography |
| `temporal_check.py` | Floating-point computation of the convolutions and diagnostic statistics |
| `temporal.csv` | 26 rows of moments, distribution distances and split diagnostics for $m=1,2,3,4$ |
| `empirical.csv` | 1,204 rows of empirical distribution data for the largest computed range of each $m$ |
| `figures.py`, `period.pdf` | Figure generator and the vector figure used in the manuscript |
| `reproduce.py`, `requirements.txt` | Reproduction program and Python dependencies |
| `.github/workflows/check.yml` | Continuous integration workflow |
| `LICENSE`, `CITATION.cff`, `CITATION.bib`, `.zenodo.json`, `CHANGELOG.md` | License and publication metadata |
| `SHA256SUMS` | SHA-256 checksums of all other distributed files |

## Reproduction

Use Python 3.12 with assertions enabled. The reference computation used Linux x86-64; an environment with extended-precision NumPy long double is preferable. Install pdfLaTeX with Latin Modern and the packages listed in `layout.tex`. On Debian or Ubuntu:

```sh
sudo apt-get install texlive-latex-extra texlive-fonts-recommended lmodern poppler-utils
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install -r requirements.txt
```

Run from the repository root:

```sh
sha256sum -c SHA256SUMS
python3 reproduce.py
python3 reproduce.py --pdf
pdfinfo paired-sudler-clt.pdf
```

The default command verifies the checksum manifest, runs `temporal_check.py` in a temporary directory, compares both regenerated CSV files with the distributed data, and rebuilds `period.pdf`. The `--pdf` option also compiles `paired-sudler-clt.tex` twice with the regenerated figure and fails if the final LaTeX log contains warnings, undefined references or box warnings.

Rebuilt documents are written to `build/paired-sudler-clt.pdf` and `build/period.pdf`. The distributed files remain unchanged, so the checksums can be verified again after reproduction. Run `python3 reproduce.py --hashes-only` to check only the manifest, or `python3 reproduce.py --edited --pdf` to skip snapshot hashes after local edits.

The comparison requires exact equality in the first four columns of `temporal.csv` and the first three columns of `empirical.csv`. Diagnostic floating-point columns allow relative tolerance $2\times10^{-7}$ or absolute tolerance $10^{-8}$. PDF metadata and binary contents may vary between environments.

To regenerate only the distributed figure, run `python3 figures.py`. To compile the manuscript directly with that figure, run `pdflatex paired-sudler-clt.tex` twice. No bibliography processor is needed. Running `temporal_check.py` directly writes both CSV files to the current working directory.

The numerical computations are floating-point diagnostics, not interval certificates. Empirical distribution plots use moments fitted on each finite range and do not determine the asymptotic constants. The theorem and its convergence rate rely on the proof.

## Citation

Use [CITATION.cff](CITATION.cff) or [CITATION.bib](CITATION.bib):

```bibtex
@unpublished{Guimaraes2026PairedSudlerCLT,
  author = {Guimarães, Gabriel Magalhães Nunes},
  title = {{A temporal central limit theorem for paired reciprocal Sudler products}},
  year = {2026},
  month = dec,
  note = {Preprint, version 1.0.0, 2026-12-29. License: CC-BY-4.0. Concept DOI (all versions): 10.5281/zenodo.25769392. Zenodo record: https://zenodo.org/records/25769393},
  doi = {10.5281/zenodo.25769393},
  url = {https://doi.org/10.5281/zenodo.25769393}
}
```

## AI assistance

Generative AI assisted with mathematical derivations, exposition, code generation and checks.

## License

The manuscript, source code, figure and data are licensed under the [Creative Commons Attribution 4.0 International License (CC-BY-4.0)](https://creativecommons.org/licenses/by/4.0/). See [LICENSE](LICENSE) for the full text.
