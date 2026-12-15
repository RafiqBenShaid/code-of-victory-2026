"""An original 16-beat miniature for the 16 flowers.

The flute, paired plucked strings, low resonances and drum are all
oscillators and filtered noise. No recordings or sound fonts are read.
"""
from math import pi, tau
import wave
import numpy as np

RATE = 32_000
BEATS = 16
BEAT = 0.75
DURATION = int(BEAT * BEATS)
LENGTH = DURATION * RATE


def pitch(note):
    """D is home. Intervals are written in semitones above D4."""
    return 440 * 2 ** ((note - 7) / 12)


def clock(seconds):
    return np.arange(round(seconds * RATE)) / RATE


def ease(x):
    x = np.clip(x, 0, 1)
    return x * x * (3 - 2 * x)


def noise(rng, t, centre, spread):
    """Soft air around a band of frequencies, tapered in the note envelope."""
    f = np.fft.rfftfreq(len(t), 1 / RATE)
    band = np.exp(-((f - centre) / spread) ** 2)
    y = np.fft.irfft(band * np.exp(1j * rng.uniform(0, tau, len(f))), n=len(t))
    return y / np.std(y)


def flute(rng, phrase):
    """One continuous breath with a slight scoop into each long note."""
    start = phrase[0][0]
    stop = phrase[-1][0]
    t = clock((stop - start) * BEAT)
    notes = np.full_like(t, phrase[0][1] - 0.56)
    articulation = np.ones_like(t)
    previous = notes[0]
    for beat, n, glide in phrase[:-1]:
        local = t - (beat - start) * BEAT
        notes += (n - previous) * ease((local + glide * 0.38) / glide)
        articulation -= 0.18 * np.exp(-((local + 0.017) / 0.026)**2)
        previous = n
    tremolo = np.sin(tau * (4.8 * t + 0.09 * np.sin(5.1 * t)))
    vibrato = 0.07 * tremolo * ease(t / 0.52) + 0.025 * np.sin(t * 10.8)
    phase = np.cumsum(tau * pitch(notes + vibrato) / RATE)
    breath = ease(t / 0.082) * ease((t[-1] - t) / 0.24)
    breath *= articulation * (0.92 + 0.034 * tremolo + 0.08 * np.sin(4.6*t))
    tone = (np.sin(phase) + 0.19 * np.sin(phase*2 + 0.12) +
            0.12 * np.sin(phase*3 - 0.34) + 0.027 * np.sin(phase*5))
    hiss = noise(rng, t, 1850, 1300) * (0.036 + 0.071 * np.exp(-t*10))
    return (tone + hiss) * breath


def strings(rng, note):
    t = clock(2.5)
    phase = tau * pitch(note) * (t + 0.00014 * (1 - np.exp(-29 * t)))
    y = np.zeros_like(t)
    # Pair of strings with a small difference in tuning and soft pick noise.
    for h, amp in enumerate((1, 0.39, 0.16, 0.13, 0.08, 0.06, 0.024, 0.016), 1):
        p = h * phase * (1 + h*h*0.000035)
        pair = np.sin(p) + 0.54 * np.sin(p*1.0024 + 0.22)
        y += amp * pair * np.exp(-t * (1.95 + 0.87 * h))
    y += noise(rng, t, 1710, 1580) * 0.13 * np.exp(-t * 132)
    return y * ease(t / 0.003) * ease((t[-1] - t) / 0.19)


def drum(rng, low):
    t = clock(0.86)
    hz = 86 if low else 219
    p = tau * hz * (t + 0.0085 * (1 - np.exp(-85*t)))
    body = np.sin(p) + 0.44 * np.sin(1.57*p) + 0.15 * np.sin(2.28*p)
    skin = noise(rng, t, 920 if low else 2100, 1430)
    decay = 10 if low else 19
    y = body * np.exp(-t*decay) + 0.38 * skin * np.exp(-t*51)
    return y * ease(t / 0.0015) * ease((t[-1] - t) / 0.06)


