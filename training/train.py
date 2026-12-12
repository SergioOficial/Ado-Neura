import argparse
import json
import random
from pathlib import Path

import torch
from tokenizers import ByteLevelBPETokenizer
from transformers import GPT2Config, GPT2LMHeadModel, GPT2TokenizerFast

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "train.txt"
OUT = ROOT / "model" / "output"


def main():
    parser = argparse.ArgumentParser(description="Entrena el primer modelo de IA-Porject desde pesos aleatorios.")
    parser.add_argument("--epochs", type=int, default=12)
    parser.add_argument("--seed", type=int, default=23)
    args = parser.parse_args()
    if args.epochs < 1:
        raise SystemExit("--epochs debe ser mayor que cero")
    if not DATA.exists() or len(DATA.read_text(encoding="utf-8").strip()) < 100:
        raise SystemExit("No hay suficiente texto en data/train.txt")

    random.seed(args.seed)
    torch.manual_seed(args.seed)
    torch.set_num_threads(max(1, min(4, torch.get_num_threads())))
    text = DATA.read_text(encoding="utf-8")
    OUT.mkdir(parents=True, exist_ok=True)
    tokenizer_dir = OUT / "tokenizer"
    tokenizer_dir.mkdir(parents=True, exist_ok=True)

    bpe = ByteLevelBPETokenizer()
    bpe.train_from_iterator([text], vocab_size=512, min_frequency=2,
                            special_tokens=["<|endoftext|>"])
    bpe.save_model(str(tokenizer_dir))
    tokenizer = GPT2TokenizerFast(vocab_file=str(tokenizer_dir / "vocab.json"),
                                  merges_file=str(tokenizer_dir / "merges.txt"),
                                  bos_token="<|endoftext|>", eos_token="<|endoftext|>",
                                  pad_token="<|endoftext|>")
    tokenizer.save_pretrained(tokenizer_dir)

    cfg = json.loads((ROOT / "model" / "config.json").read_text(encoding="utf-8"))
    config = GPT2Config(vocab_size=len(tokenizer), n_positions=cfg["n_positions"],
                        n_ctx=cfg["n_positions"], n_embd=cfg["n_embd"],
                        n_layer=cfg["n_layer"], n_head=cfg["n_head"],
                        bos_token_id=tokenizer.bos_token_id,
                        eos_token_id=tokenizer.eos_token_id,
                        pad_token_id=tokenizer.pad_token_id)
    model = GPT2LMHeadModel(config)
    model.train()
    ids = tokenizer.encode(text, add_special_tokens=False)
    block = cfg["block_size"]
    if len(ids) < 8:
        raise SystemExit("El corpus produjo muy pocos tokens")
    if len(ids) <= block:
        ids = (ids * (block // len(ids) + 1))[:block + 1]
    batches = [ids[i:i + block + 1] for i in range(0, len(ids) - 1, block)]
    batches = [b for b in batches if len(b) >= 8]
    optimizer = torch.optim.AdamW(model.parameters(), lr=3e-4)
    for epoch in range(args.epochs):
        random.shuffle(batches)
        losses = []
        for batch in batches:
            x = torch.tensor([batch[:-1]], dtype=torch.long)
            y = torch.tensor([batch[1:]], dtype=torch.long)
            optimizer.zero_grad(set_to_none=True)
            loss = model(input_ids=x, labels=y).loss
            loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
            optimizer.step()
            losses.append(float(loss.detach()))
        print(f"epoch {epoch + 1}/{args.epochs} - loss: {sum(losses) / max(1, len(losses)):.4f}")
    model.eval()
    model.save_pretrained(OUT)
    tokenizer.save_pretrained(OUT)
    (OUT / "training-info.json").write_text(json.dumps({
        "project": "IA-Porject", "training": "from_scratch", "seed": args.seed,
        "epochs": args.epochs, "examples_file": "data/train.txt",
        "architecture": cfg["architecture"], "parameters": sum(p.numel() for p in model.parameters())
    }, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Modelo guardado en: {OUT}")


if __name__ == "__main__":
    main()
