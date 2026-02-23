from fastapi import FastAPI, Body
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

app = FastAPI()

# Configuration CORS pour autoriser les requêtes du navigateur
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/calculer")
async def calculer(data: dict = Body(...)):
    nom = data.get("nom")
    prenom = data.get("prenom")
    age_utilisateur = int(data.get("age", 0))
    # On récupère la liste des réponses
    reponses_questionnaire = data.get("reponses", [])

    # --- Logique de calcul imposée ---
    cout_base = 50
    cout_questions = reponses_questionnaire.count("Oui") * 10
    surcharge_age = 0
    if isinstance(age_utilisateur, int) and age_utilisateur > 65:
        surcharge_age = 0.02 * (age_utilisateur - 65) * cout_base
    
    cout_total = round(cout_base + cout_questions + surcharge_age, 2)
    # -----------------------------------------------

    return {
        "nom": nom,
        "prenom": prenom,
        "age": age_utilisateur,
        "mensualite": cout_total
    }

# Montage des fichiers statiques
app.mount("/", StaticFiles(directory=".", html=True), name="static")

if __name__ == "__main__":
    # Port 8013 pour user1
    uvicorn.run(app, host="0.0.0.0", port=8013)