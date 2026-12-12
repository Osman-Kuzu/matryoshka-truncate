# matryoshka-truncate

Prefix-sized embeddings need a small way to inspect what survives at a lower dimension.

```console
python truncate.py vectors.csv --dimensions 2
```

```text
dimensions: 2 rows: 2
row 1 norm: 5.00
row 2 norm: 1.00
```

## How it works

The input is a CSV file with one numeric vector per row. Choose a dimension count, and the command keeps that many values from the start of each row, then reports the norm of each shortened vector. This is useful for inspecting exported embeddings; it does not generate embeddings or identify how a model was trained.

Run the tests:

```console
python test_truncate.py
```

Standard library only. The demo reads local fixtures and does not call a model or a network service.

Further work is tracked in [ROADMAP.md](ROADMAP.md).
