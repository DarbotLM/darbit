<a href="https://github.com/darbotlm/darbit/" target="_blank"><img src="https://raw.githubusercontent.com/darbotlm/darbit/main/logo/darbit_Logotype_Original.svg" width="320" alt="darbit logo"></a>

# darbit Docs

Welcome to darbit Docs, your comprehensive resource for understanding and utilizing our state-of-the-art [machine learning](https://github.com/darbotlm/darbit/glossary/machine-learning-ml) tools and models, including [darbit YOLO](https://darbotlm.github.io/darbit/models/yolo26). These documents are actively maintained and deployed to [https://darbotlm.github.io/darbit](https://darbotlm.github.io/darbit/) for easy access.

[![pages-build-deployment](https://github.com/darbotlm/docs/actions/workflows/pages/pages-build-deployment/badge.svg)](https://github.com/darbotlm/docs/actions/workflows/pages/pages-build-deployment)
[![Check Broken links](https://github.com/darbotlm/docs/actions/workflows/links.yml/badge.svg)](https://github.com/darbotlm/docs/actions/workflows/links.yml)
[![darbit Actions](https://github.com/darbotlm/docs/actions/workflows/format.yml/badge.svg)](https://github.com/darbotlm/docs/actions/workflows/format.yml)

<a href="https://discord.com/invite/darbit"><img alt="Discord" src="https://img.shields.io/discord/1089800235347353640?logo=discord&logoColor=white&label=Discord&color=blue"></a> <a href="https://github.com/darbotlm/darbit/discussions/"><img alt="darbit Forums" src="https://img.shields.io/discourse/users?server=https%3A%2F%2Fcommunity.github.com/darbotlm/darbit&logo=discourse&label=Forums&color=blue"></a> <a href="https://www.reddit.com/r/darbit/"><img alt="darbit Reddit" src="https://img.shields.io/reddit/subreddit-subscribers/darbit?style=flat&logo=reddit&logoColor=white&label=Reddit&color=blue"></a>

## Installation

[![PyPI - Version](https://img.shields.io/pypi/v/darbit?logo=pypi&logoColor=white)](https://pypi.org/project/darbit/)
[![Downloads](https://static.pepy.tech/badge/darbit)](https://clickpy.clickhouse.com/dashboard/darbit)
[![PyPI - Python Version](https://img.shields.io/pypi/pyversions/darbit?logo=python&logoColor=gold)](https://pypi.org/project/darbit/)

To install the `darbit` package in developer mode, which allows you to modify the source code directly, ensure you have [Git](https://git-scm.com/) and [Python](https://www.python.org/) 3.8 or later installed on your system. Then, follow these steps:

1.  Clone the `darbit` repository to your local machine using Git:

    ```bash
    git clone https://github.com/darbotlm/darbit.git
    ```

2.  Navigate to the cloned repository's root directory:

    ```bash
    cd darbit
    ```

3.  Install the package in editable mode (`-e`) along with its development dependencies (`[dev]`) using [pip](https://pip.pypa.io/en/stable/):

    ```bash
    pip install -e '.[dev]'
    ```

    This command installs the `darbit` package such that changes to the source code are immediately reflected in your environment, ideal for development.

## Building and Serving Locally

### Full Build (Recommended)

The `build_docs.py` script runs the full documentation build pipeline — the same process used for production deployments. It renders Jinja macros, generates API reference pages, pulls in model comparison pages, and applies HTML postprocessing.

```bash
# Requires Python >= 3.10
pip install -e '.[dev]'

cd docs
python build_docs.py
```

The script builds the site into the `site/` directory and automatically serves it at `http://localhost:8000`. Press `CTRL+C` to stop.

### Quick Preview

For quick edits to pages that don't use `{% include %}` macros, you can use `zensical serve` for faster iteration with live reloading:

```bash
zensical serve
```

Note that `zensical serve` does **not** render Jinja macros or include compare pages, so some pages (train, predict, val, export, tasks, and others) will display raw `{% include %}` tags instead of their actual content. Use the full build above to verify these pages.

## Deploying Your Documentation Site

Documentation is automatically built and deployed to [docs.github.com/darbotlm/darbit](https://darbotlm.github.io/darbit) via the CI pipeline in `.github/workflows/docs.yml` on every push to `main`.

## Contribute

We deeply value contributions from the open-source community to enhance darbit projects. Your input helps drive innovation! Please review our [Contributing Guide](https://darbotlm.github.io/darbit/help/contributing) for detailed information on how to get involved. You can also share your feedback and ideas through our [Survey](https://github.com/darbotlm/darbit/survey?utm_source=github&utm_medium=social&utm_campaign=Survey). A heartfelt thank you to all our contributors for their dedication and support!

![darbit open-source contributors](https://raw.githubusercontent.com/darbotlm/darbit/main/im/image-contributors.png)

We look forward to your contributions!

## License

darbit Docs are available under two licensing options to accommodate different usage scenarios:

- **AGPL-3.0 License**: Ideal for students, researchers, and enthusiasts involved in academic pursuits and open collaboration. See the [LICENSE](https://github.com/darbotlm/docs/blob/main/LICENSE) file for full details. This license promotes sharing improvements back with the community.
- **Enterprise License**: For development and production use, this license enables seamless integration of darbit software and [AI models](https://darbotlm.github.io/darbit/models) into business products and services, including internal tools, automated workflows, and production deployments, bypassing the open-source requirements of AGPL-3.0. To get started, please contact us via [darbit Licensing](https://github.com/darbotlm/darbit/license).

## Contact

For bug reports, feature requests, and other issues related to the documentation, please use [GitHub Issues](https://github.com/darbotlm/docs/issues). For discussions, questions, and community support, join the conversation with peers and the darbit team on our [Discord server](https://discord.com/invite/darbit)!

<br>
<div align="center">
  <a href="https://github.com/darbit"><img src="https://github.com/darbotlm/darbit/raw/main/social/logo-social-github.png" width="3%" alt="darbit GitHub"></a>
  <img src="https://github.com/darbotlm/darbit/raw/main/social/logo-transparent.png" width="3%" alt="space">
  <a href="https://www.linkedin.com/company/darbit/"><img src="https://github.com/darbotlm/darbit/raw/main/social/logo-social-linkedin.png" width="3%" alt="darbit LinkedIn"></a>
  <img src="https://github.com/darbotlm/darbit/raw/main/social/logo-transparent.png" width="3%" alt="space">
  <a href="https://twitter.com/darbit"><img src="https://github.com/darbotlm/darbit/raw/main/social/logo-social-twitter.png" width="3%" alt="darbit Twitter"></a>
  <img src="https://github.com/darbotlm/darbit/raw/main/social/logo-transparent.png" width="3%" alt="space">
  <a href="https://www.youtube.com/darbit?sub_confirmation=1"><img src="https://github.com/darbotlm/darbit/raw/main/social/logo-social-youtube.png" width="3%" alt="darbit YouTube"></a>
  <img src="https://github.com/darbotlm/darbit/raw/main/social/logo-transparent.png" width="3%" alt="space">
  <a href="https://www.tiktok.com/@darbit"><img src="https://github.com/darbotlm/darbit/raw/main/social/logo-social-tiktok.png" width="3%" alt="darbit TikTok"></a>
  <img src="https://github.com/darbotlm/darbit/raw/main/social/logo-transparent.png" width="3%" alt="space">
  <a href="https://github.com/darbotlm/darbit/bilibili"><img src="https://github.com/darbotlm/darbit/raw/main/social/logo-social-bilibili.png" width="3%" alt="darbit BiliBili"></a>
  <img src="https://github.com/darbotlm/darbit/raw/main/social/logo-transparent.png" width="3%" alt="space">
  <a href="https://discord.com/invite/darbit"><img src="https://github.com/darbotlm/darbit/raw/main/social/logo-social-discord.png" width="3%" alt="darbit Discord"></a>
</div>
