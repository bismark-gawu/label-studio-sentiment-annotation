# Movie Review Sentiment Annotation with Label Studio
**Bismark Gawu | Data annotation portfolio**

## Overview
I completed a beginner sentiment-annotation exercise using Label Studio and exported the results as CSV. The task was to read movie reviews and assign either Positive or Negative sentiment. This repository documents the exported labels and basic structural checks, rather than a trained sentiment model.

## Source and acknowledgement
Tutorial: [Getting Started with Label Studio](https://labelstud.io/learn/getting-started-with-label-studio/review-and-what-s-next/).

The tutorial sample derives from the [Stanford Large Movie Review Dataset](https://ai.stanford.edu/~amaas/data/sentiment/). The source review texts were not written by me; my contribution is the annotation exercise. Source filenames in this export refer to `train/unsup`, the unlabeled portion. All exported `stars` values are zero; these are not negative-sentiment ground-truth labels or usable ratings.

Dataset citation: Maas, A. L., Daly, R. E., Pham, P. T., Huang, D., Ng, A. Y., and Potts, C. (2011). *Learning Word Vectors for Sentiment Analysis*. ACL, 142–150. https://aclanthology.org/P11-1015/

The source data retains its original rights and terms. No new license is asserted over third-party review texts. Consult the original source for reuse terms.

## Export summary
| Measure | Result |
|---|---:|
| Exported annotated rows | 98 |
| Negative labels | 54 (55.10%) |
| Positive labels | 44 (44.90%) |
| Missing review texts | 0 |
| Missing sentiment labels | 0 |
| Distinct review texts | 98 |
| Distinct annotation IDs | 98 |
| Distinct annotator IDs | 1 |

The tutorial describes a 100-task sample. This export contains 98 annotated rows. The export alone cannot establish whether the remaining two were skipped, unsubmitted, not imported or excluded at export. No 100% completion claim is made.

## Workflow demonstrated
1. Follow the Label Studio introductory workflow.
2. Read movie-review text and assign a binary sentiment label.
3. Export annotations as CSV.
4. Check label completeness, allowed values and repeated identifiers/texts.
5. Document the result and limitations for a portfolio.

## Annotation schema
- **Positive**: favourable overall opinion of the movie.
- **Negative**: unfavourable overall opinion of the movie.

The exported schema has no Neutral or Mixed label. Mixed opinions and sarcasm can require judgement. No detailed decision log or independently reviewed adjudication record was supplied, so none is claimed. A future revision could add written tie-break rules and review notes.

## Files
- `data/annotations.csv`: original export bytes under a clearer filename; 13 columns retained.
- `export_summary.json`: machine-readable structural findings.
- `validate_annotations.py`: standard-library validation script.
- `DATA_DICTIONARY.md`: descriptions and cautions for exported columns.

## Reproduce the checks
Use Python 3.10 or later. No third-party packages are needed for validation.

```bash
python validate_annotations.py
```

This checks file structure only, not whether the sentiment assigned to each review is correct. To inspect the annotation interface, use Label Studio separately. The original interface configuration and software version were not included in the CSV; they are not reconstructed as if they were original artifacts.

## Limitations
This is a small, single-annotator learning sample. No independent reference labels, expert adjudication or second-annotator results were supplied. Accuracy and inter-annotator agreement therefore cannot be calculated from this file. `lead_time` is exported interaction timing, not a validated productivity measure. `Train` and zero-star source metadata do not establish training or model evaluation in this project. Review text may include HTML tags or offensive language; it is preserved rather than rewritten.

## Skills practised
Text annotation, sentiment classification, contextual reading, Label Studio export, CSV inspection and documentation of limitations.

## Project preparation
I labelled the movie reviews using Label Studio. I checked the exported file and prepared the validation script and project documentation. This portfolio exercise is not presented as paid annotation experience or independently certified label quality.
