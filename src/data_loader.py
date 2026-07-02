import pandas as pd
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parents[1] / 'data' / 'construction_materials.csv'


def load_data(path: str | None = None) -> pd.DataFrame:
    file_path = Path(path) if path else DATA_PATH
    df = pd.read_csv(file_path)
    return df
