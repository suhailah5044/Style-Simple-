# Jana SFX lembut: soft_chime, soft_bell, soft_whoosh (mono 44.1kHz)
import numpy as np, wave, os
SR = 44100
os.makedirs("sfx", exist_ok=True)

def save(name, x, peak=0.5):
    x = x / (np.abs(x).max() + 1e-9) * peak
    with wave.open(f"sfx/{name}.wav", "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x * 32767).astype(np.int16).tobytes())

def room(x, delays=(0.031, 0.047, 0.067), fb=0.35):
    y = np.concatenate([x, np.zeros(int(SR * 0.6))])
    for d in delays:
        n = int(SR * d)
        for k in range(1, 6):
            s = n * k
            m = min(len(x), len(y) - s)
            y[s:s + m] += x[:m] * (fb ** k) * 0.5
    return y

def tone(freqs, amps, dur, decay, attack=0.008):
    t = np.arange(int(SR * dur)) / SR
    env = np.minimum(t / attack, 1) * np.exp(-t / decay)
    return sum(a * np.sin(2 * np.pi * f * t) for f, a in zip(freqs, amps)) * env

def lowpass(x, cutoff):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    X *= 1 / (1 + (f / cutoff) ** 4)
    return np.fft.irfft(X, len(x))

# chime kecil, lembut (kata kunci)
save("soft_chime", lowpass(room(tone([1760, 2640, 3520], [1, .35, .12], 1.4, .35)), 5000), .45)
# bell rendah, panjang (hook)
save("soft_bell", lowpass(room(tone([1046.5, 1568, 2093], [1, .45, .2], 2.2, .7, .015)), 4000), .45)
# angin perlahan (cut tanpa teks)
n = int(SR * .8); t = np.arange(n) / SR
noise = np.random.default_rng(7).standard_normal(n)
X = np.fft.rfft(noise); f = np.fft.rfftfreq(n, 1 / SR)
X *= np.exp(-((np.log(f + 1) - np.log(900)) ** 2) / 1.2)
wh = np.fft.irfft(X, n) * np.sin(np.pi * t / t[-1]) ** 2
save("soft_whoosh", wh, .4)
print("ok")
