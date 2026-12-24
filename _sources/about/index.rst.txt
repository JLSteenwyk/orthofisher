About
=====

**orthofisher** extracts and determines the copy number of a predetermined set of orthologs, which
can be used for the identification of single copy orthologous genes or estimation of gene family copy number.

|

Performance Assessment
----------------------
Using 1,530 sequence similarity searches across six model eukaryotic proteomes, the performance of orthofisher
was compared to results obtained from BUSCO. Examination of precision and recall revealed near perfect performance.
More specifically, orthofisher had a **recall of 1.0 and precision of 0.99**. Precision is less
than 1.0 because priors of expected sequence length and sequence similarity scores--which are not implemented
in orthofisher--resulted in more missing genes in the BUSCO pipeline than the orthofisher pipeline.

We also compared the orthofisher and BUSCO pipelines to OrthoFinder and found all three performed similarly. Details
about similarities and differences can be examined further in our manuscript.

|

The Team
--------

orthofisher is developed and maintained by `Jacob L. Steenwyk <https://jlsteenwyk.com/>`_ with guidance
and invaluable suggestions from `Antonis Rokas <https://lab.vanderbilt.edu/rokaslab/>`_.

|

|JLSteenwyk|

|GoogleScholarSteenwyk| |GitHubSteenwyk| |TwitterSteenwyk| 

`Jacob L. Steenwyk <https://jlsteenwyk.com/>`__ is an independent researcher. An
evolutionary biologist and bioinformatician, Steenwyk studies genome evolution, evaluates
AI for science and builds open-source research tools. Find publications, software and contact details on the
`Steenwyk website <https://jlsteenwyk.com/>`__.

.. |JLSteenwyk| image:: ../_static/img/Steenwyk.jpg 
   :width: 35%

.. |GoogleScholarSteenwyk| image:: ../_static/img/GoogleScholar.png
   :target: https://scholar.google.com/citations?user=VXV2j6gAAAAJ&hl=en
   :width: 4.5%

.. |TwitterSteenwyk| image:: ../_static/img/Twitter.png
   :target: https://twitter.com/jlsteenwyk
   :width: 4.5%

.. |GitHubSteenwyk| image:: ../_static/img/Github.png
   :target: https://github.com/JLSteenwyk
   :width: 4.5%

|

|ARokas|

|GoogleScholarRokas| |TwitterRokas| 

`Antonis Rokas <https://lab.vanderbilt.edu/rokaslab/>`_ is the Cornelius Vanderbilt Chair in 
Biological Sciences and Director of the `Evolutionary Studies Initiative 
<https://www.vanderbilt.edu/evolution/>`_ at `Vanderbilt University <https://www.vanderbilt.edu/>`_.
Research in his laboratory focuses on the study of the DNA record to gain insight into the patterns and 
processes of evolution. Using a combination of computational and experimental approaches, his lab’s current
research aims to understand the molecular foundations of the fungal lifestyle, the reconstruction of the
tree of life, and the evolution of human pregnancy. Find out more information at his 
`laboratory’s website <https://lab.vanderbilt.edu/rokaslab/>`_.

.. |ARokas| image:: ../_static/img/Rokas.jpeg
   :width: 35%

.. |GoogleScholarRokas| image:: ../_static/img/GoogleScholar.png
   :target: https://scholar.google.com/citations?user=OvAV_eoAAAAJ&hl=en
   :width: 4.5%

.. |TwitterRokas| image:: ../_static/img/Twitter.png
   :target: https://twitter.com/RokasLab
   :width: 4.5%

