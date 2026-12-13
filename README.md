# Classificador de flors Iris

Quatre models predictius que classifiquen flors Iris (setosa, versicolor o virginica) a partir de la longitud i l'amplada del pètal, servits amb una API Flask.

## Models

| Nom a la URL | Model | Exactitud (test) |
|---|---|---|
| `lr` | Regressió logística | 0.978 |
| `svm` | SVM | 0.978 |
| `tree` | Arbre de decisió | 0.978 |
| `knn` | KNN | 0.978 |

## Estructura

- `notebooks/iris.ipynb`: Càrrega de dades i entrenament dels quatre models predictius, inclos el guardat d'arxius binaris amb llibreria pickle
- `notebooks/client.ipynb`: Client amb Flask per classificar flors emprant els models
- `iris_predict_service.py`: Funció per classificar una flor emprant un model concret
- `iris_predict_app.py`: API Flask per poder realitzar les prediccions al servidor
- `models/`: Ruta on es guarden els arxius .pck de cada model

## Com executar-lo

```
conda env create -f environment.yml
conda activate iris-practic
python iris_predict_app.py
```

Amb el servidor en marxa, executau `notebooks/client.ipynb`.