# Stage-contingent tones and cues

Pseudocode of the rules of the proposed protocol (Section 4.2 and Figure 5A of the main text). The wearable and the paired phone apply them after each 30-s epoch staged online, during the stimulation period (the first 3.5 h after N2 onset). LRLR is detected online by a sliding window over the eye channels. Cue 1 and cue R are given at most once per night, and cue 2 at most once per MMN run, in at most two runs per night.

```
input: online stage s[e] of each 30-s epoch e, online LRLR detection

t0    = none    # N2 onset
entry = false   # LRLR detected in the entry window
m     = 1       # MMN run
b     = 0       # successful blocks in the current run
n     = 20      # epochs needed for stable N2

for each 30-s epoch e until 3.5 h after t0:
    if t0 is none:                                  # W, N1: no tones, no cues
        if s[e-1] == s[e] == N2:
            t0 = start of epoch e-1                 # qualified N2 onset
            entry = LRLR detected online in epoch e-1 or e
        continue

    k = number of the epoch since t0, the first N2 epoch being 1

    if s[e-1] == s[e] == REM and cue R not yet given:
        give LRLR cue R

    if s[e] == W:                                   # WASO restarts the count
        pause tones; n = 6; continue

    if k <= 10:                                     # Stage 1: entry window, no tones
        if LRLR detected online:
            entry = true
        if k == 5 and not entry and s[e] == N2:
            give LRLR cue 1 at the start of epoch 6, await a response until the end of epoch 10
        continue

    stable = s[e] == N2 and no WASO in the last n epochs and at least 80% of them N2
    if stable and m <= 2:
        deliver 100-tone blocks (3-min ramp at the first start of the night)
        b = b + 1 after each successful block       # every epoch it overlaps staged N2 online,
                                                    # fewer than 20% of its trials beyond ±100 µV
        if b == 5:                                  # Stage 2
            stop tones; give LRLR cue 2; no tones in the next two epochs (response window)
            m = m + 1; b = 0
    else:
        pause tones
```
