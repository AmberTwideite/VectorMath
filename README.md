# VectorMath
A module that contains Vector and Matrix helper functions, and a calculator for basic vector math.

## Running the tests

In Bash, start at the repository root and run the following commands.

```bash
python3 -m venv .venv
source .venv/bin/activate
./test.sh
```

The script installs the requirements in the active Python environment and runs
pytest from the repository root. To select tests from another directory, run
`/path/to/VectorMath/test.sh -k "add or sub"`.

To run without the script, use `python -m pip install -r requirements.txt`
once in your environment, then `python -m pytest` from the repository root.
