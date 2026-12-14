# Assignment 02 — Preprocessing practice
# Run from repo root or this folder:
#   python preprocessing_practice.py > output.txt

import re

from nltk import ne_chunk, pos_tag
from nltk.corpus import stopwords
from nltk.stem import LancasterStemmer, PorterStemmer, SnowballStemmer, WordNetLemmatizer
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.tree import Tree

T1 = "URGENT!!! You have WON a £1,000 gift card. Call 0712345678 NOW!"
T2 = "I don't think this jacket is worth the price. Not happy at all 😞"
T3 = "Mr. Smith arrived in London on Friday. He met the Apple team at 9 a.m."
T4 = "    The   delivery   was   fast,   and the  packaging   was   great."

WORDS = [
    "connection",
    "connected",
    "connecting",
    "organization",
    "organized",
    "university",
    "universal",
    "flies",
    "wolves",
    "better",
    "ran",
]

# ---------------------------------------------------------------------------
# 1) Lowercasing
# ---------------------------------------------------------------------------
print("\n=== 1) LOWERCASING ===")
print("Before:", T1)
print("After: ", T1.lower())
print(
    "Note: A spam detector could lose shouty ALL-CAPS cues such as URGENT / WON / NOW."
)

# ---------------------------------------------------------------------------
# 2) Whitespace
# ---------------------------------------------------------------------------
print("\n=== 2) WHITESPACE NORMALIZATION ===")
print("Before:", repr(T4))
print("After: ", repr(" ".join(T4.split())))

# ---------------------------------------------------------------------------
# 3) Regex cleaning
# ---------------------------------------------------------------------------
print("\n=== 3) REGEX CLEANING ===")
t1_lower = T1.lower()
broad = re.sub(r"[^a-z\s]", " ", t1_lower)
print("Lowercased T1:", t1_lower)
print("After [^a-z\\s]:", broad)
print(
    "Deleted characters include: URGENT caps already lowered; "
    "!!! ; £ ; 1,000 digits and comma ; . ; phone digits 0712345678 ; !"
)

# Replace instead of delete: phone, money, repeated !!!
custom = T1
custom = re.sub(r"\b0?\d{10,11}\b", "PHONE_NUMBER", custom)
custom = re.sub(r"£[\d,]+", "MONEY", custom)
custom = re.sub(r"!{2,}", "!", custom)
print("Custom replace rules:", custom)

# ---------------------------------------------------------------------------
# 4) Tokenization
# ---------------------------------------------------------------------------
print("\n=== 4) TOKENIZATION ===")
split_t2 = T2.split()
wt_t2 = word_tokenize(T2)
print("T2 split():        ", split_t2)
print("T2 split count:    ", len(split_t2))
print("T2 word_tokenize():", wt_t2)
print("T2 word_tokenize n: ", len(wt_t2))

t4_norm = " ".join(T4.split())
wt_t4 = word_tokenize(t4_norm)
vocab_t4 = set(wt_t4)
print("T4 tokens:         ", wt_t4)
print("T4 token count:    ", len(wt_t4))
print("T4 vocabulary size:", len(vocab_t4))

# ---------------------------------------------------------------------------
# 5) Stopwords and negation
# ---------------------------------------------------------------------------
print("\n=== 5) STOPWORDS AND NEGATION ===")
default_stops = set(stopwords.words("english"))
tokens_t2 = word_tokenize(T2.lower())

removed_default = [t for t in tokens_t2 if t not in default_stops]

keep_negation = {"not", "no", "never", "n't"}
custom_stops = default_stops - keep_negation
# also keep token "n't" if present as separate piece from word_tokenize
removed_keep_neg = [t for t in tokens_t2 if t not in custom_stops]

print("T2 tokens (lower):     ", tokens_t2)
print("Default stopwords out: ", removed_default)
print("Keeping negation:      ", removed_keep_neg)
print(
    "Meaning: default list drops 'not' / n't-related cues and can flip "
    "'Not happy' toward looking positive; keeping negation preserves the complaint."
)

