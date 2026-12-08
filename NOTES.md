Broke: city aliases were case-sensitive; min_years took the last number; dedupe was case-sensitive.
Also found (no test): fresher_feed de-duplicated before filtering, so senior posts hid fresher ones (+12 posts).
Changed: those four fixes in jobfeed/feed.py; tests untouched. Feed went from 132 to 176 posts.
Built: frontend track, docs/index.html (city filter, search on role/company, newest first). No framework.
build.py writes docs/feed.json from the Python rules; rerun it when data/jobs.json changes.
Threw away: the backend track (no search() or /jobs), rewriting the rules in JavaScript, pagination.
Limit: dedupe ignores URL (company+title+city, as documented), so 30 fresher posts with other URLs are merged.
Limit: 17 "Senior ..." titles show because their experience field allows 0 or 1 years; I trusted that field.
AI: Claude (Sonnet 5.5) wrote the code and notes; I am new to this and still learning how it works.
