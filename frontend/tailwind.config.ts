import type { Config } from "tailwindcss";

const config: Config = {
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
          DEFAULT: "#0B0F17",
          bay: "#111826",
          elevated: "#172032",
          hover: "#1D283E",
          bezel: "#253147",
          subtle: "#1C2536",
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
          bright: "#F1F5F9",
          secondary: "#CBD5E1",
          muted: "#8B97AD",
          dim: "#5D6B82",
        },
        signal: {
          green: "#10A35B",
          "green-bright": "#19C370",
          "green-tint": "#0C291D",
          "green-border": "#17593B",
          naija: "#008751",
          amber: "#F59E0B",
          "amber-tint": "#2B1F09",
          "amber-border": "#6E4A0E",
          red: "#EF4444",
          "red-tint": "#2C1216",
          "red-border": "#73232A",
        },
      },
      boxShadow: {
        bay: "0 1px 0 0 rgba(255, 255, 255, 0.04) inset, 0 12px 28px -8px rgba(0, 0, 0, 0.5)",
        ticket: "0 20px 44px -12px rgba(0, 0, 0, 0.65), 0 1px 0 0 rgba(255, 255, 255, 0.7) inset",
        dispatch: "0 1px 0 0 rgba(255, 255, 255, 0.05) inset, 0 20px 40px -15px rgba(0, 0, 0, 0.65)",
      },
    },
  },
  plugins: [],
};

export default config;
