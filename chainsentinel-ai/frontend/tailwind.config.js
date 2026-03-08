/** @type {import('tailwindcss').Config} */
module.exports = {
  content: ["./src/**/*.{js,ts,jsx,tsx}"] ,
  theme: {
    extend: {
      colors: {
        "brand": "#4f46e5",
        "panel": "#0f172a",
        "panel-light": "#111827"
      }
    }
  },
  plugins: []
};
