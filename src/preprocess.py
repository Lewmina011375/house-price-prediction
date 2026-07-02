import pandas as pd
from sklearn.model_selection import train_test_split

FEATURE_COLUMNS = ['area_sqft', 'floors', 'bedrooms', 'bathrooms', 'wall_type', 'roof_type']
TARGET_COLUMNS = ['cement_bags', 'bricks_units', 'steel_kg', 'sand_m3', 'gravel_m3', 'cost_lkr']


def encode_categorical(df: pd.DataFrame) -> pd.DataFrame:
    encoded = df.copy()
    encoded['wall_type'] = encoded['wall_type'].map({'brick': 0, 'concrete': 1})
    encoded['roof_type'] = encoded['roof_type'].map({'concrete': 0, 'tiles': 1})
    return encoded


def prepare_data(df: pd.DataFrame, test_size: float = 0.2, random_state: int = 42):
    encoded_df = encode_categorical(df)
    X = encoded_df[FEATURE_COLUMNS]
    y = encoded_df[TARGET_COLUMNS]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=random_state
    )
    return X_train, X_test, y_train, y_test
