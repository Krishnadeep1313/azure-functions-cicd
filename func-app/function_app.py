import azure.functions as func
import datetime
import json
import logging

app = func.FunctionApp(http_auth_level=func.AuthLevel.ANONYMOUS)

DUNE_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>DUNE: PART THREE | December 18, 2026</title>
  <style>
    * { box-sizing: border-box; margin: 0; padding: 0; }
    html, body {
      min-height: 100vh;
      background: radial-gradient(circle at 50% 24%, #15191d 0%, #090b0d 55%, #030405 100%);
      color: #f1f5f9;
      font-family: 'Segoe UI', 'Helvetica Neue', Arial, sans-serif;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      text-align: center;
      padding: 2rem 1rem;
      overflow-x: hidden;
    }

    /* Subtle Arrakis spice dust & shadow vignette */
    .spice-dust {
      position: fixed;
      inset: -10%;
      background:
        radial-gradient(circle at 28% 35%, rgba(56, 189, 248, 0.08), transparent 42%),
        radial-gradient(circle at 72% 40%, rgba(14, 165, 233, 0.07), transparent 45%),
        radial-gradient(circle at 50% 82%, rgba(217, 119, 6, 0.08), transparent 50%);
      animation: desertDrift 12s ease-in-out infinite alternate;
      pointer-events: none;
      z-index: 0;
    }

    .vignette {
      position: fixed;
      inset: 0;
      background: radial-gradient(circle at center, transparent 35%, rgba(0, 0, 0, 0.88) 100%);
      pointer-events: none;
      z-index: 1;
    }

    @keyframes desertDrift {
      0% { transform: scale(1) translate(0, 0); opacity: 0.75; }
      100% { transform: scale(1.06) translate(-1%, 1.5%); opacity: 1; }
    }

    @keyframes ibadGlow {
      0%, 100% {
        filter: drop-shadow(0 0 10px rgba(29, 140, 248, 0.85)) drop-shadow(0 0 24px rgba(56, 189, 248, 0.55));
        opacity: 0.92;
      }
      50% {
        filter: drop-shadow(0 0 18px rgba(56, 189, 248, 1)) drop-shadow(0 0 38px rgba(14, 165, 233, 0.9));
        opacity: 1;
      }
    }

    .container {
      position: relative;
      z-index: 2;
      max-width: 820px;
      width: 100%;
      display: flex;
      flex-direction: column;
      align-items: center;
    }

    .fremen-poster {
      width: 210px;
      height: 230px;
      margin-bottom: 1rem;
      filter: drop-shadow(0 18px 34px rgba(0, 0, 0, 0.95));
    }

    .eyes-of-ibad {
      animation: ibadGlow 3.2s ease-in-out infinite;
    }

    /* Iconic D U N E geometric logo */
    .dune-wordmark {
      width: min(440px, 86vw);
      height: auto;
      margin-bottom: 0.35rem;
      filter: drop-shadow(0 4px 18px rgba(0, 0, 0, 0.9));
    }

    .part-three {
      font-size: clamp(0.95rem, 2.2vw, 1.35rem);
      font-weight: 400;
      letter-spacing: 0.62em;
      padding-left: 0.62em;
      color: #e2e8f0;
      text-transform: uppercase;
      margin-bottom: 0.55rem;
    }

    .release-date {
      font-size: clamp(0.75rem, 1.4vw, 0.95rem);
      font-weight: 600;
      letter-spacing: 0.34em;
      padding-left: 0.34em;
      color: #38bdf8;
      text-transform: uppercase;
      margin-bottom: 1.85rem;
      text-shadow: 0 0 14px rgba(56, 189, 248, 0.45);
    }

    /* Countdown Grid */
    .countdown {
      display: grid;
      grid-template-columns: repeat(4, minmax(72px, 128px));
      gap: 0.9rem;
      justify-content: center;
      margin-bottom: 2rem;
    }

    .time-box {
      background: rgba(12, 16, 21, 0.88);
      border: 1px solid rgba(56, 189, 248, 0.32);
      border-radius: 8px;
      padding: 1rem 0.5rem;
      box-shadow: 0 10px 25px rgba(0, 0, 0, 0.75), inset 0 0 16px rgba(29, 140, 248, 0.1);
    }

    .time-val {
      font-size: clamp(1.7rem, 4.2vw, 2.55rem);
      font-weight: 700;
      color: #ffffff;
      font-variant-numeric: tabular-nums;
      text-shadow: 0 0 16px rgba(56, 189, 248, 0.45);
    }

    .time-lbl {
      font-size: 0.68rem;
      font-weight: 600;
      letter-spacing: 0.22em;
      padding-left: 0.22em;
      color: #7dd3fc;
      text-transform: uppercase;
      margin-top: 0.3rem;
    }

    /* Author & P.S. Card */
    .credit-card {
      background: rgba(10, 14, 19, 0.92);
      border: 1px solid rgba(148, 163, 184, 0.28);
      border-left: 3px solid #38bdf8;
      border-radius: 8px;
      padding: 1.15rem 1.6rem;
      max-width: 680px;
      width: 100%;
      margin-bottom: 1.5rem;
      box-shadow: 0 12px 30px rgba(0, 0, 0, 0.8);
    }

    .created-by {
      font-size: clamp(0.9rem, 1.7vw, 1.1rem);
      font-weight: 700;
      letter-spacing: 0.18em;
      color: #f8fafc;
      text-transform: uppercase;
      margin-bottom: 0.5rem;
    }

    .created-by span {
      color: #38bdf8;
    }

    .ps-note {
      font-size: clamp(0.85rem, 1.5vw, 1rem);
      color: #cbd5e1;
      line-height: 1.55;
      font-style: italic;
    }

    .cicd-pill {
      display: inline-flex;
      align-items: center;
      gap: 0.55rem;
      font-size: 0.76rem;
      letter-spacing: 0.08em;
      color: #94a3b8;
      background: rgba(10, 14, 19, 0.85);
      border: 1px solid rgba(56, 189, 248, 0.25);
      padding: 0.45rem 1rem;
      border-radius: 999px;
    }

    .dot {
      width: 8px;
      height: 8px;
      border-radius: 50%;
      background: #38bdf8;
      box-shadow: 0 0 10px #38bdf8;
    }
  </style>
</head>
<body>
  <div class="spice-dust"></div>
  <div class="vignette"></div>

  <main class="container">
    <!-- Fremen Stillsuit Mask & Spice-Blue Eyes Illustration -->
    <svg class="fremen-poster" viewBox="0 0 240 260" xmlns="http://www.w3.org/2000/svg" aria-label="Fremen Stillsuit Portrait">
      <defs>
        <radialGradient id="faceShadow" cx="50%" cy="45%" r="55%">
          <stop offset="0%" stop-color="#8c6d5e" stop-opacity="0.72" />
          <stop offset="65%" stop-color="#3b2c25" stop-opacity="0.88" />
          <stop offset="100%" stop-color="#0b0d0f" stop-opacity="1" />
        </radialGradient>
        <linearGradient id="stillsuitFabric" x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stop-color="#27272a" />
          <stop offset="50%" stop-color="#18181b" />
          <stop offset="100%" stop-color="#09090b" />
        </linearGradient>
        <radialGradient id="spiceBlue" cx="50%" cy="50%" r="50%">
          <stop offset="0%" stop-color="#e0f2fe" />
          <stop offset="45%" stop-color="#38bdf8" />
          <stop offset="100%" stop-color="#0369a1" />
        </radialGradient>
      </defs>

      <!-- Dark Hood Silhouette -->
      <path d="M120 12 C56 12 24 68 28 146 C32 204 72 246 120 250 C168 246 208 204 212 146 C216 68 184 12 120 12 Z"
            fill="url(#stillsuitFabric)" stroke="#27272a" stroke-width="2" />

      <!-- Exposed Brow & Upper Cheek Area -->
      <path d="M52 96 C64 78 176 78 188 96 L184 134 C156 124 84 124 56 134 Z" fill="url(#faceShadow)" />

      <!-- Forehead Goggle Visor -->
      <path d="M44 58 C66 28 174 28 196 58 C202 74 192 92 178 90 C152 76 88 76 62 90 C48 92 38 74 44 58 Z"
            fill="#121316" stroke="#3f3f46" stroke-width="2.5" />
      <path d="M56 60 C76 38 164 38 184 60 C186 70 178 80 168 78 C144 66 96 66 72 78 C62 80 54 70 56 60 Z"
            fill="#1f2126" stroke="#52525b" stroke-width="1" stroke-dasharray="3 2" />

      <!-- Brow Ridges -->
      <path d="M62 102 Q84 95 106 105" stroke="#181210" stroke-width="5" stroke-linecap="round" fill="none" />
      <path d="M178 102 Q156 95 134 105" stroke="#181210" stroke-width="5" stroke-linecap="round" fill="none" />

      <!-- Glowing Eyes of Ibad -->
      <g class="eyes-of-ibad">
        <ellipse cx="86" cy="111" rx="14" ry="6.5" fill="#071926" />
        <circle cx="86" cy="111" r="6" fill="url(#spiceBlue)" />
        <circle cx="86" cy="111" r="2.2" fill="#020617" />

        <ellipse cx="154" cy="111" rx="14" ry="6.5" fill="#071926" />
        <circle cx="154" cy="111" r="6" fill="url(#spiceBlue)" />
        <circle cx="154" cy="111" r="2.2" fill="#020617" />
      </g>

      <!-- Sculpted Fremen Desert Respirator Mask -->
      <path d="M36 122 L84 134 L108 118 L132 118 L156 134 L204 122 C202 182 168 232 120 242 C72 232 38 182 36 122 Z"
            fill="url(#stillsuitFabric)" stroke="#3f3f46" stroke-width="2" />
      <!-- Nose Bridge & Intake Vents -->
      <path d="M108 118 L120 114 L132 118 L127 176 L113 176 Z" fill="#27272a" stroke="#52525b" stroke-width="1.2" />
      <path d="M90 156 C98 152 106 160 106 176 C106 194 96 206 86 200 C78 194 80 162 90 156 Z" fill="#09090b" stroke="#3f3f46" stroke-width="1.5" />
      <path d="M150 156 C142 152 134 160 134 176 C134 194 144 206 154 200 C162 194 160 162 150 156 Z" fill="#09090b" stroke="#3f3f46" stroke-width="1.5" />
    </svg>

    <!-- Geometric D U N E Wordmark -->
    <svg class="dune-wordmark" viewBox="0 0 620 90" xmlns="http://www.w3.org/2000/svg" aria-label="DUNE">
      <g fill="none" stroke="#f8fafc" stroke-width="6.5" stroke-linecap="round">
        <!-- D (open left curve) -->
        <path d="M 35 18 L 88 18 A 27 27 0 0 1 88 72 L 35 72" />
        <!-- U -->
        <path d="M 185 18 L 185 45 A 27 27 0 0 0 239 45 L 239 18" />
        <!-- N (arch) -->
        <path d="M 335 72 L 335 45 A 27 27 0 0 1 389 45 L 389 72" />
        <!-- E -->
        <path d="M 555 18 L 512 18 A 27 27 0 0 0 512 72 L 555 72" />
        <line x1="494" y1="45" x2="548" y2="45" />
      </g>
    </svg>

    <div class="part-three">Part Three</div>
    <div class="release-date">In Theaters December 18, 2026</div>

    <div class="countdown" id="countdown">
      <div class="time-box"><div class="time-val" id="days">--</div><div class="time-lbl">Days</div></div>
      <div class="time-box"><div class="time-val" id="hours">--</div><div class="time-lbl">Hours</div></div>
      <div class="time-box"><div class="time-val" id="mins">--</div><div class="time-lbl">Minutes</div></div>
      <div class="time-box"><div class="time-val" id="secs">--</div><div class="time-lbl">Seconds</div></div>
    </div>

    <div class="credit-card">
      <div class="created-by">Created by <span>Krishnadeep Chudasama</span></div>
      <div class="ps-note">P.S. I am more interested in my labs and code vs watching this movie.</div>
    </div>

    <div class="cicd-pill">
      <span class="dot"></span>
      <span>Served by Python v2 Azure Functions on Azure Container Apps &bull; GitHub Actions OIDC</span>
    </div>
  </main>

  <script>
    const releaseDate = new Date('2026-12-18T00:00:00-05:00').getTime();

    function updateCountdown() {
      const diff = releaseDate - Date.now();
      if (diff <= 0) {
        document.getElementById('countdown').innerHTML =
          '<div class="release-date" style="grid-column:1/-1;margin-bottom:0">NOW PLAYING IN THEATERS</div>';
        return;
      }
      document.getElementById('days').textContent = String(Math.floor(diff / 86400000)).padStart(2, '0');
      document.getElementById('hours').textContent = String(Math.floor((diff % 86400000) / 3600000)).padStart(2, '0');
      document.getElementById('mins').textContent = String(Math.floor((diff % 3600000) / 60000)).padStart(2, '0');
      document.getElementById('secs').textContent = String(Math.floor((diff % 60000) / 1000)).padStart(2, '0');
    }

    updateCountdown();
    setInterval(updateCountdown, 1000);
  </script>
</body>
</html>"""

@app.route(route="dune")
def dune_countdown(req: func.HttpRequest) -> func.HttpResponse:
    logging.info("Serving Dune: Part Three countdown page.")
    return func.HttpResponse(
        DUNE_HTML,
        mimetype="text/html",
        status_code=200
    )

@app.route(route="hello")
def hello(req: func.HttpRequest) -> func.HttpResponse:
    logging.info("Python v2 HTTP trigger processed a request.")
    name = req.params.get("name") or "Krishnadeep"
    return func.HttpResponse(
        json.dumps({
            "message": f"Hello, {name}! Live from Azure Functions Python v2 on Azure Container Apps via GitHub Actions OIDC!",
            "timestamp_utc": datetime.datetime.now(datetime.timezone.utc).isoformat()
        }),
        mimetype="application/json",
        status_code=200
    )

@app.route(route="health")
def health(req: func.HttpRequest) -> func.HttpResponse:
    return func.HttpResponse(
        json.dumps({"status": "healthy"}),
        mimetype="application/json",
        status_code=200
    )
