# mate-engine-yourname

> Template for building an **engine plugin** for [mate-bench](https://github.com/T0nd3/mate-bench).

An engine plugin connects mate-bench to an inference backend (e.g. llama.cpp, vLLM, LM Studio).

## Quickstart

1. **Use this template** — click "Use this template" on GitHub, name your repo `mate-engine-yourname`

2. **Rename everywhere** — replace all occurrences of `yourname` / `YourEngine`:

   | File | What to change |
   |---|---|
   | `pyproject.toml` | `name`, entry point key, author, URL |
   | `src/mate_engine_yourname/` | rename directory |
   | `src/mate_engine_yourname/__init__.py` | class name |
   | `tests/test_engine.py` | import + `assert YourEngine.name` |

3. **Implement the methods** in `__init__.py` — each has a docstring explaining what to return

4. **Test locally**:
   ```bash
   uv sync
   uv run pytest -m "not integration"   # unit tests (no backend needed)
   uv run pytest -m integration         # full tests (backend must be running)
   ```

5. **Try it with mate-bench**:
   ```bash
   uv pip install -e .
   mate run llm --profile quick
   ```

6. **Publish to PyPI**:
   ```bash
   uv build
   uv publish --token pypi-...
   ```

## Plugin interface

Your class must implement these methods (see `__init__.py` for full docstrings):

| Method | Returns | Notes |
|---|---|---|
| `is_available()` | `bool` | Is the backend reachable? |
| `version()` | `str` | Backend version string |
| `list_models()` | `list[dict]` | Each dict has at least `{"name": str}` |
| `model_info(name)` | `ModelInfo` | Metadata for one model |
| `generate(model, prompt, options)` | `GenerateResult` | Must include `tokens_per_second` |
| `pull(model, on_progress)` | `None` | Download/prepare model |

## Other plugin types

This template covers **engine** plugins. For runtime or workload plugins see
[CONTRIBUTING.md](https://github.com/T0nd3/mate-bench/blob/main/CONTRIBUTING.md).

## License

MIT
