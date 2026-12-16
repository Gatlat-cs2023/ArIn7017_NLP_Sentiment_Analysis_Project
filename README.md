# Amharic YouTube Comment Sentiment: TF-IDF vs AfroXLMR

Assignment 2 (practical NLP system), Project 6: sentiment analysis of social-media text in a local Ethiopian language.

- **Author:** Gatlat Both Dol (GSR0068/19), Dept. of Artificial Intelligence and Robotics, Addis Ababa Science and Technology University
- **Language:** Amharic (Ethiopic script and romanised Latin script)
- **Task:** 3-class sentiment (positive / negative / neutral) on YouTube comments
- **Models:** character n-gram TF-IDF + logistic regression (baseline) vs fine-tuned `Davlan/afro-xlmr-base`

## Key results

Stratified 5-fold cross-validation on 754 self-collected, hand-labeled comments (same folds for both models).

| Model | Accuracy | Macro-F1 | Macro-F1 per fold | F1 neg | F1 neu | F1 pos |
| --- | --- | --- | --- | --- | --- | --- |
| Always "positive" | 0.605 | 0.251 | n/a | 0 | 0 | 0.754 |
| TF-IDF + LR | 0.659 | 0.553 | 0.552 ± 0.043 | 0.556 | 0.318 | 0.784 |
| AfroXLMR-base | 0.671 | 0.576 | 0.575 ± 0.025 | 0.588 | 0.347 | 0.793 |

- The paired-bootstrap difference is +0.024 macro-F1 (95% CI −0.017 to +0.066). The interval includes 0, so **neither model is clearly better** on this dataset.
- Both models score about 0.11 macro-F1 lower on Latin-script (romanised) comments than on Ethiopic-script comments.
- Class weighting was the only mitigation that clearly helped (macro-F1 0.371 → 0.553). Script-aware oversampling did not help.

The full write-up is in the report (`report/`).

## Repository layout

```
01_collect_data.ipynb              Collect YouTube comments (Colab). Anonymises, tags script, de-duplicates.
labeling_guide.md                  Rules used for positive / negative / neutral / skip labels.
scripts/prepare_dataset.py         Cleans the labeled CSV into the final dataset.
02_sentiment_tfidf_vs_bert.ipynb   Data analysis, both models, evaluation, ethical audit, mitigation, demo.
requirements.txt                   Python packages.
data/
  sample_synthetic.csv             Synthetic rows with the real schema, for testing only (not real comments).
results/                           Aggregate metrics from notebook 02 (the real-data row-level files are withheld).
figures/                           Plots written by notebook 02.
report/                            Report (PDF).
slides/                            Presentation slides (PDF).
```

## How to reproduce

The notebooks are written for Google Colab.

1. **Collect data (optional, needs a YouTube Data API key).** Open `01_collect_data.ipynb` in Colab and paste your own API key when asked. Never commit or share the key. The notebook writes `comments_to_label.csv`.
2. **Label.** Fill the `label` column with `positive`, `negative`, `neutral` or `skip`, following `labeling_guide.md`.
3. **Clean.** `python scripts/prepare_dataset.py data/comments_labeled.csv data/sentiment_am.csv`
4. **Train, evaluate and audit.** Open `02_sentiment_tfidf_vs_bert.ipynb` in Colab, choose a **T4 GPU** runtime, upload `data/sentiment_am.csv` and run all cells. Fine-tuned fold results are cached in `results/`, so an interrupted run resumes.
5. **Demo.** The last cells launch a Gradio app (`LAUNCH_DEMO = True`) that anonymises the typed comment and shows both models' predictions.

Settings (in the notebook's settings cell): seed 42, 5 folds, AfroXLMR with max length 64, 6 epochs, learning rate 3e-5, batch size 16.

For a smoke test without the real data, upload `data/sample_synthetic.csv` instead. The metrics will not match the ones above, which come from the full 754-comment dataset.

## Data source, privacy and availabilityata and privacy

To protect user privacy and comply with YouTube data usage guidelines, the raw collected comments (`data/sentiment_am.csv`), collection/cleaning logs, and row-level out-of-fold predictions (`results/oof_predictions.csv`) are omitted from this public repository.

- **Source:** self-collected on 12 December 2026 through the YouTube Data API v3 from 15 public Amharic videos (14 returned comments). 1,345 comments were collected and 754 remained after labeling and cleaning (456 positive, 193 negative, 105 neutral).
- **Not stored:** usernames, channel names and comment IDs.
- **Anonymised:** URLs, e-mails, @handles, phone numbers and long digit strings are replaced by placeholders. Private people's names are replaced by `<NAME>`. One comment accusing a named private person was excluded.
- **Terms of use:** YouTube's API terms limit how stored comment data may be kept and shared, so no raw comment text is published in this repository. See "Data availability" below.

- **Included for Reproducibility:**
  - `data/sample_synthetic.csv`: A small synthetic dataset matching the exact schema for testing the preprocessing and modeling notebooks end-to-end.
  - `results/model_comparison.csv`, `results/bias_by_group_TF_IDF_LR.csv`, and `results/mitigation_experiment.csv`: Complete aggregate evaluation metrics used in the slides and report.
- **Full Dataset & Fold Artifacts:**
  - Available upon request for academic evaluation and peer review. Authorized reviewers (including course instructors) may request direct access via **[gatlatboth@gmail.com](mailto:gatlatboth@gmail.com)**. Once granted, place the provided `data/` and `results/` files into the repository root to reproduce all experiments verbatim.


## Ethical audit (summary)

- **Privacy:** PII scan and anonymiser unit tests (notebook §7.1).
- **Bias:** performance by script, topic, video, and sensitive-topic mentions. Groups with fewer than 30 comments are flagged unreliable (notebook §7.2).
- **Mitigation:** five settings compared: no weighting, class weights, random oversampling, SMOTE and script-aware oversampling (notebook §7.4).
- **Not run, proposed:** DP-SGD, transliteration augmentation, several independent annotators.
- **Intended use:** coursework prototype. It should not take automatic action about a person or comment; real use needs human review.

## Limitations

754 comments from one platform; a single annotator with no agreement measured; one hyperparameter setting and seed for AfroXLMR; too few comments about government or ethnic groups (n = 28 and n = 8) to audit.

## License

The code in this repository is released under the [MIT License](LICENSE). This covers the code, notebooks and aggregate results only. The collected YouTube comments are not part of the repository and are not licensed for redistribution (see "Data availability").

## Credits

- Model: AfroXLMR-base, Alabi et al., COLING 2022 (MIT licence), via Hugging Face.
- Libraries: scikit-learn, imbalanced-learn, PyTorch, Transformers, Gradio.
