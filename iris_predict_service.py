def predict_single(flor, sc, model):
    x = [[flor['petal_length'], flor['petal_width']]]
    x_std = sc.transform(x)
    y_pred = model.predict(x_std)
    return int(y_pred[0])