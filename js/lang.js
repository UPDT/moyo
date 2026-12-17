// The home page opens in the visitor's language unless they picked one in the footer; the pick is kept.
(function () {
  try {
    var key = "moyo.lang";
    document.addEventListener("click", function (e) {
      var a = e.target.closest && e.target.closest("a.foot-lang");
      if (a) localStorage.setItem(key, a.getAttribute("hreflang"));
    });
    var path = location.pathname;
    if ((path !== "/" && path !== "/index.html") || localStorage.getItem(key)) return;
    var pages = { ru: "/ru/", ja: "/ja/", ko: "/ko/", sl: "/sl/" };
    var langs = navigator.languages || [navigator.language];
    for (var i = 0; i < langs.length; i++) {
      var l = (langs[i] || "").toLowerCase(), base = l.split("-")[0];
      if (base === "en") return;
      if (base === "zh") { location.replace(/hant|tw|hk|mo/.test(l) ? "/zh-hant/" : "/zh-hans/"); return; }
      if (pages[base]) { location.replace(pages[base]); return; }
    }
  } catch (e) {}
})();
