# Assignment 02 – Preprocessing

**Student:** Cabdillahi  
**GitHub:** cabdillahi

---

## Part A – Research

### Question 1

**Text preprocessing** is the set of steps that turn raw text into a cleaner, more consistent form before tokenization, vectorization, or modeling. Typical steps include normalization, noise removal, tokenization, stopword handling, and stemming or lemmatization.

NLP systems need preprocessing because real text is messy: mixed case, extra spaces, punctuation, emojis, and spelling variants create many surface forms of the same idea. Without some cleaning, vocabulary size explodes and models waste capacity on noise.

**More cleaning can hurt.** Aggressive deletion can remove the signal the task needs. **Example:** a spam detector that strips all digits and currency symbols may delete `£1,000` and phone numbers that are strong spam cues, making spam look like ordinary English.

### Question 2

**Text normalization** maps text variants to a shared form so the same meaning shares features. Common steps:

- **Lowercasing** — `URGENT` and `urgent` become one token  
- **Whitespace normalization** — collapse runs of spaces  
- **Unicode normalization** — unify visually similar characters (e.g. accented forms)

**Helps:** lowercasing product reviews so `Great` and `great` count as the same word for sentiment.

**Hurts:** lowercasing can erase useful case signals such as `US` (country) vs `us` (pronoun), or shouty spam like `FREE` / `WIN`.

### Question 3

| Tokenizer | Units | Typical vocabulary effect |
| --- | --- | --- |
| **Word-level** | Whole words (and often punctuation) | Large vocab; rare words and typos become separate types |
| **Subword** (BPE, WordPiece) | Frequent pieces of words | Medium vocab; rare words split into known pieces |
| **Character-level** | Single characters | Very small vocab; sequences become long |

**Vocabulary size** is the number of unique token types the system stores. Word tokenizers grow with every new word and spelling. Subword tokenizers keep a fixed mid-size vocab and compose unknowns. Character tokenizers keep tiny vocabs but need models that handle long sequences.

### Question 4

**Stopwords** are very frequent function words (e.g. `the`, `is`, `and`) that often carry little topic content. Removing them can shrink vectors and focus models on content words.

**Risks:** some “stop” words are critical. Negation (`not`, `never`, `n't`) flips sentiment. In information retrieval, query words like `the` are rarely useful; in sentiment analysis, dropping `not` can turn “not happy” into “happy”.

The right list depends on **task** (spam vs sentiment vs search) and **language** (English lists fail on Somali; language-specific frequent words differ).

### Question 5

**Stemming** chops endings with rules to a rough stem (may not be a real word). **Lemmatization** maps a word to a dictionary lemma using vocabulary and usually part-of-speech.

- **Porter stemmer** (Porter, 1980): classic English rule cascade; conservative compared with Lancaster.  
- **WordNet lemmatization**: looks up WordNet; needs a POS hint (`v`, `n`, `a`) for best results.

**Prefer stemming** for fast, noisy IR-style pipelines where a crude conflation is enough. **Prefer lemmatization** when linguistic correctness matters (e.g. keeping readable features or careful linguistic analysis), especially if POS tags are available.

### Question 6

**Regular expressions** match character patterns for cleaning or rewriting text.

**Example patterns:**

1. `[^a-z\s]` — any character that is not a lowercase letter or space (often deleted or replaced).  
2. `\b0?\d{10,11}\b` — a phone-like digit sequence; can be replaced with `PHONE_NUMBER`.

**Overly broad damage:** applying `[^a-z\s]` to spam text deletes `£`, digits, and `!!!`, wiping money and phone evidence that a spam model should see.

### Question 7

**Case study:** Uysal and Gunal (2014), “The impact of preprocessing on text classification,” *Information Processing & Management*.

| Aspect | Detail |
| --- | --- |
| **Task** | Text classification on news/email-style corpora |
| **Options compared** | Combinations of tokenization, stopword removal, stemming, and related cleaning choices |
| **Results** | Preprocessing choices changed accuracy; the best recipe was **dataset- and classifier-dependent**. Aggressive stemming or stopword removal helped some settings and hurt others |

This supports the course idea: preprocess for the **task**, and validate with experiments rather than applying every cleaning step by default.

---

## Part B – Practical

Outputs below come from `preprocessing_practice.py` (see `output.txt`).

### Task 1 — Lowercasing

