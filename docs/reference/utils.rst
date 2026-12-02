aswf-aces-amf-utils
===================

This package provides the high-level AMF builder and utility functions. It
also installs the ``amf`` command-line tool; see the :doc:`CLI reference
<cli>`.

ACESAMF
-------

.. autoclass:: aswf.aces.amf_utils.ACESAMF
   :members:
   :inherited-members:

AMFBuilder
----------

.. autoclass:: aswf.aces.amf_utils.AMFBuilder
   :members:
   :inherited-members:

Utilities and registries
------------------------

.. automodule:: aswf.aces.amf_utils
   :members: cdl_look_transform, cdl_working_space, cdl_look_transform_to_dict, minimal_amf, prepare_for_write, diff_amf, REGISTRY, TemplateCategory, TemplateMetadata, TemplateRegistry
   :imported-members:

.. toctree::
   :hidden:

   cli
