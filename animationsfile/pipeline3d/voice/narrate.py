"""Narrate text in the bundled narrator voice (ZipVoice zero-shot clone via sherpa-onnx, CPU).

Usage:
  python narrate.py --models <dir> --text "Line to speak." --out line.wav [--speed 1.05] [--steps 16]
  python narrate.py --models <dir> --script script.txt --out voice.wav   # one line per phrase

<dir> must contain (all from sherpa-onnx GitHub releases, see SKILL.md section 8):
  sherpa-onnx-zipvoice-distill-int8-zh-en-emilia/  (encoder.int8.onnx, decoder.int8.onnx, tokens.txt, lexicon.txt, espeak-ng-data/)
  vocos_24khz.onnx
  lexicon-en-us.txt
Prompt audio + exact prompt text come from ../assets/voice/ next to this script.
"""
import argparse, os, wave
import numpy as np
import sherpa_onnx

HERE = os.path.dirname(os.path.abspath(__file__))
VOICE = os.path.join(HERE, '..', 'assets', 'voice')


def read_wav(p):
    with wave.open(p) as w:
        sr = w.getframerate()
        a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    return a, sr


def write_wav(p, a, sr):
    with wave.open(p, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((np.clip(a, -1, 1) * 32767).astype(np.int16).tobytes())


def plain_lexicon(models):
    # lexicon-en-us.txt ships as 'word || phones'; this sherpa-onnx build needs 'word phones'
    src, dst = os.path.join(models, 'lexicon-en-us.txt'), os.path.join(models, 'lexicon-en-us-plain.txt')
    if not os.path.exists(dst):
        with open(dst, 'w', encoding='utf8') as o:
            for l in open(src, encoding='utf8'):
                if l.startswith('#') or '||' not in l: continue
                w, ph = (x.strip() for x in l.split('||', 1))
                if w and ph and ' ' not in w: o.write(f'{w} {ph}\n')
    return dst


def make_tts(models):
    zv = os.path.join(models, 'sherpa-onnx-zipvoice-distill-int8-zh-en-emilia')
    fp = os.path.join(models, 'sherpa-onnx-zipvoice-distill-zh-en-emilia')
    # fp32 weights from the older package sound much less robotic than int8; fall back to int8
    enc = f'{fp}/text_encoder.onnx' if os.path.exists(f'{fp}/text_encoder.onnx') else f'{zv}/encoder.int8.onnx'
    dec = f'{fp}/fm_decoder.onnx' if os.path.exists(f'{fp}/fm_decoder.onnx') else f'{zv}/decoder.int8.onnx'
    cfg = sherpa_onnx.OfflineTtsConfig(
        model=sherpa_onnx.OfflineTtsModelConfig(
            zipvoice=sherpa_onnx.OfflineTtsZipvoiceModelConfig(
                tokens=f'{zv}/tokens.txt', encoder=enc, decoder=dec,
                vocoder=os.path.join(models, 'vocos_24khz.onnx'), data_dir=f'{zv}/espeak-ng-data',
                # English lexicon is REQUIRED, otherwise English comes out as gibberish
                lexicon=f'{zv}/lexicon.txt,' + plain_lexicon(models)),
            num_threads=max(1, os.cpu_count() or 1)),
        max_num_sentences=1)
    return sherpa_onnx.OfflineTts(cfg)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--models', required=True)
    ap.add_argument('--text')
    ap.add_argument('--script')
    ap.add_argument('--out', required=True)
    ap.add_argument('--speed', type=float, default=1.0)
    ap.add_argument('--steps', type=int, default=16)
    ap.add_argument('--gap', type=float, default=0.12, help='seconds of silence between script lines')
    a = ap.parse_args()
    prompt, psr = read_wav(os.path.join(VOICE, 'narrator_prompt.wav'))
    ptext = open(os.path.join(VOICE, 'narrator_prompt.txt')).read().strip()
    tts = make_tts(a.models)
    lines = [a.text] if a.text else [l.strip() for l in open(a.script) if l.strip()]
    parts, sr = [], 24000
    for i, line in enumerate(lines):
        g = tts.generate(line, ptext, prompt.tolist(), psr, speed=a.speed, num_steps=a.steps)
        sr = g.sample_rate
        y = np.asarray(g.samples, np.float32)
        y = y / (np.sqrt((y ** 2).mean()) + 1e-9) * 0.08  # RMS-match phrases
        parts += [y, np.zeros(int(a.gap * sr), np.float32)]
        print(f'[{i+1}/{len(lines)}] {len(y)/sr:.2f}s  {line[:60]}')
    write_wav(a.out, np.concatenate(parts[:-1]), sr)
    print('wrote', a.out)


if __name__ == '__main__':
    main()
