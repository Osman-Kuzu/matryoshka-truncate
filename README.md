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

This MVP keeps the prefix of local numeric vectors and reports its norm. It does not load embeddings or infer a model's training scheme.

Run the tests:

```console
python test_truncate.py
```

Standard library only. The demo reads local fixtures and does not call a model or a network service.

What is missing is listed in [ROADMAP.md](ROADMAP.md).
