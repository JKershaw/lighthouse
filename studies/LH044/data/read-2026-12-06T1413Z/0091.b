<!DOCTYPE html>
<html lang="en" dir="ltr">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1" />
<title>Not Found</title>
<link rel="shortcut icon" href="/favicon.ico">
<style>
* { margin: 0; padding: 0; }
body { background: #fff; font: 14px/22px system-ui, -apple-system, 'Segoe UI', Roboto, Lato, Helvetica, Arial, sans-serif; color: #202122; }
.content { box-sizing: border-box; min-height: 100vh; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 32px; margin: 0 auto; padding: 32px; max-width: 640px; text-align: center; }
#logo { display: block; max-width: 100%; height: auto; }
a img { border: 0; }
.text { display: flex; flex-direction: column; gap: 8px; }
h1 { font-size: 18px; line-height: 28px; font-weight: bold; }
#countdown { font-size: 64px; line-height: 74px; font-weight: bold; }
a { color: #36c; text-decoration: none; }
a:hover { text-decoration: underline; }
em { font-style: normal; word-break: break-all; }
.search { display: flex; width: 100%; max-width: 348px; }
.search input { flex: 1; min-width: 0; height: 32px; box-sizing: border-box; padding: 4px 8px; border: 1px solid #a2a9b1; border-radius: 2px 0 0 2px; font: inherit; color: inherit; background: #fff; }
.search input:focus { outline: 0; border-color: #36c; box-shadow: inset 0 0 0 1px #36c; }
.search button { height: 32px; padding: 0 12px; border: 1px solid #a2a9b1; border-left: 0; border-radius: 0 2px 2px 0; background: #f8f9fa; font: inherit; font-weight: bold; color: #202122; cursor: pointer; }
.home { font-weight: bold; }
.app { display: none; box-sizing: border-box; width: 100%; padding: 16px; background: #f8f9fa; text-align: left; }
/* Phones only. Detect in CSS, not by User-Agent, because the response is cached. */
@media (max-width: 639px) and (pointer: coarse) {
  .app { display: block; }
}
.app img { display: block; margin-bottom: 8px; border-radius: 4px; }
.app h2 { font-size: 16px; line-height: 24px; }
.app p { color: #54595d; }
.app .download { display: block; margin-top: 8px; padding: 6px 12px; border-radius: 2px; background: #36c; color: #fff; font-weight: bold; text-align: center; }
.app .download:hover { background: #3056a9; text-decoration: none; }
@media (prefers-color-scheme: dark) {
  body { background: #101418; color: #eaecf0; }
  a { color: #88a3e8; }
  .search input { background: #101418; border-color: #72777d; }
  .search button { background: #27292d; border-color: #72777d; color: #eaecf0; }
  #wmfLogo { filter: invert(1) hue-rotate(180deg); }
  .app { background: #202122; }
  .app p { color: #a2a9b1; }
}
</style>
<meta name="color-scheme" content="light dark">
<div class="content" role="main">
<a id="logoContainer" href="https://www.wikimedia.org"><img id="logo" src="https://www.wikimedia.org/static/images/footer/wikimedia.svg" alt="Wikimedia" width="120" height="120"></a>
<div class="text">
<h1>Page not found.</h1>
<p><em>/robots.txt</em> was not found on our servers.</p>
<p>Did you mean <a href="/wiki/robots.txt">/wiki/robots.txt</a>?</p>
</div>
<form class="search" action="/w/index.php" role="search">
<input type="search" name="search" placeholder="Search" aria-label="Search" autocomplete="off">
<button type="submit">Search</button>
</form>
<a class="home" href="/">Go back home</a>
<a href="https://wikimediafoundation.org/"><img id="wmfLogo" src="https://www.wikimedia.org/static/images/wmf.png" srcset="https://www.wikimedia.org/static/images/wmf-2x.png 2x" alt="Wikimedia Foundation" width="86" height="86"></a>
</div>
</html>
<!-- 404.php -->
