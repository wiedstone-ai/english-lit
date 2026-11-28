import { resolve } from 'path'
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import tailwindcss from '@tailwindcss/vite'

export default defineConfig({
  plugins: [react(), tailwindcss()],
  base: process.env.VERCEL ? '/' : '/english-lit/',
  build: {
    rollupOptions: {
      input: {
        main: resolve(__dirname, 'index.html'),
        levelA1: resolve(__dirname, 'level-a1.html'),
        levelA2: resolve(__dirname, 'level-a2.html'),
        levelB1: resolve(__dirname, 'level-b1.html'),
        levelB2: resolve(__dirname, 'level-b2.html'),
        unabridged: resolve(__dirname, 'unabridged.html'),
        unabridgedFiction: resolve(__dirname, 'unabridged-fiction.html'),
        unabridgedNonFiction: resolve(__dirname, 'unabridged-nonfiction.html'),
        book: resolve(__dirname, 'book.html'),
        reader: resolve(__dirname, 'reader.html'),
        vocab: resolve(__dirname, 'vocab.html'),
        review: resolve(__dirname, 'review.html'),
        admin: resolve(__dirname, 'admin.html'),
      },
    },
  },
})
