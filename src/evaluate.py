import matplotlib.pyplot as plt
import pandas as pd
from pathlib import Path

from src.data_loader import load_data
from src.preprocess import TARGET_COLUMNS, encode_categorical

ROOT_DIR = Path(__file__).resolve().parents[1]
OUTPUT_DIR = ROOT_DIR / 'outputs'
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def create_visuals():
    df = load_data()
    encoded_df = encode_categorical(df)
    corr = encoded_df[['area_sqft', 'floors', 'bedrooms', 'bathrooms', 'wall_type', 'roof_type'] + TARGET_COLUMNS].corr()

    plt.figure(figsize=(10, 8))
    plt.imshow(corr, cmap='coolwarm')
    plt.xticks(range(len(corr.columns)), corr.columns, rotation=45)
    plt.yticks(range(len(corr.columns)), corr.columns)
    plt.colorbar()
    plt.title('Correlation Heatmap')
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / 'correlation_heatmap.png')
    plt.close()

    plt.figure(figsize=(8, 5))
    encoded_df[['cement_bags', 'bricks_units', 'steel_kg']].plot(kind='box')
    plt.title('Material Quantity Distribution')
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / 'material_distribution.png')
    plt.close()
