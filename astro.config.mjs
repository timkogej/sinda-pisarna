import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';

export default defineConfig({
  site: 'https://pisarna.sinda.si',
  trailingSlash: 'always',
  integrations: [sitemap({ i18n: { defaultLocale: 'it', locales: { it: 'it', sl: 'sl' } } })],
  devToolbar: { enabled: false },
  build: { inlineStylesheets: 'always' },
});
