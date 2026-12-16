"use client";

import React from "react";
import { Moon, Sun, Volume2, VolumeX } from "lucide-react";
import { useAppPreferences } from "@/components/AppPreferencesContext";
import { playSound } from "@/lib/sound";
import type { LanguageType } from "@/lib/types";

interface PreferencesControlsProps {
  onLanguageChange?: (lang: LanguageType) => void;
  compact?: boolean;
}

export default function PreferencesControls({
  onLanguageChange,
  compact = false,
}: PreferencesControlsProps) {
  const {
    language,
    setLanguage,
    theme,
    toggleTheme,
    soundEnabled,
    toggleSound,
    t,
    mounted,
  } = useAppPreferences();

  const handleLang = (next: LanguageType) => {
    playSound("click", soundEnabled);
    setLanguage(next);
    if (onLanguageChange) {
      onLanguageChange(next);
    }
  };

  const handleToggleTheme = () => {
    playSound("click", soundEnabled);
    toggleTheme();
  };

  const handleToggleSound = () => {
    const nextEnabled = !soundEnabled;
    toggleSound();
    if (nextEnabled) {
      playSound("click", true);
    }
  };

  return (
    <div className="flex items-center gap-1.5 sm:gap-2 shrink-0">
      {/* Sound Effects Toggle */}
      <button
        type="button"
        onClick={handleToggleSound}
        aria-label={soundEnabled ? "Mute sound effects" : "Enable sound effects"}
        aria-pressed={mounted ? soundEnabled : true}
        title={soundEnabled ? "Sound On" : "Sound Muted"}
        className="inline-flex items-center justify-center p-1.5 sm:px-2.5 sm:py-1.5 rounded-lg bg-cockpit border border-cockpit-bezel hover:bg-cockpit-elevated text-telemetry-bright text-xs sm:text-sm font-semibold transition active:scale-95"
      >
        {mounted && !soundEnabled ? (
          <VolumeX className="w-3.5 h-3.5 text-telemetry-dim" />
        ) : (
          <Volume2 className="w-3.5 h-3.5 text-signal-green-bright" />
        )}
      </button>

      {/* Theme Toggle */}
      <button
        type="button"
        onClick={handleToggleTheme}
        aria-label={t.themeToggleTitle}
        aria-pressed={mounted ? theme === "light" : false}
        title={t.themeToggleTitle}
        className="inline-flex items-center gap-1.5 px-2 sm:px-2.5 py-1.5 rounded-lg bg-cockpit border border-cockpit-bezel hover:bg-cockpit-elevated text-telemetry-bright text-xs sm:text-sm font-semibold transition active:scale-95"
      >
        {mounted && theme === "light" ? (
          <>
            <Moon className="w-3.5 h-3.5 text-telemetry-muted" />
            {!compact && <span className="hidden sm:inline">{t.themeDark}</span>}
          </>
        ) : (
          <>
            <Sun className="w-3.5 h-3.5 text-signal-amber" />
            {!compact && <span className="hidden sm:inline">{t.themeLight}</span>}
          </>
        )}
      </button>

      {/* Language Comms Switch */}
      <div
        role="group"
        aria-label={t.languageSectionTitle}
        className="inline-flex items-center bg-cockpit border border-cockpit-bezel rounded-lg p-0.5 sm:p-1"
      >
        <button
          type="button"
          aria-pressed={language === "english"}
          onClick={() => handleLang("english")}
          className={`px-2 sm:px-3 py-1 sm:py-1.5 rounded-md text-xs sm:text-sm font-semibold transition active:scale-95 ${
            language === "english"
              ? "bg-cockpit-elevated text-telemetry-bright border border-cockpit-bezel"
              : "text-telemetry-muted hover:text-telemetry-bright"
          }`}
        >
          🇬🇧 <span className={compact ? "hidden md:inline" : ""}>{t.langEnglish}</span>
        </button>
        <button
          type="button"
          aria-pressed={language === "pidgin"}
          onClick={() => handleLang("pidgin")}
          className={`px-2 sm:px-3 py-1 sm:py-1.5 rounded-md text-xs sm:text-sm font-semibold transition active:scale-95 ${
            language === "pidgin"
              ? "bg-signal-naija text-white"
              : "text-telemetry-muted hover:text-telemetry-bright"
          }`}
        >
          🇳🇬{" "}
          <span className={compact ? "hidden md:inline" : ""}>
            {compact ? "Pidgin" : t.langPidgin}
          </span>
        </button>
      </div>
    </div>
  );
}
