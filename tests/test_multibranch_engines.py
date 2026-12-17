import sys
from pathlib import Path
from jinja2 import Environment, FileSystemLoader

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from digital_notes import DocumentMetadata
from digital_notes.academic_diagram_engine import render_diagram_from_spec
from digital_notes.content_structurer import structure_markdown_to_document
from digital_notes.numerical_solver_engine import parse_numerical_block, render_numerical_html
from digital_notes.syllabus_pyq_verifier import verify_notes_against_syllabus_and_pyqs
from digital_notes.table_generator import render_kmap_html, render_survey_table_html


def test_all_branch_diagrams_render_svg():
    specs = [
        {"type": "cycle", "title": "Water Cycle", "stages": ["Evaporation", "Transpiration", "Condensation", "Precipitation", "Infiltration", "Collection"]},
        {"type": "waveform", "mode": "3phase", "title": "3-Phase AC"},
        {"type": "waveform", "mode": "digital", "title": "D Flip-Flop Timing"},
        {"type": "pv_ts_cycle", "cycle": "otto", "title": "Otto Cycle"},
        {"type": "sfd_bmd", "length": 6, "load": 10, "load_type": "point"},
        {"type": "stress_strain", "title": "Mild Steel"},
        {"type": "soil_phase", "title": "3-Phase Soil"},
        {"type": "rcc_section", "title": "RCC Beam"},
        {"type": "register_bits", "title": "TMOD Register"},
        {"type": "er_diagram", "entity1": "Student", "entity2": "Course", "relationship": "Enrolls"},
        {"type": "uml_class", "classes": [{"name": "Node", "attrs": ["- data"], "methods": ["+ next()"]}]},
        {"type": "neural_network", "layers": [2, 3, 1]},
        {"type": "packet_header", "fields": ["Ver", "IHL", "TOS", "Len"]},
        {"type": "cpm_pert", "nodes": ["1", "2", "3"]},
        {"type": "pfd", "units": ["Mixer", "Reactor", "Separator"]},
        {"type": "optics_ray", "title": "Convex Lens"},
        {"type": "logic_gate", "gate": "NAND"},
        {"type": "circuit", "title": "Series RLC"},
    ]
    for sp in specs:
        svg = render_diagram_from_spec(sp, theme="academy-publication")
        assert "<svg" in svg, f"Failed for {sp['type']}"


def test_numerical_kmap_and_survey():
    env = Environment(loader=FileSystemLoader(str(ROOT / "templates")), autoescape=False)
    spec = parse_numerical_block("title: Ohm's Law\ngiven: V = 12 V; R = 4 ohm\nto_find: Current I\nformula: I = V / R\nsubstitution: I = 12 / 4\nresult: 3\nunits: A")
    html_num = render_numerical_html(env, spec)
    assert "numerical-box" in html_num and "3" in html_num

    kmap_html = render_kmap_html({"variables": "AB\\CD", "row_labels": ["00", "01", "11", "10"], "col_labels": ["00", "01", "11", "10"], "grid": [["1", "0", "0", "1"], ["0", "1", "1", "0"], ["0", "0", "0", "0"], ["1", "0", "0", "1"]]})
    assert "kmap-table" in kmap_html and "kmap-one" in kmap_html

    surv_html = render_survey_table_html(env, {"headers": ["Station", "BS", "FS", "RL"], "rows": [["A", "1.500", "-", "100.000"]], "arithmetic_check": "Sum(BS) - Sum(FS) = Last RL - First RL"})
    assert "survey-check" in surv_html


def test_syllabus_and_pyq_verifier():
    md = "## Unit 1\n### Q1. [4 Marks] [PYQ S-23] Explain the Water Cycle.\nEvaporation, transpiration, condensation, precipitation, infiltration, and collection form the water cycle."
    doc = structure_markdown_to_document(md, DocumentMetadata(subject_name="Environmental Studies"))
    syl = "## Unit 1\n- Water Cycle and its stages"
    pyqs = "- Q1. [4 Marks] [S-23] Explain the Water Cycle."
    res = verify_notes_against_syllabus_and_pyqs(doc, syllabus_text=syl, pyq_text=pyqs)
    assert res["syllabus_coverage"]["covered_count"] == 1
    assert res["pyq_coverage"]["covered_count"] == 1
    assert res["warnings"] == []


def test_content_depth_engine():
    from digital_notes.content_depth_engine import audit_content_depth_and_weightage, get_weightage_tier

    t1 = get_weightage_tier(10)
    t2 = get_weightage_tier(14)
    t3 = get_weightage_tier(22)
    assert t1["min_words"] < t2["min_words"] < t3["min_words"]

    short_doc = structure_markdown_to_document("## Unit\nShort text.", DocumentMetadata(subject_name="Test", unit_marks=14))
    res = audit_content_depth_and_weightage(short_doc, unit_marks=14)
    assert res["passed"] is False
    assert len(res["warnings"]) >= 3


def test_msbte_compliance_auditor():
    from digital_notes.msbte_compliance_auditor import run_msbte_compliance_audit

    doc = structure_markdown_to_document("## 1.1 Topic\nShort text.", DocumentMetadata(subject_name="Test", unit_marks=8))
    res = run_msbte_compliance_audit(
        doc=doc,
        engine_audits={"content_depth": {"passed": False, "warnings": ["Too short"]}, "msbte_qa": []},
        highlight_ratio=0.0,
        pdf_errors=[],
    )
    assert "overall_score" in res and "grade" in res
    assert res["compliant"] is False
