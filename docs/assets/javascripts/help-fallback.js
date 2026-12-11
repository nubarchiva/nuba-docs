// Ayuda de una pantalla que la guía no conoce. La aplicación pide la ayuda en help/<identificador>/, y help.yml dice
// qué página atiende cada identificador. Si un identificador no está en el mapa, GitHub Pages sirve la página de «no
// encontrada», que carga este script: lleva a la página del área del identificador (help/users/ para users.create)
// o, si el área tampoco está, a la portada del sitio. Solo actúa en help/ de la raíz y de la vista previa, donde no
// hay más páginas que las que escribe tools/write_help.py, que no cargan este script.
(function () {
  var match = location.pathname.match(/^(\/(?:preview\/)?)help\/([^\/]+)\/?$/);
  if (!match) {
    return;
  }
  var area = match[2].split(".")[0];
  location.replace(area !== match[2] ? match[1] + "help/" + area + "/" : match[1]);
})();
