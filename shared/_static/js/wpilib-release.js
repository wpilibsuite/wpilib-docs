(() => {
  const CF_PREFIX = "https://packages.wpilib.org/installer/";
  const FALLBACK_PREFIX = "https://frcmaven.wpi.edu/api/download/installer/";

  function detectMacTargets() {
    try {
      const gl = document.createElement("canvas").getContext("webgl");
      const info = gl?.getExtension("WEBGL_debug_renderer_info");
      const renderer = info ? gl.getParameter(info.UNMASKED_RENDERER_WEBGL) || "" : "";
      gl?.getExtension("WEBGL_lose_context")?.loseContext();
      if (/Apple (GPU|M\d)/i.test(renderer)) return ["macos-arm64"];
      if (/Intel|AMD|Radeon|NVIDIA|GeForce/i.test(renderer)) return ["macos-intel"];
    } catch {}
    return ["macos-arm64", "macos-intel"];
  }

  async function detectTargets() {
    if (navigator.userAgentData?.getHighEntropyValues) {
      try {
        const ua = await navigator.userAgentData.getHighEntropyValues([
          "architecture",
          "mobile",
          "platform",
        ]);
        const platform = (ua.platform || "").toLowerCase();
        const arch = (ua.architecture || "").toLowerCase();
        if (ua.mobile || /android|ios|chrome os/.test(platform)) return [];
        if (platform === "windows") return [arch.includes("arm") ? "windows-arm64" : "windows-x64"];
        if (platform === "macos") {
          if (arch.includes("arm")) return ["macos-arm64"];
          return arch === "x86" ? ["macos-intel"] : detectMacTargets();
        }
        if (platform === "linux") return [arch.includes("arm") ? "linux-arm64" : "linux-x64"];
      } catch {}
    }

    const ua = navigator.userAgent || "";
    if (/Android|iPhone|iPad|iPod|CrOS/i.test(ua)) return [];
    if (/Windows/i.test(ua)) return [/ARM64|aarch64/i.test(ua) ? "windows-arm64" : "windows-x64"];
    // Safari and Firefox omit Apple Silicon vs. Intel from the UA string.
    if (/Macintosh|Mac OS X/i.test(ua)) return detectMacTargets();
    if (/Linux|X11/i.test(ua)) return [/aarch64|arm64|armv8/i.test(ua) ? "linux-arm64" : "linux-x64"];
    return [];
  }

  function applySuggestion(card, ids) {
    const dropdown = card.querySelector("details.wpilibrelease-all");
    const matched = ids
      .map((id) => dropdown?.querySelector(`.wpilibrelease-id-${id}`))
      .filter(Boolean);
    if (!dropdown || !matched.length) return;

    matched.forEach((btn) => {
      btn.classList.replace("sd-btn-outline-primary", "sd-btn-primary");
      btn.classList.replace("sd-btn-outline-warning", "sd-btn-warning");
      btn.title = "Suggested for this device";
    });

    const wrap = document.createElement("div");
    wrap.className = "sd-mb-2";
    wrap.style.marginInline = "0.5em";
    matched.forEach((btn) => {
      const p = document.createElement("p");
      p.className = "sd-card-text";
      p.appendChild((btn.closest(".sd-d-grid") || btn).cloneNode(true));
      wrap.appendChild(p);
    });
    dropdown.before(wrap);
    dropdown.open = false;
  }

  async function applyMirrorFallback(card) {
    const first = card.querySelector("a.wpilibrelease-btn")?.href || "";
    if (!first.startsWith(CF_PREFIX)) return;
    try {
      await fetch(first.slice(0, first.lastIndexOf("/") + 1), { mode: "no-cors" });
    } catch {
      card.querySelectorAll("a.wpilibrelease-btn").forEach((btn) => {
        if (btn.href.startsWith(CF_PREFIX)) {
          btn.href = FALLBACK_PREFIX + btn.href.slice(CF_PREFIX.length);
        }
      });
      card.querySelector(".wpilibrelease-mirror-note")?.classList.remove("sd-d-none");
    }
  }

  document.addEventListener("DOMContentLoaded", () => {
    const cards = [...document.querySelectorAll(".wpilibrelease")];
    if (!cards.length) return;
    detectTargets().then((ids) => cards.forEach((card) => applySuggestion(card, ids)));
    cards.forEach(applyMirrorFallback);
  });
})();
