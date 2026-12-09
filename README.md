# Hashtag Generator

![Python](https://img.shields.io/badge/python-3.8%2B-blue) ![License](https://img.shields.io/badge/license-MIT-green) ![Offline](https://img.shields.io/badge/offline-no%20API%20keys-brightgreen)

Generate copy-ready hashtag sets for Instagram, TikTok, X and more — fully offline, no logins, no API keys.

## Features

- Builds hashtags from any topic (`ai tools` → `#aitools`, `#aitoolstips`, …)
- Four styles: `mixed`, `broad`, `niche`, `trending`
- Choose how many tags you want (default 15)
- Reproducible sets with `--seed`
- Removes duplicates and keeps every tag within the 30-character limit

## How to Run

```bash
python3 hashtag_generator.py --topic "ai tools" --count 15
python3 hashtag_generator.py --topic "fitness" --style niche --count 10
```

## Example output

```
Hashtags for 'ai tools' (mixed, 15 tags):
#aitools #ai #tools #aitoolstips #aitoolsdaily #aitoolscommunity #aitoolshacks #love #instagood #photooftheday #aitools2026 #aitoolsreels #aitoolsviral #aitoolsfyp #aireels
```

## Author

**Shabd Vyas** — Junior AI Engineer
