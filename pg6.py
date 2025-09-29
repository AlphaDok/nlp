import stanza
stanza.download('en')
nlp=stanza.Pipeline(lang='en',processors='tokenize,ner')          
def extract_named_entities(text):
    doc=nlp(text)
    entities=[(ent.text,ent.type) for ent in doc.entities]
    return entities
documents=[
    "Barack Obama was the 44th president of the United States.",
    "Microsoft was founded by Bill Gates in 1975.",
    "The Taj Mahal is located in India."
]
for i,doc in enumerate(documents):
    entities=extract_named_entities(doc)
    print(f"\nDocument {i+1}:")
    print(f"\nNamed Entities: {entities}")
