(function () {
  "use strict";

  var csrfToken = "";
  var currentFields = [];

  var statusBanner = document.getElementById("status-banner");
  var loginView = document.getElementById("login-view");
  var workspaceView = document.getElementById("workspace-view");
  var logoutBtn = document.getElementById("logout-btn");
  var defaultPwWarning = document.getElementById("default-pw-warning");
  var pageSelect = document.getElementById("page-select");
  var fieldFilter = document.getElementById("field-filter");
  var fieldsContainer = document.getElementById("page-fields-container");
  var placeholdersContainer = document.getElementById("placeholders-container");

  // Theme toggle
  var THEME_KEY = "ducofex-theme";
  var themeBtn = document.getElementById("theme-toggle");
  if (themeBtn) {
    themeBtn.addEventListener("click", function () {
      var html = document.documentElement;
      var nextLight = !html.classList.contains("light-theme");
      html.classList.toggle("light-theme", nextLight);
      html.classList.toggle("dark-theme", !nextLight);
      html.setAttribute("data-theme", nextLight ? "light" : "dark");
      var meta = document.querySelector('meta[name="color-scheme"]');
      if (meta) meta.setAttribute("content", nextLight ? "light" : "dark");
      try {
        localStorage.setItem(THEME_KEY, nextLight ? "light" : "dark");
      } catch (e) {}
    });
  }

  function showStatus(msg, isError) {
    statusBanner.textContent = msg;
    statusBanner.hidden = false;
    statusBanner.classList.toggle("is-error", Boolean(isError));
    statusBanner.classList.toggle("is-ok", !isError);
  }

  function clearStatus() {
    statusBanner.hidden = true;
    statusBanner.textContent = "";
  }

  async function apiCall(action, method, body, params) {
    var headers = { "Accept": "application/json" };
    if (method === "POST") {
      headers["Content-Type"] = "application/json";
      if (csrfToken) headers["X-CSRF-Token"] = csrfToken;
    }
    var url = "api.php?action=" + encodeURIComponent(action);
    if (params && typeof params === "object") {
      Object.keys(params).forEach(function (k) {
        url += "&" + encodeURIComponent(k) + "=" + encodeURIComponent(params[k]);
      });
    }
    var resp;
    try {
      resp = await fetch(url, {
        method: method,
        headers: headers,
        credentials: "same-origin",
        body: body ? JSON.stringify(body) : undefined
      });
    } catch (networkErr) {
      throw new Error("Cannot reach admin/api.php. Run on a PHP-enabled server (cPanel Apache/LiteSpeed or local `php -S`).");
    }

    var text = await resp.text();
    var data;
    try {
      data = JSON.parse(text);
    } catch (parseErr) {
      throw new Error("PHP execution is required for admin/api.php (received non-JSON response). On cPanel PHP runs automatically.");
    }

    if (!resp.ok || !data.ok) {
      throw new Error(data.error || ("Request failed (" + resp.status + ")"));
    }
    return data;
  }

  function attachSeoMeter(inputEl, meterEl, minLen, maxLen) {
    function update() {
      var len = inputEl.value.trim().length;
      meterEl.textContent = len + " chars (target " + minLen + "–" + maxLen + ")";
      var ok = len >= minLen && len <= maxLen;
      meterEl.classList.toggle("is-valid", ok);
      meterEl.classList.toggle("is-warn", !ok);
    }
    inputEl.addEventListener("input", update);
    update();
  }

  function renderPageFields() {
    var query = (fieldFilter.value || "").trim().toLowerCase();
    fieldsContainer.textContent = "";

    currentFields.forEach(function (field, idx) {
      if (query && field.id.toLowerCase().indexOf(query) === -1 && field.en.toLowerCase().indexOf(query) === -1 && field.tr.toLowerCase().indexOf(query) === -1) {
        return;
      }

      var card = document.createElement("div");
      card.className = "adm-edit-card";

      var header = document.createElement("div");
      header.className = "adm-edit-header";

      var keySpan = document.createElement("span");
      keySpan.className = "adm-edit-key";
      keySpan.textContent = field.id + " <" + field.tag + ">";
      header.appendChild(keySpan);

      if (field.is_placeholder) {
        var badge = document.createElement("span");
        badge.className = "dfx-status-tag";
        badge.textContent = "Owner Input Pending";
        header.appendChild(badge);
      }

      card.appendChild(header);

      var grid = document.createElement("div");
      grid.className = "adm-grid-2";

      var isTitle = field.id === "seo.title";
      var isDesc = field.id === "seo.description";
      var useInput = isTitle || field.en.length < 75;

      // EN column
      var enField = document.createElement("div");
      enField.className = "adm-field";
      var enId = "f-en-" + idx;
      var enLabel = document.createElement("label");
      enLabel.setAttribute("for", enId);
      enLabel.textContent = "English (EN)";
      enField.appendChild(enLabel);

      var enControl = document.createElement(useInput ? "input" : "textarea");
      enControl.id = enId;
      if (useInput) enControl.type = "text";
      enControl.value = field.en;
      enControl.addEventListener("input", function () {
        field.en = enControl.value;
      });
      enField.appendChild(enControl);

      if (isTitle || isDesc) {
        var enMeter = document.createElement("span");
        enMeter.className = "adm-char-meter";
        enField.appendChild(enMeter);
        attachSeoMeter(enControl, enMeter, isTitle ? 50 : 130, isTitle ? 60 : 155);
      }

      // TR column
      var trField = document.createElement("div");
      trField.className = "adm-field";
      var trId = "f-tr-" + idx;
      var trLabel = document.createElement("label");
      trLabel.setAttribute("for", trId);
      trLabel.textContent = "Turkish (TR)";
      trField.appendChild(trLabel);

      var trControl = document.createElement(useInput ? "input" : "textarea");
      trControl.id = trId;
      if (useInput) trControl.type = "text";
      trControl.value = field.tr;
      trControl.addEventListener("input", function () {
        field.tr = trControl.value;
      });
      trField.appendChild(trControl);

      if (isTitle || isDesc) {
        var trMeter = document.createElement("span");
        trMeter.className = "adm-char-meter";
        trField.appendChild(trMeter);
        attachSeoMeter(trControl, trMeter, isTitle ? 50 : 130, isTitle ? 60 : 155);
      }

      grid.appendChild(enField);
      grid.appendChild(trField);
      card.appendChild(grid);
      fieldsContainer.appendChild(card);
    });
  }

  async function loadSelectedPage() {
    var page = pageSelect.value;
    if (!page) return;
    try {
      var data = await apiCall("get_page", "GET", null, { page: page });
      currentFields = data.fields || [];
      renderPageFields();
    } catch (err) {
      showStatus(err.message, true);
    }
  }

  async function loadPlaceholders() {
    placeholdersContainer.textContent = "";
    try {
      var data = await apiCall("get_placeholders", "GET");
      var items = data.items || [];
      if (items.length === 0) {
        var done = document.createElement("p");
        done.textContent = "All [OWNER INPUT: ...] placeholders have been resolved.";
        placeholdersContainer.appendChild(done);
        return;
      }

      items.forEach(function (item, idx) {
        var card = document.createElement("div");
        card.className = "adm-edit-card";

        var header = document.createElement("div");
        header.className = "adm-edit-header";

        var keySpan = document.createElement("span");
        keySpan.className = "adm-edit-key";
        keySpan.textContent = item.page + " → " + item.id;
        header.appendChild(keySpan);

        var saveBtn = document.createElement("button");
        saveBtn.type = "button";
        saveBtn.className = "dfx-btn-secondary adm-visit-btn";
        saveBtn.textContent = "Save Row";
        header.appendChild(saveBtn);
        card.appendChild(header);

        var grid = document.createElement("div");
        grid.className = "adm-grid-2";

        var enDiv = document.createElement("div");
        enDiv.className = "adm-field";
        var enLbl = document.createElement("label");
        enLbl.setAttribute("for", "ph-en-" + idx);
        enLbl.textContent = "English (EN)";
        var enIn = document.createElement("input");
        enIn.type = "text";
        enIn.id = "ph-en-" + idx;
        enIn.value = item.en;
        enDiv.appendChild(enLbl);
        enDiv.appendChild(enIn);

        var trDiv = document.createElement("div");
        trDiv.className = "adm-field";
        var trLbl = document.createElement("label");
        trLbl.setAttribute("for", "ph-tr-" + idx);
        trLbl.textContent = "Turkish (TR)";
        var trIn = document.createElement("input");
        trIn.type = "text";
        trIn.id = "ph-tr-" + idx;
        trIn.value = item.tr;
        trDiv.appendChild(trLbl);
        trDiv.appendChild(trIn);

        grid.appendChild(enDiv);
        grid.appendChild(trDiv);
        card.appendChild(grid);
        placeholdersContainer.appendChild(card);

        saveBtn.addEventListener("click", async function () {
          var edits = {};
          edits[item.id] = { en: enIn.value, tr: trIn.value };
          try {
            await apiCall("save_page", "POST", { page: item.page, edits: edits });
            showStatus("Saved " + item.id + " on " + item.page + ".", false);
            await loadPlaceholders();
            if (pageSelect.value === item.page) {
              await loadSelectedPage();
            }
          } catch (err) {
            showStatus(err.message, true);
          }
        });
      });
    } catch (err) {
      showStatus(err.message, true);
    }
  }

  async function loadGlobals() {
    try {
      var data = await apiCall("get_globals", "GET");
      var g = data.globals || {};
      document.getElementById("g-email").value = g.email || "";
      document.getElementById("g-youtube").value = g.youtube || "";
      document.getElementById("g-instagram").value = g.instagram || "";
      document.getElementById("g-linkedin").value = g.linkedin || "";
      document.getElementById("g-x").value = g.x || "";
      document.getElementById("g-github").value = g.github || "";
    } catch (err) {
      showStatus(err.message, true);
    }
  }

  function enterWorkspace(statusData) {
    csrfToken = statusData.csrf_token || csrfToken;
    loginView.hidden = true;
    workspaceView.hidden = false;
    logoutBtn.hidden = false;
    defaultPwWarning.hidden = !statusData.is_default_password;

    pageSelect.textContent = "";
    (statusData.pages || []).forEach(function (p) {
      var opt = document.createElement("option");
      opt.value = p;
      opt.textContent = p;
      pageSelect.appendChild(opt);
    });

    loadSelectedPage();
    loadPlaceholders();
    loadGlobals();
  }

  // Tabs
  var tabs = document.querySelectorAll('[role="tab"]');
  tabs.forEach(function (tab) {
    tab.addEventListener("click", function () {
      var targetId = tab.getAttribute("aria-controls");
      tabs.forEach(function (t) {
        var active = t === tab;
        t.classList.toggle("is-active", active);
        t.setAttribute("aria-selected", active ? "true" : "false");
        var panel = document.getElementById(t.getAttribute("aria-controls"));
        if (panel) panel.hidden = !active;
      });
      if (targetId === "panel-placeholders") loadPlaceholders();
    });
  });

  // Event handlers
  document.getElementById("login-form").addEventListener("submit", async function (e) {
    e.preventDefault();
    clearStatus();
    var pwInput = document.getElementById("admin-password");
    try {
      var res = await apiCall("login", "POST", { password: pwInput.value });
      pwInput.value = "";
      enterWorkspace(res);
    } catch (err) {
      showStatus(err.message, true);
    }
  });

  logoutBtn.addEventListener("click", async function () {
    try {
      await apiCall("logout", "POST", {});
    } catch (e) {}
    workspaceView.hidden = true;
    logoutBtn.hidden = true;
    loginView.hidden = false;
    showStatus("Signed out.", false);
  });

  pageSelect.addEventListener("change", loadSelectedPage);
  fieldFilter.addEventListener("input", renderPageFields);

  document.getElementById("save-page-btn").addEventListener("click", async function () {
    var page = pageSelect.value;
    var edits = {};
    currentFields.forEach(function (f) {
      edits[f.id] = { en: f.en, tr: f.tr };
    });
    try {
      var res = await apiCall("save_page", "POST", { page: page, edits: edits });
      currentFields = res.fields || [];
      renderPageFields();
      showStatus("Published changes directly to " + page + " and updated sitemap.xml.", false);
    } catch (err) {
      showStatus(err.message, true);
    }
  });

  document.getElementById("globals-form").addEventListener("submit", async function (e) {
    e.preventDefault();
    try {
      await apiCall("save_globals", "POST", {
        globals: {
          email: document.getElementById("g-email").value,
          youtube: document.getElementById("g-youtube").value,
          instagram: document.getElementById("g-instagram").value,
          linkedin: document.getElementById("g-linkedin").value,
          x: document.getElementById("g-x").value,
          github: document.getElementById("g-github").value
        }
      });
      showStatus("Updated global channels across all 10 pages and Organization JSON-LD.", false);
      if (pageSelect.value === "contact-us.html") loadSelectedPage();
    } catch (err) {
      showStatus(err.message, true);
    }
  });

  document.getElementById("password-form").addEventListener("submit", async function (e) {
    e.preventDefault();
    var cur = document.getElementById("pw-current");
    var nw = document.getElementById("pw-new");
    var cf = document.getElementById("pw-confirm");
    try {
      var res = await apiCall("change_password", "POST", {
        current_password: cur.value,
        new_password: nw.value,
        confirm_password: cf.value
      });
      csrfToken = res.csrf_token || csrfToken;
      cur.value = "";
      nw.value = "";
      cf.value = "";
      defaultPwWarning.hidden = true;
      showStatus(res.message || "Password updated.", false);
    } catch (err) {
      showStatus(err.message, true);
    }
  });

  // Initial check
  (async function init() {
    try {
      var st = await apiCall("status", "GET");
      csrfToken = st.csrf_token || "";
      if (st.authenticated) {
        enterWorkspace(st);
      }
    } catch (err) {
      showStatus(err.message, true);
    }
  })();
})();
