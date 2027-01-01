// Model index: search, type filter, and "only models with files".
// The full list is in the HTML; this script only hides what does not match.
(function () {
  "use strict";

  var search = document.getElementById("model-search");
  var onlyFiles = document.getElementById("only-files");
  var count = document.getElementById("finder-count");
  var empty = document.getElementById("finder-empty");
  var list = document.getElementById("series-list");
  if (!search || !list) return;

  var buttons = Array.prototype.slice.call(document.querySelectorAll(".seg"));
  var seriesRows = Array.prototype.slice.call(list.querySelectorAll(".series"));
  var total = list.querySelectorAll(".chip").length;
  var group = "all";

  function squash(text) {
    return text.toLowerCase().replace(/[\s\-_]+/g, "");
  }

  function apply() {
    var query = squash(search.value);
    var shown = 0;

    seriesRows.forEach(function (row) {
      var groupMatch = group === "all" || row.getAttribute("data-group") === group;
      var visibleInRow = 0;
      Array.prototype.forEach.call(row.querySelectorAll(".chip"), function (chip) {
        var match =
          groupMatch &&
          (!query || squash(chip.getAttribute("data-search")).indexOf(query) !== -1) &&
          (!onlyFiles.checked || chip.getAttribute("data-files") === "1");
        chip.parentNode.hidden = !match;
        if (match) visibleInRow += 1;
      });
      row.hidden = visibleInRow === 0;
      shown += visibleInRow;
    });

    empty.hidden = shown !== 0;
    count.textContent =
      shown === total ? "Showing all " + total + " models" : "Showing " + shown + " of " + total + " models";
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

  search.addEventListener("input", apply);
  onlyFiles.addEventListener("change", apply);
  apply();
})();
