/// <reference types="vitest/config" />
import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

// Served from https://manishpolidas.github.io/trackmytrip/
export default defineConfig({
  base: '/trackmytrip/',
  plugins: [react()],
  build: {
    outDir: '../trackmytrip',
    emptyOutDir: true,
    sourcemap: false,
    chunkSizeWarningLimit: 900,
  },
  test: {
    environment: 'node',
    include: ['src/**/*.test.ts'],
  },
});
