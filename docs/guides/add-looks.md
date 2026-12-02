# Add looks to an AMF

An AMF can store creative looks as look transforms. Each look transform can
contain embedded ASC CDL values or reference a separate CLF file. Embedded CDL
data travels inside the AMF. A referenced CLF stays external, so keep it with
the AMF when you move or deliver the file.

Start with an AMF such as the `first.amf` created in
[Create, validate, and write an AMF](create-amf.md).

## Add an embedded CDL look transform

The `cdl_look_transform()` helper creates a look transform with embedded ASC
CDL values. This example uses ARRI LogC4 as the CDL working space and assumes `first.amf`
declares ACES system version 2.0.0:

```python
from aswf.aces.amf_utils import ACESAMF, cdl_look_transform

document = ACESAMF.from_file("first.amf")
look = cdl_look_transform(
    slope=(1.2, 1.0, 0.8),
    saturation=0.95,
    aces_version=(2, 0, 0),
    working_space=(
        "urn:ampas:aces:transformId:v2.0:"
        "CSC.Arri.LogC4_to_ACES.a2.v1"
    ),
)
document.with_look_transform(look)
document.write("first-with-cdl.amf")
```

The working-space URN must identify a CSC transform in the registry for the
declared ACES system version, and the registry must provide its inverse. The
helper stores the forward and inverse URNs as the CDL working-space pair. If
you omit `working_space`, the helper defaults to ACEScct.

The CLI can add the same CDL look transform:

```bash
amf add-cdl first.amf \
  --slope 1.2 1.0 0.8 \
  --saturation 0.95 \
  --working-space "urn:ampas:aces:transformId:v2.0:CSC.Arri.LogC4_to_ACES.a2.v1" \
  --description "Primary grade" \
  --output first-with-cdl.amf
```

See the [`aswf-aces-amf-utils` reference](../reference/utils.rst) for the CDL
factory API and additional options.

## Reference an external CLF look transform

Keep the CLF at the path referenced by the AMF. In this example, the files are
laid out like this:

```text
project/
├── first.amf
└── creative-look.clf
```

Load the AMF, append a file-based look, and write the updated document:

```python
from aswf.aces.amf_lib import amf
from aswf.aces.amf_utils import ACESAMF

document = ACESAMF.from_file("first.amf")
document.with_look_transform(
    amf.LookTransformType(
        description="Show grade",
        file="creative-look.clf",
        applied=False,
    )
)
document.write("first-with-clf.amf")
```

Because the CLF is used as a Look Modification Transform (LMT), it must take
ACES 2065-1 as input and produce ACES 2065-1 as output. See the official
[ACES look transform guidance](https://docs.acescentral.com/system-components/look-transforms/).

The `file` value is relative to the directory containing the output AMF. The
AMF stores this reference; it does not copy or embed the CLF. `write()` validates
the AMF and checks that referenced files are available. Set `applied=True` only
when the look transform has already been applied to the image data.

If you include a hash for the CLF, `ACESAMF.compute_file_hashes()` can calculate
it before writing. `ACESAMF.write()` validates using the output AMF's directory
to resolve referenced files. For standalone `validate_all()` calls, pass the
AMF's directory as `base_path`. The CLI does not currently provide this base
path, so it cannot check referenced-file existence or hashes.

## Preserve look order

Look transforms are stored in order. The builder appends each look where it is
added. In Python, call `with_working_location()` between look additions when
you need a marker separating looks before and after the working location.

Validate the final AMF with `amf validate first-with-clf.amf`. For details on
validation profiles and Python validation APIs, see
[Validation and errors](validation.md).
