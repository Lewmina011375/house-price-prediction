import joblib
import numpy as np
from pathlib import Path

from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

from src.data_loader import load_data
from src.preprocess import TARGET_COLUMNS, prepare_data

ROOT_DIR = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT_DIR / 'models' / 'construction_model.pkl'


def train_model():
    df = load_data()
    X_train, X_test, y_train, y_test = prepare_data(df)

    model = RandomForestRegressor(n_estimators=200, random_state=42)
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    metrics = {}
    for i, target in enumerate(TARGET_COLUMNS):
        metrics[target] = {
            'mae': mean_absolute_error(y_test[target], predictions[:, i]),
            'mse': mean_squared_error(y_test[target], predictions[:, i]),
            'rmse': np.sqrt(mean_squared_error(y_test[target], predictions[:, i])),
            'r2': r2_score(y_test[target], predictions[:, i]),
        }

    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, MODEL_PATH)

    return model, metrics


def load_model(path: str | None = None):
    model_path = Path(path) if path else MODEL_PATH
    return joblib.load(model_path)


if __name__ == '__main__':
    model, metrics = train_model()
    print('Training complete.')
    print(metrics)