def compose():
    rng = np.random.default_rng(16121971)
    mix = np.zeros((LENGTH, 2))
    # Wrap every tail into the start of the next cycle.
    def play(beat, sound, gain, pan):
        tick = round(beat * BEAT * RATE)
        samples = (tick + np.arange(len(sound))) % LENGTH
        pos = (pan + 1) * pi / 4
        mix[samples, 0] += gain * np.cos(pos) * sound
        mix[samples, 1] += gain * np.sin(pos) * sound

    # An open fifth with long swells, exactly periodic over the whole loop.
    t = clock(DURATION)
    for n, level, pan in ((-24, 0.11, 0), (-12, 0.09, -0.32), (-5, 0.068, 0.32)):
        cycles = round(pitch(n) * DURATION)
        swell = 0.82 + 0.18 * np.cos(4 * tau * t / DURATION + n)
        p = tau * cycles * t / DURATION + 0.31 * np.sin(tau * t / 3)
        play(0, swell * (np.sin(p) + 0.25*np.sin(2*p)), level, pan)

    ground = (-12, -5, 0, -5, -15, -5, 4, -5, -17, -5, 2, -5, -12, -5, 0, -5)
    for i, n in enumerate(ground):
        play(i, strings(rng, n), (0.33, 0.18, 0.25, 0.16)[i % 4], -0.36)
        if i % 4 in (0, 2):
            play(i, drum(rng, True), 0.39 if i % 4 == 0 else 0.23, 0.08)
        else:
            play(i + 0.02, drum(rng, False), 0.14, 0.26)
    for beat, n in ((1.5, 2), (3.5, 7), (5.5, 4), (7.5, 7), (9.5, 9),
                    (11.5, 2), (13.5, 2), (14.5, 7), (15.5, -5)):
        play(beat, strings(rng, n), 0.14, 0.39)

    # The last entry of a phrase marks the release of the breath.
    phrases = (
        ((0.38, 0, .11), (1.33, 2, .09), (1.65, 4, .10), (2.53, 7, .15), (3.86, 0, 0)),
        ((4.12, 9, .17), (4.82, 7, .12), (5.48, 4, .10), (6.15, 2, .16), (7.68, 0, 0)),
        ((8.12, 4, .09), (8.72, 7, .13), (9.40, 9, .10), (10.05, 12, .12),
         (10.85, 9, .15), (11.55, 7, .10), (12.64, 0, 0)),
        ((12.88, 4, .11), (13.44, 2, .07), (14.05, 0, .18), (15.78, 0, 0)),
    )
    for phrase in phrases:
        play(phrase[0][0], flute(rng, phrase), 0.38, 0.04)

    # Stagger the early reflections and let them fade across the loop boundary.
    dry = mix.copy()
    for seconds, level in ((.043, .10), (.067, .08), (.121, .06), (.284, .092),
                           (.377, .105), (.561, .057), (.754, .04), (1.125, .025)):
        delay = round(seconds * RATE)
        mix[:, 0] += level * np.roll(dry[:, 1], delay)
        mix[:, 1] += level * np.roll(dry[:, 0], delay + 461)
    mix -= mix.mean(axis=0)
    mix = np.tanh(mix * 1.15)
    mix *= 0.52 / np.max(np.abs(mix))
    # End the last breath in a short rest. This also leaves room for the
    # 50 ms priming delay of the 32 kHz AAC encoder in the GStreamer path.
    mix *= (ease(t / .009) * ease((DURATION - t - .055) / .071))[:, None]
    return np.rint(mix * 32767).astype('<i2')


def write(path):
    with wave.open(str(path), 'wb') as dst:
        dst.setparams((2, 2, RATE, LENGTH, 'NONE', 'NONE'))
        dst.writeframes(compose().tobytes())
