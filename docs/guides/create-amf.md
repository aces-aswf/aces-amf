# Create, validate, and write an AMF

This walkthrough uses `aswf-aces-amf-utils` and its `ACESAMF` wrapper to create
an AMF, write it with validation enabled, and reopen the result.

## Install the utilities package

```bash
pip install aswf-aces-amf-utils
```

The `aces_version` argument below is the ACES system version declared by the
pipeline. The package currently writes AMF v2 documents; the AMF schema version
and ACES system version describe different things.

## Create and write the document

The example includes an input transform and an output transform. Replace their
URNs with the transforms used by your pipeline and make sure they match the
declared ACES system version.

Copy the complete script below into a file named `create_amf.py`.

```{literalinclude} ../examples/create_amf.py
:language: python
:caption: create_amf.py
```

With `aswf-aces-amf-utils` installed, run the script with:

```bash
python create_amf.py
```

`ACESAMF.new()` creates a minimal document with the requested ACES system
version. The `with_*()` methods add its description and transforms.
`write()` prepares the document's timestamps and UUIDs, writes the AMF, and
validates it by default. The wrapper supplies the official ACES Transform
Registry, so the example does not need to construct a registry explicitly.

The final `ACESAMF.from_file()` call reloads the written file and validates it
by default as well. To see the schema and registry checks in detail, read
[Validation and errors](validation.md).

## Use transforms from your pipeline

The URNs in the example are registered ACES transforms for ACES 2.0. Use the
correct transform URNs for your pipeline and declared system version. The
[transform registry reference](../reference/transforms.rst) describes lookup
and version-equivalence support.

This example has no look transforms or external file references. For examples
of embedded CDL looks and external CLF references, see [Add looks to an AMF](add-looks.md).

For lower-level I/O and validation APIs, see the
[core library reference](../reference/lib.rst). For custom registry integration
and validation profiles, see [the validation guide](validation.md).
