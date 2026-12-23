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

## Hints for reproducing the results

For using the code, the Fasttext model file `cc.en.300.bin` is needed
(as it is very large, it is omitted here via `.gitignore`). The current
version of the code assumes that it sits in a `semanticvectors` folder
in the root directory of the repository. It can be downloded on
<https://fasttext.cc/> or via the following Python code:

``` python
import fasttext.util
fasttext.util.download_model('en', if_exists='ignore')  
ft = fasttext.load_model('cc.en.300.bin')
```

## Note on AI use

OpenAI GPT 6.3 was used for troubleshooting and optimizing code (e.g.,
improving the readability of the semantic vector-space plots). All
automatically generated or modified code was reviewed and double-checked
by the authors.
