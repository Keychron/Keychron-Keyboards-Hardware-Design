// Model index: search, filters by type, firmware and part, "only models with
// files", and opening series. The full list is in the HTML as one closed
// <details> per series; this script hides what does not match and opens the
// series that a search finds.
(function () {
  "use strict";

  var search = document.getElementById("model-search");
  var onlyFiles = document.getElementById("only-files");
  var count = document.getElementById("finder-count");
  var empty = document.getElementById("finder-empty");
  var list = document.getElementById("series-list");
  var toggle = document.getElementById("series-toggle");
  if (!search || !list) return;

  var buttons = Array.prototype.slice.call(document.querySelectorAll(".seg[data-group]"));
  var firmwareButtons = Array.prototype.slice.call(document.querySelectorAll(".seg[data-firmware]"));
  var partButtons = Array.prototype.slice.call(document.querySelectorAll(".seg[data-part]"));
  var seriesRows = Array.prototype.slice.call(list.querySelectorAll(".series"));
  var total = list.querySelectorAll(".chip").length;
  var group = "all";
  // Filters add up: a model has to match all of them.
  var firmware = "";
  var parts = [];
  // A search, or a filter that leaves only a few series, opens what it finds.
  var AUTO_OPEN_MAX_SERIES = 6;
  var autoOpened = false;
  // Series the visitor opened by hand. Opening matches automatically does not
  // touch this, so clearing the search puts the index back as it was.
  var opened = [];

  function squash(text) {
    return text.toLowerCase().replace(/[\s\-_]+/g, "");
  }

  function remember(row, isOpen) {
    var at = opened.indexOf(row);
    if (isOpen && at === -1) opened.push(row);
    if (!isOpen && at !== -1) opened.splice(at, 1);
  }

  function visibleRows() {
    return seriesRows.filter(function (row) {
      return !row.hidden;
    });
  }

  function updateToggle() {
    if (!toggle) return;
    var rows = visibleRows();
    var allOpen = rows.length > 0 && rows.every(function (row) {
      return row.open;
    });
    toggle.hidden = rows.length === 0;
    toggle.textContent = allOpen ? "Close all series" : "Open all series";
    toggle.setAttribute("aria-expanded", allOpen ? "true" : "false");
  }

  function has(chip, name, value) {
    return chip.getAttribute(name).split("|").indexOf(value) !== -1;
  }

  function apply() {
    var query = squash(search.value);
    var shown = 0;
    var rowsShown = 0;

    seriesRows.forEach(function (row) {
      var groupMatch = group === "all" || row.getAttribute("data-group") === group;
      var visibleInRow = 0;
      Array.prototype.forEach.call(row.querySelectorAll(".chip"), function (chip) {
        var match =
          groupMatch &&
          (!query || squash(chip.getAttribute("data-search")).indexOf(query) !== -1) &&
          (!onlyFiles.checked || chip.getAttribute("data-files") === "1") &&
          (!firmware || has(chip, "data-firmware", firmware)) &&
          parts.every(function (part) {
            return has(chip, "data-parts", part);
          });
        chip.parentNode.hidden = !match;
        if (match) visibleInRow += 1;
      });
      row.hidden = visibleInRow === 0;
      shown += visibleInRow;
      if (visibleInRow) rowsShown += 1;

      var label = row.querySelector(".series-n");
      if (label) {
        var models = visibleInRow || Number(label.getAttribute("data-total"));
        label.textContent = models + (models === 1 ? " model" : " models");
      }
    });

    var filtered = group !== "all" || Boolean(firmware) || parts.length > 0;
    var auto = Boolean(query) || (filtered && rowsShown <= AUTO_OPEN_MAX_SERIES);
    if (auto || autoOpened) {
      seriesRows.forEach(function (row) {
        row.open = auto ? !row.hidden : opened.indexOf(row) !== -1;
      });
    }
    autoOpened = auto;

    empty.hidden = shown !== 0;
    count.textContent =
      shown === total ? "Showing all " + total + " models" : "Showing " + shown + " of " + total + " models";
    updateToggle();
  }

  buttons.forEach(function (button) {
    button.addEventListener("click", function () {
      group = button.getAttribute("data-group");
      buttons.forEach(function (other) {
        other.setAttribute("aria-pressed", other === button ? "true" : "false");
      });
      apply();
    });
  });

  // One firmware at a time; pressing it again clears it.
  firmwareButtons.forEach(function (button) {
    button.addEventListener("click", function () {
      var kind = button.getAttribute("data-firmware");
      firmware = firmware === kind ? "" : kind;
      firmwareButtons.forEach(function (other) {
        other.setAttribute("aria-pressed", other.getAttribute("data-firmware") === firmware ? "true" : "false");
      });
      apply();
    });
  });

  // Any number of parts; each one narrows the list further.
  partButtons.forEach(function (button) {
    button.addEventListener("click", function () {
      var part = button.getAttribute("data-part");
      var at = parts.indexOf(part);
      if (at === -1) parts.push(part);
      else parts.splice(at, 1);
      button.setAttribute("aria-pressed", at === -1 ? "true" : "false");
      apply();
    });
  });

  seriesRows.forEach(function (row) {
    var summary = row.querySelector("summary");
    if (!summary) return;
    // A click on the row flips it right after this handler, so the new state is the opposite.
    summary.addEventListener("click", function () {
      remember(row, !row.open);
    });
    row.addEventListener("toggle", updateToggle);
  });

  if (toggle) {
    toggle.addEventListener("click", function () {
      var rows = visibleRows();
      var open = !rows.every(function (row) {
        return row.open;
      });
      rows.forEach(function (row) {
        row.open = open;
        remember(row, open);
      });
      updateToggle();
    });
  }

  // "/" jumps to the search, unless the visitor is already typing somewhere.
  document.addEventListener("keydown", function (event) {
    if (event.key !== "/" || event.ctrlKey || event.metaKey || event.altKey || event.target === search) return;
    event.preventDefault();
    search.focus();
  });

  search.addEventListener("input", apply);
  onlyFiles.addEventListener("change", apply);
  apply();
})();
