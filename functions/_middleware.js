// Shop-Sperre (Wunsch Nicolas 2026-11-30): Shop-Seite und Produktbilder erst nach Admin-Passwort,
// damit das Design nicht vorab gespoilert wird. Mit Passwort gilt die Freigabe nur bis der Browser geschlossen wird; nur Nicolas' Handy (persönlicher Link) bleibt 1 Jahr freigeschaltet (Wunsch 2026-11-30). Gespeichert wird nur ein Freigabe-Zeichen im Browser, nichts auf dem Server; steht in der Datenschutzerklärung.
// Kein echter Schutz, nur gegen neugierige Link-Besitzer.
const HASH = "a5489b7ee4a586c197c8e6b1eba6e17e9d993a8307b8c2b0b75545d5633ac691"; // sha256("nekos-shop:" + Passwort)
const GERAET = "1fb2919ac3a920006f056dc014d06c3f26586d46b86fc657f7253ec59ddd07db"; // sha256("nekos-geraet:" + Schlüssel aus Nicolas' persönlichem Link), Link nur bei Nicolas
const GESCHUETZT = [/^\/shop(\.html)?\/?$/, /^\/bilder\/shop\/(hoodie|drop01)\//];
async function sha(t) { const b = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(t)); return [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, "0")).join(""); }
function seite(fehler) {
  return new Response(`<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Shop · Nekos News</title>
<link rel="stylesheet" href="/schriften/schriften.css?v=5"><style>
html,body{margin:0;height:100%;background:#070707 url(/bilder/shop/teddy.jpg?v=2) 0 0/200px;color:#ece8e1;font-family:"Libre Franklin",Arial,sans-serif}
main{min-height:100%;display:grid;place-items:center;padding:1.5rem;box-sizing:border-box}
form{display:grid;gap:1rem;justify-items:center;text-align:center;width:min(20rem,100%)}
img{width:11rem;height:auto;filter:drop-shadow(0 8px 14px rgba(0,0,0,.75))}
h1{margin:0;font:400 2rem/1.1 "Reenie Beanie","Caveat",cursive}
p{margin:0;font-size:.9rem;color:#bdb7ae}
input{width:100%;box-sizing:border-box;padding:.9rem;border-radius:10px;border:2px dashed rgba(236,232,225,.5);background:rgba(0,0,0,.4);color:#ece8e1;font:700 1.2rem "Libre Franklin",sans-serif;text-align:center;letter-spacing:.3em}
button{width:100%;padding:.9rem;border:0;border-radius:10px;background:#c8603a;color:#fff;font:800 .9rem "Libre Franklin",sans-serif;letter-spacing:.14em;text-transform:uppercase;cursor:pointer}
.f{color:#f0a07e;font-weight:700} a{color:#bdb7ae}
</style></head><body><main><form method="post">
<img src="/bilder/shop/stop_patch.png" alt="STOP – F*cking Fascists">
<h1>Noch geheim</h1><p>Drop 01 ist noch nicht veröffentlicht. Zugang nur mit Passwort.</p>
${fehler ? '<p class="f">Falsches Passwort.</p>' : ''}
<input type="password" name="pw" inputmode="numeric" autocomplete="current-password" aria-label="Passwort" autofocus required>
<button type="submit">Öffnen</button><p><a href="/">Zurück zur Startseite</a></p>
</form></main></body></html>`, { status: fehler ? 401 : 200, headers: { "content-type": "text/html; charset=utf-8", "cache-control": "no-store" } });
}
export async function onRequest(ctx) {
  const url = new URL(ctx.request.url), pfad = url.pathname;
  if (!GESCHUETZT.some(r => r.test(pfad))) return ctx.next();
  const keks = (ctx.request.headers.get("cookie") || "").match(/(?:^|;\s*)shop_ok=([a-f0-9]{64})/);
  if (keks && keks[1] === await sha(HASH + ":ok2")) { const a = await ctx.next(); const n = new Response(a.body, a); n.headers.set("cache-control", "private, no-store"); return n; }
  const schl = url.searchParams.get("schluessel");   // persönlicher Link von Nicolas: sein Handy bleibt 1 Jahr freigeschaltet (Wunsch 2026-11-30)
  if (schl && await sha("nekos-geraet:" + schl) === GERAET) {
    return new Response(null, { status: 303, headers: { location: pfad, "cache-control": "no-store", "set-cookie": `shop_ok=${await sha(HASH + ":ok2")}; Path=/; Max-Age=31536000; Secure; HttpOnly; SameSite=Lax` } });
  }
  if (pfad.startsWith("/bilder/")) return new Response("gesperrt", { status: 403, headers: { "cache-control": "no-store" } });
  if (ctx.request.method === "POST") {
    const f = await ctx.request.formData(), pw = String(f.get("pw") || "");
    if (await sha("nekos-shop:" + pw) === HASH) {
      return new Response(null, { status: 303, headers: { location: pfad, "set-cookie": `shop_ok=${await sha(HASH + ":ok2")}; Path=/; Secure; HttpOnly; SameSite=Lax` } });
    }
    return seite(true);
  }
  return seite(false);
}
