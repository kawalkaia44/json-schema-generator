# JSON Schema Generator

Generate JSON Schema from sample data automatically.

## Usage

```bash
python3 generator.py sample.json
python3 generator.py sample.json -o schema.json
```

## Features

- Infer types from sample data (string, number, boolean, array, object)
- Detect required fields
- Support nested objects and arrays
- Output valid JSON Schema 2020-12
