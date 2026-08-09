---
id: roadmap
title: Roadmap
sidebar_position: 10
description: Where Darbit is headed across models, tasks, export targets, and the local platform, and how the roadmap is prioritized.
keywords: [darbit roadmap, future plans, upcoming features, project direction]
---

# Roadmap

This page tracks the general direction of the project rather than committing to fixed dates. Priorities shift based on community feedback and issue activity — the most reliable source for what is actively being worked on is always the [GitHub issue tracker](https://github.com/darbotlm/darbit/issues) and open pull requests.

## Recently landed

- **Depth estimation** as a first-class task (`darbit depth`), pretrained on a broad multi-dataset mix and evaluated on NYU Depth V2.
- **Semantic segmentation** as a first-class task (`darbit semantic`), pretrained on Cityscapes.
- End-to-end, NMS-free inference across the newest detection, segmentation, and pose checkpoints, reducing post-processing latency at deployment.

## In progress

- **Broader oriented-bounding-box and text-region tooling**, including clearer dataset-preparation guidance for document-layout and text-detection workflows referenced in [OCR](./ocr.md).
- **Expanded export coverage** for emerging edge accelerators, alongside continued maintenance of the existing 20 export formats.
- **Local platform ergonomics**, expanding `darbit serve` beyond its current status page, event ingestion, and artifact storage APIs.

## Under consideration

- Deeper integration guidance for pairing Darbit's text-localization models with popular open-source recognition engines, expanding the [OCR](./ocr.md) pattern into a documented reference pipeline.
- Additional tracker algorithms alongside the existing BoT-SORT and ByteTrack implementations.
- Expanded benchmark tooling for comparing accuracy/latency tradeoffs across model families on custom hardware targets.

## How priorities are set

- **Community demand**: issues and discussions with active engagement are weighted heavily.
- **Maintenance burden**: new surface area is evaluated against the ongoing cost of supporting it across every export target and platform.
- **Consistency with the existing architecture**: features that fit the [Model facade / task_map pattern](./architecture.md) ship faster than those that would require a parallel system.

## Contributing to the roadmap

If there is a model family, task, or export target you would like to see supported, open an issue describing the use case, expected accuracy/speed tradeoff, and any reference implementation you are aware of. See [Contributing](./contributing.md#proposing-a-new-model-family-or-task) for the process of proposing and implementing larger additions.

Back to [Overview](./overview.md) for the full documentation map.
