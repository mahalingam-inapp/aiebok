(() => {
  if (typeof HTMLDialogElement === "undefined" || !HTMLDialogElement.prototype.showModal) return;

  const deckPath = /\/slides\/(?:books|courses|concepts)\/(?:[^/]+\/)*[^/]+\.html$/;
  let returnFocus;
  const dialog = document.createElement("dialog");
  dialog.className = "learning-card-overlay";
  dialog.setAttribute("aria-labelledby", "learning-card-overlay-title");
  dialog.innerHTML = `
    <div class="learning-card-overlay__toolbar">
      <h2 id="learning-card-overlay-title">Learning cards</h2>
      <a target="_blank" rel="noopener">Open in new tab</a>
      <button type="button" autofocus>Close</button>
    </div>
    <iframe title="Learning cards"></iframe>`;
  const frame = dialog.querySelector("iframe");
  const close = dialog.querySelector("button");
  const standalone = dialog.querySelector("a");

  function plainClick(event) {
    return !event.defaultPrevented && event.button === 0
      && !event.metaKey && !event.ctrlKey && !event.shiftKey && !event.altKey;
  }

  close.addEventListener("click", () => dialog.close());
  dialog.addEventListener("close", () => {
    if (dialog.open) return;
    frame.removeAttribute("src");
    returnFocus?.focus({ preventScroll: true });
    returnFocus = null;
  });

  standalone.addEventListener("click", () => {
    if (frame.contentDocument && deckPath.test(frame.contentWindow.location.pathname)) {
      standalone.href = frame.contentWindow.location.href;
    }
  });

  frame.addEventListener("load", () => {
    const cards = frame.contentDocument;
    if (!dialog.open || !cards || !deckPath.test(frame.contentWindow.location.pathname)) return;

    cards.addEventListener("keydown", (event) => {
      if (event.key === "Escape" && !event.defaultPrevented) {
        event.preventDefault();
        dialog.close();
      }
    });
    cards.addEventListener("click", (event) => {
      const link = event.target.closest?.("a[href]");
      if (!link || !plainClick(event) || link.getAttribute("href").startsWith("#")) return;
      const destination = new URL(link.href);
      if (destination.origin !== location.origin) return;
      event.preventDefault();
      dialog.close();
      if (destination.pathname === location.pathname && destination.search === location.search) {
        if (destination.hash) {
          location.hash = destination.hash;
          const heading = document.getElementById(decodeURIComponent(destination.hash.slice(1)));
          if (heading) {
            heading.tabIndex = -1;
            heading.scrollIntoView();
            returnFocus = heading;
          }
        }
      } else {
        location.assign(destination.href);
      }
    });
  });

  document.addEventListener("click", (event) => {
    const link = event.target.closest?.("a[href]");
    if (!link || !plainClick(event) || link.hasAttribute("download")
        || (link.target && link.target !== "_self")) return;
    const destination = new URL(link.href);
    if (destination.origin !== location.origin || !deckPath.test(destination.pathname) || dialog.open) return;

    if (!dialog.isConnected) document.body.append(dialog);
    dialog.showModal();
    event.preventDefault();
    returnFocus = link;
    standalone.href = destination.href;
    frame.src = destination.href;
  });
})();
