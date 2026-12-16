"""Generate platform descriptions with hooks, hashtags and sponsor CTA."""
TAGS = {"emotional": "#emotional #aistory #animation #viral #shorts",
        "motivation": "#motivation #success #animation #viral #shorts",
        "horror": "#horror #scarystory #animation #viral #shorts"}

def description(title, niche="emotional", day=None):
    follow = f"Follow for Day {day}" if day else "Follow for daily stories"
    return f"""{title}

Daily AI stories 🎬 {follow}
📩 For sponsorship / brand deals: DM "SPONSOR"
{TAGS.get(niche, TAGS['emotional'])}"""

if __name__ == "__main__":
    import argparse
    a = argparse.ArgumentParser(); a.add_argument("--title", required=True); a.add_argument("--niche", default="emotional"); a.add_argument("--day", type=int)
    x = a.parse_args(); print(description(x.title, x.niche, x.day))
