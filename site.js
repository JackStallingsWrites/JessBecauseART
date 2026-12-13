// Menu: open, close, Escape, focus return
(function () {
  const btn = document.querySelector(".menu-btn");
  const menu = document.getElementById("menu");
  if (!btn || !menu) return;
  const close = menu.querySelector(".menu-close");
  function setOpen(open) {
    menu.dataset.open = String(open);
    btn.setAttribute("aria-expanded", String(open));
    document.body.style.overflow = open ? "hidden" : "";
    (open ? menu.querySelector("a") : btn).focus();
  }
  btn.addEventListener("click", () => setOpen(true));
  close.addEventListener("click", () => setOpen(false));
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && menu.dataset.open === "true") setOpen(false);
  });
})();

// Portfolio: build sections from window.WORKS, lightbox on click
(function () {
  const root = document.getElementById("portfolio");
  if (!root || !window.WORKS) return;
  const box = document.getElementById("lightbox");
  const boxImg = box.querySelector("img");
  const boxCap = box.querySelector("p");

  window.WORKS.forEach((section) => {
    const h = document.createElement("h2");
    h.id = section.id;
    h.textContent = section.title;
    root.appendChild(h);
    const grid = document.createElement("div");
    grid.className = section.layout === "squares" ? "gallery squares" : "gallery";
    section.items.forEach((w) => {
      const fig = document.createElement("figure");
      const src = "images/" + w.file;
      const img = new Image();
      img.alt = w.alt;
      img.loading = "lazy";
      img.src = src;
      const b = document.createElement("button");
      b.type = "button";
      b.setAttribute("aria-label", "Enlarge: " + w.alt);
      b.appendChild(img);
      img.onerror = () => {
        const m = document.createElement("div");
        m.className = "missing";
        m.textContent = "Image coming: " + w.alt;
        b.replaceWith(m);
      };
      b.addEventListener("click", () => {
        boxImg.src = src;
        boxImg.alt = w.alt;
        boxCap.textContent = w.caption || "";
        box.showModal();
      });
      fig.appendChild(b);
      if (w.caption) {
        const c = document.createElement("figcaption");
        c.textContent = w.caption;
        fig.appendChild(c);
      }
      grid.appendChild(fig);
    });
    root.appendChild(grid);
  });

  box.querySelector(".close").addEventListener("click", () => box.close());
  box.addEventListener("click", (e) => { if (e.target === box) box.close(); });
})();
