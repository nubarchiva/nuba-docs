// El buscador de Zensical solo trae sus rótulos en inglés. Los traduce cuando los pinta.
(function () {
  var texts = {
    "Search": "Buscar", "Close search": "Cerrar la búsqueda", "Filters": "Filtros", "Tags": "Lector",
    "Search results": "Resultados de la búsqueda", "No results": "Sin resultados",
    "Search is unavailable. Reload the page to try again.":
      "La búsqueda no está disponible. Vuelve a cargar la página.",
    "Loading search…": "Cargando la búsqueda…",
    "Use Up and Down arrow keys to move between tags. Press Space or Enter to toggle a tag.":
      "Muévete entre los lectores con las flechas arriba y abajo. Pulsa Espacio o Intro para elegir uno."
  };
  function translate(text) {
    var count = text.match(/^([\d,]+) results?$/);
    if (count) {
      return count[1].replace(/,/g, ".") + (count[1] === "1" ? " resultado" : " resultados");
    }
    return texts[text];
  }
  function apply(root) {
    var walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
    while (walker.nextNode()) {
      var node = walker.currentNode;
      // Ni los resultados ni los nombres de los lectores: son texto de la guía
      if (node.parentElement && node.parentElement.closest("ol, style")) continue;
      var text = translate(node.data);
      if (text) node.data = text;
    }
    root.querySelectorAll("[aria-label], [placeholder]").forEach(function (e) {
      ["aria-label", "placeholder"].forEach(function (name) {
        var value = e.getAttribute(name), text = value && translate(value);
        if (text) e.setAttribute(name, text);
      });
    });
  }
  function watch(host) {
    if (!host.shadowRoot) return false;
    apply(host.shadowRoot);
    new MutationObserver(function () { apply(host.shadowRoot); }).observe(host.shadowRoot,
      {subtree: true, childList: true, characterData: true, attributes: true, attributeFilter: ["aria-label", "placeholder"]});
    return true;
  }
  function find() { return Array.prototype.some.call(document.body.children, watch); }
  if (!find()) {
    var body = new MutationObserver(function () { if (find()) body.disconnect(); });
    body.observe(document.body, {childList: true});
  }
})();
