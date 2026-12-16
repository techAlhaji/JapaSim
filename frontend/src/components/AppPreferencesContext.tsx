"use client";

import React, { createContext, useCallback, useContext, useEffect, useState } from "react";
import type { LanguageType } from "@/lib/types";
import { TRANSLATIONS, type ThemeMode, type TranslationBundle } from "@/lib/i18n";

const LANG_STORAGE_KEY = "japasim_language";
const THEME_STORAGE_KEY = "japasim_theme";
const SOUND_STORAGE_KEY = "japasim_sound_enabled";

interface AppPreferencesContextValue {
  language: LanguageType;
  setLanguage: (lang: LanguageType) => void;
  t: TranslationBundle;
  theme: ThemeMode;
  setTheme: (mode: ThemeMode) => void;
  toggleTheme: () => void;
  soundEnabled: boolean;
  toggleSound: () => void;
  mounted: boolean;
}

const AppPreferencesContext = createContext<AppPreferencesContextValue | null>(null);

function applyThemeToDocument(mode: ThemeMode) {
  if (typeof document === "undefined") return;
  const root = document.documentElement;
  if (mode === "light") {
    root.classList.remove("dark");
    root.classList.add("light");
    root.style.colorScheme = "light";
  } else {
    root.classList.remove("light");
    root.classList.add("dark");
    root.style.colorScheme = "dark";
  }
}

export function AppPreferencesProvider({ children }: { children: React.ReactNode }) {
  const [language, setLanguageState] = useState<LanguageType>("english");
  const [theme, setThemeState] = useState<ThemeMode>("dark");
  const [soundEnabled, setSoundEnabledState] = useState<boolean>(true);
  const [mounted, setMounted] = useState(false);

  useEffect(() => {
    try {
      const savedLang = window.localStorage.getItem(LANG_STORAGE_KEY);
      if (savedLang === "english" || savedLang === "pidgin") {
        setLanguageState(savedLang);
      }
      const savedTheme = window.localStorage.getItem(THEME_STORAGE_KEY);
      if (savedTheme === "dark" || savedTheme === "light") {
        setThemeState(savedTheme);
        applyThemeToDocument(savedTheme);
      } else {
        applyThemeToDocument("dark");
      }
      const savedSound = window.localStorage.getItem(SOUND_STORAGE_KEY);
      if (savedSound === "false") {
        setSoundEnabledState(false);
      }
    } catch {
      applyThemeToDocument("dark");
    }
    setMounted(true);
  }, []);

  const toggleSound = useCallback(() => {
    setSoundEnabledState((prev) => {
      const next = !prev;
      try {
        window.localStorage.setItem(SOUND_STORAGE_KEY, String(next));
      } catch {
        // ignore storage errors
      }
      return next;
    });
  }, []);

  const setLanguage = useCallback((nextLang: LanguageType) => {
    setLanguageState(nextLang);
    try {
      window.localStorage.setItem(LANG_STORAGE_KEY, nextLang);
    } catch {
      // ignore storage errors
    }
  }, []);

  const setTheme = useCallback((nextTheme: ThemeMode) => {
    setThemeState(nextTheme);
    applyThemeToDocument(nextTheme);
    try {
      window.localStorage.setItem(THEME_STORAGE_KEY, nextTheme);
    } catch {
      // ignore storage errors
    }
  }, []);

  const toggleTheme = useCallback(() => {
    setTheme(theme === "dark" ? "light" : "dark");
  }, [theme, setTheme]);

  return (
    <AppPreferencesContext.Provider
      value={{
        language,
        setLanguage,
        t: TRANSLATIONS[language],
        theme,
        setTheme,
        toggleTheme,
        soundEnabled,
        toggleSound,
        mounted,
      }}
    >
      {children}
    </AppPreferencesContext.Provider>
  );
}

export function useAppPreferences(): AppPreferencesContextValue {
  const ctx = useContext(AppPreferencesContext);
  if (!ctx) {
    throw new Error("useAppPreferences must be used inside AppPreferencesProvider");
  }
  return ctx;
}
