// „/heute“ zeigt die Tagesausgabe (index.html) mit allen Artikeln; „/“ zeigt dieselbe Datei als Startseite (Wunsch Nicolas 2026-11-29)
export async function onRequest({ request, env }) {
  const antwort = await env.ASSETS.fetch(new URL("/", request.url));
  return new Response(antwort.body, { status: antwort.status, headers: antwort.headers });
}
