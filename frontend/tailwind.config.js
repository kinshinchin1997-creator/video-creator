/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    './app/**/*.{js,ts,jsx,tsx,mdx}',
    './components/**/*.{js,ts,jsx,tsx,mdx}',
  ],
  theme: {
    extend: {
      colors: {
        primary: {
          400: '#f39432',
          500: '#f0770f',
          600: '#e15c09',
        },
        accent: {
          400: '#9c86fc',
          500: '#7c54f8',
          600: '#6c32ef',
        },
        dark: {
          200: '#c5c6ca',
          300: '#a0a2a8',
          400: '#7c7e85',
          500: '#62646a',
          600: '#4e4f54',
          700: '#404145',
          800: '#363739',
          900: '#1e1f21',
          950: '#121315',
        },
      },
      fontFamily: {
        sans: ['Outfit', 'system-ui', 'sans-serif'],
        display: ['Sora', 'system-ui', 'sans-serif'],
      },
    },
  },
  plugins: [],
}

