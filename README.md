# Sample Project

Small demo project with a `User` dataclass, logging helpers, and a CI workflow.

**Documentation**

- Project docs are under the `docs/` folder. Start with `docs/index.md`.

**Run locally**

```powershell
python "project\app.py"
```

**Development & tests**

Install developer dependencies:

```powershell
python -m pip install -r requirements-dev.txt
```

Run tests:

```powershell
pytest project/tests -q
```

**CI**

GitHub Actions workflow is in `.github/workflows/ci.yml` and runs the test matrix on push/pull requests.

**Contributing**

If you expand this project, add tests under `project/tests` and update `requirements-dev.txt` accordingly.
