import spacy
from spacy_syllables import SpacySyllables
import pandas as pd

# load spacy model
nlp = spacy.load("en_core_web_md")
nlp.add_pipe("syllables", after="tagger")

# load dataset
df = pd.read_csv('/Users/stefanhartmann/sciebo/Projekte/The life and death of constructional idioms/Case studies/1_MAGA/results/unique_slot_fillers.csv')

# list with unique slot fillers
collector = []
d  = df['slot_filler'].to_list()

# loop over slot fillers
for i, val in enumerate(d):
    d1 = nlp(d[i])
    collector.append([(token._.syllables_count) for token in d1])
    print(i)

# save as dataframe
df = pd.DataFrame({"slot_filler": d, "syllable_length": collector})

# export
df.to_csv("syllables.csv")

