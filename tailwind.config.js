/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./templates/**/*.html", //Templates at the project level
    "./**/templates/**/*.html" //Templates insides app
  ],
  theme: {
    extend: {},
  },
  plugins: [],
}

