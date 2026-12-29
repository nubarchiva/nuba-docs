// Los botones que pliegan el menú y la tabla de contenidos y ensanchan el texto. Lo elegido se guarda en el navegador;
// theme/main.html lo aplica antes de pintar la página. Sin JavaScript no hay botones y la guía se lee igual.
(function () {
  var root = document.documentElement;
  var icons = {
    menu: '<path d="M3 5h18v14H3zM9 5v14"/>',
    toc: '<path d="M3 5h18v14H3zM15 5v14"/>',
    wide: '<path d="M3 12h18M7 8l-4 4 4 4M17 8l4 4-4 4"/>',
    narrow: '<path d="M2 12h7M6 8l4 4-4 4M22 12h-7M18 8l-4 4 4 4"/>'
  };
  // Por debajo de este ancho, el de reading.css, el menú es un cajón y no se oculta
  var wide = window.matchMedia("(min-width: 76.25em)");
  function on(key) { return root.classList.contains("guide-" + key); }
  function button(key, host, off, active) {
    if (!host) return;
    var b = document.createElement("button");
    b.type = "button";
    var column = key === "wide" ? null : host.querySelector(".md-sidebar__scrollwrap");
    b.className = "guide-button" + (column ? "" : " guide-width");
    function paint() {
      var label = on(key) ? active : off;
      b.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true">' + icons[key === "wide" && on(key) ? "narrow" : key] + "</svg>";
      b.title = label;
      b.setAttribute("aria-label", label);
      if (column) wide.matches && on(key) ? column.setAttribute("inert", "") : column.removeAttribute("inert");
    }
    b.addEventListener("click", function () {
      root.classList.toggle("guide-" + key);
      try { on(key) ? localStorage.setItem("guide." + key, "1") : localStorage.removeItem("guide." + key); } catch (e) {}
      paint();
    });
    paint();
    if (column) { host.prepend(b); wide.addEventListener("change", paint); return; }
    var place = document.createElement("div");
    place.className = "guide-width-place";
    place.append(b);
    host.prepend(place);
  }
  var toc = document.querySelector(".md-sidebar--secondary:not([hidden])");
  var menu = document.querySelector(".md-sidebar--primary:not([hidden])");
  // La página de «no encontrada» tiene la columna del menú, pero vacía
  if (!menu || !menu.querySelector(".md-nav__item--active")) return;
  button("menu", menu, "Ocultar el menú", "Mostrar el menú");
  if (toc && toc.querySelector(".md-nav__item")) button("toc", toc, "Ocultar la tabla de contenidos", "Mostrar la tabla de contenidos");
  button("wide", document.querySelector(".md-content"), "Ensanchar el texto", "Estrechar el texto");
})();
