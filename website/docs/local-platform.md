---
id: local-platform
title: Local Platform (darbit serve)
sidebar_position: 7
description: Run darbit serve to launch Darbit's portable local service for platform events, settings, and model artifacts.
keywords: [darbit serve, local platform, portable service, local API, self-hosted]
---

# Local Platform

`darbit serve` starts Darbit's portable platform service on your machine. It provides a small browser status page and
local APIs for settings, training events, webhooks, and model artifact uploads. No cloud account is required.

```bash
darbit serve
```

The service listens on `http://127.0.0.1:8765` by default and stores persistent data under
`~/.darbit/platform`. It rejects non-loopback bind addresses so platform data is not exposed to the network
accidentally.

## Local API

The service exposes these endpoints:

| Method | Endpoint | Purpose |
| --- | --- | --- |
| `GET` | `/api/health` | Report the Darbit version and service status. |
| `GET` | `/api/settings` | Report local storage and telemetry settings. |
| `GET` | `/api/events` | Report the number and path of persisted events. |
| `POST` | `*/training/metrics` | Persist a training metrics event. |
| `POST` | `*/models/upload` | Allocate a local model artifact upload. |
| `PUT` | `/api/uploads/{name}` | Store bytes for an allocated upload. |
| `POST` | `/api/webhooks/{name}` | Persist a local webhook event. |

For example:

```bash
curl http://127.0.0.1:8765/api/health
curl http://127.0.0.1:8765/api/settings
```

## Interactive inference

`darbit serve` owns platform integration and persistence; it is not an inference dashboard. Use the dedicated
solution commands for interactive inference:

```bash
darbit streamlit-predict
darbit solutions inference
```

These commands are separate from the portable platform service and may require the `solutions` extra:

```bash
pip install "darbit[solutions]"
```

## Stopping the server

The local server runs in the foreground. Press `Ctrl+C` to stop it. Events and uploaded artifacts remain under
`~/.darbit/platform`.

Continue to [API](./api.md) for the Python interface or [CLI](./cli.md) for other commands.
