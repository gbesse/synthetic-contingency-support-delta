# synthetic-contingency-support-delta

## Français

Comparer les couples observés en gardant les catégories absentes explicites.

Données fictives ; aucun accès réseau ni secret requis.

```sh
python -m synthetic_contingency_support_delta examples/demo.json --lang fr
python -m unittest discover -s tests -v
```

### Méthode et différence

Comparer les couples observés en gardant les catégories absentes explicites

### Limites

Les zéros observés peuvent venir de l’échantillon. Aucune garantie de confidentialité.

### Validation

Tests de domaine, cas limites et interface FR/EN/ES. La CI teste Python 3.11/3.13 et exécute la wheel installée hors du checkout. JSON conserve les identifiants techniques et les données fournis. Erreur d’entrée : code de sortie 2.

## English

Compare observed pairs with explicit absent categories.

Synthetic data; no network access or secret required.

```sh
python -m synthetic_contingency_support_delta examples/demo.json --lang en
python -m unittest discover -s tests -v
```

### Method and difference

Compare observed pairs with explicit absent categories

### Limits

Observed zeros can be sampling effects. No privacy guarantee.

### Validation

Domain tests, boundary cases and FR/EN/ES interface. CI tests Python 3.11/3.13 and runs the installed wheel outside the checkout. JSON preserves technical identifiers and supplied data. Invalid input exits with code 2.

## Español

Comparar pares observados con categorías ausentes explícitas.

Datos sintéticos; no requiere red ni secretos.

```sh
python -m synthetic_contingency_support_delta examples/demo.json --lang es
python -m unittest discover -s tests -v
```

### Método y diferencia

Comparar pares observados con categorías ausentes explícitas

### Límites

Los ceros observados pueden deberse al muestreo. Sin garantía de privacidad.

### Validación

Pruebas de dominio, casos límite e interfaz FR/EN/ES. CI prueba Python 3.11/3.13 y ejecuta la wheel instalada fuera del repositorio. JSON conserva identificadores técnicos y datos proporcionados. Entrada inválida termina con código 2.

## Sources / Fuentes

- https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.contingency.margins.html
