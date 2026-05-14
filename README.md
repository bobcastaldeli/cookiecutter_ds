# Cookiecutter Safra Data Science

Template Cookiecutter para padronização de projetos de Data Science e Machine Learning.

## Como usar

```bash
pip install cookiecutter
cookiecutter /caminho/para/cookiecutter-safra-ds-v2
```

Ou, depois de publicar em um repositório GitLab:

```bash
cookiecutter https://gitlab.safra.local/datascience/cookiecutter-safra-ds.git
```

## O que vem no template

- Estrutura simples para projetos de ML
- DVC configurado para Azure Blob Storage
- MLflow para experiment tracking
- CML para comentários em Merge Requests no GitLab
- GitLab CI
- Makefile
- Pre-commit
- Pytest
- Ruff
- Estrutura `src/`
