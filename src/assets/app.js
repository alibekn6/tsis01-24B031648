/* Recipient of the contact form. Replace when a public address is chosen. */
const CONTACT_EMAIL = "TODO-public-email@example.com";

(function () {
  "use strict";

  var LANGS = ["kk", "ru", "en"];
  var STORAGE_KEY = "lang";
  var root = document.documentElement;
  var currentLang = "en";
  var renderForm = function () {};

  root.classList.add("js");

  function t(key) {
    return window.I18N[currentLang][key];
  }

  /* ---------- Language switcher ---------- */

  function isLang(code) {
    return LANGS.indexOf(code) !== -1;
  }

  function readStored() {
    try {
      return window.localStorage.getItem(STORAGE_KEY);
    } catch (e) {
      return null;
    }
  }

  function store(code) {
    try {
      window.localStorage.setItem(STORAGE_KEY, code);
    } catch (e) {
      /* Storage is blocked: the choice lasts until the page is closed. */
    }
  }

  function initialLang() {
    var fromQuery = new URLSearchParams(window.location.search).get("lang");
    if (isLang(fromQuery)) return fromQuery;

    var stored = readStored();
    if (isLang(stored)) return stored;

    var preferred = navigator.languages || [];
    for (var i = 0; i < preferred.length; i++) {
      var prefix = String(preferred[i]).slice(0, 2).toLowerCase();
      if (isLang(prefix)) return prefix;
    }
    return "en";
  }

  function setLang(code) {
    currentLang = code;
    root.lang = code;

    document.querySelectorAll("[data-i18n]").forEach(function (el) {
      var text = t(el.getAttribute("data-i18n"));
      if (text !== undefined) el.textContent = text;
    });

    /* Format: "attr:key", several pairs separated by ";". */
    document.querySelectorAll("[data-i18n-attr]").forEach(function (el) {
      el.getAttribute("data-i18n-attr").split(";").forEach(function (pair) {
        var parts = pair.split(":");
        if (parts.length !== 2) return;
        var text = t(parts[1].trim());
        if (text !== undefined) el.setAttribute(parts[0].trim(), text);
      });
    });

    /* The meta description is covered by data-i18n-attr above. */
    var title = document.querySelector("title");
    document.title = t(title.getAttribute("data-i18n"));

    document.querySelectorAll("[data-lang]").forEach(function (button) {
      button.setAttribute("aria-pressed", String(button.getAttribute("data-lang") === code));
    });

    store(code);
    renderForm();
  }

  /* Keeps an existing ?lang= in step, so a reload does not undo the choice. */
  function updateQuery(code) {
    var url = new URL(window.location.href);
    if (!url.searchParams.has("lang")) return;
    url.searchParams.set("lang", code);
    window.history.replaceState(null, "", url);
  }

  function initLanguage() {
    document.querySelectorAll("[data-lang]").forEach(function (button) {
      button.addEventListener("click", function () {
        var code = button.getAttribute("data-lang");
        setLang(code);
        updateQuery(code);
      });
    });
    setLang(initialLang());
  }

  /* ---------- Mobile menu ---------- */

  function initMenu() {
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

    window.matchMedia("(min-width: 720px)").addEventListener("change", function () {
      setOpen(false);
    });
  }

  /* ---------- Contact form ---------- */

  function initForm() {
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

    function showError(field, invalid) {
      field.invalid = invalid;
      if (invalid) {
        field.input.setAttribute("aria-invalid", "true");
      } else {
        field.input.removeAttribute("aria-invalid");
      }
    }

    /* Texts are read from the dictionary here, so they follow the language. */
    renderForm = function () {
      fields.forEach(function (field) {
        var error = document.getElementById(field.input.id + "-error");
        error.textContent = field.invalid ? t(field.errorKey) : "";
        error.hidden = !field.invalid;
      });
      note.hidden = draftUrl === "";
      noteText.textContent = draftUrl ? t("form.note") : "";
      noteAddress.textContent = draftUrl ? CONTACT_EMAIL : "";
      if (draftUrl) {
        noteAddress.href = draftUrl;
      } else {
        noteAddress.removeAttribute("href");
      }
    };

    fields.forEach(function (field) {
      field.input.addEventListener("input", function () {
        if (field.invalid && field.isValid(field.input.value.trim())) {
          showError(field, false);
          renderForm();
        }
      });
    });

    form.addEventListener("submit", function (event) {
      event.preventDefault();
      draftUrl = "";

      var firstInvalid = null;
      fields.forEach(function (field) {
        var invalid = !field.isValid(field.input.value.trim());
        showError(field, invalid);
        if (invalid && !firstInvalid) firstInvalid = field.input;
      });

      if (firstInvalid) {
        renderForm();
        firstInvalid.focus();
        return;
      }

      var name = fields[0].input.value.trim();
      var email = fields[1].input.value.trim();
      var message = fields[2].input.value.trim().replace(/\r\n|\r|\n/g, "\r\n");
      var body = message + "\r\n\r\n" +
        t("form.name") + ": " + name + "\r\n" +
        t("form.email") + ": " + email;

      draftUrl = "mailto:" + CONTACT_EMAIL +
        "?subject=" + encodeURIComponent(t("form.subject") + ": " + name) +
        "&body=" + encodeURIComponent(body);

      renderForm();
      window.location.href = draftUrl;
    });

    /* Disabled in the HTML so that nothing can be submitted without this script. */
    form.querySelector('[type="submit"]').disabled = false;
  }

  /* ---------- Section reveal ---------- */

  function initReveal() {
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

  /* The sticky header gets taller when its items wrap (enlarged text, tablet
     widths). The menu panel height and the anchor offset in style.css both read
     --header-offset, so it is kept equal to the real header height. */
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

  initForm();
  initLanguage();
  initMenu();
  initReveal();
  initHeaderOffset();
})();
