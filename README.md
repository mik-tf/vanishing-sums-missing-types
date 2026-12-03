# Missing types in the conjectural classification of minimal vanishing sums of roots of unity of weights 17 to 21

Author: Michaël Perreault

Version 1.0.5, 2026-12-03.

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24562183.svg)](https://doi.org/10.5281/zenodo.24562183)

Christie, Dykema and Klep list conjectural types of minimal vanishing sums of roots of unity for weights 17 to 21. This note exhibits two minimal vanishing sums of weight 17 that are not in that list, proves by hand that they vanish and are minimal (Theorem 4), proves without any search that the weight 17 list is not closed under Galois conjugation and so is incomplete (Theorem 6), and reports an exact search (8260, 22349, 56819, 147137 and 401896 classes at weights 17 to 21 against 8258, 22325, 56639, 145587 and 388920, computed; the same totals were reported earlier as provisional by Ward, Daugherty and Ryan, Zenodo 10.5281/zenodo.23483793). The omissions are traced to code paths of the released generator (Section 7).

Source: [paper.md](paper.md). Text: CC BY 4.0 ([LICENSE-paper.md](LICENSE-paper.md)). Code in `code/`: MIT ([LICENSE](LICENSE)).

## Changes

Version 1.0.5: credits Ward, Daugherty and Ryan, who reported 336 minimal vanishing sums of weight 21 with a repeated root before us, and makes seven smaller changes (what the paper claims about the table of Christie, Dykema and Klep, how the earlier record counted weight 17, the five types of height above 1, two reference numbers of Christie, Dykema and Klep, which sources the novelty paragraph says were searched and when, and that the Correction section of version 1.0.4 is now its entry in a new Version history, and an example at weight 16 of a subsidiary type that cannot occur there is removed); see the Version history; no result or count changes. Version 1.0.4 (2026-11-29): adds a Correction section: Lemma 2 of versions 1.0 to 1.0.2 omitted a hypothesis needed for its "only if" half (every subsidiary sum nonempty, or the top-prime hypothesis of Christie, Dykema and Klep); the corrected statement was already in version 1.0.3; the search, Proposition 3 and all results and counts are unchanged. Version 1.0.3 (2026-11-27): Lemma 2 now states that every subsidiary sum is nonempty (or CDK's top-prime hypothesis) for the "only if" half of minimality; the earlier record of Ward, Daugherty and Ryan, which reports the same five totals as provisional, is cited; no result, search or count changes. Version 1.0.2: an apostrophe fix. Version 1.0.1: the DOI.

## Re-run

Python 3 with numpy, sympy and mpmath; see [code/REPRODUCE.md](code/REPRODUCE.md).

## Cite as

Perreault, M. Missing types in the conjectural classification of minimal vanishing sums of roots of unity of weights 17 to 21, version 1.0.5. https://github.com/mik-tf/vanishing-sums-missing-types (DOI: [10.5281/zenodo.24562183](https://doi.org/10.5281/zenodo.24562183) (all versions; v1.0 is [10.5281/zenodo.24562184](https://doi.org/10.5281/zenodo.24562184))). See [CITATION.cff](CITATION.cff).
