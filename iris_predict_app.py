import pickle
from flask import Flask, jsonify, request
from iris_predict_service import predict_single

app = Flask('iris-predict')

CLASSES = ['setosa', 'versicolor', 'virginica']

models = {}
for nom in ['lr', 'svm', 'tree', 'knn']:
    with open(f'models/{nom}.pck', 'rb') as f:
        models[nom] = pickle.load(f)


@app.route('/predict/<nom>', methods=['POST'])
def predict(nom):
    if nom not in models:
        return jsonify({'error': f'Model desconegut: {nom}'}), 404

    flor = request.get_json()
    sc, model = models[nom]
    classe = predict_single(flor, sc, model)

    return jsonify({
        'model': nom,
        'classe': classe,
        'nom_classe': CLASSES[classe],
    })


if __name__ == '__main__':
    app.run(debug=True, port=8000)