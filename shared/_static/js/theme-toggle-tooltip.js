// Furo's view/edit icons use the title attribute for hover text. The theme
// toggle only has an aria-label, so give every toggle the same kind of tooltip.
(function () {
  function addThemeToggleTooltips() {
    document.querySelectorAll("button.theme-toggle").forEach(function (button) {
      button.title = "Toggle color theme";
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", addThemeToggleTooltips);
  } else {
    addThemeToggleTooltips();
  }
})();
