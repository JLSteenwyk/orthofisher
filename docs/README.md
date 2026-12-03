# orthofisher documentation

This directory contains the Sphinx source for the [online documentation](https://jlsteenwyk.com/orthofisher/).

To build the documentation locally:

```shell
python -m venv .venv
source .venv/bin/activate
python -m pip install -r docs/requirements.txt
make -C docs html
```

To preview changes with live reload, run `make -C docs watch`.
