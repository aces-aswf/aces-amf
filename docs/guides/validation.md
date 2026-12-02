# Validation: syntax and official transform identity

**Full AMF validation requires the ACES Transform Registry from `aswf-aces-transforms`.**

Schema validation and semantic validation answer different questions. Schema validation checks XML structure, required fields, and the allowed patterns for transform URNs. A transform ID (URN) that passes those rules has an allowed form, but that does not establish that it identifies an official ACES transform.

Registry-backed semantic validation checks whether that URN is recognized as an official ACES transform for the declared ACES system version. It uses the version declared in the AMF pipeline to scope the lookup.

| Check | What it establishes | Official registry required? |
|---|---|---|
| Schema validation | XML structure and permitted URN form | No |
| Semantic transform registry validation | Transform ID (URN) is recognized as an official ACES transform | Yes |
| Full validation | Schema and semantic checks, including official transform lookup | Yes |

## Why schema validation is insufficient

This invented transform ID (URN) has an allowed form:

```text
urn:ampas:aces:transformId:v2.0:CSC.Example.UnregisteredCamera_to_ACES.a2.v1
```

In a minimal AMF v2 document declaring ACES system version 2.0.0, it passes schema validation. Semantic validation with the official registry reports `INVALID_TRANSFORM_ID` because this URN is not registered.

## Use the official registry for full validation

`ACESTransformRegistry` is provided by the `aswf-aces-transforms` distribution and imported from `aswf.aces.transforms`. It bundles a snapshot of official ACES transform data, so lookup works offline. Results reflect the snapshot shipped with the installed package.

```python
from pathlib import Path

from aswf.aces.amf_lib import validate_all, ValidationLevel
from aswf.aces.transforms import ACESTransformRegistry

registry = ACESTransformRegistry()
amf_path = Path("shot_001.amf")
messages = validate_all(
    amf_path,
    base_path=amf_path.parent,
    transform_registry=registry,
)
for message in messages:
    print(f"[{message.level.value}] {message.message}")

has_errors = any(m.level == ValidationLevel.ERROR for m in messages)
```

This example requires an existing AMF and its referenced assets. `base_path` lets file-reference and file-hash validators resolve those assets relative to the AMF. `validate_all()` combines schema and semantic checks. `validate_semantic()` also needs the registry when transform registry validation is active. Core I/O functions such as `load_amf()` default to validation enabled and take the same `transform_registry` argument.

An unrecognized transform ID (URN) produces an error. A recognized previous-equivalent URN produces a warning recommending the canonical URN for the declared system version.

## Wrapper and CLI defaults

The `aswf-aces-amf-utils` package depends on `aswf-aces-transforms`. Its `ACESAMF` wrapper and `amf` CLI supply `ACESTransformRegistry` by default. Users still rely on the registry even when they do not instantiate it themselves.

```python
from aswf.aces.amf_utils import ACESAMF

# Validation is enabled and the official registry is supplied by default.
document = ACESAMF.from_file("shot_001.amf")
```

The CLI's `strict` profile enables all registered semantic validators, including file hashes and transform registry checks. The default `standard` profile omits file hashes. Run strict validation with:

```bash
amf validate --profile strict shot_001.amf
```

The CLI does not provide the base path that file-reference and file-hash validators need, so this command does not check whether referenced files exist or verify their stored hashes. Use the Python example above when you need those checks.

## Partial validation is not full validation

Schema-only checking does not require the registry:

```python
from aswf.aces.amf_lib import validate_schema

messages = validate_schema("shot_001.amf")
```

Individual semantic checks, such as date or UUID checks, can run without official transform lookup when that validator is explicitly omitted. Excluding `transform_id_registry`, using `validate=False`, or selecting the CLI's `minimal` profile does not establish that transform IDs (URNs) identify official ACES transforms and does not provide full AMF validation.

If the registry validator is active and no registry is supplied, the core library raises `RegistryNotConfiguredError`. The core library accepts implementations of the shared `TransformRegistry` protocol; using `ACESTransformRegistry` supplies the official ACES data for this lookup.
