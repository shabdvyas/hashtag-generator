#!/usr/bin/env python3
"""Hashtag Generator - build copy-ready hashtag sets for any topic (offline, stdlib only).

Usage:
    python3 hashtag_generator.py --topic "ai tools" --count 15
    python3 hashtag_generator.py --topic "fitness" --style niche
"""
import argparse
import random
import re
import sys

BROAD = ["love", "instagood", "photooftheday", "follow", "like4like",
         "daily", "inspiration", "trending", "viral", "explore"]
NICHE_SUFFIXES = ["tips", "community", "daily", "life", "hacks", "club",
                  "lover", "world", "hub", "journey"]
TRENDING_SUFFIXES = ["2026", "reels", "viral", "trending", "foryou", "fyp"]


def slugify(text):
    text = text.lower().strip()
    text = re.sub(r"[^a-z0-9 ]+", "", text)
    return re.sub(r"\s+", "", text)


def generate(topic, count=15, style="mixed", seed=None):
    rng = random.Random(seed)
    words = [w for w in re.split(r"[^a-zA-Z0-9]+", topic.lower()) if w]
    if not words:
        raise ValueError("Please give a topic, e.g. --topic 'ai tools'")
    base = "".join(words)
    tags = []
    seen = set()

    def add(tag):
        tag = slugify(tag)
        if tag and tag not in seen and len(tag) <= 30:
            seen.add(tag)
            tags.append("#" + tag)

    # Core tags from the topic itself
    add(base)
    for w in words:
        add(w)
    add(base + "tips")
    add(base + "daily")

    pool_broad = BROAD[:]
    pool_niche = [base + s for s in NICHE_SUFFIXES]
    pool_trend = [base + s for s in TRENDING_SUFFIXES] +                  [w + s for w in words for s in ("reels", "viral")]
    rng.shuffle(pool_broad)
    rng.shuffle(pool_niche)
    rng.shuffle(pool_trend)

    if style == "broad":
        pools = [pool_broad, pool_niche, pool_trend]
    elif style == "niche":
        pools = [pool_niche, pool_trend, pool_broad]
    elif style == "trending":
        pools = [pool_trend, pool_broad, pool_niche]
    else:  # mixed
        pools = [pool_niche, pool_broad, pool_trend]
    i = 0
    while len(tags) < count:
        progressed = False
        for pool in pools:
            if len(tags) >= count:
                break
            if i < len(pool):
                add(pool[i])
                progressed = True
        i += 1
        if not progressed:
            break
    return tags[:count]


def main(argv=None):
    p = argparse.ArgumentParser(description="Generate hashtag sets for social media posts.")
    p.add_argument("--topic", required=True, help="Topic, e.g. 'ai tools'")
    p.add_argument("--count", type=int, default=15, help="How many hashtags (default 15)")
    p.add_argument("--style", choices=["mixed", "broad", "niche", "trending"],
                   default="mixed", help="Hashtag style")
    p.add_argument("--seed", type=int, default=None, help="Seed for reproducible sets")
    args = p.parse_args(argv)
    try:
        tags = generate(args.topic, args.count, args.style, args.seed)
    except ValueError as e:
        print("Error:", e, file=sys.stderr)
        return 1
    print("Hashtags for '%s' (%s, %d tags):" % (args.topic, args.style, len(tags)))
    print(" ".join(tags))
    print()
    print("One per line:")
    for t in tags:
        print(" ", t)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
