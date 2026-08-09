import {themes as prismThemes} from 'prism-react-renderer';
import type {Config} from '@docusaurus/types';
import type * as Preset from '@docusaurus/preset-classic';

// This runs in Node.js - Don't use client-side code here (browser APIs, JSX...)

const ORG_NAME = 'darbotlm';
const PROJECT_NAME = 'darbit';
const REPO_URL = `https://github.com/${ORG_NAME}/${PROJECT_NAME}`;
const SITE_URL = `https://${ORG_NAME}.github.io`;
const BASE_URL = `/${PROJECT_NAME}/`;

const config: Config = {
  title: 'Darbit',
  tagline:
    'Real-time object detection, segmentation, pose, OCR-ready text localization, and deployment, in one Python package and CLI.',
  favicon: 'img/favicon.ico',

  // Future flags, see https://docusaurus.io/docs/api/docusaurus-config#future
  future: {
    v4: true, // Improve compatibility with the upcoming Docusaurus v4
  },

  // Set the production url of your site here
  url: SITE_URL,
  // Set the /<baseUrl>/ pathname under which your site is served
  baseUrl: BASE_URL,

  // GitHub Pages deployment config.
  organizationName: ORG_NAME,
  projectName: PROJECT_NAME,
  deploymentBranch: 'gh-pages',
  trailingSlash: false,

  onBrokenLinks: 'throw',
  onBrokenAnchors: 'throw',
  markdown: {
    hooks: {
      onBrokenMarkdownLinks: 'throw',
    },
  },

  // English-only site: this also sets <html lang="en">.
  i18n: {
    defaultLocale: 'en',
    locales: ['en'],
  },

  presets: [
    [
      'classic',
      {
        docs: {
          path: 'docs',
          routeBasePath: 'docs',
          sidebarPath: './sidebars.ts',
          editUrl: `${REPO_URL}/tree/main/website/`,
        },
        blog: false,
        theme: {
          customCss: './src/css/custom.css',
        },
        sitemap: {
          changefreq: 'weekly',
          priority: 0.5,
          filename: 'sitemap.xml',
        },
      } satisfies Preset.Options,
    ],
  ],

  themeConfig: {
    image: 'img/darbit-social-card.jpg',
    metadata: [
      {
        name: 'keywords',
        content:
          'darbit, computer vision, YOLO, object detection, image segmentation, OCR, text detection, machine learning, deep learning, python',
      },
      {name: 'author', content: 'darbotlm'},
      {name: 'robots', content: 'index, follow'},
    ],
    colorMode: {
      defaultMode: 'light',
      respectPrefersColorScheme: true,
    },
    announcementBar: {
      id: 'darbit-repo-banner',
      content:
        '<strong>Darbit</strong> is open source under AGPL-3.0. Star the project on <a href="https://github.com/darbotlm/darbit" target="_blank" rel="noopener noreferrer">GitHub</a>.',
      backgroundColor: '#0b1d3a',
      textColor: '#f5f7fb',
      isCloseable: true,
    },
    navbar: {
      title: 'Darbit',
      logo: {
        alt: 'Darbit Logo',
        src: 'img/logo.svg',
      },
      items: [
        {
          type: 'docSidebar',
          sidebarId: 'docsSidebar',
          position: 'left',
          label: 'Docs',
        },
        {to: '/docs/overview', label: 'Overview', position: 'left'},
        {to: '/docs/cli', label: 'CLI', position: 'left'},
        {to: '/docs/local-platform', label: 'Local Platform', position: 'left'},
        {href: REPO_URL, label: 'GitHub', position: 'right'},
      ],
    },
    footer: {
      style: 'dark',
      links: [
        {
          title: 'Documentation',
          items: [
            {label: 'Overview', to: '/docs/overview'},
            {label: 'Installation', to: '/docs/installation'},
            {label: 'CLI', to: '/docs/cli'},
            {label: 'Vision Tasks', to: '/docs/vision-tasks'},
            {label: 'OCR', to: '/docs/ocr'},
          ],
        },
        {
          title: 'Platform',
          items: [
            {label: 'Architecture', to: '/docs/architecture'},
            {label: 'Local Platform', to: '/docs/local-platform'},
            {label: 'API', to: '/docs/api'},
          ],
        },
        {
          title: 'Project',
          items: [
            {label: 'Contributing', to: '/docs/contributing'},
            {label: 'Roadmap', to: '/docs/roadmap'},
            {label: 'GitHub Repository', href: REPO_URL},
            {label: 'Issues', href: `${REPO_URL}/issues`},
            {label: 'License', href: `${REPO_URL}/blob/main/LICENSE`},
          ],
        },
      ],
      copyright: `Copyright © ${new Date().getFullYear()} Darbit. Built with Docusaurus.`,
    },
    prism: {
      theme: prismThemes.github,
      darkTheme: prismThemes.dracula,
      additionalLanguages: ['bash', 'python', 'yaml', 'docker'],
    },
  } satisfies Preset.ThemeConfig,

  themes: [
    [
      '@easyops-cn/docusaurus-search-local',
      {
        hashed: true,
        language: ['en'],
        indexDocs: true,
        indexBlog: false,
        indexPages: true,
        docsRouteBasePath: '/docs',
        highlightSearchTermsOnTargetPage: true,
        explicitSearchResultPath: true,
      },
    ],
  ],
};

export default config;
