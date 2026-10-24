(() => {
  "use strict";
  const supported = new Set(["en", "pt-PT", "pt-BR"]);
  const resolveLocale = languages => {
    for (const language of languages) {
      try {
        const locale = new Intl.Locale(language.replaceAll("_", "-"));
        if (locale.language === "pt") return locale.region === "BR" ? "pt-BR" : "pt-PT";
        if (locale.language === "en") return "en";
      } catch { /* Ignore malformed browser language tags and continue. */ }
    }
    return "en";
  };
  const script = document.currentScript || document.querySelector("script[data-locale]");
  const current = script.dataset.locale;
  const key = "morphio.website.language";
  const save = locale => { try { localStorage.setItem(key, locale); } catch {} };
  document.querySelectorAll("[data-language]").forEach(link => {
    link.addEventListener("click", () => save(link.dataset.language));
  });
  const explicit = new URLSearchParams(location.search).get("lang");
  if (supported.has(explicit)) {
    save(explicit);
    if (explicit === current) return;
  }
  // A regional URL is an explicit choice and is never overridden by the browser.
  if (current !== "en" && !supported.has(explicit)) return;
  let saved;
  try { saved = localStorage.getItem(key); } catch {}
  const selected = supported.has(explicit) ? explicit : supported.has(saved) ? saved : resolveLocale(navigator.languages || [navigator.language]);
  if (selected === current) return;
  const base = new URL(".", script.src);
  const path = (selected === "en" ? "" : selected + "/") + script.dataset.route;
  const target = new URL(path, base);
  target.hash = location.hash;
  location.replace(target.href);
})();
