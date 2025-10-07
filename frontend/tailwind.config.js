/** @type {import('tailwindcss').Config} */
export default {
  content: [
    './index.html',
    './src/**/*.{vue,js,ts,jsx,tsx}'
  ],
  theme: {
    extend: {
      colors: {
        brand: {
          50: '#f0f7ff',
          100: '#dcecff',
          200: '#b7d9ff',
          300: '#85bfff',
          400: '#4a9bff',
          500: '#1f7fff',
          600: '#085ff5',
          700: '#0048d0',
          800: '#013ca6',
          900: '#0a367f'
        }
      }
    }
  },
  plugins: [require('@tailwindcss/forms')]
};
