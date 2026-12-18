// The home page's pre-flight checklist.
//
// Without this script the boxes still tick; with it, the page counts them,
// fills the gauge, sends the rocket up when the list is complete, and
// remembers the ticks in this browser. Nothing leaves the page.
(function () {
  "use strict";

  var STORAGE_KEY = "djangorocket:preflight";

  var root = document.querySelector("[data-preflight]");
  if (!root) return;

  var boxes = Array.prototype.slice.call(
    root.querySelectorAll("[data-preflight-check]")
  );
  var segments = root.querySelectorAll(".dr-preflight__gauge span");
  var footer = root.querySelector("[data-preflight-footer]");
  var status = root.querySelector("[data-preflight-status]");
  var go = root.querySelector("[data-preflight-go]");
  var reset = root.querySelector("[data-preflight-reset]");

  // Storage can be missing, full or forbidden. The list works without it.
  function load() {
    try {
      var saved = JSON.parse(window.localStorage.getItem(STORAGE_KEY));
      return Array.isArray(saved) ? saved : [];
    } catch (error) {
      return [];
    }
  }

  function save(done) {
    try {
      window.localStorage.setItem(STORAGE_KEY, JSON.stringify(done));
    } catch (error) {
      /* Not remembered, and that is all. */
    }
  }

  function done() {
    return boxes
      .filter(function (box) {
        return box.checked;
      })
      .map(function (box) {
        return box.getAttribute("data-preflight-check");
      });
  }

  function render(settled) {
    var count = done().length;
    var complete = count === boxes.length;

    for (var i = 0; i < segments.length; i += 1) {
      segments[i].classList.toggle("is-on", i < count);
    }

    status.textContent = complete
      ? "All systems go."
      : count + " of " + boxes.length + " done";
    go.hidden = !complete;
    reset.hidden = count === 0;

    root.classList.toggle("is-go", complete);
    // "Settled" means the list was already complete when the page opened,
    // so the launch is not replayed on every visit.
    root.classList.toggle("is-settled", complete && settled);
  }

  var saved = load();
  boxes.forEach(function (box) {
    box.checked = saved.indexOf(box.getAttribute("data-preflight-check")) !== -1;
    box.addEventListener("change", function () {
      save(done());
      render(false);
    });
  });

  reset.addEventListener("click", function () {
    boxes.forEach(function (box) {
      box.checked = false;
    });
    save([]);
    render(false);
    boxes[0].focus();
  });

  footer.hidden = false;
  render(true);
})();
