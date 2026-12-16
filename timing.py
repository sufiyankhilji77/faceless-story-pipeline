"""Map narration text to caption timings using a words-per-second model."""
def caption_timings(text, wps=2.6, words_per_caption=4):
    words = text.split(); out=[]; t=0.0
    for i in range(0, len(words), words_per_caption):
        chunk = " ".join(words[i:i+words_per_caption])
        dur = max(0.8, len(words[i:i+words_per_caption])/wps)
        out.append((round(t,2), round(t+dur,2), chunk.upper())); t += dur
    return out
