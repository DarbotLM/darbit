import type {SidebarsConfig} from '@docusaurus/plugin-content-docs';

// This runs in Node.js - Don't use client-side code here (browser APIs, JSX...)

/**
 * Manually ordered sidebar for the Darbit documentation wiki. Each entry maps
 * to a Markdown file's `id` (the filename without extension) under
 * `website/docs/`, grouped into categories that mirror the top navigation.
 */
const sidebars: SidebarsConfig = {
  docsSidebar: [
    'overview',
    'installation',
    {
      type: 'category',
      label: 'Usage',
      collapsed: false,
      items: ['cli', 'vision-tasks', 'ocr', 'api'],
    },
    {
      type: 'category',
      label: 'Platform',
      collapsed: false,
      items: ['architecture', 'local-platform'],
    },
    {
      type: 'category',
      label: 'Project',
      collapsed: false,
      items: ['contributing', 'roadmap'],
    },
  ],
};

export default sidebars;
