import argparse
from pathlib import Path
import torch
from transformers import GPT2LMHeadModel, GPT2TokenizerFast

MODEL_DIR = Path(__file__).resolve().parents[1] / "model" / "output"


def generate(prompt: str, max_new_tokens: int = 60) -> str:
    if not (MODEL_DIR / "config.json").exists():
        raise FileNotFoundError("Modelo no entrenado. Ejecuta: python training/train.py")
    tokenizer = GPT2TokenizerFast.from_pretrained(MODEL_DIR)
    model = GPT2LMHeadModel.from_pretrained(MODEL_DIR)
    model.eval()
    inputs = tokenizer(prompt, return_tensors="pt", truncation=True, max_length=120)
    with torch.no_grad():
        output = model.generate(**inputs, max_new_tokens=max_new_tokens,
                                do_sample=True, temperature=0.8, top_k=40,
                                pad_token_id=tokenizer.eos_token_id)
    return tokenizer.decode(output[0][inputs["input_ids"].shape[1]:], skip_special_tokens=True).strip()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--prompt", required=True)
    parser.add_argument("--max-new-tokens", type=int, default=60)
    args = parser.parse_args()
    print(generate(args.prompt, args.max_new_tokens))
