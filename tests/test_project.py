from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]


def test_training_corpus_exists_and_is_spanish():
    corpus = (ROOT / "data" / "train.txt").read_text(encoding="utf-8")
    assert len(corpus) > 500
    assert "Usuario:" in corpus and "Asistente:" in corpus


def test_model_config_is_small_and_valid():
    cfg = json.loads((ROOT / "model" / "config.json").read_text(encoding="utf-8"))
    assert cfg["n_layer"] >= 1
    assert cfg["n_embd"] % cfg["n_head"] == 0
    assert cfg["n_positions"] >= cfg["block_size"]
