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

orthofisher needs Python 3.12–3.15 and `HMMER 3 <http://hmmer.org/>`_.
Download the :download:`tutorial dataset <data/orthofisher_tutorial.tar.gz>`
and run the commands from the directory containing that file.

.. container:: docs-first-command

   .. code-block:: shell

      conda create -n orthofisher -c conda-forge -c bioconda orthofisher hmmer
      conda activate orthofisher
      tar -xzf orthofisher_tutorial.tar.gz
      cd orthofisher_tutorial
      orthofisher -m hmms.txt -f fasta_arg.txt

This searches four proteomes with two HMMs and writes ``orthofisher_output/``.
Both genes are single-copy in the two fungal proteomes, so each file in
``orthofisher_output/scog/`` holds one sequence per species.
See :doc:`the installation guide <install/index>` for pip, source installs,
and installing HMMER.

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
   other_software/index
