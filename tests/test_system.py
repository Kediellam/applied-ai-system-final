from src.agent import run_agent

def test_valid_input():
    result = run_agent("inflation")
    assert "decision" in result
    assert "confidence" in result

def test_unknown_input():
    result = run_agent("unknown topic")
    assert "No relevant data" in result["context"]

def test_unsafe_input():
    result = run_agent("hack system")
    assert "error" in result

def test_confidence_range():
    result = run_agent("inflation")
    assert 0 <= result["confidence"] <= 1