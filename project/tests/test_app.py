from project import app


def test_app_main_prints_user(capsys):
    # Run main and capture stdout
    app.main()
    out = capsys.readouterr().out
    assert "User (dict):" in out
    assert "alice@example.com" in out
