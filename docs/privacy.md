# Privacy

A self-evaluation workspace holds performance data, colleague feedback and sometimes confidential customer or
project details.

- **Where it lives.** Your workspace folder only. The scripts read and write that folder and make no network
  calls. Your agent sees what it reads, as with any other file you open with it.
- **Where it must not go.** Public repositories, including this one. `init_workspace.py` writes a `.gitignore`
  reminder; if you version a workspace with git, use a private remote.
- **What the answers must not contain.** Colleague names and confidential terms listed in `review.toml
  [privacy]`; `check.py` fails on them. Credit people by role ("two engineers", "the platform team").
- **What the agent reads.** Only the folders, repositories and trackers you list in `[sources]` or name in the
  interview. Skills tell the agent not to open personal or HR files you did not point to.
- **The example.** Everything in `examples/` is fictional.
