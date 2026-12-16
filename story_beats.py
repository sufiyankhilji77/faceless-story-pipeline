"""Split a story into short-form beats with target timings."""
BEATS = [("HOOK", 3), ("CONFLICT", 8), ("TWIST", 8), ("PAYOFF", 6), ("CTA", 3)]

def beats(story):
    sents = [s.strip() for s in story.replace("!", ".").split(".") if s.strip()]
    out, t = [], 0
    for i, (name, dur) in enumerate(BEATS):
        text = sents[min(i, len(sents)-1)] if sents else ""
        out.append((name, t, t+dur, text)); t += dur
    return out

if __name__ == "__main__":
    import sys
    for b in beats(" ".join(sys.argv[1:])): print(b)
