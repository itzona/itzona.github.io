# Коледна мелодия за „Анимирана коледна картичка“ (7. клас): припевът на „Jingle Bells“ (Дж. Пиърпонт, 1857 –
# обществено достояние), изсвирен наново тук – звънчета, бас и шейнени звънчета се синтезират с numpy, ffmpeg прави .mp3.
# Не се използва чужд запис. Мелодията се върти в кръг, затова краят преминава гладко в началото.
import numpy as np, subprocess, os, tempfile, wave

SR = 44100
BPM = 140
B = 60 / BPM  # една четвъртина в секунди
N = {"C4": 261.63, "D4": 293.66, "E4": 329.63, "F4": 349.23, "G4": 392.0, "A4": 440.0, "B4": 493.88,
     "C5": 523.25, "D5": 587.33, "E5": 659.25, "F5": 698.46, "G5": 783.99,
     "C3": 130.81, "D3": 146.83, "E3": 164.81, "F3": 174.61, "G3": 196.0, "A3": 220.0, "B3": 246.94, "G2": 98.0}
L1 = [("E5", 1), ("E5", 1), ("E5", 2), ("E5", 1), ("E5", 1), ("E5", 2), ("E5", 1), ("G5", 1), ("C5", 1.5), ("D5", .5), ("E5", 4)]
L2 = [("F5", 1), ("F5", 1), ("F5", 1.5), ("F5", .5), ("F5", 1), ("E5", 1), ("E5", 1), ("E5", .5), ("E5", .5), ("E5", 1), ("D5", 1), ("D5", 1), ("E5", 1), ("D5", 2), ("G5", 2)]
L4 = [("F5", 1), ("F5", 1), ("F5", 1.5), ("F5", .5), ("F5", 1), ("E5", 1), ("E5", 1), ("E5", .5), ("E5", .5), ("G5", 1), ("G5", 1), ("F5", 1), ("D5", 1), ("C5", 4)]
MEL = L1 + L2 + L1 + L4
# акорд за всеки такт (бас: основен тон на 1. и 3. време, акорд – на 2. и 4.)
CH = ["C", "C", "C", "C", "F", "C", "D", "G", "C", "C", "C", "C", "F", "C", "G", "C"]
CHORD = {"C": ["C3", "E4", "G4"], "F": ["F3", "A4", "C5"], "G": ["G2", "B4", "D5"], "D": ["D3", "A4", "C5"]}


def bell(f, dur, amp):
    t = np.arange(int(SR * dur)) / SR
    env = np.exp(-t * 3.2) * np.minimum(1, t / .004)
    s = np.sin(2 * np.pi * f * t) + .45 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 3) + .22 * np.sin(2 * np.pi * 3.01 * f * t) * np.exp(-t * 6) + .1 * np.sin(2 * np.pi * 4.2 * f * t) * np.exp(-t * 9)
    return amp * env * s


def soft(f, dur, amp):
    t = np.arange(int(SR * dur)) / SR
    env = np.minimum(1, t / .01) * np.exp(-t * 2.2)
    return amp * env * (np.sin(2 * np.pi * f * t) + .3 * np.sin(2 * np.pi * 2 * f * t))


def jingle(dur, amp, rng):
    t = np.arange(int(SR * dur)) / SR
    n = rng.standard_normal(len(t))
    n = np.diff(n, prepend=0)  # по-светъл шум – звук на звънчета
    return amp * n * np.exp(-t * 28)


def make(path):
    total = sum(d for _, d in MEL) * B
    out = np.zeros(int(SR * (total + 2)))
    rng = np.random.default_rng(2026)
    def add(sig, at):
        i = int(at * SR); j = min(len(out), i + len(sig)); out[i:j] += sig[:j - i]
    t = 0
    for nt, d in MEL:
        add(bell(N[nt], max(d * B, .9) + .6, .32), t); t += d * B
    for k, ch in enumerate(CH):
        c = CHORD[ch]; t0 = k * 4 * B
        for b in (0, 2): add(soft(N[c[0]], 2 * B, .22), t0 + b * B)
        for b in (1, 3):
            for nt in c[1:]: add(soft(N[nt] / 2, B, .07), t0 + b * B)
        for b in range(8): add(jingle(.18, .05 if b % 2 else .08, rng), t0 + b * B / 2)
    # кръг: отзвукът след края се добавя в началото, за да няма прекъсване при повторение
    n = int(total * SR); tail = out[n:].copy(); out = out[:n]; out[:len(tail)] += tail
    out = out / np.max(np.abs(out)) * .85
    fade = int(.02 * SR); out[:fade] *= np.linspace(0, 1, fade) ** .5
    pcm = (out * 32767).astype("<i2")
    with tempfile.TemporaryDirectory() as d:
        w = os.path.join(d, "m.wav")
        with wave.open(w, "wb") as f:
            f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes(pcm.tobytes())
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", w, "-codec:a", "libmp3lame", "-b:a", "96k", "-map_metadata", "-1",
                        "-metadata", "title=Jingle Bells (припев) – коледна мелодия за урока", path], check=True)
    return total


if __name__ == "__main__":
    print(make("/tmp/m.mp3"))
