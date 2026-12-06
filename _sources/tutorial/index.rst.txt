Tutorial
========

**orthofisher** enables researchers to conduct high-throughput identification
of orthologous genes using Hidden Markov Models (HMM). This tutorial covers the
easy-to-implement workflow needed for using orthofisher.

|

1) Creating HMMs
################

Before using orthofisher, users will have to create (or curate) sets of HMMs of interest. 
HMMs can be curated from various sources including databases such as `Pfam
<https://www.ebi.ac.uk/interpro/entry/pfam/>`_. In this tutorial, we will go over creating your own HMMs.

First, we have to decide on genes of interest, download them, and align them. In this tutorial,
we will download protein sequences that are top hits in BLASTP searches
to the GAL1, GAL7, and GAL10 genes in *Saccharomyces cerevisiae*, which make up a very famous
metabolic gene cluster in fungi. To do so, I individually BLASTed the
`GAL1 <https://www.yeastgenome.org/locus/S000000224/protein>`_,
`GAL7 <https://www.yeastgenome.org/locus/S000000222/protein>`_, and
`GAL10 <https://www.yeastgenome.org/locus/S000000223/protein>`_ genes against NCBI's default database.
Next, I downloaded the aligned FASTA sequences for each gene, which can be downloaded here:

.. centered::
   Download GAL1/7/10 alignments:
   :download:`GAL alignments </data/gal_sequences.tar.gz>`

Unzip the directory and from within the new directory, and generate alignments for each set
of protein sequences. To do so, I will use `Clustal Omega
<https://www.ebi.ac.uk/jdispatcher/msa/clustalo>`_, which is available through EMBL-EBI.
However, other alignment software like `MAFFT <https://mafft.cbrc.jp/alignment/software/>`_ can be used.
This optional model-building step uses the ``hmmbuild`` command from the HMMER suite.
If you already have HMMs or are using the downloadable tutorial dataset, skip to step 2.

.. code-block:: shell

   $ hmmbuild Gal1p.hmm Gal1p.aln.faa
   $ hmmbuild Gal7p.hmm Gal7p.aln.faa
   $ hmmbuild Gal10p.hmm Gal10p.aln.faa

|

2) Download the test data
#########################

For ease of use, this tutorial will rely on a small dataset, which can be downloaded using
the following link:

.. centered::
   Download test data:
   :download:`tutorial dataset </data/orthofisher_tutorial.tar.gz>`

Next, unzip the downloaded directory and change directory to the newly downloaded directory.

.. code-block:: shell

   $ cd path_to_unzipped_directory/orthofisher_tutorial

|

3) Run orthofisher
##################

Two arguments are required when using orthofisher. 

The first argument, -f/--fasta, points to a two column tab delimited file that specifies
the location of fasta files that will be searched using HMMs. Typically, these are protein
fasta files from the entire genome/transcriptome of an organism. Additionally, the second
column of the file specifies the identifier for the organism. This will be used when
representing sequences from a given proteome in a multi-fasta file. In this tutorial,
this is file **fasta_arg.txt**.

The second argument, -m is a file that points to the location of HMMs that you wish to 
identify or *fish out* of a given proteome. In this tutorial, this is file **hmms.txt**.

.. code-block:: shell

   $ orthofisher -m hmms.txt -f fasta_arg.txt

If you rerun the same command to the same output directory, include ``--force``:

.. code-block:: shell

   $ orthofisher -m hmms.txt -f fasta_arg.txt --force

To write larger raw outputs (``all_sequences/`` and ``hmmsearch_output/``), include
``--verbose-output``:

.. code-block:: shell

   $ orthofisher -m hmms.txt -f fasta_arg.txt --verbose-output --force

|

4) Examine output
#################

In the current working directory, a subdirectory will be made titled *orthofisher_output*.
By default, orthofisher writes a slim output with:

1. scog: a directory of single copy orthologous HMMs identified in the various fasta files
2. long_summary.txt
3. short_summary.txt

If you use ``--verbose-output``, orthofisher also writes:

1. all_sequences: multi-fasta file sequences of every hit identified during sequence similarity search.
2. hmmsearch_output: output files generated during hmmsearches.

Also, two text files are made with helpful information that summarizes all the searches:

1. long_summary.txt: Hits identified during sequence similarity search per fasta file per HMM. 
HMMs are considered single-copy, multi-copy, or absent in a given fasta file.

