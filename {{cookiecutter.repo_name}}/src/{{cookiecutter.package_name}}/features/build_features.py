import pandas as pd

from {{ cookiecutter.package_name }}.config import get_project_root, load_params


def build_features_from_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """Implemente aqui as transformações de features do projeto."""
    return df.copy()


def build_features() -> None:
    params = load_params()
    project_root = get_project_root()

    processed_path = project_root / params["data"]["processed_path"]
    features_path = project_root / params["data"]["features_path"]

    df = pd.read_parquet(processed_path)
    features = build_features_from_dataframe(df)

    features_path.parent.mkdir(parents=True, exist_ok=True)
    features.to_parquet(features_path, index=False)

    print(f"Features salvas em: {features_path}")
    print(f"Shape: {features.shape}")


if __name__ == "__main__":
    build_features()
