(function () {
  var STORAGE_KEY = "ducofex-language";
  var DEFAULT_LANG = "en";

  function getCurrentLanguage() {
    try {
      var stored = localStorage.getItem(STORAGE_KEY);
      if (stored === "tr" || stored === "en") {
        return stored;
      }
      return DEFAULT_LANG;
    } catch (error) {
      return DEFAULT_LANG;
    }
  }

  function setStoredLanguage(lang) {
    try {
      localStorage.setItem(STORAGE_KEY, lang);
    } catch (error) {
      return;
    }
  }

  function applyLanguage(lang) {
    var safeLang = lang === "tr" ? "tr" : "en";
    document.documentElement.lang = safeLang;

    var nodes = document.querySelectorAll("[data-i18n-tr][data-i18n-en]");
    nodes.forEach(function (node) {
      var value = node.getAttribute("data-i18n-" + safeLang);
      if (value === null) return;
      if (node.tagName === "META") {
        node.setAttribute("content", value);
      } else {
        node.textContent = value;
      }
    });

    var ariaNodes = document.querySelectorAll("[data-i18n-aria-tr][data-i18n-aria-en]");
    ariaNodes.forEach(function (node) {
      var ariaValue = node.getAttribute("data-i18n-aria-" + safeLang);
      if (ariaValue !== null) {
        node.setAttribute("aria-label", ariaValue);
      }
    });

    var placeholderNodes = document.querySelectorAll("[data-i18n-placeholder-tr][data-i18n-placeholder-en]");
    placeholderNodes.forEach(function (node) {
      var phValue = node.getAttribute("data-i18n-placeholder-" + safeLang);
      if (phValue !== null) {
        node.setAttribute("placeholder", phValue);
      }
    });

    var buttons = document.querySelectorAll("[data-lang-toggle]");
    buttons.forEach(function (button) {
      var isActive = button.getAttribute("data-lang-toggle") === safeLang;
      button.classList.toggle("is-active", isActive);
      button.setAttribute("aria-pressed", isActive ? "true" : "false");
    });
  }

  document.addEventListener("DOMContentLoaded", function () {
    var currentLanguage = getCurrentLanguage();

    document.querySelectorAll("[data-lang-toggle]").forEach(function (button) {
      button.addEventListener("click", function () {
        var selectedLanguage = button.getAttribute("data-lang-toggle");
        setStoredLanguage(selectedLanguage);
        applyLanguage(selectedLanguage);
      });
    });

    applyLanguage(currentLanguage);
  });
})();