.. code-block:: shell

   $ cat orthofisher_output/long_summary.txt
   GCF_010094145.1_Didex1_protein.faa 718307-1.fa.mafft.hmm single-copy 1 XP_033451061.1 6.7e-239 792.3
   GCF_010094145.1_Didex1_protein.faa 1001705at2759.hmm single-copy 1 XP_033445010.1 4.8e-69 232.3
   GCA_011032825.1_Masph1_protein.faa 718307-1.fa.mafft.hmm single-copy 1 KAF2869753.1 1.1e-252 837.9
   GCA_011032825.1_Masph1_protein.faa 1001705at2759.hmm single-copy 1 KAF2868776.1 1e-68 231.3
   no_copy.faa 718307-1.fa.mafft.hmm absent 0 NA NA NA
   no_copy.faa 1001705at2759.hmm absent 0 NA NA NA
   multi_copy.faa 718307-1.fa.mafft.hmm multi-copy 2 Massariosphaeria_phaeospora 1.6e-256 837.9
   multi_copy.faa 718307-1.fa.mafft.hmm multi-copy 2 Didymella_exigua 1.1e-242 792.3
   multi_copy.faa 1001705at2759.hmm absent 0 NA NA NA

col. 1: Query proteome fasta file. |br|
col. 2: HMM file used during sequence similarity search. |br|
col. 3: The sequence represented by the HMM is considered single-copy, multi-copy, or absent in a query proteome. |br|
col. 4: Absolute copy number of hits from the sequence similarity search. |br|
col. 5: The fasta entry identifier of the gene identified. |br|
col. 6: e-value for the identified hit (``NA`` if absent). |br|
col. 7: bitscore for the identified hit (``NA`` if absent). |br|

2. short_summary.txt: Summary of the absolute number and percentage of single-copy, multi-copy, or absent HMMs
per fasta file.

.. code-block:: shell

   $ cat orthofisher_output/short_summary.txt
   file_name                           single-copy  multi-copy  absent  per_single-copy  per_multi-copy  per_absent
   GCF_010094145.1_Didex1_protein.faa  2            0           0       1.0              0.0             0.0
   GCA_011032825.1_Masph1_protein.faa  2            0           0       1.0              0.0             0.0
   no_copy.faa                         0            0           2       0.0              0.0             1.0
   multi_copy.faa                      0            1           1       0.0              0.5             0.5

col. 1: Query proteome fasta file. |br|
col. 2-4: Absolute number of sequences represented by HMMs that are present in single-copy, multi-copy, or absent. |br|
col. 5-7: Fraction of HMMs represented by HMMs that are present in single-copy, multi-copy, or absent. |br|

|

5) Estimating gene family copy number
#####################################

In the original paper describing orthofisher, we note that orthofisher can also be used to estimate gene family
copy number using a zinc finger, C2H2 type, (Pfam: PF00096) as an example. Following that, we will now estimate
PF00096 domain copy number among the tutorial proteomes.

To do so, download the PF00096 HMM from `InterPro <https://www.ebi.ac.uk/interpro/entry/pfam/PF00096/>`_
or use the copy here, and save it in the ``orthofisher_tutorial`` directory:

.. centered::
   Download Zinc Finger, C2H2 type, HMM:
   :download:`PF00096.hmm </data/PF00096.hmm>`

The default bitscore threshold keeps hits within 85% of the best hit's bitscore, which follows the
`BUSCO <https://busco.ezlab.org/>`_ pipeline. Gene family members are often more divergent than that,
so lowering the threshold with ``-b`` may suit the research question. Compare the default with ``-b 0.2``:

.. code-block:: shell

   $ echo PF00096.hmm > pfam_hmm.txt
   $ orthofisher -m pfam_hmm.txt -f fasta_arg.txt -o pf00096_default
   $ orthofisher -m pfam_hmm.txt -f fasta_arg.txt -b 0.2 -o pf00096_b0.2

With the default threshold, each of the two fungal proteomes has 1 copy of PF00096. With ``-b 0.2``,
GCF_010094145.1_Didex1_protein.faa has 46 copies and GCA_011032825.1_Masph1_protein.faa has 45.

We provide an additional level of user-flexibility by having a e-value threshold that can be used during HMM-based sequence similarity search. To change the 
e-value threshold from the default value of 1e-3, use the -e parameter.

|

6) Running orthofisher faster
#############################

In this section, I go over some suggestions to make orthofisher run faster.

As of version 1.0.0,
two new arguments have been added to orthofisher. The first is -c/\-\-cpu, which can be use for
multithreading during the HMMsearch. The second is -o/\-\-output_dir, which can be used to specify
the name of the output directory. These arguments enable users to accelerate the HMMsearch and
pseudo-parallelize orthofisher runs. 

To pseudo-parallelize orthofisher runs, users can split up their -f/\-\-fasta input file into
multiple pieces and then run orthofisher using each smaller file in an array of jobs.
When doing so, users can write to different output directories for each input file and then
combine results at the end.

.. |br| raw:: html

   <br />
