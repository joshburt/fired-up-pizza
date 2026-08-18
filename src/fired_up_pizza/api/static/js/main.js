// Fired Up Pizza — vanilla JS
// No framework, no bundler, no build step.

(function () {
  "use strict";

  document.addEventListener("DOMContentLoaded", function () {
    // Highlight the price on each pizza card on hover
    var cards = document.querySelectorAll("[data-testid^='pizza-card-']");
    cards.forEach(function (card) {
      card.addEventListener("mouseenter", function () {
        var price = card.querySelector("[data-testid^='pizza-price-']");
        if (price) {
          price.style.color = "#e67e22";
        }
      });
      card.addEventListener("mouseleave", function () {
        var price = card.querySelector("[data-testid^='pizza-price-']");
        if (price) {
          price.style.color = "";
        }
      });
    });
  });
})();