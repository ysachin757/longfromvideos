#!/usr/bin/env python3
"""
Kokoro TTS wrapper for the longfromvideos pipeline.
Usage: python kokoro_tts.py <voice> <output_wav> <input_txt>
  <voice>      Kokoro voice id, e.g. hm_omega (Hindi male) or hm_psi
  <output_wav> Where to write the WAV audio
  <input_txt>  Path to a UTF-8 text file with the narration
Prints WAV duration in seconds to stdout on success.
"""
import os, sys, warnings
os.environ.setdefault("HF_HUB_DISABLE_SYMLINKS_WARNING", "1")
warnings.filterwarnings("ignore")

import numpy as np
import soundfile as sf
from kokoro import KPipeline

SAMPLE_RATE = 24000

def main():
    if len(sys.argv) != 4:
        print("Usage: kokoro_tts.py <voice> <output_wav> <input_txt>", file=sys.stderr)
        sys.exit(1)

    voice = sys.argv[1]
    output_wav = sys.argv[2]
    input_txt = sys.argv[3]

    with open(input_txt, "r", encoding="utf-8") as f:
        text = f.read().strip()

    if not text:
        print("Error: narration text is empty", file=sys.stderr)
        sys.exit(1)

    # Infer lang_code from voice prefix
    # hf_*/hm_* = Hindi-accented English, af_*/am_* = American English, bf_*/bm_* = British English
    if voice.startswith(("hf_", "hm_")):
        lang_code = "h"
    elif voice.startswith(("bf_", "bm_")):
        lang_code = "b"
    else:
        lang_code = "a"

    pipeline = KPipeline(lang_code=lang_code, repo_id="hexgrad/Kokoro-82M")
    generator = pipeline(text, voice=voice, speed=0.95)

    segments = []
    for _, _, audio in generator:
        segments.append(audio)

    if not segments:
        print("Error: Kokoro produced no audio segments", file=sys.stderr)
        sys.exit(1)

    combined = np.concatenate(segments)
    sf.write(output_wav, combined, SAMPLE_RATE)

    duration = len(combined) / SAMPLE_RATE
    print(f"{duration:.4f}")

if __name__ == "__main__":
    main()
