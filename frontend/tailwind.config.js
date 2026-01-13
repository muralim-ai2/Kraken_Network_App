/** @type {import('tailwindcss').Config} */
export default {
    content: [
        "./index.html",
        "./src/**/*.{js,ts,jsx,tsx}",
    ],
    theme: {
        extend: {
            colors: {
                gray: {
                    750: '#2d3748', // Custom gray for hover states
                    850: '#1a202c', // Custom darker gray
                    950: '#0d1117', // Custom darkest gray
                }
            }
        },
    },
    plugins: [],
}
