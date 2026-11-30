(() => {
  const start = () => {
    const themeButton = document.querySelector("#theme");
    const setTheme = (dark) => {
      document.body.classList.toggle("dark", dark);
      if (themeButton) {
        const label = dark ? "Switch to light mode" : "Switch to dark mode";
        themeButton.setAttribute("aria-label", label);
        themeButton.title = label;
        themeButton.querySelector(".theme-icon").textContent = dark ? "☀︎" : "☾";
        themeButton.setAttribute("aria-pressed", String(dark));
      }
    };

    let prefersDark = false;
    try {
      prefersDark = localStorage.getItem("aces-amf-theme") === "dark";
    } catch (_) {
      // The theme toggle still works when storage is unavailable.
    }
    setTheme(prefersDark);
    themeButton?.addEventListener("click", () => {
      const dark = !document.body.classList.contains("dark");
      setTheme(dark);
      try {
        localStorage.setItem("aces-amf-theme", dark ? "dark" : "light");
      } catch (_) {
        // Ignore storage errors; keep the current page theme.
      }
    });

    document.querySelectorAll(".document .highlight").forEach((block) => {
      const pre = block.querySelector("pre");
      if (!pre || block.querySelector(".copy")) return;

      const button = document.createElement("button");
      button.className = "copy";
      button.type = "button";
      button.textContent = "Copy";
      button.setAttribute("aria-label", "Copy code to clipboard");
      button.addEventListener("click", async () => {
        try {
          await navigator.clipboard.writeText(pre.innerText);
          button.textContent = "Copied";
          window.setTimeout(() => { button.textContent = "Copy"; }, 1500);
        } catch (_) {
          button.textContent = "Copy unavailable";
          window.setTimeout(() => { button.textContent = "Copy"; }, 1800);
        }
      });
      block.append(button);
    });
  };

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", start, { once: true });
  } else {
    start();
  }
})();
