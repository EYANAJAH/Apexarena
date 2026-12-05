# VERSION TEMPORAIRE: remplacee le jour 2 par le vrai modele
def classify_answer(question, answer):
    n = len(answer.split())
    if n < 8:
        return "faible"
    if n < 30:
        return "moyen"
    return "bon"
