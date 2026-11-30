# SPDX-License-Identifier: Apache-2.0
"""Create, validate, write, and reopen a simple AMF."""

from aswf.aces.amf_lib import amf
from aswf.aces.amf_utils import ACESAMF


def main() -> None:
    output_path = "shot_001.amf"

    document = (
        ACESAMF.new(aces_version=(2, 0, 0))
        .with_description("Example pipeline for shot 001")
        .with_input_transform(
            amf.InputTransformType(
                transform_id="urn:ampas:aces:transformId:v2.0:CSC.Arri.LogC4_to_ACES.a2.v1",
                applied=False,
            )
        )
        .with_output_transform(
            amf.OutputTransformType(
                transform_id="urn:ampas:aces:transformId:v2.0:Output.Academy.Rec709-D65_100nit_in_Rec709-D65_BT1886.a2.v1",
                applied=False,
            )
        )
    )

    document.write(output_path)

    reopened = ACESAMF.from_file(output_path)
    print(f"Wrote and reopened {output_path}: {reopened.description}")


if __name__ == "__main__":
    main()
