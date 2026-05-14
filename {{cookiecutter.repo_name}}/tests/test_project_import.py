def test_project_import():
    import {{ cookiecutter.package_name }}

    assert {{ cookiecutter.package_name }} is not None
