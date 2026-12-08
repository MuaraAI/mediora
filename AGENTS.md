# AGENTS.md — Mediora Engineering Guide

1. **No semicolons** in `.mr` files; use `{ }` blocks.
2. **Native AOT compatibility**: Keep `src/` 100% compatible with `mora build --native` (avoid `try/catch` and `path.join`/`path.dirname`; use `join_path`/`dir_name` from `src/template.mr` and status-checked calls).
3. **Tests**: Every change must pass `mora test tests/` and `mora build src/main.mr -o mediora --native`.
4. **License**: Apache-2.0 (`LICENSE`, `NOTICE`).
