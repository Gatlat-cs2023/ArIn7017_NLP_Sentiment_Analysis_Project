# Labeling guide: sentiment of Amharic product comments

Put one word in the `label` column for each comment.

| Label | Use when the writer... | Example |
|---|---|---|
| `positive` | praises, likes, recommends or thanks for the product | በጣም ጥሩ ነው (It is very good) |
| `negative` | complains, dislikes or warns others about the product | በጣም መጥፎ ነው (It is very bad) |
| `neutral` | asks a question or states a fact with no opinion | ዋጋው ስንት ነው? (What is the price?) |
| `skip` | writes spam, something unrelated to the product, another language, or text you cannot understand | |

## Rules for hard cases
1. Judge the opinion about the **product or service**, not about the video or presenter.
2. Mixed opinion: choose the stronger side. If both are equal, use `neutral`.
3. Sarcasm: label what the writer really means.
4. Latin-script Amharic counts as Amharic. Label it normally.
5. If you see a person's name, replace it with `<NAME>` in the text. Remove any other personal detail the script missed, and keep a count of these fixes for the ethical audit.
6. If unsure for more than 30 seconds, use `skip`.

## Target
At least 500 comments labeled `positive`, `negative` or `neutral` (`skip` does not count).

## Consistency check
After finishing, copy 50 labeled comments without their labels, label them again, and count how many match. Report this number. A second Amharic reader labeling the same 50 is even better.
