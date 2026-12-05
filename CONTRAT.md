# CONTRAT ApexArena

Chaque fonction ci-dessous est le "contrat" entre Aya (B) et Soukaina (A).
On ne change ni le nom, ni les arguments, ni le format du retour sans en parler.

| Fonction                                     | Fichier                                    | Responsable | Retour                                             |
| -------------------------------------------- | ------------------------------------------ | ----------- | -------------------------------------------------- |
| analyze(cv_text, offer_text)                 | agents/cv_analyst.py                       | Soukaina    | {"matching": 72, "missing": ["Docker", "SQL"]}     |
| get_question(context)                        | agents/recruiter.py, tech_expert.py, hr.py | Soukaina    | une question (str)                                 |
| evaluate(question, answer)                   | agents/judge.py                            | Soukaina    | {"label": "moyen", "score": 64, "feedback": "..."} |
| classify_answer(question, answer)            | ml/predict.py                              | Aya         | "bon", "moyen" ou "faible"                         |
| predict_next(scores)                         | ml/progression.py                          | Aya         | un nombre (float) entre 0 et 100                   |
| save_session(question, answer, score, label) | db.py                                      | Aya         | rien                                               |
| get_history()                                | db.py                                      | Aya         | historique des sessions                            |

Regles :

- Chacune travaille uniquement dans ses fichiers.
- Branches : feat-ml (Aya), feat-agents (Soukaina).
- Chaque soir : pull request, merge dans main, puis git pull.
