# Code Walkthrough for GitBook

A GitBook integration with one custom block, **Code walkthrough**, that embeds a lesson from the [code-walkthrough player](../code-walkthrough/) in a GitBook page.

GitBook runs a block's code on its own servers and only accepts ContentKit output, so the block cannot run the player directly. Instead it renders a `webframe` (an iframe) that loads `embed.html` from wherever you host the player:

```
GitBook page
 └─ Code walkthrough block      src/index.tsx, runs on GitBook's backend
     ├─ editors: Lesson URL field (and audio language for multilingual lessons)
     └─ webframe ──────────────▶ https://your-host/code-walkthrough/embed.html?src=<lesson.md URL>
                                 the player itself: editor, audio, subtitles, preview
                                   └─ fetches lesson.md and its audio, e.g. from raw.githubusercontent.com
```

## 1. Host the player

The player is a static site. Publish the `code-walkthrough/` folder on any HTTPS host, for example GitHub Pages, Netlify or Cloudflare Pages. You don't need `narration-stack/`, `tools/` or `docs/` on the host.

Check that this loads in a browser:

- `https://your-host/code-walkthrough/embed.html?lesson=clicker-button`

The lessons themselves don't have to be on that host. A block plays any `lesson.md` at an https URL whose host allows other sites to read it (CORS), for example a file in a GitHub repository through `https://raw.githubusercontent.com/<user>/<repo>/<branch>/<path>/lesson.md`. Audio paths in the lesson are relative to that URL, so keep the `audio/` folder next to the `lesson.md`.

## 2. Configure the integration

In `gitbook-manifest.yaml`:

- `organization`: your GitBook organization's ID or subdomain.
- `urlUnfurl`: replace `YOUR-HOST` with your player's address. When an editor pastes a link that matches, GitBook turns it into the block. Links to a `lesson.md` on `raw.githubusercontent.com` are already listed; add other hosts where you keep lessons. Player links work too: `embed.html?src=<url>&lang=<lang>`, `embed.html?lesson=<id>` and `index.html#<id>`.

## 3. Publish

```bash
npm install
npx gitbook auth --token <personal API token>   # app.gitbook.com/account/developer
npx gitbook integration check                   # validate the manifest and build
npx gitbook integration publish
```

Publishing needs a personal API token; `gitbook login` (browser sign-in) cannot publish. With `visibility: private` the integration is only visible to your organization.

## 4. Install and use

1. In GitBook, open **Integrations**, find **Code Walkthrough** and install it on the spaces where you want it.
2. Fill in **Player URL** with the folder where you host the player, for example `https://your-host/code-walkthrough/`.
3. In a page, insert the **Code walkthrough** block from the `/` menu, or paste a lesson.md or player link.
4. Paste the https URL of the `lesson.md` into **Lesson URL** and press **Show lesson** (GitBook text fields don't report changes as you type). For lessons with several languages you can also fix the audio language. *Reader's language* follows each reader's browser.

Readers see only the player. The fields are only shown while editing.

Blocks made with the earlier version, which stored a lesson id, keep playing `lessons/<id>/lesson.md` from the player's host. Their Lesson URL field shows that address; pressing **Show lesson** turns them into URL blocks.

## Development

```bash
npm run typecheck
npx gitbook integration dev    # live-reload against your GitBook organization
```

## How it fits together

| Piece | What it does |
|---|---|
| `src/index.tsx` | The block: reads the Player URL from the installation settings, stores the lesson URL, fetches the lesson's `lesson.md` for the languages in its front matter (editors only), renders the `webframe` |
| `embed.html` (in `code-walkthrough/`) | Player only, configured by query parameters. Reports its height to GitBook with `@webframe.resize`, so the block always fits the player |
| `?theme=` | The block passes GitBook's light or dark theme on to the player |

Lesson URLs must be https (`embed.html` also accepts `http://localhost` for testing). Any host is allowed: a lesson is text, audio and code shown in an editor; the player never runs a lesson's code outside its sandboxed preview. Old-style lesson ids are checked against `^[a-z0-9][a-z0-9_-]*$`.

## Limits

- **The player and the lessons must be public.** The iframe and the lesson load in the reader's browser, and GitBook's servers fetch the `lesson.md` for the language list. Neither can reach a localhost or intranet address, or a private repository.
- **The frame starts at a fixed aspect ratio** (`INITIAL_ASPECT_RATIO` in `src/index.tsx`) and resizes as soon as the player has loaded.
- **Readers' settings** (typing speed, pause after each step, languages) are stored in the browser's storage for the player's host, shared by every embed on that host. Some browsers partition or block storage in third-party iframes. The player then just doesn't remember the settings.
