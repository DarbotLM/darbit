# Darbit Documentation Website

This is the Darbit landing and documentation site, built with [Docusaurus](https://docusaurus.io/) and published to GitHub Pages at [darbotlm.github.io/darbit](https://darbotlm.github.io/darbit).

Source for the underlying `darbit` Python package lives at the repository root; this `website/` directory is a self-contained Node/TypeScript project that only touches the site itself.

## Installation

```bash
npm install
```

The lockfile retains versions and integrity hashes without registry-specific download URLs, so installs use the configured npm registry.
Security overrides keep `serialize-javascript`, `tinypool`, `uuid`, and `websocket-driver` on patched releases until upstream dependency ranges include them.

## Local development

```bash
npm run start
```

Starts a local dev server and opens a browser window. Most edits are reflected live without a restart.

## Build

```bash
npm run build
```

Generates static content into the `build` directory, ready to be served by any static host. Validate a production build locally with:

```bash
npm run serve
```

## Deployment

The `.github/workflows/pages.yml` workflow typechecks and builds website changes on pull requests and pushes to `main`. Deployment runs only on `main`, with Pages and OIDC write permissions restricted to the deploy job. The workflow builds the site with `baseUrl: /darbit/` and publishes the `build` directory using the official GitHub Pages actions — no `docusaurus deploy` / SSH keys required.

To test the production build locally before pushing:

```bash
npm run build
npm run serve
```
