// Un grupo del menú no tiene portada, y el tema lo pinta como un texto que se pulsa. Aquí se comporta como un botón: un
// lector de pantalla dice que se abre y si está abierto, y Espacio lo abre como Intro.
document.querySelectorAll(".md-nav--primary .md-nav__item--nested > label.md-nav__link").forEach(function (group) {
  var toggle = document.getElementById(group.htmlFor);
  function paint() { group.setAttribute("aria-expanded", String(toggle.checked)); }
  group.setAttribute("role", "button");
  toggle.addEventListener("change", paint);
  group.addEventListener("keydown", function (event) {
    if (event.key !== " ") return;
    event.preventDefault();
    group.click();
  });
  paint();
});