# ---------------------------------------------------------------------------
# 6) Stemming
# ---------------------------------------------------------------------------
print("\n=== 6) STEMMING ===")
porter = PorterStemmer()
lancaster = LancasterStemmer()
snowball = SnowballStemmer("english")

print(f"{'word':<14} {'Porter':<12} {'Lancaster':<12} {'Snowball':<12}")
for w in WORDS:
    print(f"{w:<14} {porter.stem(w):<12} {lancaster.stem(w):<12} {snowball.stem(w):<12}")

print(
    "Observation: different words can share a stem "
    "(e.g. organization/organized → organ via Lancaster); "
    "some stems are not real words (e.g. univers)."
)

# ---------------------------------------------------------------------------
# 7) Lemmatization
# ---------------------------------------------------------------------------
print("\n=== 7) LEMMATIZATION ===")
lemmatizer = WordNetLemmatizer()

# POS hints for the word list
pos_hints = {
    "connection": "n",
    "connected": "v",
    "connecting": "v",
    "organization": "n",
    "organized": "v",
    "university": "n",
    "universal": "a",
    "flies": "n",  # also try verb below in note
    "wolves": "n",
    "better": "a",
    "ran": "v",
}

print(f"{'word':<14} {'default':<12} {'with POS':<12} {'pos'}")
changed_only_with_hint = []
for w in WORDS:
    default = lemmatizer.lemmatize(w)
    hint = pos_hints[w]
    with_pos = lemmatizer.lemmatize(w, pos=hint)
    print(f"{w:<14} {default:<12} {with_pos:<12} {hint}")
    if default != with_pos:
        changed_only_with_hint.append(w)

# also show flies as verb
print("flies (pos='v'):", lemmatizer.lemmatize("flies", pos="v"))
print("Words that changed only with POS hint:", changed_only_with_hint)

# ---------------------------------------------------------------------------
# 8) Sentence splitting
# ---------------------------------------------------------------------------
print("\n=== 8) SENTENCE SPLITTING ===")
sents = sent_tokenize(T3)
print("Sentences:", sents)
print("Count:", len(sents))
print(
    "Check: Mr. and a.m. should not create false sentence breaks "
    "if the splitter handles abbreviations well."
)

# ---------------------------------------------------------------------------
# 9) POS tagging and NER
# ---------------------------------------------------------------------------
print("\n=== 9) POS TAGGING AND NER ===")
tagged = pos_tag(word_tokenize(T3))
print("POS tags:", tagged)

chunked = ne_chunk(tagged)
print("NER tree:", chunked)

entities = []
for node in chunked:
    if isinstance(node, Tree):
        label = node.label()
        text = " ".join(token for token, _pos in node.leaves())
        entities.append((text, label))

print("Entity table (text, label):")
for text, label in entities:
    print(f"  - {text!r}: {label}")

print(
    "Review: check PERSON / GPE / ORGANIZATION correctness; "
    "note whether Apple (company), Friday (day), Mr. Smith were found."
)

# ---------------------------------------------------------------------------
# 10) Full pipeline on T2
# ---------------------------------------------------------------------------
print("\n=== 10) FULL PIPELINE (T2) ===")


def pipeline(text, stops):
    print("Original:         ", text)
    step_lower = text.lower()
    print("Lowercased:       ", step_lower)
    # light regex: remove non letters/spaces but keep apostrophes for n't
    step_clean = re.sub(r"[^a-z\s']", " ", step_lower)
    step_clean = " ".join(step_clean.split())
    print("Regex cleaned:    ", step_clean)
    step_tokens = word_tokenize(step_clean)
    print("Tokens:           ", step_tokens)
    step_no_stop = [t for t in step_tokens if t not in stops]
    print("Stopwords removed:", step_no_stop)
    step_lemmas = [lemmatizer.lemmatize(t) for t in step_no_stop]
    print("Lemmatized:       ", step_lemmas)
    return step_lemmas


print("\n--- Pipeline A: default NLTK stopwords ---")
pipeline(T2, default_stops)

print("\n--- Pipeline B: keep negation words ---")
pipeline(T2, custom_stops)

print(
    "\nWhich keeps the complaint? Pipeline B, because negation tokens survive."
)
