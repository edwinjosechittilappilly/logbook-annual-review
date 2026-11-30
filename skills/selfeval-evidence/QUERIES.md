# Evidence queries

Replace the dates with the review period and the handles with `review.toml [sources] git_handles`.

## GitHub (`gh`)

```bash
# Merged pull requests you authored in the period
gh search prs --author <handle> --merged --merged-at 2026-01-01..2026-12-31 --limit 500 \
  --json repository,number,title,closedAt,url

# Pull requests you reviewed (reviews are a level signal for senior roles)
gh search prs --reviewed-by <handle> --merged-at 2026-01-01..2026-12-31 --limit 300 \
  --json repository,number,title,author,url

# One change in detail: who wrote it, who reviewed, when it opened and merged
gh pr view <N> -R <owner/repo> --json author,reviews,createdAt,mergedAt,body,url

# Lead time for a kind of change: open -> merge per pull request
gh pr list -R <owner/repo> --state merged --search '<keyword> in:title' --limit 100 \
  --json number,title,createdAt,mergedAt
```

For a GitHub Enterprise host, prefix with `GH_HOST=<host>`.

## GitLab (`glab`)

```bash
glab mr list --author=@me --merged --per-page 100 -R <group/project>
glab mr list --reviewer=@me --merged --per-page 100 -R <group/project>
```

## Local repositories (`git`)

```bash
git log --author='<name or email>' --since=2026-01-01 --until=2026-12-31 --no-merges --pretty='%h %ad %s' --date=short
git log --author='<name or email>' --since=2026-01-01 --pretty=tformat: --numstat | awk '{a+=$1; d+=$2} END {print a, d}'
```

## Document folders

```bash
# Files changed in the period, newest first
find <folder> -type f \( -name '*.md' -o -name '*.docx' -o -name '*.pdf' -o -name '*.pptx' \) \
  -newermt 2026-01-01 ! -newermt 2027-01-01 -exec ls -lt {} + | head -50
# Decisions and authorship inside markdown
rg -n -i '^(#+ )?(decision|status|author|owner|approved)' <folder>
```

## Trackers

- Jira (JQL): `assignee was currentUser() AND resolved >= 2026-01-01 AND resolved < 2027-01-01 ORDER BY resolved`
- Linear: filter Assignee = me, Completed in the period; export CSV into `materials/exports/`.
- GitHub Projects: `gh project item-list <number> --owner <owner> --format json`.

Ask the user to export when you cannot reach the tracker; save under `materials/exports/`.
