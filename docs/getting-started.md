# Getting started

The `aswf-aces-amf-utils` package provides the `amf` command-line tool and depends on the other packages. All four distributions are available on PyPI. Python 3.10 or newer is required.

```bash
pip install aswf-aces-amf-utils
```

This installs the CLI, high-level Python API, AMF library, and transform registry. To use only core AMF I/O, install `aswf-aces-amf-lib` instead.

## Create an AMF with the CLI

```bash
amf create first.amf \
  --description "My first AMF" \
  --idt "urn:ampas:aces:transformId:v2.0:CSC.Arri.LogC4_to_ACES.a2.v1" \
  --odt "urn:ampas:aces:transformId:v2.0:Output.Academy.Rec709-D65_100nit_in_Rec709-D65_BT1886.a2.v1"
```

The command defaults to ACES system version 2.0.0 and uses the official transform registry. It validates the AMF as it writes it. Replace the transform URNs with those used by your pipeline, making sure they match its declared ACES system version.

## Load the AMF in Python

```python
from aswf.aces.amf_utils import ACESAMF

document = ACESAMF.from_file("first.amf")
print(document.description)
```

`ACESAMF.from_file()` validates the AMF by default. For a complete Python workflow that builds, writes, and reopens a document, see [Create, validate, and write an AMF](guides/create-amf.md).

## Validate an existing AMF with the CLI

```bash
amf validate first.amf
```

The default `standard` profile checks the AMF schema and semantic rules, including transform IDs against the official registry. It skips file-hash checks; use the `strict` profile to include them. For Python validation APIs and profile details, see [Validation and errors](guides/validation.md).

### Validate an AMF with Python

The core library provides the same checks through `validate_all()`. Pass the official transform registry explicitly; excluding `file_hashes` matches the CLI's default `standard` profile.

```python
from aswf.aces.amf_lib import validate_all
from aswf.aces.transforms import ACESTransformRegistry

messages = validate_all(
    "first.amf",
    transform_registry=ACESTransformRegistry(),
    exclude=["file_hashes"],
)
for message in messages:
    print(f"[{message.level.value}] {message.message}")
```
