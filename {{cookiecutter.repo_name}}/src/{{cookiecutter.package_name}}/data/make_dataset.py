import pandas as pd

from {{ cookiecutter.package_name }}.config import get_project_root, load_params


def validate_input_data(df: pd.DataFrame) -> None:
    if df.empty:
        raise ValueError("Dataset de entrada está vazio.")


def make_dataset() -> None:
    params = load_params()
    project_root = get_project_root()

    raw_path = project_root / params["data"]["raw_path"]
    processed_path = project_root / params["data"]["processed_path"]

    if not raw_path.exists():
        raise FileNotFoundError(
            f"Arquivo bruto não encontrado em {raw_path}. "
            "Adicione o dataset em data/raw/dataset.parquet ou ajuste params.yaml."
        )

    df = pd.read_parquet(raw_path)
    validate_input_data(df)

    processed_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(processed_path, index=False)

    print(f"Dataset processado salvo em: {processed_path}")
    print(f"Shape: {df.shape}")


if __name__ == "__main__":
    make_dataset()
