# Darbit Documentation Website

This is the Darbit landing and documentation site, built with [Docusaurus](https://docusaurus.io/) and published to GitHub Pages at [darbotlm.github.io/darbit](https://darbotlm.github.io/darbit).

Source for the underlying `darbit` Python package lives at the repository root; this `website/` directory is a self-contained Node/TypeScript project that only touches the site itself.

## Installation

```bash
npm install
```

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

The site deploys automatically to GitHub Pages via the `.github/workflows/pages.yml` workflow on every push to `main` that touches `website/`. The workflow builds the site with `baseUrl: /darbit/` and publishes the `build` directory using the official GitHub Pages actions — no `docusaurus deploy` / SSH keys required.

To test the production build locally before pushing:

```bash
npm run build
npm run serve
```

