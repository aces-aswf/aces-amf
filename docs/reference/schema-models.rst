AMF v2 schema models
====================

The ``aswf.aces.amf_lib.amf`` module exports Pydantic models generated from
the AMF v2 schema. Python field names use ``snake_case``; the XML serializer
maps them to the schema's element and attribute names.

This page maps the core document and pipeline models. The module also exports
models for embedded ASC CDL, SMPTE metadata, and XML signatures.

Document structure
------------------

An ``AcesMetadataFile`` contains document metadata and an active pipeline. It
can also include archived pipelines and optional clip identification.

.. code-block:: text

   AcesMetadataFile
   ├── amf_info: InfoType
   ├── clip_id: ClipIdType | None
   ├── pipeline: PipelineType
   ├── archived_pipeline: list[PipelineType]
   └── version: Decimal = 2.0

The ``version`` field identifies the AMF schema version. The ACES system
version belongs to ``PipelineInfoType.system_version`` inside the pipeline.

.. list-table:: Top-level fields
   :header-rows: 1
   :widths: 32 28 40

   * - Python field
     - Model type
     - Purpose
   * - ``amf_info``
     - ``InfoType``
     - Description, authors, creation and modification dates, and document UUID.
   * - ``clip_id``
     - ``ClipIdType`` or ``None``
     - Optional clip name, sequence, file, or UUID information.
   * - ``pipeline``
     - ``PipelineType``
     - The active ACES pipeline.
   * - ``archived_pipeline``
     - ``list[PipelineType]``
     - Earlier pipeline descriptions retained with the AMF.
   * - ``version``
     - ``Decimal``
     - The AMF schema version represented by this model: ``2.0``.

Pipeline structure
------------------

``PipelineType`` represents the transforms and metadata for one pipeline.
Looks and working-location markers share an ordered list, so their position is
significant.

.. code-block:: text

   PipelineType
   ├── pipeline_info: PipelineInfoType
   ├── input_transform: InputTransformType | None
   ├── working_location_or_look_transform:
   │      list[WorkingLocationType | LookTransformType]
   └── output_transform: OutputTransformType | None

``PipelineInfoType`` extends ``InfoType`` with the required ``system_version``
field. This is the ACES system version used to interpret and validate the
pipeline's transform URNs.

Transform models
----------------

All pipeline transform models inherit optional ``description`` and ``hash``
fields from ``TransformType``. Their ``applied`` field records whether the
transform has already been applied.

.. list-table:: Main pipeline transform models
   :header-rows: 1
   :widths: 26 40 34

   * - Model
     - Main fields
     - Notes
   * - ``InputTransformType``
     - ``transform_id``, ``file``, ``applied``
     - May include inverse output-transform references.
   * - ``LookTransformType``
     - ``transform_id``, ``file``, ``cdl_working_space``, CDL data, ``applied``
     - Can describe a file-based look or embedded CDL data.
   * - ``OutputTransformType``
     - ``transform_id``, ``file``, ``applied``
     - May include reference-rendering and output-device transform details.

``transform_id`` contains an ACES transform URN. A ``file`` field refers to an
external asset; the model does not embed that file. Both fields can be optional
in the generated Python models, while schema and semantic validation enforce
the applicable AMF rules.

Working-location markers are represented by ``WorkingLocationType`` in the
pipeline's ordered look list. They divide looks into those before and after
the working location.

Import the models from the public ``amf`` namespace:

.. code-block:: python

   from aswf.aces.amf_lib import amf

   document: amf.AcesMetadataFile
   pipeline: amf.PipelineType
   look: amf.LookTransformType
