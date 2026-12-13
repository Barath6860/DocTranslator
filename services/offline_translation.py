"""Run the packaged English and Spanish Argos models with CTranslate2."""

import os
import re
from functools import lru_cache
from pathlib import Path


@lru_cache(maxsize=2)
def load_model(pair):
    import ctranslate2
    import sentencepiece

    model_dir = Path(os.environ["OFFLINE_TRANSLATION_MODELS"], pair)
    tokenizer = sentencepiece.SentencePieceProcessor(model_file=str(model_dir / "sentencepiece.model"))
    translator = ctranslate2.Translator(str(model_dir / "model"), compute_type="int8", intra_threads=1)
    return tokenizer, translator


def translate_offline(text, direction):
    pair = "en_es" if direction in ("eng-spa", "en-es") else "es_en"
    tokenizer, translator = load_model(pair)
    # Translate the prose around masking tokens so the model cannot rewrite them.
    parts = re.split(r"(\[[A-Z_0-9]+\]|(?<=[.!?])\s+)", text)
    for index in range(0, len(parts), 2):
        part = parts[index]
        sentence = part.strip()
        if not sentence:
            continue
        tokens = tokenizer.encode(sentence, out_type=str)
        segments = [tokens[start:start + 200] for start in range(0, len(tokens), 200)]
        translations = translator.translate_batch(segments, beam_size=3, replace_unknowns=True)
        translated = " ".join(tokenizer.decode(result.hypotheses[0]) for result in translations)
        parts[index] = part[:len(part) - len(part.lstrip())] + translated + part[len(part.rstrip()):]
    return "".join(parts)


def install_models():
    import shutil
    import tempfile
    from urllib.request import urlopen
    from zipfile import ZipFile

    root = Path(os.environ["OFFLINE_TRANSLATION_MODELS"])
    for pair in ("en_es", "es_en"):
        with tempfile.TemporaryDirectory() as temporary:
            archive = Path(temporary, "model.zip")
            url = f"https://data.argosopentech.com/argospm/v1/translate-{pair}-1_0.argosmodel"
            with urlopen(url, timeout=60) as source, archive.open("wb") as output:
                shutil.copyfileobj(source, output)
            with ZipFile(archive) as package:
                files = package.namelist()
                tokenizer = next(entry for entry in files if entry.endswith("/sentencepiece.model"))
                prefix = tokenizer.removesuffix("sentencepiece.model")
                model_files = (
                    entry for entry in files
                    if entry.startswith(f"{prefix}model/") and not entry.endswith("/")
                )
                for entry in (tokenizer, *model_files):
                    relative_path = Path(entry.removeprefix(prefix))
                    if relative_path.is_absolute() or ".." in relative_path.parts:
                        raise ValueError(f"Unexpected model archive entry: {entry}")
                    destination = root / pair / relative_path
                    destination.parent.mkdir(parents=True, exist_ok=True)
                    with package.open(entry) as source, destination.open("wb") as output:
                        shutil.copyfileobj(source, output)


if __name__ == "__main__":
    install_models()
