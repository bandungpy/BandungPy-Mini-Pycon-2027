(() => {
  const toggle = document.querySelector("[data-language-toggle]");
  const supportedLanguages = ["en", "id"];
  const storageKey = "bandungpy-language";

  if (!toggle) {
    return;
  }

  const setLanguage = (language) => {
    const activeLanguage = supportedLanguages.includes(language) ? language : "en";
    document.documentElement.lang = activeLanguage;

    document.querySelectorAll("[data-en][data-id]").forEach((element) => {
      const translation = element.dataset[activeLanguage];
      if (translation !== undefined) {
        element.textContent = translation;
      }
    });

    const nextLanguage = activeLanguage === "en" ? "id" : "en";
    const currentToggle = document.querySelector("[data-language-toggle]");
    if (currentToggle) {
      currentToggle.textContent = activeLanguage.toUpperCase();
      currentToggle.setAttribute(
        "aria-label",
        nextLanguage === "id" ? "Ganti bahasa ke Bahasa Indonesia" : "Switch language to English",
      );
      currentToggle.setAttribute(
        "title",
        nextLanguage === "id" ? "Ganti bahasa ke Bahasa Indonesia" : "Switch language to English",
      );
    }
    updateMenuLabel();
    try {
      window.localStorage.setItem(storageKey, activeLanguage);
    } catch {
      // Changing languages remains available even when storage is disabled.
    }
  };

  const updateMenuLabel = () => {
    const menuToggle = document.querySelector("[data-menu-toggle]");
    if (!menuToggle) {
      return;
    }

    const isExpanded = menuToggle.getAttribute("aria-expanded") === "true";
    const language = document.documentElement.lang;
    const label =
      language === "id"
        ? isExpanded
          ? "Tutup navigasi"
          : "Buka navigasi"
        : isExpanded
          ? "Close navigation"
          : "Open navigation";
    menuToggle.setAttribute("aria-label", label);
  };

  let initialLanguage = "en";
  try {
    initialLanguage = window.localStorage.getItem(storageKey) || "en";
  } catch {
    // The page still works in English if browser storage is unavailable.
  }

  setLanguage(initialLanguage);
  document.addEventListener("click", (event) => {
    const target = event.target;
    if (!(target instanceof Element)) {
      return;
    }
    const clickedLanguageToggle = target.closest("[data-language-toggle]");
    if (clickedLanguageToggle) {
      setLanguage(document.documentElement.lang === "en" ? "id" : "en");
      return;
    }

    const clickedMenuToggle = target.closest("[data-menu-toggle]");
    if (clickedMenuToggle) {
      const header = clickedMenuToggle.closest(".site-header");
      if (!header) {
        return;
      }
      const isExpanded = clickedMenuToggle.getAttribute("aria-expanded") === "true";
      header.classList.toggle("menu-open", !isExpanded);
      clickedMenuToggle.setAttribute("aria-expanded", String(!isExpanded));
      updateMenuLabel();
      return;
    }

    if (target.closest(".site-nav a")) {
      const header = target.closest(".site-header");
      const menuToggle = header?.querySelector("[data-menu-toggle]");
      if (header && menuToggle) {
        header.classList.remove("menu-open");
        menuToggle.setAttribute("aria-expanded", "false");
        updateMenuLabel();
      }
    }
  });
  document.body.addEventListener("htmx:afterSettle", () => {
    let activeLanguage = "en";
    try {
      activeLanguage = window.localStorage.getItem(storageKey) || "en";
    } catch {
      // Default to English if storage is unavailable.
    }
    setLanguage(activeLanguage);
  });
})();
