from os import path
from setuptools import setup

from orthofisher.version import __version__

here = path.abspath(path.dirname(__file__))

with open(path.join(here, "README.md"), encoding="utf-8") as f:
    long_description = f.read()

CLASSIFIERS = [
    'Operating System :: OS Independent',
    'Intended Audience :: Science/Research',
    'Programming Language :: Python',
    'Programming Language :: Python :: 3.12',
    'Programming Language :: Python :: 3.13',
    'Programming Language :: Python :: 3.14',
    'Programming Language :: Python :: 3.15',
    'Topic :: Scientific/Engineering',
]

REQUIRES = ["biopython>=1.82", "numpy>=1.24.0", "pyhmmer>=0.12.3", "tqdm>=4.66.3"]

setup(
    name="orthofisher",
    description="orthofisher is a command-line tool for identifying single-copy orthologs and estimating gene family copy number across proteomes.",
    keywords=["orthology", "phylogenomics", "gene identification", "gene copy number"],
    project_urls={
        "Documentation": "https://jlsteenwyk.com/orthofisher/",
        "Issues": "https://github.com/JLSteenwyk/orthofisher/issues",
        "Publication": "https://doi.org/10.1093/g3journal/jkab250",
    },
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="Jacob L. Steenwyk",
    author_email="jlsteenwyk@gmail.com",
    url="https://github.com/JLSteenwyk/orthofisher.git",
    packages=["orthofisher"],
    classifiers=CLASSIFIERS,
    entry_points={"console_scripts": ["orthofisher = orthofisher.orthofisher:main"]},
    version=__version__,
    include_package_data=True,
    install_requires=REQUIRES,
    python_requires=">=3.12",
)

## push new version to pypi
# rm -rf dist
# python3 setup.py sdist bdist_wheel --universal
# twine upload dist/* -r pypi
