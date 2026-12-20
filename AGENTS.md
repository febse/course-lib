# Agent guide: course-lib

- `plot_theme.py` is the only place for colours and matplotlib defaults. Courses must not define literal colours.
  Vermillion is for emphasis only (mean, model curve, highlighted area), not for a data series.
- Keep dependencies minimal (matplotlib, pyyaml). Never add torch, scipy or pandas here.
- A change that alters the look of existing figures is a minor or major release; announce it in the release notes.
- Tag every release `vX.Y.Z`; courses pin the tag in `pyproject.toml`.
