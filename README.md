# Tozyx Maven

[Repository](https://tozyx.github.io/maven/) · [Action Limits](https://github.com/tozyx/ActionLimits)

GitHub Pages serves `docs/` from `main`. Mirror the same directory without a build step or URL rewrites. Keep unknown paths as HTTP 404.

Action Limits publishes all three artifacts via the tag workflow in its source repository. Published version directories are immutable. Do not edit generated metadata or checksums by hand.

## Directory indexes

Run `python3 generate_index.py` from the repository root after publishing artifacts and before committing. The script builds a static index at each level using relative links. It reads Git history for UTC modification dates, so CI should use a full checkout. The site icon is the 256 px Action Limits logo.
