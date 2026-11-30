# 3D Models

Parametric 3D-printable parts, mostly repairs and replacements around the house. Every model is generated from Python source with [build123d](https://github.com/gumyr/build123d), so dimensions can be adjusted and the printable files rebuilt.

| Project | What it is |
|---|---|
| [miele-da416-lampenring](miele-da416-lampenring/) | Replacement lamp cover ring for the Miele DA 416-4 range hood |

## Layout

Each project folder contains:

- `<name>.py`: the parametric model, exports STL and STEP
- `test_<name>.py`: pytest checks for the critical dimensions
- `<name>.stl`, `<name>.step`, `<name>.3mf`: ready-to-print files (3MF is an OrcaSlicer project)
- `docs/`: design notes, measurements, reference photos
- `printables.md`: the text published on Printables

## Building

```bash
uv venv ~/.venvs/build123d --python 3.12
uv pip install --python ~/.venvs/build123d/bin/python -r requirements.txt

make test      # run all project tests
make release   # test, then regenerate STL/STEP for every project
```

Use a different interpreter with `make release PY=/path/to/python`.

## License

Models, drawings and docs: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Code: MIT. See [LICENSE](LICENSE).

Brand and model names are used only to describe compatibility. These projects are not affiliated with or endorsed by any manufacturer.
