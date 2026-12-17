// Visits for the developer: which page, from which site, search or tagged link, and taps on the App Store button.
// GoatCounter (moyo.goatcounter.com): no cookies, nothing that identifies the visitor.
(function () {
  var CODE = "moyo";  // GoatCounter account: https://moyo.goatcounter.com
  var PT = "";        // App Store Connect provider token, so App Store Analytics shows the campaign too

  // Where the visitor came from: a utm tag on the link, else the referring site, kept for the visit.
  var key = "moyo.src", src = "direct";
  try {
    var q = new URLSearchParams(location.search), ref = document.referrer ? new URL(document.referrer).hostname : "";
    var tag = q.get("utm_campaign") || q.get("utm_source") || (ref && ref !== location.hostname ? ref.replace(/^www\./, "") : "");
    if (tag) sessionStorage.setItem(key, tag);
    src = sessionStorage.getItem(key) || "direct";
  } catch (e) {}

  if (CODE && location.hostname === "moyo.updt.cc") {
    var s = document.createElement("script");
    s.async = true; s.src = "/js/count.js";  // GoatCounter's own script, served from this site (ISC licence)
    s.setAttribute("data-goatcounter", "https://" + CODE + ".goatcounter.com/count");
    document.head.appendChild(s);
  }

  // The App Store button: counted as an event "app-store/<language>/<source>", and the link carries the source.
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest('a[href*="apps.apple.com"]');
    if (!a) return;
    var lang = document.documentElement.lang;
    if (window.goatcounter && goatcounter.count)
      goatcounter.count({ path: "app-store/" + lang + "/" + src, title: "App Store tap", event: true });
    if (PT) {
      var u = new URL(a.href);
      u.searchParams.set("pt", PT);
      u.searchParams.set("ct", ("site-" + lang + "-" + src).slice(0, 40));
      u.searchParams.set("mt", "8");
      a.href = u.toString();
    }
  }, true);
})();
