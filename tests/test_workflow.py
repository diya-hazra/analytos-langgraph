import json
from pathlib import Path
from langgraph_builder import load_workflow, run_workflow

def test_example_workflow_runs():
    wf = load_workflow("examples/workflow.example.json")
    ctx = run_workflow(wf)
    assert "prospect_search" in ctx
    assert "scoring" in ctx
