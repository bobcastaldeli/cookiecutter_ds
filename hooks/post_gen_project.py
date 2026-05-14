import re
import shutil
import subprocess
from pathlib import Path


PACKAGE_NAME = "{{ cookiecutter.package_name }}"
USE_DVC = "{{ cookiecutter.use_dvc }}"
USE_CML = "{{ cookiecutter.use_cml }}"
USE_MLFLOW = "{{ cookiecutter.use_mlflow }}"


def remove_path(path: str) -> None:
    target = Path(path)
    if target.is_dir():
        shutil.rmtree(target)
    elif target.is_file():
        target.unlink()


def main() -> None:
    if not re.match(r"^[a-zA-Z_][a-zA-Z0-9_]*$", PACKAGE_NAME):
        raise ValueError(
            "package_name inválido. Use apenas letras, números e underscore, "
            "e não comece com número."
        )

    if USE_DVC != "yes":
        remove_path(".dvc")
        remove_path("dvc.yaml")
        remove_path("params.yaml")

    if USE_CML != "yes":
        # O CI continua existindo, mas sem o job de comentário CML.
        gitlab_ci = Path(".gitlab-ci.yml")
        if gitlab_ci.exists():
            content = gitlab_ci.read_text(encoding="utf-8")
            marker = "# --- CML JOB ---"
            if marker in content:
                content = content.split(marker)[0].rstrip() + "\n"
                gitlab_ci.write_text(content, encoding="utf-8")

    if USE_MLFLOW != "yes":
        # Mantém o esqueleto de treino, mas remove a dependência explícita do pyproject.
        pyproject = Path("pyproject.toml")
        if pyproject.exists():
            content = pyproject.read_text(encoding="utf-8")
            content = content.replace('    "mlflow>=2.12",\n', "")
            pyproject.write_text(content, encoding="utf-8")

    subprocess.run(["git", "init"], check=False)

    print("")
    print("Projeto gerado com sucesso.")
    print("")
    print("Próximos comandos:")
    print("  cd {{ cookiecutter.repo_name }}")
    print("  make install")
    print("  make check")
    print("  make test")
    if USE_DVC == "yes":
        print("  dvc pull")


if __name__ == "__main__":
    main()
