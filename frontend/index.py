# Nécessite : pip install ipywidgets matplotlib numpy
# Pour Colab, exécutez d'abord : !pip install ipywidgets
# Puis activez les widgets : from google.colab import output; output.enable_custom_widget_manager()

import numpy as np
import matplotlib.pyplot as plt
import ipywidgets as widgets
from IPython.display import display, clear_output

# --- Modèle du neurone ---
def prime_neurone(x, w, b, activation='exp'):
    z = np.dot(x, w) + b
    if activation == 'exp':
        return np.exp(z)
    elif activation == 'relu':
        return max(0, z)
    elif activation == 'softplus':
        return np.log(1 + np.exp(z))
    else:
        return z

# --- Paramètres des assurances ---
auto_w = np.array([-0.3, 0.5, 0.9])
auto_b = 2.1
auto_var_names = ["Âge normalisé", "Puissance normalisée", "Historique sinistres"]
auto_activation = 'exp'

sante_w = np.array([0.2, 0.7, 0.4])
sante_b = 1.5
sante_var_names = ["Âge normalisé", "IMC normalisé", "Tabagisme (0/1)"]
sante_activation = 'exp'

# --- Widgets ---
type_assurance = widgets.Dropdown(options=['Auto', 'Santé'], value='Auto', description='Type:')
var_inputs = []  # sera mis à jour

# Zone de sortie pour la prime
prime_output = widgets.Output()
# Zone pour le graphique
graph_output = widgets.Output()

def update_variables(change=None):
    """Met à jour les curseurs en fonction du type d'assurance."""
    for child in var_inputs:
        child.close()
    var_inputs.clear()
    
    if type_assurance.value == 'Auto':
        w = auto_w
        b = auto_b
        names = auto_var_names
    else:
        w = sante_w
        b = sante_b
        names = sante_var_names
    
    # Créer un FloatSlider pour chaque variable
    for i, name in enumerate(names):
        slider = widgets.FloatSlider(value=0.0, min=-2, max=2, step=0.05, description=name, continuous_update=False)
        var_inputs.append(slider)
    
    # Afficher les curseurs
    display(widgets.VBox(var_inputs))
    
    # Calcul initial
    compute_prime()

def compute_prime(change=None):
    """Calcule la prime avec les valeurs actuelles."""
    with prime_output:
        clear_output(wait=True)
        if type_assurance.value == 'Auto':
            w = auto_w
            b = auto_b
            activation = auto_activation
        else:
            w = sante_w
            b = sante_b
            activation = sante_activation
        
        x = np.array([s.value for s in var_inputs])
        prime = prime_neurone(x, w, b, activation)
        print(f"Prime calculée : {prime:.2f} €")
    
    update_graph()

def update_graph():
    """Met à jour le graphique pour la première variable (ou celle sélectionnée)."""
    with graph_output:
        clear_output(wait=True)
        if not var_inputs:
            return
        
        if type_assurance.value == 'Auto':
            w = auto_w
            b = auto_b
            activation = auto_activation
            names = auto_var_names
        else:
            w = sante_w
            b = sante_b
            activation = sante_activation
            names = sante_var_names
        
        # Variable à faire varier : on choisit la première (on pourrait ajouter un menu)
        idx = 0
        current_x = np.array([s.value for s in var_inputs])
        x_range = np.linspace(-2, 2, 100)
        primes = []
        for val in x_range:
            x_test = current_x.copy()
            x_test[idx] = val
            primes.append(prime_neurone(x_test, w, b, activation))
        
        fig, ax = plt.subplots(figsize=(8, 4))
        ax.plot(x_range, primes, 'b-', lw=2)
        ax.set_xlabel(names[idx])
        ax.set_ylabel('Prime (€)')
        ax.set_title(f'Prime en fonction de {names[idx]} (autres variables fixes)')
        ax.grid(True)
        # Marquer la valeur actuelle
        ax.plot(current_x[idx], prime_neurone(current_x, w, b, activation), 'ro', markersize=8, label='Valeur actuelle')
        ax.legend()
        plt.show()

# Liaison des événements
type_assurance.observe(update_variables, 'value')
update_variables()  # initialisation

# Affichage
display(type_assurance)
display(widgets.VBox([prime_output, graph_output]))