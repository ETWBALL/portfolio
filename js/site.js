(function () {
  "use strict";

  function setFilter(kind) {
    var items = document.querySelectorAll(".clist .ci");
    var buttons = document.querySelectorAll(".tabs button");
    var empty = document.getElementById("filter-empty");
    var visible = 0;

    items.forEach(function (item) {
      var match = kind === "all" || item.getAttribute("data-kind") === kind;
      item.hidden = !match;
      if (match) visible += 1;
    });

    buttons.forEach(function (button) {
      var active = button.getAttribute("data-filter") === kind;
      button.classList.toggle("on", active);
      button.setAttribute("aria-pressed", active ? "true" : "false");
    });

    if (empty) {
      empty.hidden = visible !== 0;
    }
  }

  var tabs = document.querySelector(".tabs");
  if (tabs) {
    tabs.addEventListener("click", function (event) {
      var button = event.target.closest("button[data-filter]");
      if (!button || !tabs.contains(button)) return;
      setFilter(button.getAttribute("data-filter"));
    });
  }

  var play = document.getElementById("intro-play");
  var status = document.getElementById("video-status");
  if (play && status) {
    play.addEventListener("click", function () {
      status.hidden = false;
      status.textContent = "Intro video coming soon.";
    });
  }
})();
