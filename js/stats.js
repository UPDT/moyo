// Visits for the developer: which page, from which site, search or link, and taps on the App Store button.
// Google Analytics 4. In the EU, UK and Switzerland it counts without cookies; ads signals are off everywhere.
(function () {
  var ID = "";  // GA4 measurement ID, "G-…"
  var PT = "";  // App Store Connect provider token, so App Store Analytics shows the campaign too
  var EU = ["AT","BE","BG","HR","CY","CZ","DK","EE","FI","FR","DE","GR","HU","IE","IT","LV","LT","LU","MT","NL","PL","PT",
            "RO","SK","SI","ES","SE","IS","LI","NO","GB","CH"];

  // Where the visitor came from: a utm tag on the link, else the referring site, kept for the visit.
  var key = "moyo.src", src = null;
  try {
    var q = new URLSearchParams(location.search), ref = document.referrer ? new URL(document.referrer).hostname : "";
    src = q.get("utm_campaign") || q.get("utm_source") || (ref && ref !== location.hostname ? ref.replace(/^www\./, "") : "");
    if (src) sessionStorage.setItem(key, src); else src = sessionStorage.getItem(key) || "direct";
  } catch (e) { src = "direct" }

  window.dataLayer = window.dataLayer || [];
  function gtag() { dataLayer.push(arguments) }
  window.gtag = gtag;
  if (ID) {
    gtag("consent", "default", { ad_storage: "denied", ad_user_data: "denied", ad_personalization: "denied", analytics_storage: "granted" });
    gtag("consent", "default", { analytics_storage: "denied", region: EU });
    gtag("js", new Date());
    gtag("config", ID, { allow_google_signals: false });
    var s = document.createElement("script");
    s.async = true; s.src = "https://www.googletagmanager.com/gtag/js?id=" + ID;
    document.head.appendChild(s);
  }

  // The App Store button: counted as an event, and the link carries the source as an App Store campaign.
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest('a[href*="apps.apple.com"]');
    if (!a) return;
    var place = a.closest("header") ? "header" : a.closest("footer") ? "footer" : (a.closest("section") || {}).id || "page";
    if (ID) gtag("event", "app_store", { source: src, place: place, lang: document.documentElement.lang });
    if (PT) {
      var u = new URL(a.href);
      u.searchParams.set("pt", PT);
      u.searchParams.set("ct", ("site-" + document.documentElement.lang + "-" + src).slice(0, 40));
      u.searchParams.set("mt", "8");
      a.href = u.toString();
    }
  }, true);
})();
