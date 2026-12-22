# The life cycle of snowclones


This repository contains data and code from a project on two
“snowclones”, \[Make X great again\]/\[Make America X again\] as well as
\[NOUN(CARD) shades of X\].

The HTML versions of the Quarto Markdown scripts can be found here:

[Make X great again](1_MAGA/analysis.html)

[NOUN(CARD) shades of X](2_SHADES/analysis.html)

The repository is organized as follows:

- `1_MAGA` contains data and analyses for the MAGA snowclone.

  - `0_Data_exports` contains concordances exported from the English
    Trends corpus via SketchEngine, with one subfolder for each
    subconstruction, \[*Make America* X *again*\], \[*Make* X *great
    again*\], \[*Make America great again*\], and \[*Make* X Y *again*\]
    (the latter not analyzed in the present paper due to the relatively
    high number of false positives.
  - `analysis.qmd` contains the data analysis script. The remaining
    subfolders contain the results that the script outputs.

- `2_SHADES` contains data and analyses for the *shades* snowclone

  - `0_Data_exports` contains concordances exported from the English
    Trends corpus via SketchEngine.
  - `analysis.qmd` contains the data analysis script. The remaining
    subfolders contain the results that the script outputs.

## Note on AI use

OpenAI GPT 6.3 was used for troubleshooting and optimizing code (e.g.,
improving the readability of the semantic vector-space plots). All
automatically generated or modified code was reviewed and double-checked
by the authors.
