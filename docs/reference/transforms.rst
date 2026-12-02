aswf-aces-transforms
====================

This package provides an offline registry for looking up ACES transform IDs (URNs)
and mapping transform versions.

The registry data is bundled with the installed package; it does not fetch
updates at runtime. When a new ACES system version or registry correction is
incorporated, it becomes available in a new ``aswf-aces-transforms`` package
release. Upgrade the package to receive that updated snapshot. Use
``list_versions()`` to see which ACES system versions are present in your
installed copy:

.. code-block:: python

   from aswf.aces.transforms import ACESTransformRegistry

   registry = ACESTransformRegistry()
   print(registry.list_versions())

Transform registry
------------------

.. autoclass:: aswf.aces.transforms.ACESTransformRegistry
   :members:
