// El buscador del tema solo enseña los apartados que contienen todas las palabras, tal como se escriben. Este se pone
// delante de él: cuando salen menos de cinco, la lista empieza por las páginas que más se parecen a la pregunta. Cuenta
// igual «cambio» que «cambiar», y pesan más la palabra poco corriente y la que está en un título. Las novedades, que
// nombran de todo, van detrás. theme/main.html lo carga con la dirección del buscador del tema en «engine».
var ENOUGH = 5, SHOWN = 10;
var WEIGHTS = {title: 4, path: 2, text: 1}, SAME_PAGE = 0.6, NEWS = 0.1;
// Verbos que acompañan a cualquier tarea y no dicen cuál es
var EMPTY = ["dar", "hacer", "tener", "querer"];

var reply = self.postMessage.bind(self), waiting = null;
// El buscador del tema contesta con postMessage: su respuesta se recoge aquí mientras se espera, y si no, pasa
self.postMessage = function (message) {
  if (waiting && message.type !== 1) waiting(message);
  else reply(message);
};
importScripts(new URL(self.location.href).searchParams.get("engine"));
var engine = self.onmessage;

var separator, sections = [], rootsByPage = {}, sectionsWith = {}, list = {items: []};

function plain(text) { return text.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase(); }
function rootOf(word) {
  var root = word.replace(/(aciones|acion|adas|ados|ada|ado|idas|idos|ida|ido|ando|iendo|ar|er|ir|as|es|os|a|e|o|s)$/, "");
  return root.length >= 3 ? root : word;
}
// Las palabras de un texto, cada una con su raíz y dónde está. Las etiquetas de HTML no cuentan, pero ocupan su sitio
function wordsOf(text) {
  var bare = text.replace(/<[^>]*>/g, function (tag) { return " ".repeat(tag.length); });
  return Array.from(bare.matchAll(/[\p{L}\p{N}]+/gu), function (m) {
    return {root: rootOf(plain(m[0])), start: m.index, end: m.index + m[0].length};
  });
}
function read(index) {
  separator = new RegExp(index.config.separator, "g");
  index.items.forEach(function (item, id) {
    var page = item.location.replace(/#.*/, ""), section = {id: id, page: page, tags: item.tags || [], words: {}, roots: {}};
    section.news = /(^|\/)news\//.test(page);
    rootsByPage[page] = rootsByPage[page] || new Set();
    var all = new Set();
    Object.keys(WEIGHTS).forEach(function (field) {
      section.words[field] = wordsOf([].concat(item[field] || "").join(" "));
      section.roots[field] = new Set(section.words[field].map(function (w) { return w.root; }));
      section.roots[field].forEach(function (root) { all.add(root); rootsByPage[page].add(root); });
    });
    all.forEach(function (root) { sectionsWith[root] = (sectionsWith[root] || 0) + 1; });
    sections.push(section);
  });
}
function scoreOf(section, asked) {
  var score = asked.reduce(function (sum, root) {
    var best = rootsByPage[section.page].has(root) ? SAME_PAGE : 0;
    Object.keys(WEIGHTS).forEach(function (field) {
      if (section.roots[field].has(root)) best = Math.max(best, WEIGHTS[field]);
    });
    return sum + best * Math.log(1 + sections.length / sectionsWith[root]);
  }, 0);
  return section.news ? score * NEWS : score;
}
function rootsAsked(input) {
  var words = input.split(separator).map(function (w) { return plain(w || ""); })
    // Un número solo, como el de una versión, no se parece a nada
    .filter(function (w) { return /\p{L}/u.test(w) && !EMPTY.includes(w); });
  var roots = words.map(rootOf), last = words[words.length - 1];
  // La última palabra puede estar a medias: vale por la primera, en orden de uso, que empieza así
  if (last && !sectionsWith[rootOf(last)]) {
    roots.push(Object.keys(sectionsWith).filter(function (root) { return root.startsWith(last); })
      .sort(function (a, b) { return sectionsWith[b] - sectionsWith[a]; })[0]);
  }
  return Array.from(new Set(roots)).filter(function (root) { return sectionsWith[root]; });
}
// De cada página, el apartado que más se parece, en la forma en que contesta el buscador del tema
function closest(input, tags) {
  var asked = rootsAsked(input), best = {};
  sections.forEach(function (section) {
    if (!tags.every(function (t) { return section.tags.includes(t); })) return;
    var score = scoreOf(section, asked);
    if (score && !(best[section.page] && best[section.page].score >= score)) best[section.page] = {section: section, score: score};
  });
  return Object.values(best).sort(function (a, b) { return b.score - a.score; }).map(function (b) {
    return {id: b.section.id, matches: ["title", "text"].map(function (field) {
      var ranges = b.section.words[field].filter(function (w) { return asked.includes(w.root); }).slice(0, 20)
        .map(function (w) { return {start: w.start, end: w.end, value: w.end - w.start}; });
      return {field: field, value: {highlight: {ranges: ranges}}, score: 0};
    }).filter(function (m) { return m.value.highlight.ranges.length; })};
  });
}
// La lista, de lo más parecido a lo menos. Lo que contiene todas las palabras está siempre entre lo primero que se ve: ocupa
// el puesto de su página, y lo demás se reparte los sitios que deja libres
function complete(guide, news, near) {
  var pageOf = function (item) { return sections[item.id].page; };
  var free = SHOWN - guide.length, left = guide.slice(), items = [], inNews = new Set(news.map(pageOf));
  near.forEach(function (item) {
    var exact = left.filter(function (i) { return pageOf(i) === pageOf(item); });
    if (exact.length) {
      items = items.concat(exact);
      left = left.filter(function (i) { return !exact.includes(i); });
    } else if (free > 0 && !inNews.has(pageOf(item))) {
      items.push(item);
      free--;
    }
  });
  return items.concat(left, news);
}
// Los filtros por lector de una lista completada: los de todas las páginas parecidas, sin cifra, porque la lista no las
// enseña todas
function readersOf(items) {
  var names = new Set(items.flatMap(function (i) { return sections[i.id].tags; }));
  return [{type: "term", data: {field: "tags", value: Array.from(names, function (name) {
    return {node: {value: name, count: ""}, children: []};
  })}}];
}

// Pregunta al buscador del tema. Cambia la consulta que recibe, y por eso se le da una copia
function ask(query) {
  return new Promise(function (done) {
    waiting = function (message) { waiting = null; done(message); };
    engine({data: {type: 2, data: structuredClone(query)}});
  });
}
async function search(query) {
  var answer = await ask(Object.assign({}, query, {page: undefined})), data = answer.data;
  if (answer.type !== 3) return answer;
  var found = data.items, next = data.pagination.next;
  if (next) {
    var rest = await ask(Object.assign({}, query, {page: Object.assign({}, next, {size: data.pagination.total})}));
    if (rest.type !== 3) return rest;
    found = found.concat(rest.data.items);
  }
  var isNews = function (item) { return sections[item.id].news; };
  var guide = found.filter(function (i) { return !isNews(i); }), news = found.filter(isNews);
  list = {id: Date.now(), items: guide.concat(news), data: data, closest: false};
  if (typeof query.input === "string" && guide.length < ENOUGH) {
    var tags = (query.filter.input.data.operands || []).map(function (o) { return o.data.value; });
    var items = complete(guide, news, closest(query.input, tags));
    // El rótulo solo habla de páginas parecidas si se ha añadido alguna
    if (items.length > found.length) {
      list.items = items;
      list.closest = true;
      list.data = Object.assign({}, data, {aggregations: readersOf(closest(query.input, []))});
    }
  }
  return part(0);
}
// La lista se enseña de diez en diez: el sitio pide la parte siguiente al llegar al final
function part(from) {
  var total = list.items.length, page = function (at) { return {id: list.id, size: SHOWN, from: at}; };
  return {type: 3, data: Object.assign({}, list.data, {
    items: list.items.slice(from, from + SHOWN), closest: list.closest,
    pagination: {total: total, prev: from ? page(from - SHOWN) : undefined, next: from + SHOWN < total ? page(from + SHOWN) : undefined}
  })};
}

var queue = Promise.resolve();
self.onmessage = function (event) {
  var message = event.data;
  if (message.type === 0) read(message.data);
  if (message.type !== 2) return engine(event);
  queue = queue.then(function () {
    var page = message.data.page;
    return page && page.id === list.id ? part(page.from) : search(message.data);
  }).then(reply).catch(function () { waiting = null; reply({type: 4}); });
};
