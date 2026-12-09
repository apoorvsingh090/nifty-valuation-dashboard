"""Cache-loader tolerance: one bad CSV must never kill the dashboard."""
import data_loader


def _write(tmp_path, name, text):
    (tmp_path / name).write_text(text)


def test_load_pe_missing_file_returns_none(tmp_path, monkeypatch):
    monkeypatch.setattr(data_loader, "PE_DIR", str(tmp_path))
    assert data_loader.load_pe("nope") is None


def test_load_pe_malformed_csv_returns_none(tmp_path, monkeypatch):
    monkeypatch.setattr(data_loader, "PE_DIR", str(tmp_path))
    _write(tmp_path, "bad.csv", "not,a,valid\n1,2,3\n")
    _write(tmp_path, "bad2.csv", "Month,PE\nnot-a-date,20\n")
    assert data_loader.load_pe("bad") is None
    assert data_loader.load_pe("bad2") is None


def test_load_all_pe_skips_bad_keeps_good(tmp_path, monkeypatch):
    monkeypatch.setattr(data_loader, "PE_DIR", str(tmp_path))
    _write(tmp_path, "good.csv", "Month,PE,PB,DividendYield\n2024-01-01,20,2.5,1.2\n2024-02-01,21,2.6,1.1\n")
    _write(tmp_path, "bad.csv", "junk")
    out = data_loader.load_all_pe()
    assert list(out) == ["good"]
    assert out["good"].iloc[0]["PE"] == 20
