(function () {
  var NUMERIC_KEYS = { stage: true };

  function valueFor(item, key) {
    return item.dataset[key] || "";
  }

  function compareValues(a, b, key, direction) {
    var left = valueFor(a, key);
    var right = valueFor(b, key);

    if (NUMERIC_KEYS[key]) {
      var leftNum = Number.parseFloat(left);
      var rightNum = Number.parseFloat(right);
      if (Number.isNaN(leftNum)) leftNum = direction === "asc" ? Number.MAX_SAFE_INTEGER : Number.MIN_SAFE_INTEGER;
      if (Number.isNaN(rightNum)) rightNum = direction === "asc" ? Number.MAX_SAFE_INTEGER : Number.MIN_SAFE_INTEGER;
      return leftNum - rightNum;
    }

    return left.localeCompare(right, undefined, {
      numeric: true,
      sensitivity: "base"
    });
  }

  function sortBlock(block) {
    var list = block.querySelector("[data-sortable-documents]");
    var keySelect = block.querySelector("[data-sort-key]");
    var dirSelect = block.querySelector("[data-sort-dir]");
    if (!list || !keySelect || !dirSelect) return;

    var key = keySelect.value;
    var direction = dirSelect.value;
    var items = Array.prototype.slice.call(list.querySelectorAll("li"));

    items.sort(function (a, b) {
      var result = compareValues(a, b, key, direction);
      if (result === 0) {
        result = compareValues(a, b, "name", "asc");
      }
      return direction === "desc" ? -result : result;
    });

    items.forEach(function (item) {
      list.appendChild(item);
    });
  }

  function initSorters() {
    document.querySelectorAll("[data-document-list-block]").forEach(function (block) {
      block.querySelectorAll("select").forEach(function (select) {
        select.addEventListener("change", function () {
          sortBlock(block);
        });
      });
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initSorters);
  } else {
    initSorters();
  }
})();
