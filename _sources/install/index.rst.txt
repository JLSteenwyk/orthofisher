Installation
============

orthofisher supports Python 3.12 through 3.15. It runs searches with
`HMMER 3 <http://hmmer.org/>`_, so ``hmmsearch`` (and ``nhmmer`` for
nucleotide HMMs) must be on your ``PATH``.

Install with conda
------------------

Install the `Bioconda package <https://anaconda.org/bioconda/orthofisher>`_
and HMMER into a dedicated environment.

.. code-block:: shell

   conda create -n orthofisher -c conda-forge -c bioconda orthofisher hmmer
   conda activate orthofisher
   orthofisher --help

Install from PyPI
-----------------

Install HMMER first, either from the `HMMER website <http://hmmer.org/>`_
or with a package manager such as ``brew install hmmer`` or
``sudo apt install hmmer``. Then create a virtual environment and install
orthofisher into it.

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

Check HMMER
-----------

If HMMER is missing, orthofisher stops with
``FileNotFoundError: [Errno 2] No such file or directory: 'hmmsearch'``.
Check that the programs are on your ``PATH``:

.. code-block:: shell

   hmmsearch -h

If you built HMMER yourself, add its binary directory to ``PATH``, for example
in ``~/.bashrc``:

.. code-block:: shell

   export PATH="$PATH:/path/to/hmmer/bin"

Continue to :doc:`the tutorial </tutorial/index>` to build HMMs and run a search.
