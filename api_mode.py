"""One switch for every outside service the app calls (Claude and GitHub).

Placeholder mode (REAL_APIS = False) is on because the Claude API key and the GitHub token expired.
While it's on, the app never contacts Claude or GitHub, whatever is in .env:
  - the repo agent replays the recorded sample runs in data/mock/ (mock mode), whatever repo you enter,
  - the AI explanation chat shows canned text,
  - the "is this repo public?" check is skipped (any well-formed GitHub link is accepted),
  - full source files aren't downloaded; the code panel shows the excerpts saved in the exhibit.

To use the real services again:
  1. put new keys in .env (ANTHROPIC_API_KEY, and GITHUB_TOKEN if you use one),
  2. set USE_MOCK=false in .env,
  3. change REAL_APIS below to True.
"""

REAL_APIS = False
