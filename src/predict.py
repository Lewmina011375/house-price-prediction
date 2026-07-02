import pandas as pd


def _get_model():
    from src.train import load_model, train_model

    try:
        return load_model()
    except FileNotFoundError:
        model, _ = train_model()
        return model


def predict_materials(inputs: dict, model=None):
    from src.preprocess import FEATURE_COLUMNS, encode_categorical

    if model is None:
        model = _get_model()

    if isinstance(inputs, dict):
        input_df = pd.DataFrame([inputs])
    else:
        input_df = pd.DataFrame(inputs)

    encoded_df = encode_categorical(input_df)
    features = encoded_df[FEATURE_COLUMNS]
    prediction = model.predict(features)[0]
    return [round(float(value), 2) for value in prediction]


def predict_price(inputs: dict, model=None):
    prediction = predict_materials(inputs, model=model)
    return prediction[-1] if prediction else 0.0


__all__ = ['predict_materials', 'predict_price']
