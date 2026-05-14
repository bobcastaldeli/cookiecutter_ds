import json
import os
import pickle

import mlflow
import mlflow.sklearn
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, roc_auc_score
from sklearn.model_selection import train_test_split

from {{ cookiecutter.package_name }}.config import get_project_root, load_params


def train_model() -> None:
    params = load_params()
    project_root = get_project_root()

    features_path = project_root / params["data"]["features_path"]
    model_path = project_root / params["model"]["model_path"]
    metrics_path = project_root / params["reports"]["metrics_path"]

    target_column = params["model"]["target_column"]

    df = pd.read_parquet(features_path)

    if target_column not in df.columns:
        raise ValueError(f"Coluna target '{target_column}' não encontrada no dataset de features.")

    X = df.drop(columns=[target_column])
    y = df[target_column]

    X = pd.get_dummies(X, drop_first=True)

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=params["model"]["test_size"],
        random_state=params["model"]["random_state"],
        stratify=y if y.nunique() > 1 else None,
    )

    model = RandomForestClassifier(
        n_estimators=params["training"]["n_estimators"],
        max_depth=params["training"]["max_depth"],
        random_state=params["model"]["random_state"],
        n_jobs=-1,
    )

    mlflow.set_tracking_uri(os.getenv("MLFLOW_TRACKING_URI", "file:./mlruns"))
    mlflow.set_experiment(
        os.getenv("MLFLOW_EXPERIMENT_NAME", params["project"]["experiment_name"])
    )

    with mlflow.start_run(run_name="train_model"):
        mlflow.log_param("model_type", "RandomForestClassifier")
        mlflow.log_params(params["training"])
        mlflow.log_param("target_column", target_column)

        model.fit(X_train, y_train)

        y_pred = model.predict(X_test)

        metrics = {
            "accuracy": float(accuracy_score(y_test, y_pred)),
        }

        if y.nunique() == 2 and hasattr(model, "predict_proba"):
            y_score = model.predict_proba(X_test)[:, 1]
            metrics["roc_auc"] = float(roc_auc_score(y_test, y_score))

        mlflow.log_metrics(metrics)

        model_path.parent.mkdir(parents=True, exist_ok=True)
        with open(model_path, "wb") as file:
            pickle.dump(model, file)

        metrics_path.parent.mkdir(parents=True, exist_ok=True)
        with open(metrics_path, "w", encoding="utf-8") as file:
            json.dump(metrics, file, indent=4)

        mlflow.sklearn.log_model(model, artifact_path="model")

        print(metrics)


if __name__ == "__main__":
    train_model()
