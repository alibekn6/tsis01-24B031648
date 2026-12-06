/* ---------- Configuration ---------- */

/* Recipient of the contact form: the public address shown in the Contact section.
   Global on purpose: check T-25 in tests/check_site.py reads it by this name. */
const CONTACT_EMAIL = "al_anuarbek@kbtu.kz";

(function () {
  "use strict";

  var CONFIG = {
    recipient: CONTACT_EMAIL,
    languages: ["kk", "ru", "en", "zh"],
    defaultLanguage: "en",
    storageKey: "lang"
  };

  var root = document.documentElement;

  /* Without the dictionary (i18n.js failed to load) the page stays as it is
     without JavaScript: English text, section links visible, form disabled. */
  if (!window.I18N) return;

  /* ---------- Language switcher ---------- */

  /* Owns the current language: chooses it, translates the page, remembers the
     choice and tells the listeners that it changed. */
  var languageSwitcher = (function () {
    var currentLang = CONFIG.defaultLanguage;
    var listeners = [];
    var warned = {}; /* "language:key" pairs already reported */

    function isSupported(code) {
      return CONFIG.languages.indexOf(code) !== -1;
    }

    function readStored() {
      try {
        return window.localStorage.getItem(CONFIG.storageKey);
      } catch (e) {
        return null;
      }
    }

    function store(code) {
      try {
        window.localStorage.setItem(CONFIG.storageKey, code);
      } catch (e) {
        /* Storage is blocked: the choice lasts until the page is closed. */
      }
    }

    /* Order: ?lang=, stored choice, browser languages, default. */
    function initialLang() {
      var fromQuery = new URLSearchParams(window.location.search).get("lang");
      if (isSupported(fromQuery)) return fromQuery;

      var stored = readStored();
      if (isSupported(stored)) return stored;

      var preferred = navigator.languages || [];
      for (var i = 0; i < preferred.length; i++) {
        var prefix = String(preferred[i]).slice(0, 2).toLowerCase();
        if (isSupported(prefix)) return prefix;
      }
      return CONFIG.defaultLanguage;
    }

    /* Returns undefined for a missing key and reports it once. */
    function t(key) {
      var text = (window.I18N[currentLang] || {})[key];
      var id = currentLang + ":" + key;
      if (text === undefined && !warned[id]) {
        warned[id] = true;
        console.warn('Missing translation: key "' + key + '", language "' + currentLang + '"');
      }
      return text;
    }

    /* Includes <title>, so this also sets document.title. */
    function translateTexts() {
      document.querySelectorAll("[data-i18n]").forEach(function (el) {
        var text = t(el.getAttribute("data-i18n"));
        if (text !== undefined) el.textContent = text;
      });
    }

    /* Format: "attr:key", several pairs separated by ";".
       Includes the meta description. */
    function translateAttributes() {
      document.querySelectorAll("[data-i18n-attr]").forEach(function (el) {
        el.getAttribute("data-i18n-attr").split(";").forEach(function (pair) {
          var parts = pair.split(":");
          if (parts.length !== 2) return;
          var text = t(parts[1].trim());
          if (text !== undefined) el.setAttribute(parts[0].trim(), text);
        });
      });
    }

    function markPressedButton() {
      document.querySelectorAll("[data-lang]").forEach(function (button) {
        button.setAttribute("aria-pressed", String(button.getAttribute("data-lang") === currentLang));
      });
    }

    function setLang(code) {
      currentLang = code;
      root.lang = code;
      translateTexts();
      translateAttributes();
      markPressedButton();
      store(code);
      listeners.forEach(function (listener) {
        listener();
      });
    }

    /* Keeps an existing ?lang= in step, so a reload does not undo the choice. */
    function updateQuery(code) {
      var url = new URL(window.location.href);
      if (!url.searchParams.has("lang")) return;
      url.searchParams.set("lang", code);
      window.history.replaceState(null, "", url);
    }

    /* The listener is called after every language change, including the first. */
    function onChange(listener) {
      listeners.push(listener);
    }

    function init() {
      document.querySelectorAll("[data-lang]").forEach(function (button) {
        button.addEventListener("click", function () {
          var code = button.getAttribute("data-lang");
          setLang(code);
          updateQuery(code);
        });
      });
      setLang(initialLang());
    }

    return { init: init, onChange: onChange, t: t };
  })();

  /* ---------- Mobile menu ---------- */

  /* Owns the open or closed state of the section links on narrow screens. */
  function initMobileMenu() {
    var button = document.querySelector('[data-testid="menu"]');
    var nav = document.getElementById("section-nav");
    if (!button || !nav) return;

    function setOpen(open) {
      button.setAttribute("aria-expanded", String(open));
      nav.classList.toggle("is-open", open);
    }

    function isOpen() {
      return button.getAttribute("aria-expanded") === "true";
    }

    button.addEventListener("click", function () {
      setOpen(!isOpen());
    });

    nav.addEventListener("click", function (event) {
      if (event.target.closest("a")) setOpen(false);
    });

    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape" && isOpen()) {
        setOpen(false);
        button.focus();
      }
    });

    /* Tabbing past the last link or clicking the page closes the panel, so it
       never stays open over the content. */
    nav.addEventListener("focusout", function (event) {
      var next = event.relatedTarget;
      if (isOpen() && next && !nav.contains(next) && next !== button) setOpen(false);
    });

    document.addEventListener("click", function (event) {
      if (isOpen() && !event.target.closest(".site-header")) setOpen(false);
    });

    window.matchMedia("(min-width: 720px)").addEventListener("change", function () {
      setOpen(false);
    });
  }

  /* ---------- Contact form ---------- */

  /* Owns validation, the error messages and the mailto: draft. */
  function initContactForm(language) {
    var form = document.getElementById("contact-form");
    if (!form) return;

    var fields = [
      {
        input: document.getElementById("name"),
        errorKey: "form.errorName",
        isValid: function (value) { return value !== ""; }
      },
      {
        input: document.getElementById("email"),
        errorKey: "form.errorEmail",
        isValid: function (value) { return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value); }
      },
      {
        input: document.getElementById("message"),
        errorKey: "form.errorMessage",
        isValid: function (value) { return value !== ""; }
      }
    ];
    var note = document.getElementById("form-note");
    var noteText = document.getElementById("form-note-text");
    var noteAddress = document.getElementById("form-note-address");
    var draftUrl = "";

    function valueOf(field) {
      return field.input.value.trim();
    }

    function setInvalid(field, invalid) {
      field.invalid = invalid;
      if (invalid) {
        field.input.setAttribute("aria-invalid", "true");
      } else {
        field.input.removeAttribute("aria-invalid");
      }
    }

    /* Marks every field and returns the first invalid input, or null. */
    function validateAll() {
      var firstInvalid = null;
      fields.forEach(function (field) {
        var invalid = !field.isValid(valueOf(field));
        setInvalid(field, invalid);
        if (invalid && !firstInvalid) firstInvalid = field.input;
      });
      return firstInvalid;
    }

    /* Texts are read from the dictionary here, so they follow the language. */
    function render() {
      fields.forEach(function (field) {
        var error = document.getElementById(field.input.id + "-error");
        error.textContent = field.invalid ? language.t(field.errorKey) : "";
        error.hidden = !field.invalid;
      });
      note.hidden = draftUrl === "";
      noteText.textContent = draftUrl ? language.t("form.note") : "";
      noteAddress.textContent = draftUrl ? CONFIG.recipient : "";
      /* The fallback link is the plain address: a long message makes the draft
         URL several thousand characters, which some mail programs refuse. */
      if (draftUrl) {
        noteAddress.href = "mailto:" + CONFIG.recipient;
        form.setAttribute("data-draft-url", draftUrl); /* read by test T-14 */
      } else {
        noteAddress.removeAttribute("href");
        form.removeAttribute("data-draft-url");
      }
    }

    function buildDraftUrl() {
      var name = valueOf(fields[0]);
      var email = valueOf(fields[1]);
      var message = valueOf(fields[2]).replace(/\r\n|\r|\n/g, "\r\n");
      var body = message + "\r\n\r\n" +
        language.t("form.name") + ": " + name + "\r\n" +
        language.t("form.email") + ": " + email;

      return "mailto:" + CONFIG.recipient +
        "?subject=" + encodeURIComponent(language.t("form.subject") + ": " + name) +
        "&body=" + encodeURIComponent(body);
    }

    fields.forEach(function (field) {
      field.input.addEventListener("input", function () {
        var changed = false;
        if (draftUrl) {
          draftUrl = ""; /* the prepared draft no longer matches the fields */
          changed = true;
        }
        if (field.invalid && field.isValid(valueOf(field))) {
          setInvalid(field, false);
          changed = true;
        }
        if (changed) render();
      });
    });

    form.addEventListener("submit", function (event) {
      event.preventDefault();

      var firstInvalid = validateAll();
      draftUrl = firstInvalid ? "" : buildDraftUrl();
      render();

      if (firstInvalid) {
        firstInvalid.focus();
      } else {
        window.location.href = draftUrl;
      }
    });

    language.onChange(function () {
      if (draftUrl) draftUrl = buildDraftUrl(); /* subject and labels in the new language */
      render();
    });

    /* Disabled in the HTML so that nothing can be submitted without this script. */
    form.querySelector('[type="submit"]').disabled = false;
  }

  /* ---------- Section reveal ---------- */

  /* Owns the fade-in of sections; does nothing if reduced motion is requested. */
  function initSectionReveal() {
    if (!("IntersectionObserver" in window)) return;
    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;

    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        entry.target.classList.add("is-visible");
        observer.unobserve(entry.target);
      });
    });

    document.querySelectorAll("[data-section]").forEach(function (section) {
      section.classList.add("reveal");
      observer.observe(section);
    });
  }

  /* ---------- Header offset ---------- */

  /* Owns --header-offset. The sticky header gets taller when its items wrap
     (enlarged text, tablet widths). The menu panel height and the anchor offset
     in style.css both read it, so it is kept equal to the real header height. */
  function initHeaderOffset() {
    var header = document.querySelector(".site-header");
    if (!header) return;

    function sync() {
      root.style.setProperty("--header-offset", header.offsetHeight + "px");
    }

    sync();
    if ("ResizeObserver" in window) {
      new ResizeObserver(sync).observe(header);
    } else {
      window.addEventListener("resize", sync);
    }
  }

  /* ---------- Start ---------- */

  root.classList.add("js");
  initContactForm(languageSwitcher); /* first, so that it hears the first change */
  languageSwitcher.init();
  initMobileMenu();
  initSectionReveal();
  initHeaderOffset();
})();
