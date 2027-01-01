from types import SimpleNamespace

from orthofisher import helper
from orthofisher.helper import (
    conduct_hmm_search,
    determine_search_tool,
    get_hmm_alphabet,
    parse_nhmmer_tblout,
)


def test_get_hmm_alphabet_reads_dna_hmm():
    hmm = "tests/samples/bena.fa.mafft.hmm"
    assert get_hmm_alphabet(hmm) == "DNA"


def test_determine_search_tool_auto_uses_nhmmer_for_dna_hmm():
    hmm = "tests/samples/bena.fa.mafft.hmm"
    assert determine_search_tool("auto", hmm) == "nhmmer"


def test_determine_search_tool_forced_protein_uses_hmmsearch():
    hmm = "tests/samples/bena.fa.mafft.hmm"
    assert determine_search_tool("protein", hmm) == "hmmsearch"


def test_determine_search_tool_forced_nucleotide_uses_nhmmer():
    hmm = "tests/samples/1001705at2759.hmm"
    assert determine_search_tool("nucleotide", hmm) == "nhmmer"


def test_parse_nhmmer_tblout_extracts_hits(tmp_path):
    tbl_path = tmp_path / "nhmmer.tbl"
    tbl_path.write_text(
        "# target name accession query name accession hmmfrom hmmto alifrom alito envfrom envto sqlen strand E-value score bias description of target\n"
        "targetA - modelA - 1 10 5 20 5 20 100 + 1e-20 75.5 0.0 desc\n"
        "targetB - modelA - 1 10 7 21 7 21 100 - 2e-05 40.1 0.1 desc\n"
    )

    hits = parse_nhmmer_tblout(str(tbl_path))
    assert len(hits) == 2
    assert hits[0].id == "targetA"
    assert hits[0]._id == "targetA"
    assert hits[0].evalue == 1e-20
    assert hits[0].bitscore == 75.5


def test_shared_targets_read_proteome_once_with_same_results(tmp_path, monkeypatch):
    fasta = "tests/samples/small_set.faa"
    hmms = ["tests/samples/1001705at2759.hmm", "tests/samples/42at3041.hmm"]
    opened = []
    sequence_file = helper.easel.SequenceFile

    def counted(*args, **kwargs):
        opened.append(args[0])
        return sequence_file(*args, **kwargs)

    # PyHMMER needs the real class, so replace only the name in this module.
    monkeypatch.setattr(helper, "easel", SimpleNamespace(SequenceFile=counted))

    def search(name, cpu, **kwargs):
        tables = []
        for index, hmm in enumerate(hmms * 2):
            table = tmp_path / f"{name}{index}.tbl"
            conduct_hmm_search(str(table), hmm, fasta, 10.0, cpu, **kwargs)
            tables.append(table.read_text())
        return tables

    separate = search("separate", 2)
    assert len(opened) == 4
    opened.clear()
    assert search("shared", 2, loaded_targets={}) == separate
    assert opened == [fasta]
    opened.clear()
    # One worker streams the file, so that it is never held in memory.
    search("streamed", 1, loaded_targets={})
    assert len(opened) == 4
