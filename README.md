# course-lib

Shared Python code for the course books (`stat`, `ts`, `ta`, ...).

## Install

```bash
uv add "course-lib @ git+https://github.com/febse/course-lib@v0.3.0"
```

In a notebook that may run in Colab:

```python
try:
    from course_lib.plot_theme import *
except ModuleNotFoundError:
    %pip install -q "course-lib @ git+https://github.com/febse/course-lib@v0.3.0"
    from course_lib.plot_theme import *
```

## Contents

- `course_lib.plot_theme`: colours, shapes and matplotlib defaults. Importing it sets the defaults.
  Use its names (`C_BLUE`, `MEAN`, `REF`, `BAR`, ...) instead of literal colours.
- `course-videos [--root DIR]`: collects the videos of all chapters listed in `_quarto.yml` into `99-Videos.ipynb`.
- `course-strip-metadata FILE...`: strips execution counters and machine-specific metadata (including the kernel display name) from notebooks.
- `course-strip-bib FILE...`: removes the `file = {...}` fields (local Zotero paths) from `.bib` files.

The library has no torch or other heavy dependency. Course-specific libraries go into the course's own `pyproject.toml`.

## Releasing

Bump `version` in `pyproject.toml`, tag `vX.Y.Z`, and update the pin in each course by hand.
