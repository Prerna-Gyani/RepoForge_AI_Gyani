from repoforge.scanner import scan_repository

def test_scanner_finds_python_files(tmp_path):
    (tmp_path / 'sample.py').write_text('x=1')
    result = scan_repository(str(tmp_path))
    assert result['python_file_count'] == 1