Lowercasing T1 removes the visual “shouting” of `URGENT`, `WON`, and `NOW`. A spam detector that relies on ALL-CAPS emphasis can lose a useful cue even though the words remain.

### Task 3 — Regex

The broad pattern `[^a-z\s]` deletes punctuation, currency (`£`), digits, and commas from lowercased T1, including the gift amount and phone number. Custom replace rules keep the structure of the message while normalizing phone → `PHONE_NUMBER`, money → `MONEY`, and `!!!` → `!`, which is safer for spam features.

### Task 5 — Stopwords and negation

Default NLTK stopwords remove negation-related tokens, so “Not happy” can look closer to “happy”. A custom list that keeps `not` / `no` / `never` / `n't` preserves the complaint polarity.

### Task 6 — Stemming comparison

| word | Porter | Lancaster | Snowball |
| --- | --- | --- | --- |
| connection | connect | connect | connect |
| connected | connect | connect | connect |
| connecting | connect | connect | connect |
| organization | organ | org | organ |
| organized | organ | org | organ |
| university | univers | univers | univers |
| universal | univers | univers | univers |
| flies | fli | fli | fli |
| wolves | wolv | wolv | wolv |
| better | better | bet | better |
| ran | ran | ran | ran |

**Merged different words:** `university` and `universal` both become `univers` (Porter/Snowball/Lancaster).  
**Non-word stem:** `univers`, `fli`, `wolv`, and Lancaster’s `org` / `bet` are not normal dictionary words.

### Task 7 — Lemmatization

Default (noun) vs POS hint from `output.txt`: `connected`→`connect`, `connecting`→`connect`, `organized`→`organize`, `better`→`good`, `ran`→`run` changed **only** with the hint. Nouns like `connection` / `university` stayed the same. `flies`→`fly` and `wolves`→`wolf` already changed under the default noun setting.

### Task 8 — Sentence splitting

`sent_tokenize` on T3 yielded **2** sentences: (1) `Mr. Smith arrived in London on Friday.` (2) `He met the Apple team at 9 a.m.`  
`Mr.` and `a.m.` did **not** cause false breaks.

### Task 9 — Entity table

| Entity text | Model label | Correct? |
| --- | --- | --- |
| Mr. | PERSON | Acceptable (title treated as person-related) |
| Smith | PERSON | Yes |
| London | GPE | Yes |
| Apple | *(not chunked)* | **Missed** — should be ORGANIZATION (company) |
| Friday | *(not chunked)* | **Missed** as a day entity |

**Missed overall:** company `Apple`, day `Friday`; person `Smith` and place `London` were found.

### Task 10 — Full pipeline

Pipeline A (default stopwords) tends to drop negation and weakens the complaint. Pipeline B (keep negation) keeps tokens like `not`, so “not happy” survives as a negative signal. **Pipeline B better keeps the customer’s complaint.**

### Spam detector: which steps to use or avoid?

For spam, I would **use** light whitespace cleanup, tokenization, and **replace-style** regex for phones/money (keep signals as placeholders). I would **avoid** blanket `[^a-z\s]` deletion and aggressive lowercasing-only pipelines that erase ALL-CAPS cues without replacing them with another spam feature. I would **keep** negation if any ham/spam phrases depend on it, and I would treat stemming as optional—validate on a hold-out set because over-stemming can merge unrelated tokens.

---

## References

1. Jurafsky, D., & Martin, J. H. (2025). *Speech and Language Processing* (3rd ed. draft). https://web.stanford.edu/~jurafsky/slp3/
2. Porter, M. F. (1980). An algorithm for suffix stripping. *Program*, 14(3), 130–137.
3. Bird, S., Klein, E., & Loper, E. (2009). *Natural Language Processing with Python*. O’Reilly. (NLTK stemming, WordNet lemmatizer, Punkt)
4. Manning, C. D., Raghavan, P., & Schütze, H. (2008). *Introduction to Information Retrieval*. Cambridge University Press. (tokenization, stopwords)
5. Uysal, A. K., & Gunal, S. (2014). The impact of preprocessing on text classification. *Information Processing & Management*, 50(1), 104–112.
6. Sennrich, R., Haddow, B., & Birch, A. (2016). Neural Machine Translation of Rare Words with Subword Units. *ACL*. https://aclanthology.org/P16-1162/
