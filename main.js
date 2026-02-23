document.getElementById('mutuelleForm').addEventListener('submit', async (e) => {
    e.preventDefault();

    const reponses = [
        document.querySelector('input[name="q1"]:checked').value,
        document.querySelector('input[name="q2"]:checked').value,
        document.querySelector('input[name="q3"]:checked').value,
        document.querySelector('input[name="q4"]:checked').value,
        document.querySelector('input[name="q5"]:checked').value
    ];

    const data = {
        nom: document.getElementById('nom').value,
        prenom: document.getElementById('prenom').value,
        age: document.getElementById('age').value,
        reponses: reponses
    };

    // Appel API relatif pour fonctionner sur VM et Cloud [cite: 90]
    const response = await fetch('/calculer', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify(data)
    });

    const res = await response.json();

    document.getElementById('resultat').innerHTML = `
        <div class="res-card">
            <h3>Résultat de l'Inscription</h3>
            <p>Merci, <strong>${res.prenom} ${res.nom}</strong>.</p>
            <p>Votre âge : ${res.age} ans</p>
            <p>Montant estimé : <strong>${res.mensualite} €</strong></p>
        </div>
    `;
});