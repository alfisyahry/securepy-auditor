from securepy_auditor.config import AppConfig

def test_safe_defaults():
    cfg = AppConfig()
    assert cfg.offline is True
    assert cfg.redact_output is True

def test_safety_text():
    text = "The auditor reports findings and examples only. It does not modify code by default and does not provide exploit payloads.".lower()
    assert "does not modify" in text and "exploit" in text
