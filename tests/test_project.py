from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]


def test_training_corpus_has_many_spanish_dialogue_examples():
    corpus = (ROOT / "data" / "train.txt").read_text(encoding="utf-8")
    assert len(corpus) > 5000
    assert corpus.count("Usuario:") >= 50
    assert corpus.count("Asistente:") == corpus.count("Usuario:")
    assert "<|endoftext|>" in corpus


def test_training_examples_are_not_exact_duplicates():
    corpus = (ROOT / "data" / "train.txt").read_text(encoding="utf-8")
    examples = [part.strip() for part in corpus.split("<|endoftext|>") if part.strip()]
    assert len(examples) >= 50
    assert len(examples) == len(set(examples))
    assert all("Usuario:" in item and "Asistente:" in item for item in examples)


def test_model_config_is_small_and_valid():
    cfg = json.loads((ROOT / "model" / "config.json").read_text(encoding="utf-8"))
    assert cfg["n_layer"] >= 1
    assert cfg["n_embd"] % cfg["n_head"] == 0
    assert cfg["n_positions"] >= cfg["block_size"]
