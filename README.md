# kishansharma.in

Hugo source for https://kishansharma.in (theme: PaperMod, git submodule).
Every push to `main` builds and publishes the site through GitHub Actions
(`.github/workflows/deploy.yml`). You never build or commit HTML by hand.

## Setup (new machine)

    brew install hugo
    git clone --recurse-submodules git@github.com:kshnsink/kshnsink.github.io.git

## Write

    hugo new content posts/my-post.md   # or copy an existing post's front matter
    hugo server -D                      # preview at http://localhost:1313 (-D shows drafts)

Front matter used by posts: title, date, description, tags, categories, series,
cover.image (files live in static/img/), ShowToc. Set `draft: true` until ready.
When renaming a post's URL, add the old path under `aliases:` so links keep working.

Diagrams: a ```mermaid code block renders as a diagram (light and dark aware).

## Publish

    git add -A && git commit -m "post: <title>" && git push

Then watch the run in the repo's **Actions** tab (about a minute). A red ❌
means the build failed and the live site still shows the previous version.
Click the run to see the error. Rerun manually with "Run workflow" if needed.

## Upgrading

- Hugo: bump `HUGO_VERSION` in `.github/workflows/deploy.yml` to match `hugo version`.
- Theme: `git submodule update --remote themes/PaperMod`, preview, commit.
