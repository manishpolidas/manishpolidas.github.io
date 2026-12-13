/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{ts,tsx}'],
  theme: {
    extend: {
      colors: {
        ink: { 950: '#07090d', 900: '#0b0e14', 850: '#10141c', 800: '#151a24', 700: '#1e2531', 600: '#2a3342', 500: '#3a4556' },
        accent: { DEFAULT: '#3ee0a1', soft: '#3ee0a133' },
      },
      fontFamily: {
        sans: ['Inter', 'system-ui', '-apple-system', 'Segoe UI', 'Roboto', 'sans-serif'],
      },
      fontVariantNumeric: { tabular: 'tabular-nums' },
    },
  },
  plugins: [],
};
