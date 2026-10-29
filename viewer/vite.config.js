import { defineConfig } from 'vite';

// base './' keeps asset and scene URLs relative, so the build works from any
// static host or sub-path (e.g. GitHub Pages /repo/).
export default defineConfig({
  base: './',
  build: {
    target: 'es2022',
    chunkSizeWarningLimit: 4000, // Spark embeds its WASM + workers
  },
  server: { host: '127.0.0.1' },
  preview: { host: '127.0.0.1' },
});
