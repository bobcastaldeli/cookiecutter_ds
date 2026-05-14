from {{ cookiecutter.package_name }}.data.make_dataset import make_dataset
from {{ cookiecutter.package_name }}.features.build_features import build_features
from {{ cookiecutter.package_name }}.models.train import train_model


def run_pipeline() -> None:
    print("Etapa 1/3 - Processando dataset")
    make_dataset()

    print("Etapa 2/3 - Construindo features")
    build_features()

    print("Etapa 3/3 - Treinando modelo")
    train_model()

    print("Pipeline finalizado com sucesso.")


if __name__ == "__main__":
    run_pipeline()
