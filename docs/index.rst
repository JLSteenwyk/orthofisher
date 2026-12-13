.. _orthofisher:

.. rst-class:: docs-home

Find genes across proteomes with HMMs
=====================================

.. container:: docs-intro

   orthofisher searches proteomes with profile hidden Markov models (HMMs),
   classifies each gene as single-copy, multi-copy, or absent, and collects
   the single-copy sequences for phylogenomics.

Quick Start
-----------

Use Python 3.12–3.15. Pip installs PyHMMER with orthofisher.
Download the :download:`tutorial dataset <data/orthofisher_tutorial.tar.gz>`
and run the commands from the directory containing that file.

.. container:: docs-first-command

   .. code-block:: shell

      python -m venv .venv
      source .venv/bin/activate
      python -m pip install orthofisher
      tar -xzf orthofisher_tutorial.tar.gz
      cd orthofisher_tutorial
      orthofisher -m hmms.txt -f fasta_arg.txt

This searches four proteomes with two HMMs and writes ``orthofisher_output/``.
Both genes are single-copy in the two fungal proteomes, so each file in
``orthofisher_output/scog/`` holds one sequence per species.
See :doc:`the installation guide <install/index>` for pip, conda environments, and source installs.

Explore the docs
----------------

.. container:: docs-paths

   :doc:`Work through the tutorial <tutorial/index>`
      Build HMMs, run a search, read the summaries, and estimate gene family copy number.

   :doc:`Look up arguments <arguments/index>`
      Set e-value and bitscore thresholds, output, search mode, and resumed runs.

   :doc:`Review performance <about/index>`
      See how orthofisher compares with BUSCO and OrthoFinder.

Citation
--------

If you use orthofisher, cite Steenwyk and Rokas (2021), *orthofisher: a broadly
applicable tool for automated gene identification and retrieval*, G3: Genes |
Genomes | Genetics, `doi:10.1093/g3journal/jkab250 <https://doi.org/10.1093/g3journal/jkab250>`_.

The documentation covers orthofisher |release|. Report the version you used.
`Download citation metadata (CFF) <https://jlsteenwyk.com/orthofisher/CITATION.cff>`__
or :doc:`compare related tools and their papers <other_software/index>`.

.. toctree::
   :caption: Get started
   :hidden:

   install/index
   tutorial/index

.. toctree::
   :caption: Use orthofisher
   :hidden:

   arguments/index
   Frequently asked questions <frequently_asked_questions/index>

.. toctree::
   :caption: Project
   :hidden:

   about/index
   Release notes <change_log/index>
   Compare tools <other_software/index>
