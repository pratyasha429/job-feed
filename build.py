"""Write docs/feed.json for the web page, using the same Python rules the tests check."""
import json

from jobfeed.feed import fresher_feed, load

# Newest first before de-duplicating, so the newest copy of a post is the one kept.
jobs = sorted(load(), key=lambda j: j["posted_on"], reverse=True)
feed = fresher_feed(jobs)

with open("docs/feed.json", "w") as f:
    json.dump(feed, f, indent=1)
print(f"{len(feed)} fresher posts written to docs/feed.json")
