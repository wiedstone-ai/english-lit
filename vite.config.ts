import { resolve } from 'path'
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import tailwindcss from '@tailwindcss/vite'

export default defineConfig({
  plugins: [react(), tailwindcss()],
  base: '/litera-vocab/',
  build: {
    rollupOptions: {
      input: {
        main: resolve(__dirname, 'index.html'),
        levelA2: resolve(__dirname, 'level-a2.html'),
        levelB1: resolve(__dirname, 'level-b1.html'),
        levelB2: resolve(__dirname, 'level-b2.html'),
        unabridged: resolve(__dirname, 'unabridged.html'),
        reader: resolve(__dirname, 'reader.html'),
        vocab: resolve(__dirname, 'vocab.html'),
        review: resolve(__dirname, 'review.html'),
      },
    },
  },
})
