.. _faq:

FAQ
===

How do I troubleshoot installation?
-----------------------------------

Follow the steps in :doc:`the installation guide </install/index>`. If you are still running into issues, please contact the main
software developer via `email <https://jlsteenwyk.com/contact.html>`_ or
`twitter <https://twitter.com/jlsteenwyk>`_.


Why does orthofisher stop with FileNotFoundError for hmmsearch?
---------------------------------------------------------------

Versions through 1.2.0 use the HMMER executables. Check your installed
version with ``orthofisher --version``. To use PyHMMER, upgrade in the same
environment with ``python -m pip install --upgrade orthofisher``.

