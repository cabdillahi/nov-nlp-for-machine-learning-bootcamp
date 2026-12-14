# Assignment 01 – NLP Foundations

**Student:** Cabdillahi  
**GitHub:** cabdillahi

---

## Question 1

**Natural Language Processing (NLP)** is the area of computer science and linguistics that builds systems that can read, analyze, transform, or generate human language in spoken or written form. It covers tasks such as classification, information extraction, translation, and dialogue.

**Artificial Intelligence (AI)** is the broad goal of making machines perform tasks that people associate with intelligence. **Machine Learning (ML)** is one family of methods inside AI: instead of writing every rule by hand, a model learns patterns from data. NLP sits inside AI as the language-focused problem area. Many modern NLP systems use ML (for example classifiers or neural language models), but NLP can also use hand-crafted rules or linguistic resources without learning from labeled data.

**Real-life example:** an email spam filter. AI frames the problem (“decide if this message is unwanted”). NLP handles the language side (tokenize and represent the email body). ML trains a classifier on thousands of past emails marked as spam or not-spam so the system can score new messages. The three layers work together: AI defines the goal, NLP handles the text, and ML supplies the learning method.

---

## Question 2

I use a small **customer support ticket** dataset as the running example: 5,000 short tickets about a mobile banking app, each with a category.

| Term | Meaning | How it applies in this dataset |
| --- | --- | --- |
| **Corpus** | The full collection of texts used for a study or system | All 5,000 support tickets together |
| **Document** | One text unit treated as a single example | One ticket, e.g. “I cannot reset my PIN” |
| **Token** | A unit produced by a tokenizer (word, subword, character, or punctuation) | After word tokenization: `I`, `cannot`, `reset`, `my`, `PIN` |
| **Vocabulary** | The set of unique token types the system recognizes | Unique tokens across tickets, e.g. `{pin, reset, login, transfer, …}` |
| **Feature** | A numeric value the model uses as input | Count or TF-IDF weight of the token `pin` in a ticket |
| **Label** | The target answer attached to one example | Ticket category: `login_issue`, `payment`, or `other` |

So the **corpus** is made of **documents**; each document is split into **tokens**; unique tokens form the **vocabulary**; numeric **features** are built from those tokens; and for supervised work each document has a **label**.

---

## Question 3

| NLP task | Input | Output |
| --- | --- | --- |
| **Text classification** | A whole document (SMS, review, ticket) | One (or more) category labels, e.g. spam/ham or topic |
| **Sequence labeling** | A sequence of tokens (a sentence) | A label for each token or span, e.g. person/location names (NER) |
| **Search and similarity** | A query text plus a collection of documents | A ranked list of relevant or similar documents |
| **Text generation** | A prompt, source sentence, or document | Newly produced text (summary, translation, reply) |

These four cover “label the whole text,” “label pieces inside the text,” “find related text,” and “produce new text.”

---

## Question 4

**Supervised learning** needs a target answer for every training example. The model sees pairs `(text, label)` and learns to predict the label for new text. Example: sentiment classification where each product review is marked positive or negative by annotators. Labels are required because the learning signal is “match this human-assigned answer.”

**Unsupervised learning** does not use task labels for the objective being learned. The model looks for structure in raw text alone. Example: clustering news articles into groups by similarity, or learning word embeddings from context windows without topic tags. Labels are not needed because the objective is pattern discovery (similarity, clusters, co-occurrence), not predicting a predefined category.

The same texts can later be reused in a supervised setting if someone adds labels; the difference is whether the training objective depends on those targets.

---

## Question 5

Most classical Machine Learning models expect a **fixed-length vector of numbers**. Raw text is variable-length sequences of symbols, so it cannot be fed directly into algorithms such as logistic regression or SVM in its original form. We must map each document into a numeric feature vector with a consistent layout.

**One simple method: Bag of Words (BoW).** Choose a vocabulary, then represent each document by counts (or binary presence) of vocabulary words. Example vocabulary `["pin", "reset", "fee"]`; document “reset my pin” → `[1, 1, 0]`.

**Main limitation:** BoW ignores word order and deeper meaning. “not good” and “good” can look similar if stopwords are removed, and synonyms are treated as unrelated dimensions. It also creates sparse, high-dimensional vectors when the vocabulary is large.

---

## Question 6

Somali is often treated as a **low-resource** language for NLP: fewer large public labeled datasets, tools, and benchmarks than for English.

**1. Limited labeled datasets.** Many Somali tasks (sentiment, NER, spam) lack large, clean, publicly shared corpora. Without enough labeled examples, supervised models underfit, overfit small samples, or cannot be fairly evaluated. Practitioners must collect and annotate data themselves, which is slow and expensive.

**2. Spelling variation and morphology.** Informal Somali writing mixes orthographic variants (for example long vowels written inconsistently) and rich word endings (`nin` vs `ninka`). A word-level tokenizer treats variants as separate vocabulary entries, so features become fragmented: the model sees less evidence per “true” word and needs more data to learn. Mixed Somali–English forms (e.g. English stems with Somali endings) make tokenization and vocabulary design even harder.

Together, scarce labels and high surface variation reduce coverage and hurt generalization for Somali NLP systems.

---

## Question 7

**Case study:** Orife et al. (2020), *Masakhane — Machine Translation For Africa* (and related Masakhane community work), focuses on improving neural machine translation for African languages, including low-resource settings relevant to Somali and many other African languages.

| Aspect | Summary |
| --- | --- |
| **Task** | Machine translation between English and African languages (text generation / transduction) |
| **Data** | Parallel sentence corpora contributed and curated by a distributed African NLP community; sizes vary by language and are often much smaller than high-resource pairs |
| **Method** | Community-driven dataset building plus neural MT experiments; emphasis on open collaboration, reproducible baselines, and documenting language-specific challenges |
| **Findings** | Open, participatory data collection improves coverage for languages that commercial pipelines ignore; low-resource pairs still need careful data quality work, and transfer/multilingual methods help but do not remove the need for local language expertise |

**Link to Question 3:** this is primarily a **text generation** (machine translation) task: input is text in a source language; output is generated text in a target language.

---

## References

1. Jurafsky, D., & Martin, J. H. (2025). *Speech and Language Processing* (3rd ed. draft). https://web.stanford.edu/~jurafsky/slp3/
2. Manning, C. D., Raghavan, P., & Schütze, H. (2008). *Introduction to Information Retrieval*. Cambridge University Press. (Bag of Words / vector space foundations)
3. Bird, S., Klein, E., & Loper, E. (2009). *Natural Language Processing with Python*. O’Reilly.
4. Orife, I., et al. (2020). Masakhane — Machine Translation For Africa. *arXiv:2003.11529*. https://arxiv.org/abs/2003.11529
5. Joshi, P., Santy, S., Budhiraja, A., Bali, K., & Choudhury, M. (2020). The State and Fate of Linguistic Diversity and Inclusion in the NLP World. *ACL*. https://aclanthology.org/2020.acl-main.560/
6. Adelani, D. I., et al. (2021). MasakhaNER: Named Entity Recognition for African Languages. *TACL*. https://aclanthology.org/2021.tacl-1.66/
