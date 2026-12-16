"""Build the clean Amharic sentiment dataset from the hand-labeled YouTube comments.

Usage: python scripts/prepare_dataset.py data/comments_labeled.csv data/sentiment_am.csv
Input columns: id, text, script, video_topic, video_id, collected_on, label
"""
import json, re, sys
import pandas as pd

KEEP = ["positive", "negative", "neutral"]
# Rows removed for privacy. Matched by text so the rule survives re-numbering.
PRIVACY_EXCLUDE = {
    "ዝናሽ ታያቸው": "names a private individual together with a defamatory accusation",
}

def norm(t):  # used only to find near-duplicates
    return re.sub(r"[^\wሀ-፿]+", "", t.lower())

def main(src, dst):
    df = pd.read_csv(src, encoding="utf-8-sig")
    log = {"rows_in_file": len(df)}
    df = df[df.text.notna() & (df.text.str.strip() != "")]
    log["after_dropping_empty_rows"] = len(df)
    log["unlabeled_rows"] = int(df.label.isna().sum())
    log["skipped_rows"] = int((df.label == "skip").sum())
    bad = df[df.label.notna() & ~df.label.isin(KEEP + ["skip"])]
    assert bad.empty, f"Unknown labels: {bad.label.unique()}"
    df = df[df.label.isin(KEEP)]
    log["labeled_usable"] = len(df)

    log["privacy_excluded"] = {}
    for key, why in PRIVACY_EXCLUDE.items():
        hit = df.text.str.contains(key, regex=False)
        log["privacy_excluded"][why] = int(hit.sum())
        df = df[~hit]

    dup = df.text.map(norm).duplicated()
    log["near_duplicates_removed"] = int(dup.sum())
    df = df[~dup].reset_index(drop=True)

    df.insert(0, "uid", range(1, len(df) + 1))
    df = df.drop(columns=["id"])
    df.to_csv(dst, index=False, encoding="utf-8-sig")
    log["final_rows"] = len(df)
    log["label_counts"] = df.label.value_counts().to_dict()
    log["script_counts"] = df.script.value_counts().to_dict()
    log["topic_counts"] = df.video_topic.value_counts().to_dict()
    log["name_placeholders_in_text"] = int(df.text.str.contains("<NAME>").sum())
    with open(dst.replace(".csv", "_cleaning_log.json"), "w", encoding="utf-8") as f:
        json.dump(log, f, indent=2, ensure_ascii=False)
    print(json.dumps(log, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
