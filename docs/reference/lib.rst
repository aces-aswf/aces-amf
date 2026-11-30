aswf-aces-amf-lib
==================

The core library provides AMF loading, serialization, schema-derived models,
and validation APIs.

Public API
----------

.. automodule:: aswf.aces.amf_lib
   :members: AcesMetadataFile, load_amf, load_amf_data, save_amf, render_amf, dump_amf, write_amf, get_working_location_index, validate_schema, validate_semantic, validate_all, AMFSchemaError, AMFValidationError, RegistryNotConfiguredError, ValidatorRegistry, ValidationContext, ValidationLevel, ValidationMessage, ValidationType, AMFValidator, TransformRegistry, compute_file_hash, DEFAULT_HASH_ALGORITHM
   :imported-members:

The generated Pydantic models are available from
``aswf.aces.amf_lib.amf``. See the :doc:`AMF v2 schema models <schema-models>`
for the core document structure and its main fields.

.. toctree::
   :hidden:

   schema-models
