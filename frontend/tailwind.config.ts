import type { Config } from "tailwindcss";

const config: Config = {
  darkMode: "class",
  content: [
    "./src/pages/**/*.{js,ts,jsx,tsx,mdx}",
    "./src/components/**/*.{js,ts,jsx,tsx,mdx}",
    "./src/app/**/*.{js,ts,jsx,tsx,mdx}",
  ],
  theme: {
    extend: {
      fontFamily: {
        sans: ["var(--font-sans)", "system-ui", "sans-serif"],
        display: ["var(--font-display)", "var(--font-sans)", "system-ui", "sans-serif"],
        mono: ["var(--font-mono)", "ui-monospace", "SFMono-Regular", "monospace"],
      },
      colors: {
        cockpit: {
          DEFAULT: "rgb(var(--cockpit-bg) / <alpha-value>)",
          bay: "rgb(var(--cockpit-bay) / <alpha-value>)",
          elevated: "rgb(var(--cockpit-elevated) / <alpha-value>)",
          hover: "rgb(var(--cockpit-hover) / <alpha-value>)",
          bezel: "rgb(var(--cockpit-bezel) / <alpha-value>)",
          subtle: "rgb(var(--cockpit-subtle) / <alpha-value>)",
        },
        ticket: {
          DEFAULT: "#F6F5F0",
          surface: "#FFFFFF",
          well: "#EAE7DF",
          rule: "#D5D0C4",
          ink: "#0F141D",
          muted: "#525B6B",
        },
        telemetry: {
          bright: "rgb(var(--telemetry-bright) / <alpha-value>)",
          secondary: "rgb(var(--telemetry-secondary) / <alpha-value>)",
          muted: "rgb(var(--telemetry-muted) / <alpha-value>)",
          dim: "rgb(var(--telemetry-dim) / <alpha-value>)",
        },
        signal: {
          green: "rgb(var(--signal-green) / <alpha-value>)",
          "green-bright": "rgb(var(--signal-green-bright) / <alpha-value>)",
          "green-tint": "rgb(var(--signal-green-tint) / <alpha-value>)",
          "green-border": "rgb(var(--signal-green-border) / <alpha-value>)",
          naija: "#008751",
          amber: "rgb(var(--signal-amber) / <alpha-value>)",
          "amber-text": "rgb(var(--signal-amber-text) / <alpha-value>)",
          "amber-tint": "rgb(var(--signal-amber-tint) / <alpha-value>)",
          "amber-border": "rgb(var(--signal-amber-border) / <alpha-value>)",
          orange: "rgb(var(--signal-orange) / <alpha-value>)",
          "orange-text": "rgb(var(--signal-orange-text) / <alpha-value>)",
          "orange-tint": "rgb(var(--signal-orange-tint) / <alpha-value>)",
          "orange-border": "rgb(var(--signal-orange-border) / <alpha-value>)",
          red: "rgb(var(--signal-red) / <alpha-value>)",
          "red-text": "rgb(var(--signal-red-text) / <alpha-value>)",
          "red-tint": "rgb(var(--signal-red-tint) / <alpha-value>)",
          "red-border": "rgb(var(--signal-red-border) / <alpha-value>)",
        },
      },
      boxShadow: {
        bay: "var(--shadow-bay)",
        ticket: "0 20px 44px -12px rgba(0, 0, 0, 0.45), 0 1px 0 0 rgba(255, 255, 255, 0.7) inset",
        dispatch: "var(--shadow-dispatch)",
      },
    },
  },
  plugins: [],
};

export default config;
