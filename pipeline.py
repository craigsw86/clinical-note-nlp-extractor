import spacy
import scispacy
from scispacy.abbreviation import AbbreviationDetector
from negspact.negation import Negex    # is there a typo?? ent.end_char

nlp = spacy.load("en_core_sci_md")
nlp.add_pipe("abbreviation_detector")
nlp.add_pipe("negex")

def extract(note: str):
    doc = nlp(note)
    results = []
    for ent in doc.ents:
        results.append({
            "text": ent.text,
            "label": ent.label_,
            "negated": bool(ent._.negex),
            "end": ent.end_span    #is there a typo here. i beleive it should be ent.end_char
        })
    return results

if __name__ == "__main__":
    sample = "Patient has a history of HTN but denies chest pain. No prior MI. Current medications include lisinopril."
    for r in extract(sample):
        print(r)

# Is this working now?
