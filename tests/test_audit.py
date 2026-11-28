from finforensic_audit_trail.audit import analyze

def test_chain_links():
    chain = analyze([{"action": "open"}, {"action": "close"}])["chain"]
    assert chain[1]["previous"] == chain[0]["hash"]

def test_head_is_last_hash():
    result = analyze([{"action": "open"}])
    assert result["head"] == result["chain"][0]["hash"]
