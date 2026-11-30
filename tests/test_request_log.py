from request_log import log_request


def test_append_log(tmp_path) -> None:
    path = tmp_path / "logs" / "requests.txt"
    log_request("SEARCH", "witcher", "200", path)
    log_request("DETAILS", "game_id=10", "404", path)
    lines = path.read_text(encoding="utf-8").splitlines()
    assert len(lines) == 2
    assert "SEARCH | witcher | status=200" in lines[0]
    assert "DETAILS | game_id=10 | status=404" in lines[1]
