Installation
============

orthofisher supports Python 3.12 through 3.15. Installing orthofisher with pip
or from source also installs PyHMMER for protein and nucleotide searches.

Install with conda
------------------

To use the current PyPI release in a conda environment:

.. code-block:: shell

   conda create -n orthofisher -c conda-forge python=3.14 pip
   conda activate orthofisher
   python -m pip install orthofisher
   orthofisher --version

`Bioconda <https://anaconda.org/bioconda/orthofisher>`_ also distributes
orthofisher. Its 1.2.0 package requires the HMMER command-line tools.

Install from PyPI
-----------------

Create a virtual environment and install orthofisher into it.

.. code-block:: shell

   python -m venv .venv
   source .venv/bin/activate
   python -m pip install orthofisher
   orthofisher --help

Keep the environment active while using orthofisher. Run ``deactivate``
when you finish.

Install from source
-------------------

.. code-block:: shell

   git clone https://github.com/JLSteenwyk/orthofisher.git
   cd orthofisher
   python -m venv .venv
   source .venv/bin/activate
   make install

Continue to :doc:`the tutorial </tutorial/index>` to build HMMs and run a search.
