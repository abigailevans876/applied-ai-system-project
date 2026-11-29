from src.evaluate import run_evaluation


def test_evaluation_suite_passes(capsys):
    assert run_evaluation() == 0
    assert "Evaluation: 6/6 checks passed" in capsys.readouterr().out
