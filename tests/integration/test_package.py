def test_package_can_be_imported() -> None:
    import hanneia_core

    assert hanneia_core.__name__ == "hanneia_core"
