from flask import Flask, render_template
import random

app = Flask(__name__)

def get_transformer_data():
    """Génère des données factices pour un transformateur."""
    data = {
        'id_transformateur': 'TR-101',
        'temperature_huile_c': round(random.uniform(75.0, 95.0), 2),
        'pression_huile_psi': round(random.uniform(1.5, 2.5), 2),
        'analyse_gaz_dissous_ppm': {
            'hydrogene_h2': random.randint(10, 50),
            'methane_ch4': random.randint(20, 80),
            'acetylene_c2h2': random.randint(0, 5),
        },
        'etat_sante': 'Normal', # Sera ajusté ci-dessous
        'prediction_panne_jours': random.randint(30, 365)
    }

    # Rendre les données un peu plus réalistes et interdépendantes
    if data['temperature_huile_c'] > 90 or data['analyse_gaz_dissous_ppm']['acetylene_c2h2'] > 3:
        data['prediction_panne_jours'] = random.randint(1, 29)
        data['etat_sante'] = 'Critique'
    elif data['temperature_huile_c'] > 85 or data['analyse_gaz_dissous_ppm']['methane_ch4'] > 60:
        data['prediction_panne_jours'] = random.randint(30, 90)
        data['etat_sante'] = 'Avertissement'

    return data

@app.route('/')
def index():
    transformer_data = get_transformer_data()
    return render_template('index.html', data=transformer_data)

if __name__ == '__main__':
    app.run(debug=True, port=5001)
