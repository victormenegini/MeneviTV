<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
  <title>MeneviTV — Entretenimento organizado em todas as telas</title>
  <meta name="description" content="MeneviTV: entretenimento multi-tela com reprodução adaptável, compatível com Smart TVs, TV Box e smartphones. Solicite um acesso teste." />
  <meta name="theme-color" content="#090C0B" />
  <meta property="og:title" content="MeneviTV" />
  <meta property="og:description" content="Todo o seu entretenimento organizado em um só lugar." />
  <meta property="og:type" content="website" />
  <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%23111614'/%3E%3Ccircle cx='16' cy='16' r='5' fill='%2322C55E'/%3E%3C/svg%3E" />

  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap" rel="stylesheet" />

  <style>
    /* =========================================================
       TOKENS DE DESIGN
       ========================================================= */
    :root {
      --bg: #090C0B;
      --surface: #111614;
      --surface-2: #151B18;
      --border: rgba(255, 255, 255, 0.08);
      --border-strong: rgba(255, 255, 255, 0.14);
      --accent: #22C55E;
      --accent-soft: rgba(34, 197, 94, 0.12);
      --text: #F8FAFC;
      --muted: #94A3B8;
      --radius: 18px;
      --radius-sm: 12px;
      --ease: cubic-bezier(0.22, 1, 0.36, 1);      /* saída orgânica */
      --ease-spring: cubic-bezier(0.34, 1.56, 0.64, 1);
      --maxw: 1120px;
    }

    *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
    [hidden] { display: none !important; }
    html { scroll-behavior: smooth; -webkit-text-size-adjust: 100%; }
    body {
      font-family: "Plus Jakarta Sans", "Inter", system-ui, -apple-system, sans-serif;
      background: var(--bg);
      color: var(--text);
      line-height: 1.6;
      -webkit-font-smoothing: antialiased;
      overflow-x: hidden;
    }
    /* Gradiente radial difuso no topo */
    body::before {
      content: "";
      position: fixed;
      inset: 0;
      pointer-events: none;
      z-index: -1;
      background:
        radial-gradient(60% 45% at 50% -8%, rgba(34, 197, 94, 0.14), transparent 70%),
        radial-gradient(40% 30% at 85% 0%, rgba(34, 197, 94, 0.05), transparent 70%);
    }
    a { color: inherit; text-decoration: none; }
    button { font: inherit; color: inherit; background: none; border: 0; cursor: pointer; }
    :focus-visible { outline: 2px solid var(--accent); outline-offset: 3px; border-radius: 8px; }
    ::selection { background: rgba(34, 197, 94, 0.3); }

    .container { width: 100%; max-width: var(--maxw); margin: 0 auto; padding: 0 20px; }
    section { padding: 96px 0; scroll-margin-top: 80px; }

    .eyebrow {
      display: inline-flex; align-items: center; gap: 8px;
      font-size: 0.8rem; font-weight: 500; letter-spacing: 0.02em;
      color: var(--muted);
      padding: 6px 12px;
      border: 1px solid var(--border);
      border-radius: 999px;
      background: rgba(17, 22, 20, 0.6);
    }
    .section-head { max-width: 620px; margin-bottom: 48px; }
    .section-head h2 {
      font-size: clamp(1.75rem, 4vw, 2.5rem);
      line-height: 1.15; letter-spacing: -0.03em; font-weight: 600;
      margin: 16px 0 12px;
    }
    .section-head p { color: var(--muted); font-size: 1.05rem; }

    /* =========================================================
       BOTÕES
       ========================================================= */
    .btn {
      display: inline-flex; align-items: center; justify-content: center; gap: 10px;
      height: 48px; padding: 0 22px;
      border-radius: 999px;
      font-weight: 600; font-size: 0.95rem;
      transition: transform 0.35s var(--ease), background 0.35s var(--ease),
                  border-color 0.35s var(--ease), box-shadow 0.35s var(--ease);
      white-space: nowrap;
    }
    .btn:active { transform: scale(0.97); }
    .btn-primary {
      background: var(--accent); color: #04140A;
      box-shadow: 0 0 0 0 rgba(34, 197, 94, 0.4), 0 8px 24px -8px rgba(34, 197, 94, 0.5);
    }
    .btn-primary:hover { transform: translateY(-2px); box-shadow: 0 0 0 4px rgba(34, 197, 94, 0.15), 0 12px 32px -8px rgba(34, 197, 94, 0.6); }
    .btn-ghost {
      border: 1px solid var(--border-strong);
      background: rgba(17, 22, 20, 0.5);
      backdrop-filter: blur(12px); -webkit-backdrop-filter: blur(12px);
    }
    .btn-ghost:hover { transform: translateY(-2px); border-color: rgba(255,255,255,0.24); background: rgba(21, 27, 24, 0.8); }
    .btn svg { width: 18px; height: 18px; flex-shrink: 0; }
    .btn .arrow { transition: transform 0.35s var(--ease); }
    .btn:hover .arrow { transform: translateX(3px); }

    /* =========================================================
       NAVBAR FLUTUANTE
       ========================================================= */
    .nav-wrap {
      position: fixed; top: 14px; left: 0; right: 0; z-index: 50;
      display: flex; justify-content: center; padding: 0 14px;
      transition: transform 0.5s var(--ease);
    }
    .nav {
      width: 100%; max-width: 920px;
      display: flex; align-items: center; justify-content: space-between; gap: 16px;
      height: 58px; padding: 0 10px 0 20px;
      border: 1px solid var(--border);
      border-radius: 999px;
      background: rgba(13, 17, 15, 0.55);
      backdrop-filter: blur(14px) saturate(140%); -webkit-backdrop-filter: blur(14px) saturate(140%);
      transition: background 0.4s var(--ease), border-color 0.4s var(--ease), box-shadow 0.4s var(--ease);
    }
    .nav.scrolled { background: rgba(13, 17, 15, 0.82); border-color: var(--border-strong); box-shadow: 0 10px 40px -12px rgba(0,0,0,0.6); }
    .logo { font-weight: 600; letter-spacing: -0.02em; font-size: 1.05rem; display: flex; align-items: center; gap: 8px; }
    .logo-dot { width: 7px; height: 7px; border-radius: 50%; background: var(--accent); box-shadow: 0 0 12px var(--accent); }
    .logo span { color: var(--muted); font-weight: 500; }
    .nav-links { display: none; gap: 4px; }
    .nav-links a {
      font-size: 0.9rem; color: var(--muted);
      padding: 8px 14px; border-radius: 999px;
      transition: color 0.25s var(--ease), background 0.25s var(--ease);
    }
    .nav-links a:hover { color: var(--text); background: rgba(255,255,255,0.04); }
    .nav-cta {
      display: inline-flex; align-items: center; gap: 8px;
      height: 40px; padding: 0 16px;
      border-radius: 999px;
      font-size: 0.875rem; font-weight: 500;
      border: 1px solid var(--border-strong);
      transition: border-color 0.3s var(--ease), background 0.3s var(--ease);
    }
    .nav-cta:hover { border-color: rgba(34,197,94,0.5); background: var(--accent-soft); }
    @media (min-width: 820px) { .nav-links { display: flex; } }

    /* Indicador pulsante de online */
    .pulse { position: relative; width: 8px; height: 8px; border-radius: 50%; background: var(--accent); flex-shrink: 0; }
    .pulse::after {
      content: ""; position: absolute; inset: 0; border-radius: 50%;
      background: var(--accent);
      animation: pulse 2.2s var(--ease) infinite;
    }
    @keyframes pulse { 0% { transform: scale(1); opacity: 0.7; } 80%, 100% { transform: scale(2.8); opacity: 0; } }

    /* =========================================================
       HERO
       ========================================================= */
    .hero { padding: 168px 0 72px; text-align: center; }
    .hero h1 {
      font-size: clamp(2.25rem, 7vw, 4.25rem);
      line-height: 1.04; letter-spacing: -0.045em; font-weight: 600;
      max-width: 860px; margin: 24px auto 20px;
    }
    .hero h1 .soft {
      background: linear-gradient(180deg, #F8FAFC 20%, #94A3B8 120%);
      -webkit-background-clip: text; background-clip: text; color: transparent;
    }
    .hero p.lead { color: var(--muted); font-size: clamp(1rem, 2.2vw, 1.15rem); max-width: 560px; margin: 0 auto 36px; }
    .hero-actions { display: flex; flex-wrap: wrap; gap: 12px; justify-content: center; }
    .hero-actions .btn { width: 100%; max-width: 320px; }
    @media (min-width: 560px) { .hero-actions .btn { width: auto; } }

    /* Vitrine do hero: TV + celular com interface ilustrativa */
    .showcase { position: relative; max-width: 820px; margin: 72px auto 0; display: flex; align-items: flex-end; justify-content: center; gap: 18px; }
    .device-tv, .device-phone {
      position: relative; overflow: hidden;
      background: linear-gradient(180deg, #0F1513, #0B100E);
      border: 1px solid var(--border-strong);
      box-shadow: 0 40px 80px -30px rgba(0,0,0,0.9), 0 0 0 6px rgba(255,255,255,0.015);
    }
    .device-tv { width: 76%; aspect-ratio: 16 / 9.6; border-radius: 16px; padding: clamp(10px, 2.4vw, 22px); animation: float 8s var(--ease) infinite; }
    .device-phone { width: 19%; min-width: 72px; aspect-ratio: 9 / 19; border-radius: 22px; padding: clamp(10px, 2.4vw, 18px) clamp(7px, 1.6vw, 12px); animation: float 8s var(--ease) infinite; animation-delay: -4s; }
    @keyframes float { 0%, 100% { transform: translateY(0); } 50% { transform: translateY(-8px); } }
    .ui-top { display: flex; align-items: center; gap: 2%; margin-bottom: 3.2%; }
    .ui-top b { width: 7px; height: 7px; border-radius: 50%; background: var(--accent); box-shadow: 0 0 8px var(--accent); flex-shrink: 0; }
    .ui-top i { height: 5px; border-radius: 4px; background: rgba(255,255,255,0.12); }
    .ui-top i:nth-of-type(1) { width: 11%; background: rgba(255,255,255,0.3); }
    .ui-top i:nth-of-type(2) { width: 8%; } .ui-top i:nth-of-type(3) { width: 9%; }
    .ui-top u { margin-left: auto; width: 14px; height: 14px; border-radius: 50%; border: 1px solid rgba(255,255,255,0.2); }
    .ui-feature {
      position: relative; height: 50%; border-radius: 10px; overflow: hidden;
      background: radial-gradient(80% 120% at 85% 20%, rgba(34,197,94,0.35), transparent 60%),
                  linear-gradient(120deg, #0E2A1D 0%, #10261F 45%, #16222E 100%);
    }
    .ui-feature::after { content: ""; position: absolute; inset: 0; background: linear-gradient(105deg, transparent 35%, rgba(255,255,255,0.07) 50%, transparent 65%); transform: translateX(-100%); animation: sheen 7s var(--ease) infinite; }
    .ui-copy { position: absolute; left: 5%; bottom: 12%; width: 45%; display: flex; flex-direction: column; gap: 7px; }
    .ui-copy i { display: block; height: 7px; border-radius: 4px; background: rgba(255,255,255,0.55); }
    .ui-copy i:nth-child(1) { width: 70%; height: 10px; background: rgba(255,255,255,0.85); }
    .ui-copy i:nth-child(2) { width: 90%; background: rgba(255,255,255,0.25); }
    .ui-play { display: flex; align-items: center; gap: 6px; margin-top: 4px; }
    .ui-play span { width: 22px; height: 22px; border-radius: 50%; background: var(--accent); display: grid; place-items: center; box-shadow: 0 0 16px rgba(34,197,94,0.6); }
    .ui-play span::after { content: ""; border-left: 7px solid #04140A; border-top: 4.5px solid transparent; border-bottom: 4.5px solid transparent; margin-left: 2px; }
    .ui-play em { width: 40px; height: 6px; border-radius: 4px; background: rgba(255,255,255,0.3); }
    .ui-label { height: 5px; width: 16%; border-radius: 4px; background: rgba(255,255,255,0.22); margin: 4% 0 2.4%; }
    .ui-row { display: grid; grid-template-columns: repeat(5, 1fr); gap: 2.4%; }
    .ui-row i { aspect-ratio: 16 / 10; border-radius: 7px; animation: focus 10s var(--ease) infinite; }
    .ui-row i:nth-child(1) { background: linear-gradient(135deg, #1C3B2E, #0F2219); animation-delay: 0s; }
    .ui-row i:nth-child(2) { background: linear-gradient(135deg, #1E2B3B, #111A24); animation-delay: 2s; }
    .ui-row i:nth-child(3) { background: linear-gradient(135deg, #2A2A3D, #15151F); animation-delay: 4s; }
    .ui-row i:nth-child(4) { background: linear-gradient(135deg, #173A33, #0D1F1B); animation-delay: 6s; }
    .ui-row i:nth-child(5) { background: linear-gradient(135deg, #2B3424, #161C12); animation-delay: 8s; }
    /* Foco percorrendo os cards, como a navegação pelo controle remoto */
    @keyframes focus { 0%, 18% { box-shadow: 0 0 0 2px var(--accent), 0 0 18px rgba(34,197,94,0.45); transform: scale(1.06); } 22%, 100% { box-shadow: 0 0 0 0 transparent; transform: scale(1); } }
    .device-phone .ui-top { margin-bottom: 10%; }
    .device-phone .ui-top i:nth-of-type(n+2) { display: none; }
    .device-phone .ui-top i:nth-of-type(1) { width: 40%; }
    .device-phone .ui-feature { height: 34%; border-radius: 9px; }
    .device-phone .ui-copy { gap: 4px; width: 70%; }
    .device-phone .ui-copy i:nth-child(2), .device-phone .ui-play em { display: none; }
    .device-phone .ui-play span { width: 14px; height: 14px; }
    .device-phone .ui-play span::after { border-left-width: 5px; border-top-width: 3px; border-bottom-width: 3px; }
    .device-phone .ui-label { width: 45%; margin: 12% 0 7%; }
    .device-phone .ui-row { grid-template-columns: 1fr 1fr; gap: 7%; }
    .device-phone .ui-row i { aspect-ratio: 3 / 4; animation: none; }
    .device-phone .ui-row i:nth-child(5) { display: none; }
    .float-chip {
      position: absolute; z-index: 2; display: flex; align-items: center; gap: 8px;
      padding: 8px 12px; border-radius: 999px; font-size: 0.75rem; font-weight: 500; color: var(--text);
      background: rgba(17,22,20,0.78); border: 1px solid var(--border-strong);
      backdrop-filter: blur(12px); -webkit-backdrop-filter: blur(12px);
      box-shadow: 0 10px 30px -10px rgba(0,0,0,0.7);
      animation: float 6s var(--ease) infinite;
    }
    .float-chip.c1 { top: -5%; left: 0; }
    .float-chip.c2 { bottom: 10%; right: 22%; animation-delay: -3s; }
    .float-chip svg { width: 14px; height: 14px; color: var(--accent); }
    @media (max-width: 560px) { .float-chip { font-size: 0.68rem; padding: 6px 10px; } .float-chip.c1 { top: -12%; } .float-chip.c2 { right: 18%; bottom: -6%; } .showcase { gap: 10px; } }
    @keyframes sheen { 0%, 60% { transform: translateX(-100%); } 100% { transform: translateX(100%); } }

    /* =========================================================
       CARTÕES + SPOTLIGHT (brilho na borda seguindo o ponteiro)
       ========================================================= */
    .card {
      position: relative;
      background: rgba(17, 22, 20, 0.72);
      backdrop-filter: blur(12px); -webkit-backdrop-filter: blur(12px);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 28px;
      overflow: hidden;
      isolation: isolate;
    }
    .spot::before, .spot::after {
      content: ""; position: absolute; inset: 0; border-radius: inherit; pointer-events: none;
      opacity: 0; transition: opacity 0.5s var(--ease);
    }
    /* Borda iluminada */
    .spot::before {
      padding: 1px;
      background: radial-gradient(320px circle at var(--mx, 50%) var(--my, 50%), rgba(34, 197, 94, 0.55), transparent 45%);
      -webkit-mask: linear-gradient(#000 0 0) content-box, linear-gradient(#000 0 0);
      -webkit-mask-composite: xor;
      mask: linear-gradient(#000 0 0) content-box exclude, linear-gradient(#000 0 0);
      z-index: 2;
    }
    /* Luz interna suave */
    .spot::after {
      background: radial-gradient(420px circle at var(--mx, 50%) var(--my, 50%), rgba(34, 197, 94, 0.06), transparent 50%);
      z-index: -1;
    }
    .spotlight-zone:hover .spot::before, .spotlight-zone:hover .spot::after { opacity: 1; }

    /* =========================================================
       BENTO GRID
       ========================================================= */
    .bento { display: grid; gap: 14px; grid-template-columns: 1fr; }
    @media (min-width: 760px) {
      .bento { grid-template-columns: repeat(6, 1fr); grid-auto-rows: minmax(220px, auto); }
      .b-hd { grid-column: span 4; grid-row: span 2; }
      .b-tv { grid-column: span 2; grid-row: span 2; }
      .b-multi { grid-column: span 3; }
      .b-support { grid-column: span 3; }
    }
    .card h3 { font-size: 1.15rem; font-weight: 600; letter-spacing: -0.02em; margin-bottom: 8px; }
    .card p { color: var(--muted); font-size: 0.95rem; }
    .icon-box {
      width: 40px; height: 40px; border-radius: 11px;
      display: grid; place-items: center;
      background: var(--accent-soft); color: var(--accent);
      border: 1px solid rgba(34,197,94,0.2);
      margin-bottom: 18px;
    }
    .icon-box svg { width: 20px; height: 20px; }

    /* Visual: qualidade adaptável */
    .adaptive { margin-top: 32px; display: flex; flex-direction: column; gap: 14px; }
    .quality-row { display: flex; align-items: center; gap: 14px; font-size: 0.8rem; color: var(--muted); }
    .quality-row b { width: 56px; font-weight: 500; color: var(--text); font-variant-numeric: tabular-nums; }
    .q-track { flex: 1; height: 6px; border-radius: 6px; background: rgba(255,255,255,0.05); overflow: hidden; }
    .q-fill { height: 100%; border-radius: 6px; background: linear-gradient(90deg, rgba(34,197,94,0.35), var(--accent)); transform-origin: left; transform: scaleX(0); transition: transform 1.4s var(--ease); }
    .in .q-fill { transform: scaleX(var(--w)); }
    .signal { display: flex; align-items: flex-end; gap: 4px; height: 56px; margin-top: 26px; }
    .signal i { flex: 1; border-radius: 3px 3px 0 0; background: rgba(34,197,94,0.25); animation: eq 2.4s var(--ease) infinite; }
    .signal i:nth-child(odd) { background: rgba(34,197,94,0.45); }
    @keyframes eq { 0%, 100% { height: 30%; } 50% { height: 100%; } }

    /* Chips de marcas */
    .chips { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 22px; }
    .chip {
      font-size: 0.82rem; padding: 7px 12px; border-radius: 999px;
      border: 1px solid var(--border); color: var(--text);
      background: rgba(255,255,255,0.02);
      transition: border-color 0.3s var(--ease), background 0.3s var(--ease);
    }
    .chip:hover { border-color: rgba(34,197,94,0.4); background: var(--accent-soft); }

    .support-line { display: flex; align-items: center; gap: 10px; margin-top: 22px; font-size: 0.85rem; color: var(--muted); }

    /* =========================================================
       DISPOSITIVOS
       ========================================================= */
    .devices { display: grid; gap: 14px; grid-template-columns: 1fr; }
    @media (min-width: 480px) { .devices { grid-template-columns: repeat(3, 1fr); } }
    @media (min-width: 760px) { .devices { grid-template-columns: repeat(3, 1fr); } }
    .device { padding: 24px; text-align: left; }
    .device svg { width: 30px; height: 30px; color: var(--text); opacity: 0.9; margin-bottom: 18px; }
    .device h4 { font-size: 1rem; font-weight: 600; margin-bottom: 4px; }
    .device p { font-size: 0.85rem; color: var(--muted); }

    /* =========================================================
       PLANOS
       ========================================================= */
    .plans { display: grid; gap: 14px; grid-template-columns: 1fr; }
    @media (min-width: 860px) { .plans { grid-template-columns: repeat(3, 1fr); align-items: stretch; } }
    .plan { display: flex; flex-direction: column; padding: 32px 28px; }
    .plans.single { grid-template-columns: 1fr; max-width: 440px; margin: 0 auto; }
    .plan.featured { border-color: rgba(34,197,94,0.35); background: linear-gradient(180deg, rgba(34,197,94,0.07), rgba(17,22,20,0.72) 45%); }
    .plan-top { display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; }
    .plan-name { font-weight: 600; font-size: 1rem; }
    .badge { font-size: 0.72rem; font-weight: 600; color: var(--accent); background: var(--accent-soft); border: 1px solid rgba(34,197,94,0.25); padding: 4px 10px; border-radius: 999px; }
    .price { font-size: 2.5rem; font-weight: 600; letter-spacing: -0.04em; line-height: 1; }
    .price small { font-size: 0.95rem; color: var(--muted); font-weight: 500; letter-spacing: 0; margin-left: 4px; }
    .plan-note { color: var(--muted); font-size: 0.85rem; margin: 10px 0 24px; min-height: 1.4em; }
    .plan ul { list-style: none; display: flex; flex-direction: column; gap: 12px; margin-bottom: 30px; flex: 1; }
    .plan li { display: flex; gap: 10px; align-items: flex-start; font-size: 0.92rem; color: #CBD5E1; }
    .plan li svg { width: 18px; height: 18px; color: var(--accent); flex-shrink: 0; margin-top: 2px; }
    .plan .btn { width: 100%; }
    .plans-foot { text-align: center; color: var(--muted); font-size: 0.88rem; margin-top: 28px; }
    .plans-foot a { color: var(--text); border-bottom: 1px solid var(--border-strong); transition: border-color 0.3s; }
    .plans-foot a:hover { border-color: var(--accent); }

    /* =========================================================
       FAQ (acordeão animado com grid-template-rows)
       ========================================================= */
    .faq { max-width: 760px; margin: 0 auto; display: flex; flex-direction: column; gap: 10px; }
    .faq-item { border: 1px solid var(--border); border-radius: var(--radius-sm); background: rgba(17,22,20,0.6); transition: border-color 0.4s var(--ease), background 0.4s var(--ease); }
    .faq-item.open { border-color: var(--border-strong); background: rgba(17,22,20,0.95); }
    .faq-q { width: 100%; display: flex; justify-content: space-between; align-items: center; gap: 16px; padding: 20px 22px; text-align: left; font-weight: 500; font-size: 0.98rem; }
    .faq-icon { position: relative; width: 14px; height: 14px; flex-shrink: 0; }
    .faq-icon::before, .faq-icon::after { content: ""; position: absolute; left: 0; top: 6px; width: 14px; height: 2px; border-radius: 2px; background: var(--muted); transition: transform 0.45s var(--ease), background 0.3s; }
    .faq-icon::after { transform: rotate(90deg); }
    .faq-item.open .faq-icon::after { transform: rotate(0deg); }
    .faq-item.open .faq-icon::before, .faq-item.open .faq-icon::after { background: var(--accent); }
    .faq-a { display: grid; grid-template-rows: 0fr; transition: grid-template-rows 0.5s var(--ease); }
    .faq-item.open .faq-a { grid-template-rows: 1fr; }
    .faq-a > div { overflow: hidden; }
    .faq-a p { padding: 0 22px 22px; color: var(--muted); font-size: 0.94rem; opacity: 0; transform: translateY(-6px); transition: opacity 0.4s var(--ease), transform 0.4s var(--ease); }
    .faq-item.open .faq-a p { opacity: 1; transform: none; transition-delay: 0.08s; }

    /* =========================================================
       CTA FINAL + RODAPÉ
       ========================================================= */
    .final { text-align: center; padding: 64px 28px; }
    .final h2 { font-size: clamp(1.6rem, 4vw, 2.25rem); letter-spacing: -0.03em; font-weight: 600; margin-bottom: 12px; }
    .final p { margin: 0 auto 28px; max-width: 460px; }
    footer { border-top: 1px solid var(--border); padding: 40px 0 120px; margin-top: 40px; }
    .foot { display: flex; flex-direction: column; gap: 20px; align-items: flex-start; justify-content: space-between; font-size: 0.875rem; color: var(--muted); }
    .foot-links { display: flex; flex-wrap: wrap; gap: 20px; }
    .foot-links a:hover { color: var(--text); }
    @media (min-width: 760px) { .foot { flex-direction: row; align-items: center; } footer { padding-bottom: 48px; } }

    /* =========================================================
       ANIMAÇÕES DE ENTRADA (fade-up escalonado)
       ========================================================= */
    .reveal { opacity: 0; transform: translateY(22px); transition: opacity 0.9s var(--ease), transform 0.9s var(--ease); transition-delay: calc(var(--i, 0) * 80ms); }
    .reveal.in { opacity: 1; transform: none; }

    /* =========================================================
       WIDGET DE CHAT
       ========================================================= */
    /* Orbe do assistente (substitui avatar com letra) */
    .orb {
      position: relative; flex-shrink: 0;
      width: 34px; height: 34px; border-radius: 50%;
      background:
        radial-gradient(circle at 32% 28%, rgba(255,255,255,0.85) 0 6%, transparent 22%),
        radial-gradient(circle at 35% 35%, #86EFAC 0%, #22C55E 38%, #0B6B3A 72%, #03261A 100%);
      box-shadow: 0 0 0 1px rgba(134,239,172,0.25), 0 0 18px rgba(34,197,94,0.45), inset 0 -4px 10px rgba(0,0,0,0.35);
      animation: breathe 4s var(--ease) infinite;
      overflow: hidden;
    }
    .orb::after {
      content: ""; position: absolute; inset: -30%;
      background: conic-gradient(from 0deg, transparent 0 60%, rgba(255,255,255,0.28) 70%, transparent 80%);
      animation: spin 6s linear infinite; mix-blend-mode: overlay;
    }
    .orb.sm { width: 24px; height: 24px; }
    .chat.thinking .chat-head .orb { animation-duration: 1.4s; }
    .chat.thinking .chat-head .orb::after { animation-duration: 1.2s; }
    @keyframes breathe { 0%, 100% { transform: scale(1); box-shadow: 0 0 0 1px rgba(134,239,172,0.25), 0 0 14px rgba(34,197,94,0.35), inset 0 -4px 10px rgba(0,0,0,0.35); } 50% { transform: scale(1.05); box-shadow: 0 0 0 1px rgba(134,239,172,0.35), 0 0 24px rgba(34,197,94,0.6), inset 0 -4px 10px rgba(0,0,0,0.35); } }
    @keyframes spin { to { transform: rotate(360deg); } }

    .chat-fab {
      position: fixed; right: 18px; bottom: 18px; z-index: 60;
      display: flex; align-items: center; gap: 10px;
      height: 54px; padding: 0 20px 0 12px;
      border-radius: 999px;
      background: rgba(17, 22, 20, 0.85);
      border: 1px solid var(--border-strong);
      backdrop-filter: blur(14px); -webkit-backdrop-filter: blur(14px);
      box-shadow: 0 12px 40px -12px rgba(0,0,0,0.7);
      font-weight: 500; font-size: 0.92rem;
      transition: transform 0.45s var(--ease-spring), opacity 0.3s var(--ease), border-color 0.3s;
    }
    .chat-fab:hover { transform: translateY(-3px); border-color: rgba(34,197,94,0.45); }
    .chat-fab.hidden { transform: scale(0.8) translateY(10px); opacity: 0; pointer-events: none; }

    .chat {
      position: fixed; z-index: 70;
      right: 0; bottom: 0; left: 0;
      height: min(640px, 88dvh);
      display: flex; flex-direction: column;
      background: rgba(13, 17, 15, 0.95);
      border: 1px solid var(--border-strong);
      border-radius: 22px 22px 0 0;
      backdrop-filter: blur(18px) saturate(140%); -webkit-backdrop-filter: blur(18px) saturate(140%);
      box-shadow: 0 30px 80px -20px rgba(0,0,0,0.8);
      transform-origin: bottom right;
      transform: translateY(24px) scale(0.96);
      opacity: 0; pointer-events: none; visibility: hidden;
      transition: transform 0.5s var(--ease), opacity 0.35s var(--ease), visibility 0s linear 0.5s;
      overflow: hidden;
    }
    .chat.open { transform: none; opacity: 1; pointer-events: auto; visibility: visible; transition: transform 0.5s var(--ease), opacity 0.35s var(--ease), visibility 0s; }
    @media (min-width: 560px) {
      .chat { left: auto; right: 18px; bottom: 18px; width: 400px; border-radius: 22px; }
    }
    .chat-head { display: flex; align-items: center; gap: 12px; padding: 14px 12px 12px 16px; border-bottom: 1px solid var(--border); flex-shrink: 0; }
    .chat-title { flex: 1; min-width: 0; }
    .chat-title strong { display: block; font-size: 0.95rem; font-weight: 600; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
    .chat-status { display: flex; align-items: center; gap: 7px; font-size: 0.78rem; color: var(--muted); }
    .head-actions { display: flex; gap: 2px; }
    .icon-btn { position: relative; width: 34px; height: 34px; border-radius: 10px; display: grid; place-items: center; color: var(--muted); transition: background 0.25s, color 0.25s; }
    .icon-btn:hover { background: rgba(255,255,255,0.06); color: var(--text); }
    .icon-btn.active { background: var(--accent-soft); color: var(--accent); }
    .icon-btn svg { width: 18px; height: 18px; }
    .icon-btn[disabled] { opacity: 0.35; pointer-events: none; }

    /* Duas "telas" dentro do chat: conversa e histórico */
    .chat-views { position: relative; flex: 1; min-height: 0; }
    .view { position: absolute; inset: 0; display: flex; flex-direction: column; transition: transform 0.45s var(--ease), opacity 0.3s var(--ease); }
    .view-history { transform: translateX(100%); opacity: 0; pointer-events: none; }
    .chat.history .view-chat { transform: translateX(-24%); opacity: 0; pointer-events: none; }
    .chat.history .view-history { transform: none; opacity: 1; pointer-events: auto; }

    .chat-body { flex: 1; overflow-y: auto; padding: 18px; display: flex; flex-direction: column; gap: 10px; overscroll-behavior: contain; }
    .chat-body::-webkit-scrollbar, .hist-list::-webkit-scrollbar { width: 6px; }
    .chat-body::-webkit-scrollbar-thumb, .hist-list::-webkit-scrollbar-thumb { background: rgba(255,255,255,0.08); border-radius: 6px; }
    .msg { max-width: 86%; padding: 11px 14px; border-radius: 16px; font-size: 0.92rem; line-height: 1.55; overflow-wrap: anywhere; animation: msgIn 0.45s var(--ease) both; }
    .msg.bot { align-self: flex-start; background: var(--surface-2); border: 1px solid var(--border); border-bottom-left-radius: 6px; }
    .msg.user { align-self: flex-end; background: var(--accent); color: #04140A; font-weight: 500; border-bottom-right-radius: 6px; }
    .msg a { color: var(--accent); text-decoration: underline; text-underline-offset: 2px; }
    .msg.user a { color: #04140A; }
    .msg.note { align-self: center; max-width: 92%; background: transparent; border: 0; padding: 2px 6px; font-size: 0.78rem; color: var(--muted); text-align: center; }
    @keyframes msgIn { from { opacity: 0; transform: translateY(8px) scale(0.98); } to { opacity: 1; transform: none; } }

    .typing { align-self: flex-start; display: flex; flex-direction: column; gap: 8px; animation: msgIn 0.4s var(--ease) both; }
    .dots { display: inline-flex; gap: 5px; padding: 14px 16px; background: var(--surface-2); border: 1px solid var(--border); border-radius: 16px; border-bottom-left-radius: 6px; width: fit-content; }
    .dots i { width: 7px; height: 7px; border-radius: 50%; background: var(--muted); animation: blink 1.3s var(--ease) infinite; }
    .dots i:nth-child(2) { animation-delay: 0.16s; }
    .dots i:nth-child(3) { animation-delay: 0.32s; }
    @keyframes blink { 0%, 80%, 100% { opacity: 0.25; transform: translateY(0); } 40% { opacity: 1; transform: translateY(-3px); } }
    .wake-note { font-size: 0.78rem; color: var(--muted); max-width: 280px; padding-left: 4px; animation: msgIn 0.5s var(--ease) both; }

    .suggestions { display: flex; flex-wrap: wrap; gap: 8px; padding: 4px 0 2px; }
    .suggestion { font-size: 0.82rem; padding: 8px 12px; border-radius: 999px; border: 1px solid var(--border-strong); color: var(--text); transition: border-color 0.25s, background 0.25s, transform 0.3s var(--ease); animation: msgIn 0.5s var(--ease) both; }
    .suggestion:hover { border-color: rgba(34,197,94,0.5); background: var(--accent-soft); transform: translateY(-1px); }

    .inline-actions { display: flex; flex-wrap: wrap; gap: 8px; align-self: flex-start; animation: msgIn 0.45s var(--ease) both; }
    .pill-btn { display: inline-flex; align-items: center; gap: 8px; font-size: 0.84rem; font-weight: 600; padding: 9px 14px; border-radius: 999px; background: var(--accent-soft); border: 1px solid rgba(34,197,94,0.3); color: var(--accent); transition: background 0.25s, transform 0.3s var(--ease); }
    .pill-btn:hover { background: rgba(34,197,94,0.2); transform: translateY(-1px); }
    .pill-btn.neutral { background: rgba(255,255,255,0.03); border-color: var(--border-strong); color: var(--text); }
    .pill-btn svg { width: 16px; height: 16px; }

    .chat-input { display: flex; gap: 8px; align-items: flex-end; padding: 12px 12px 8px; border-top: 1px solid var(--border); flex-shrink: 0; }
    .input-wrap { flex: 1; min-width: 0; position: relative; }
    .chat-input textarea {
      display: block; width: 100%; resize: none;
      height: 44px; max-height: 120px;
      padding: 11px 14px; border-radius: 14px;
      background: rgba(255,255,255,0.03); border: 1px solid var(--border);
      color: var(--text); font: inherit; font-size: 0.92rem; line-height: 1.45;
      overflow-y: hidden;               /* sem barra de rolagem até atingir a altura máxima */
      scrollbar-width: thin; scrollbar-color: rgba(255,255,255,0.12) transparent;
      transition: border-color 0.25s;
    }
    .chat-input textarea::-webkit-scrollbar { width: 4px; }
    .chat-input textarea::-webkit-scrollbar-thumb { background: rgba(255,255,255,0.12); border-radius: 4px; }
    .chat-input textarea::-webkit-scrollbar-button { display: none; height: 0; }
    .chat-input textarea:focus { outline: none; border-color: rgba(34,197,94,0.45); }
    .chat-input textarea::placeholder { color: #64748B; }
    .chat.listening .chat-input textarea { border-color: rgba(34,197,94,0.6); }

    .round-btn { width: 44px; height: 44px; flex-shrink: 0; border-radius: 13px; display: grid; place-items: center; transition: transform 0.3s var(--ease-spring), opacity 0.2s, background 0.25s, color 0.25s; }
    .round-btn svg { width: 18px; height: 18px; }
    .send { background: var(--accent); color: #04140A; }
    .send:hover { transform: scale(1.05); }
    .send:disabled { opacity: 0.35; cursor: not-allowed; transform: none; }
    .mic { position: relative; border: 1px solid var(--border-strong); color: var(--muted); background: rgba(255,255,255,0.02); }
    .mic:hover { color: var(--text); border-color: rgba(255,255,255,0.25); }
    .mic.on { color: #04140A; background: var(--accent); border-color: var(--accent); }
    .mic.on::before, .mic.on::after { content: ""; position: absolute; inset: -1px; border-radius: inherit; border: 2px solid var(--accent); animation: ring 1.6s var(--ease) infinite; }
    .mic.on::after { animation-delay: 0.8s; }
    @keyframes ring { from { transform: scale(1); opacity: 0.7; } to { transform: scale(1.5); opacity: 0; } }
    .chat-foot { text-align: center; font-size: 0.7rem; color: #64748B; padding: 0 12px calc(10px + env(safe-area-inset-bottom)); min-height: 1.2em; transition: color 0.3s; flex-shrink: 0; }
    .chat-foot.alert { color: #FBBF24; }

    /* Histórico */
    .hist-head { display: flex; align-items: center; justify-content: space-between; padding: 14px 16px 6px; }
    .hist-head h3 { font-size: 0.85rem; font-weight: 600; color: var(--muted); letter-spacing: 0.01em; }
    .hist-list { flex: 1; overflow-y: auto; padding: 6px 10px 10px; display: flex; flex-direction: column; gap: 4px; overscroll-behavior: contain; }
    .hist-item { display: flex; align-items: center; gap: 6px; border-radius: 12px; border: 1px solid transparent; transition: background 0.25s, border-color 0.25s; animation: msgIn 0.4s var(--ease) both; }
    .hist-item:hover { background: rgba(255,255,255,0.03); border-color: var(--border); }
    .hist-item.current { background: var(--accent-soft); border-color: rgba(34,197,94,0.25); }
    .hist-open { flex: 1; min-width: 0; text-align: left; padding: 11px 4px 11px 12px; }
    .hist-open strong { display: block; font-size: 0.88rem; font-weight: 500; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
    .hist-open span { font-size: 0.74rem; color: var(--muted); }
    .hist-del { flex-shrink: 0; height: 30px; min-width: 30px; margin-right: 6px; border-radius: 9px; display: grid; place-items: center; color: var(--muted); font-size: 0.75rem; font-weight: 600; transition: background 0.25s, color 0.25s, padding 0.3s var(--ease); }
    .hist-del:hover { background: rgba(248,113,113,0.12); color: #F87171; }
    .hist-del svg { width: 15px; height: 15px; }
    .hist-del.confirm { padding: 0 10px; background: rgba(248,113,113,0.16); color: #F87171; }
    .hist-empty { margin: auto; text-align: center; color: var(--muted); font-size: 0.88rem; padding: 40px 20px; }
    .hist-foot { padding: 10px 12px calc(12px + env(safe-area-inset-bottom)); border-top: 1px solid var(--border); display: flex; gap: 8px; }
    .hist-foot button { flex: 1; height: 42px; border-radius: 12px; font-size: 0.85rem; font-weight: 600; transition: background 0.25s, color 0.25s, border-color 0.25s; }
    .btn-new { background: var(--accent); color: #04140A; }
    .btn-clear { border: 1px solid var(--border-strong); color: var(--muted); }
    .btn-clear:hover { color: #F87171; border-color: rgba(248,113,113,0.4); }
    .btn-clear.confirm { background: rgba(248,113,113,0.16); color: #F87171; border-color: rgba(248,113,113,0.5); }
    .btn-clear[disabled] { opacity: 0.4; pointer-events: none; }
    .hist-note { font-size: 0.72rem; color: #64748B; text-align: center; padding: 0 16px 8px; }

    /* =========================================================
       PRÉ-CHECK (assistente de 30 segundos antes do teste)
       ========================================================= */
    .sheet-bg { position: fixed; inset: 0; z-index: 80; background: rgba(4,6,5,0.62); backdrop-filter: blur(8px); -webkit-backdrop-filter: blur(8px); opacity: 0; pointer-events: none; transition: opacity 0.35s var(--ease); display: flex; align-items: flex-end; justify-content: center; }
    .sheet-bg.open { opacity: 1; pointer-events: auto; }
    .sheet {
      width: 100%; max-width: 520px; max-height: 92dvh; overflow-y: auto; overscroll-behavior: contain;
      background: rgba(15,20,18,0.97); border: 1px solid var(--border-strong); border-bottom: 0;
      border-radius: 24px 24px 0 0; padding: 22px 20px calc(20px + env(safe-area-inset-bottom));
      box-shadow: 0 -20px 60px -20px rgba(0,0,0,0.8);
      transform: translateY(40px); transition: transform 0.5s var(--ease);
    }
    .sheet-bg.open .sheet { transform: none; }
    @media (min-width: 640px) { .sheet-bg { align-items: center; } .sheet { border-radius: 24px; border-bottom: 1px solid var(--border-strong); padding: 26px; } }
    .sheet-top { display: flex; align-items: center; justify-content: space-between; margin-bottom: 18px; }
    .progress { display: flex; gap: 6px; }
    .progress i { width: 22px; height: 4px; border-radius: 4px; background: rgba(255,255,255,0.1); transition: background 0.4s var(--ease), width 0.4s var(--ease); }
    .progress i.on { background: var(--accent); width: 34px; }
    .step { display: none; animation: stepIn 0.45s var(--ease) both; }
    .step.active { display: block; }
    @keyframes stepIn { from { opacity: 0; transform: translateX(14px); } to { opacity: 1; transform: none; } }
    .step h3 { font-size: 1.3rem; font-weight: 600; letter-spacing: -0.02em; margin-bottom: 6px; }
    .step > p { color: var(--muted); font-size: 0.92rem; margin-bottom: 18px; }
    .opts { display: grid; grid-template-columns: 1fr 1fr; gap: 10px; }
    .opt {
      display: flex; flex-direction: column; align-items: flex-start; gap: 10px; text-align: left;
      padding: 14px; border-radius: 14px; border: 1px solid var(--border); background: rgba(255,255,255,0.02);
      font-size: 0.9rem; font-weight: 500; transition: border-color 0.25s, background 0.25s, transform 0.3s var(--ease);
    }
    .opt:hover { border-color: rgba(34,197,94,0.45); background: var(--accent-soft); transform: translateY(-2px); }
    .opt.sel { border-color: var(--accent); background: var(--accent-soft); }
    .opt svg { width: 22px; height: 22px; color: var(--accent); }
    .opt small { display: block; font-size: 0.75rem; color: var(--muted); font-weight: 400; margin-top: 2px; }
    .opts.one { grid-template-columns: 1fr; }
    .hint-box { display: flex; gap: 12px; align-items: flex-start; padding: 12px 14px; border-radius: 12px; border: 1px dashed var(--border-strong); color: var(--muted); font-size: 0.82rem; margin-top: 14px; }
    .hint-box svg { width: 44px; height: 32px; flex-shrink: 0; }
    .sheet-foot { display: flex; justify-content: space-between; align-items: center; gap: 12px; margin-top: 20px; }
    .link-btn { font-size: 0.84rem; color: var(--muted); text-decoration: underline; text-underline-offset: 3px; }
    .link-btn:hover { color: var(--text); }

    .gauge { position: relative; width: 210px; height: 120px; margin: 4px auto 6px; }
    .gauge svg { width: 100%; height: 100%; overflow: visible; }
    .gauge .track { stroke: rgba(255,255,255,0.08); }
    .gauge .val { stroke: var(--accent); stroke-dasharray: 283; stroke-dashoffset: 283; transition: stroke-dashoffset 0.4s var(--ease), stroke 0.4s; filter: drop-shadow(0 0 6px rgba(34,197,94,0.5)); }
    .gauge-num { position: absolute; left: 0; right: 0; bottom: 4px; text-align: center; }
    .gauge-num b { display: block; font-size: 2.2rem; font-weight: 600; letter-spacing: -0.04em; line-height: 1; font-variant-numeric: tabular-nums; }
    .gauge-num span { font-size: 0.78rem; color: var(--muted); }
    .test-state { text-align: center; color: var(--muted); font-size: 0.85rem; min-height: 1.4em; }

    .summary { display: flex; flex-direction: column; gap: 2px; border: 1px solid var(--border); border-radius: 14px; overflow: hidden; margin-bottom: 14px; }
    .summary div { display: flex; justify-content: space-between; gap: 12px; padding: 12px 14px; background: rgba(255,255,255,0.02); font-size: 0.88rem; }
    .summary span { color: var(--muted); }
    .verdict { display: flex; gap: 12px; align-items: flex-start; padding: 14px; border-radius: 14px; font-size: 0.9rem; margin-bottom: 4px; }
    .verdict b { display: block; margin-bottom: 2px; }
    .verdict.good { background: var(--accent-soft); border: 1px solid rgba(34,197,94,0.3); }
    .verdict.mid { background: rgba(245,158,11,0.1); border: 1px solid rgba(245,158,11,0.3); }
    .verdict.bad { background: rgba(248,113,113,0.1); border: 1px solid rgba(248,113,113,0.3); }
    .verdict ul { margin: 6px 0 0 18px; color: var(--muted); font-size: 0.84rem; }
    .verdict .ico { font-size: 1.2rem; line-height: 1.3; }

    /* =========================================================
       AVISO (notificação publicada pela página do operador)
       ========================================================= */
    .notice {
      position: fixed; z-index: 55; left: 50%; top: 84px; width: min(520px, calc(100% - 28px));
      display: flex; gap: 12px; align-items: flex-start; padding: 14px 12px 14px 16px; border-radius: 16px;
      background: rgba(17,22,20,0.92); border: 1px solid var(--border-strong);
      backdrop-filter: blur(14px); -webkit-backdrop-filter: blur(14px);
      box-shadow: 0 20px 50px -18px rgba(0,0,0,0.8);
      transform: translate(-50%, -16px); opacity: 0; pointer-events: none;
      transition: transform 0.55s var(--ease), opacity 0.4s var(--ease);
    }
    .notice.show { transform: translate(-50%, 0); opacity: 1; pointer-events: auto; }
    .notice .n-dot { width: 9px; height: 9px; border-radius: 50%; margin-top: 6px; flex-shrink: 0; background: #F59E0B; box-shadow: 0 0 10px #F59E0B; }
    .notice[data-tipo="info"] .n-dot, .notice[data-tipo="resolvido"] .n-dot { background: var(--accent); box-shadow: 0 0 10px var(--accent); }
    .notice[data-tipo="manutencao"] .n-dot { background: #60A5FA; box-shadow: 0 0 10px #60A5FA; }
    .notice .n-body { flex: 1; min-width: 0; }
    .notice strong { display: block; font-size: 0.88rem; font-weight: 600; margin-bottom: 2px; }
    .notice p { font-size: 0.86rem; color: #CBD5E1; overflow-wrap: anywhere; }
    .notice small { display: block; font-size: 0.72rem; color: var(--muted); margin-top: 4px; }
    .notice button { width: 30px; height: 30px; border-radius: 9px; display: grid; place-items: center; color: var(--muted); flex-shrink: 0; }
    .notice button:hover { background: rgba(255,255,255,0.06); color: var(--text); }
    .notice button svg { width: 16px; height: 16px; }

    @media (prefers-reduced-motion: reduce) {
      *, *::before, *::after { animation-duration: 0.01ms !important; animation-iteration-count: 1 !important; transition-duration: 0.01ms !important; scroll-behavior: auto !important; }
      .reveal { opacity: 1; transform: none; }
    }
  </style>
</head>
<body>

  <!-- ===================== NAVBAR ===================== -->
  <div class="nav-wrap">
    <nav class="nav" id="nav" aria-label="Principal">
      <a href="#topo" class="logo" aria-label="MeneviTV, início"><i class="logo-dot"></i>Menevi<span>TV</span></a>
      <div class="nav-links">
        <a href="#experiencia">Experiência</a>
        <a href="#dispositivos">Dispositivos</a>
        <a href="#planos">Planos</a>
        <a href="#duvidas">Dúvidas</a>
      </div>
      <button class="nav-cta" data-open-chat><span class="pulse"></span>Assistente</button>
    </nav>
  </div>

  <main id="topo">
    <!-- ===================== HERO ===================== -->
    <section class="hero">
      <div class="container">
        <span class="eyebrow reveal"><span class="pulse"></span>Atendimento online agora</span>
        <h1 class="reveal" style="--i:1"><span class="soft">Todo o seu entretenimento organizado em um só lugar.</span></h1>
        <p class="lead reveal" style="--i:2">Assista na Smart TV, no TV Box ou no celular, com a mesma conta e qualidade que se ajusta à sua internet.</p>
        <div class="hero-actions reveal" style="--i:3">
          <a class="btn btn-primary" data-wa="teste" data-precheck target="_blank" rel="noopener">
            Solicitar Acesso Teste
            <svg class="arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>
          </a>
          <button class="btn btn-ghost" data-open-chat>
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l1.9 4.6L18.5 9.5l-4.6 1.9L12 16l-1.9-4.6L5.5 9.5l4.6-1.9z"/><path d="M19 15l.8 2.2L22 18l-2.2.8L19 21l-.8-2.2L16 18l2.2-.8z"/></svg>
            Tirar Dúvidas com IA
          </button>
        </div>

        <div class="showcase reveal" style="--i:4" aria-hidden="true">
          <div class="float-chip c1"><span class="pulse"></span>Qualidade ajustada à sua internet</div>
          <div class="device-tv">
            <div class="ui-top"><b></b><i></i><i></i><i></i><u></u></div>
            <div class="ui-feature"><div class="ui-copy"><i></i><i></i><div class="ui-play"><span></span><em></em></div></div></div>
            <div class="ui-label"></div>
            <div class="ui-row"><i></i><i></i><i></i><i></i><i></i></div>
          </div>
          <div class="device-phone">
            <div class="ui-top"><b></b><i></i><i></i><i></i></div>
            <div class="ui-feature"><div class="ui-copy"><i></i><i></i><div class="ui-play"><span></span><em></em></div></div></div>
            <div class="ui-label"></div>
            <div class="ui-row"><i></i><i></i><i></i><i></i><i></i></div>
          </div>
          <div class="float-chip c2"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>TV e celular, mesma conta</div>
        </div>
        </div>
      </div>
    </section>

    <!-- ===================== EXPERIÊNCIA (BENTO) ===================== -->
    <section id="experiencia">
      <div class="container">
        <div class="section-head">
          <span class="eyebrow reveal">Experiência</span>
          <h2 class="reveal" style="--i:1">Feito para funcionar bem, sem complicação.</h2>
          <p class="reveal" style="--i:2">Uma configuração rápida e suporte de verdade sempre que precisar.</p>
        </div>

        <div class="bento spotlight-zone">
          <article class="card spot b-hd reveal" data-adaptive>
            <div class="icon-box"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="4" width="20" height="14" rx="2"/><path d="M8 21h8"/><path d="M7 9v4M7 11h3M10 9v4M14 9h1.5a2 2 0 010 4H14z"/></svg></div>
            <h3>Alta definição que se adapta à sua internet</h3>
            <p>A reprodução ajusta a qualidade automaticamente conforme a velocidade da conexão. Assim você assiste com menos travamentos, mesmo quando a rede oscila.</p>
            <div class="adaptive">
              <div class="quality-row"><b>Full HD</b><div class="q-track"><div class="q-fill" style="--w:.95"></div></div></div>
              <div class="quality-row"><b>HD</b><div class="q-track"><div class="q-fill" style="--w:.7"></div></div></div>
              <div class="quality-row"><b>SD</b><div class="q-track"><div class="q-fill" style="--w:.42"></div></div></div>
            </div>
            <div class="signal" aria-hidden="true">
              <i style="animation-delay:-.2s"></i><i style="animation-delay:-.9s"></i><i style="animation-delay:-.5s"></i><i style="animation-delay:-1.4s"></i><i style="animation-delay:-.1s"></i><i style="animation-delay:-1.8s"></i><i style="animation-delay:-.7s"></i><i style="animation-delay:-1.1s"></i><i style="animation-delay:-.3s"></i><i style="animation-delay:-2s"></i><i style="animation-delay:-.6s"></i><i style="animation-delay:-1.6s"></i><i style="animation-delay:-.4s"></i><i style="animation-delay:-1.2s"></i><i style="animation-delay:-.8s"></i><i style="animation-delay:-1.9s"></i>
            </div>
          </article>

          <article class="card spot b-tv reveal" style="--i:1">
            <div class="icon-box"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="5" width="20" height="13" rx="2"/><path d="M8 21h8M12 18v3"/></svg></div>
            <h3>Compatível com as principais Smart TVs</h3>
            <p>Funciona nas marcas e sistemas mais usados no Brasil. A gente te guia na instalação passo a passo.</p>
            <div class="chips">
              <span class="chip">LG</span><span class="chip">Samsung</span><span class="chip">Philips</span><span class="chip">Android TV</span><span class="chip">TV Box</span>
            </div>
          </article>

          <article class="card spot b-multi reveal" style="--i:2">
            <div class="icon-box"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="7" y="2" width="10" height="20" rx="2.5"/><path d="M11 18h2"/></svg></div>
            <h3>No celular também</h3>
            <p>Leve junto no smartphone Android ou iPhone e continue assistindo onde estiver.</p>
          </article>

          <article class="card spot b-support reveal" style="--i:3">
            <div class="icon-box"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12a8 8 0 01-11.6 7.1L4 20.5l1.4-4.9A8 8 0 1121 12z"/></svg></div>
            <h3>Suporte técnico rápido</h3>
            <p>Atendimento humano pelo WhatsApp e um assistente no site para as dúvidas do dia a dia.</p>
            <div class="support-line"><span class="pulse"></span>Respostas pelo WhatsApp</div>
          </article>
        </div>
      </div>
    </section>

    <!-- ===================== DISPOSITIVOS ===================== -->
    <section id="dispositivos">
      <div class="container">
        <div class="section-head">
          <span class="eyebrow reveal">Dispositivos</span>
          <h2 class="reveal" style="--i:1">Uma conta, todas as telas.</h2>
          <p class="reveal" style="--i:2">Não sabe se o seu aparelho é compatível? Pergunte ao assistente: ele te diz em segundos.</p>
        </div>
        <div class="devices spotlight-zone">
          <div class="card spot device reveal">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="5" width="20" height="13" rx="2"/><path d="M8 21h8M12 18v3"/></svg>
            <h4>Smart TV</h4><p>LG, Samsung, Philips e Android TV</p>
          </div>
          <div class="card spot device reveal" style="--i:1">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="7" width="14" height="10" rx="2"/><circle cx="12" cy="12" r="1.5"/><path d="M9 20h6"/></svg>
            <h4>TV Box</h4><p>Aparelhos com Android</p>
          </div>
          <div class="card spot device reveal" style="--i:2">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><rect x="7" y="2" width="10" height="20" rx="2.5"/><path d="M11 18h2"/></svg>
            <h4>Smartphone</h4><p>Android e iPhone</p>
          </div>
        </div>
      </div>
    </section>

    <!-- ===================== PLANOS ===================== -->
    <section id="planos">
      <div class="container">
        <div class="section-head" style="margin-left:auto;margin-right:auto;text-align:center">
          <span class="eyebrow reveal">Planos</span>
          <h2 class="reveal" style="--i:1">Simples, sem fidelidade.</h2>
          <p class="reveal" style="--i:2">Um plano só, com tudo incluído. Teste antes de assinar.</p>
        </div>
        <!-- Os cartões são gerados a partir de CONFIG.PLANOS (no script abaixo) -->
        <div class="plans spotlight-zone" id="plans"></div>
        <p class="plans-foot reveal">Ainda em dúvida? <a data-wa="teste" data-precheck target="_blank" rel="noopener">Peça um acesso teste</a> antes de escolher.</p>
      </div>
    </section>

    <!-- ===================== FAQ ===================== -->
    <section id="duvidas">
      <div class="container">
        <div class="section-head" style="margin-left:auto;margin-right:auto;text-align:center">
          <span class="eyebrow reveal">Dúvidas</span>
          <h2 class="reveal" style="--i:1">Perguntas frequentes</h2>
        </div>
        <div class="faq" id="faq"></div>
      </div>
    </section>

    <!-- ===================== CTA FINAL ===================== -->
    <section style="padding-top:24px">
      <div class="container spotlight-zone">
        <div class="card spot final reveal">
          <h2>Pronto para testar?</h2>
          <p>Fale com a gente no WhatsApp e receba seu acesso teste com o passo a passo para o seu aparelho.</p>
          <a class="btn btn-primary" data-wa="teste" data-precheck target="_blank" rel="noopener">
            Solicitar Acesso Teste
            <svg class="arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>
          </a>
        </div>
      </div>
    </section>
  </main>

  <!-- ===================== RODAPÉ ===================== -->
  <footer>
    <div class="container foot">
      <a href="#topo" class="logo"><i class="logo-dot"></i>Menevi<span>TV</span></a>
      <div class="foot-links">
        <a href="#planos">Planos</a>
        <a href="#duvidas">Dúvidas</a>
        <a data-wa="geral" target="_blank" rel="noopener">WhatsApp</a>
      </div>
      <span>© <span id="year"></span> MeneviTV</span>
    </div>
  </footer>

  <!-- ===================== AVISO ===================== -->
  <div class="notice" id="notice" role="status" aria-live="polite">
    <span class="n-dot"></span>
    <div class="n-body"><strong id="noticeTitle"></strong><p id="noticeText"></p><small id="noticeTime"></small></div>
    <button id="noticeClose" aria-label="Fechar aviso"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg></button>
  </div>

  <!-- ===================== PRÉ-CHECK ===================== -->
  <div class="sheet-bg" id="pc" aria-hidden="true">
    <div class="sheet" role="dialog" aria-modal="true" aria-labelledby="pcTitle">
      <div class="sheet-top">
        <div class="progress" id="pcProg"><i></i><i></i><i></i><i></i></div>
        <button class="icon-btn" id="pcClose" aria-label="Fechar"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg></button>
      </div>

      <!-- 1. Aparelho -->
      <div class="step active" data-step="1">
        <h3 id="pcTitle">Onde você vai assistir?</h3>
        <p>Leva 30 segundos e o seu teste já chega configurado para o aparelho certo.</p>
        <div class="opts" id="pcDevices"></div>
      </div>

      <!-- 2. Ano da TV -->
      <div class="step" data-step="2">
        <h3>Qual o ano da sua TV?</h3>
        <p>Pode ser aproximado.</p>
        <div class="opts" id="pcYears"></div>
        <div class="hint-box">
          <svg viewBox="0 0 44 32" fill="none" stroke="currentColor" stroke-width="1.4"><rect x="1" y="1" width="42" height="26" rx="3"/><path d="M16 31h12"/><rect x="27" y="15" width="12" height="8" rx="1" stroke="#22C55E" stroke-width="1.6"/><path d="M29 18h8M29 20.5h5" stroke="#22C55E"/></svg>
          <span>Não sabe? Olhe a etiqueta atrás da TV, ou vá em <b>Configurações › Suporte › Sobre esta TV</b>.</span>
        </div>
      </div>

      <!-- 3. Internet -->
      <div class="step" data-step="3">
        <h3>Vamos testar sua internet</h3>
        <p id="pcNetHint">Faça o teste com o celular conectado no <b>mesmo Wi-Fi da TV</b>, de preferência perto dela.</p>
        <div class="opts" id="pcConn"></div>
        <div id="pcTestArea" hidden>
          <div class="gauge" aria-hidden="true">
            <svg viewBox="0 0 210 120"><path class="track" d="M15 110 A90 90 0 0 1 195 110" fill="none" stroke-width="12" stroke-linecap="round"/><path class="val" id="pcArc" d="M15 110 A90 90 0 0 1 195 110" fill="none" stroke-width="12" stroke-linecap="round"/></svg>
            <div class="gauge-num"><b id="pcMbps">0</b><span>Mbps</span></div>
          </div>
          <div class="test-state" id="pcState">Preparando…</div>
        </div>
      </div>

      <!-- 4. Resultado -->
      <div class="step" data-step="4">
        <h3>Tudo pronto!</h3>
        <p>Confira o resumo. Ele vai junto na mensagem para agilizar o seu teste.</p>
        <div class="summary" id="pcSummary"></div>
        <div id="pcVerdict"></div>
        <a class="btn btn-primary" id="pcSend" target="_blank" rel="noopener" style="width:100%;margin-top:16px">
          Enviar pedido de teste no WhatsApp
          <svg class="arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>
        </a>
      </div>

      <div class="sheet-foot">
        <button class="link-btn" id="pcBack" type="button" hidden>Voltar</button>
        <a class="link-btn" data-wa="teste" target="_blank" rel="noopener" id="pcSkip" style="margin-left:auto">Pular e falar direto no WhatsApp</a>
      </div>
    </div>
  </div>

  <!-- ===================== CHAT ===================== -->
  <button class="chat-fab" id="chatFab" data-open-chat aria-label="Abrir assistente">
    <span class="orb sm" aria-hidden="true"></span>
    Assistente
  </button>

  <div class="chat" id="chat" role="dialog" aria-label="Assistente MeneviTV" aria-hidden="true">
    <div class="chat-head">
      <span class="orb" aria-hidden="true"></span>
      <div class="chat-title">
        <strong>Assistente MeneviTV</strong>
        <span class="chat-status"><span class="pulse"></span><span id="chatStatus">Online</span></span>
      </div>
      <div class="head-actions">
        <button class="icon-btn" id="btnNew" title="Nova conversa" aria-label="Nova conversa">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 013 3L7 19l-4 1 1-4z"/></svg>
        </button>
        <button class="icon-btn" id="btnHistory" title="Histórico de conversas" aria-label="Histórico de conversas" aria-pressed="false">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 12a9 9 0 109-9 9.7 9.7 0 00-6.7 2.8L3 8"/><path d="M3 3v5h5"/><path d="M12 7v5l3 2"/></svg>
        </button>
        <a class="icon-btn" data-wa="chat" target="_blank" rel="noopener" title="Falar com atendente no WhatsApp" aria-label="Falar com atendente no WhatsApp">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 18v-6a9 9 0 0118 0v6"/><path d="M21 19a2 2 0 01-2 2h-1v-6h3zM3 19a2 2 0 002 2h1v-6H3z"/></svg>
        </a>
        <button class="icon-btn" id="chatClose" title="Fechar" aria-label="Fechar assistente">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>
        </button>
      </div>
    </div>

    <div class="chat-views">
      <!-- Tela da conversa -->
      <div class="view view-chat">
        <div class="chat-body" id="chatBody" aria-live="polite"></div>
        <form class="chat-input" id="chatForm">
          <div class="input-wrap">
            <textarea id="chatText" rows="1" placeholder="Escreva sua dúvida…" maxlength="800" aria-label="Mensagem"></textarea>
          </div>
          <button class="round-btn mic" id="chatMic" type="button" aria-label="Falar pelo microfone" title="Falar pelo microfone" hidden>
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0014 0M12 18v3"/></svg>
          </button>
          <button class="round-btn send" id="chatSend" type="submit" aria-label="Enviar" disabled>
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>
          </button>
        </form>
        <div class="chat-foot" id="chatFoot">Assistente automático · para assinar, fale no WhatsApp</div>
      </div>

      <!-- Tela do histórico -->
      <div class="view view-history" aria-label="Histórico de conversas">
        <div class="hist-head">
          <h3>Suas conversas</h3>
          <button class="icon-btn" id="histBack" title="Voltar para a conversa" aria-label="Voltar">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M19 12H5M11 6l-6 6 6 6"/></svg>
          </button>
        </div>
        <div class="hist-list" id="histList"></div>
        <p class="hist-note">Salvo apenas neste navegador.</p>
        <div class="hist-foot">
          <button class="btn-clear" id="histClear" type="button">Apagar tudo</button>
          <button class="btn-new" id="histNew" type="button">Nova conversa</button>
        </div>
      </div>
    </div>
  </div>

  <script>
  /* =================================================================
     CONFIGURAÇÃO — edite aqui
     ================================================================= */
  const CONFIG = {
    // Número no formato internacional, só dígitos (55 + DDD + número)
    WHATSAPP: "5511951360513",

    // URL do back-end no Render (sem barra no final)
    API_URL: "https://menevitv.onrender.com",

    // Arquivo usado no teste de internet do pré-check (suba o speedtest.bin junto com o site)
    SPEEDTEST_FILE: "speedtest.bin",

    // Aviso publicado pela página do operador (aba Aviso)
    STATUS_URL: "https://api.github.com/repos/victormenegini/MeneviTV/contents/status.json?ref=main",

    // Todas as mensagens começam com "MeneviTV" para você reconhecer
    // na hora quem veio do site (e já casam com os gatilhos do webhook futuro).
    MENSAGENS_WA: {
      teste: "MeneviTV #teste — Olá! Vim pelo site e gostaria de solicitar um acesso teste.",
      geral: "MeneviTV — Olá! Vim pelo site e tenho uma dúvida.",
      chat:  "MeneviTV #suporte — Olá! Estava falando com o assistente do site e quero falar com um atendente.",
      plano: (p) => `MeneviTV #planos — Olá! Vim pelo site e quero assinar o plano ${p.nome} (${p.preco}).`
    },

    PLANOS: [
      {
        id: "mensal", nome: "Mensal", preco: "R$ 30,00", periodo: "/mês",
        nota: "Sem fidelidade · pagamento via PIX", destaque: "Plano único",
        beneficios: [
          "Acesso completo",
          "Smart TV, TV Box e celular",
          "Qualidade que se adapta à sua internet",
          "Suporte pelo WhatsApp",
          "Teste grátis antes de assinar"
        ]
      }
    ],

    FAQ: [
      { q: "Funciona na minha Smart TV?",
        a: "Funciona nas principais marcas (LG, Samsung, Philips) e em TVs com Android TV ou TV Box. Se tiver dúvida sobre o seu modelo, pergunte ao assistente ou chame no WhatsApp informando a marca e o ano da TV." },
      { q: "Como funciona o período de teste?",
        a: "Você solicita pelo WhatsApp, recebe um acesso temporário e o passo a passo para o seu aparelho. Assim você confere a qualidade e a compatibilidade antes de escolher um plano." },
      { q: "Posso trocar de tela ou de aparelho?",
        a: "Sim. Se trocar de TV ou quiser usar em outro aparelho, é só avisar no WhatsApp que enviamos as instruções para o novo dispositivo." },
      { q: "O que fazer se travar ou ficar lento?",
        a: "Na maioria dos casos ajuda: usar cabo de rede em vez de Wi-Fi, aproximar o roteador, reiniciar roteador e aparelho e evitar downloads pesados ao mesmo tempo. Recomendamos ao menos 15 a 20 Mbps estáveis para HD. Se persistir, o suporte te ajuda." },
      { q: "Como faço o pagamento e a renovação?",
        a: "O pagamento é feito via PIX. Perto do vencimento você recebe um lembrete pelo WhatsApp, sem cobrança automática." }
    ],

    SUGESTOES: ["Como funciona o teste?", "Funciona na minha Smart TV?", "Como melhorar a estabilidade?"],
    BOAS_VINDAS: "Oi! 👋 Sou o assistente da MeneviTV. Posso te ajudar a ver se o seu aparelho é compatível, explicar o teste ou resolver travamentos. Como posso ajudar?"
  };

  /* =================================================================
     UTILITÁRIOS
     ================================================================= */
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const waLink = (text) => `https://wa.me/${CONFIG.WHATSAPP}?text=${encodeURIComponent(text)}`;
  const escapeHTML = (s) => s.replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

  const ICON_CHECK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>';
  const ICON_WA = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12a8 8 0 01-11.6 7.1L4 20.5l1.4-4.9A8 8 0 1121 12z"/></svg>';

  document.getElementById("year").textContent = new Date().getFullYear();

  /* =================================================================
     RENDERIZAÇÃO: PLANOS E FAQ
     ================================================================= */
  $("#plans").classList.toggle("single", CONFIG.PLANOS.length === 1);
  $("#plans").innerHTML = CONFIG.PLANOS.map((p, i) => `
    <article class="card spot plan reveal ${p.destaque ? "featured" : ""}" style="--i:${i}">
      <div class="plan-top">
        <span class="plan-name">${escapeHTML(p.nome)}</span>
        ${p.destaque ? `<span class="badge">${escapeHTML(p.destaque)}</span>` : ""}
      </div>
      <div class="price">${escapeHTML(p.preco)}<small>${escapeHTML(p.periodo)}</small></div>
      <p class="plan-note">${escapeHTML(p.nota || "")}</p>
      <ul>${p.beneficios.map((b) => `<li>${ICON_CHECK}${escapeHTML(b)}</li>`).join("")}</ul>
      <a class="btn ${p.destaque ? "btn-primary" : "btn-ghost"}" href="${waLink(CONFIG.MENSAGENS_WA.plano(p))}" target="_blank" rel="noopener">
        Assinar o ${escapeHTML(p.nome)}
        <svg class="arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>
      </a>
    </article>`).join("");

  $("#faq").innerHTML = CONFIG.FAQ.map((f, i) => `
    <div class="faq-item reveal" style="--i:${i}">
      <button class="faq-q" aria-expanded="false" aria-controls="faq-a-${i}" id="faq-q-${i}">
        <span>${escapeHTML(f.q)}</span><span class="faq-icon" aria-hidden="true"></span>
      </button>
      <div class="faq-a" id="faq-a-${i}" role="region" aria-labelledby="faq-q-${i}"><div><p>${escapeHTML(f.a)}</p></div></div>
    </div>`).join("");

  $$(".faq-q").forEach((btn) => btn.addEventListener("click", () => {
    const item = btn.parentElement;
    const willOpen = !item.classList.contains("open");
    $$(".faq-item.open").forEach((o) => { o.classList.remove("open"); $(".faq-q", o).setAttribute("aria-expanded", "false"); });
    if (willOpen) { item.classList.add("open"); btn.setAttribute("aria-expanded", "true"); }
  }));

  // Links de WhatsApp declarativos: data-wa="teste|geral|chat"
  $$("[data-wa]").forEach((a) => { a.href = waLink(CONFIG.MENSAGENS_WA[a.dataset.wa]); });

  /* =================================================================
     ANIMAÇÕES: reveal ao rolar + navbar + spotlight
     ================================================================= */
  const io = new IntersectionObserver((entries) => {
    entries.forEach((e) => { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } });
  }, { threshold: 0.12, rootMargin: "0px 0px -40px 0px" });
  $$(".reveal").forEach((el) => io.observe(el));
  // Garantia: se algo não animou (navegador antigo, link com #âncora), mostra mesmo assim
  setTimeout(() => $$(".reveal:not(.in)").forEach((el) => { if (el.getBoundingClientRect().top < innerHeight) el.classList.add("in"); }), 1500);
  addEventListener("hashchange", () => setTimeout(() => $$(".reveal:not(.in)").forEach((el) => { if (el.getBoundingClientRect().top < innerHeight) el.classList.add("in"); }), 400));

  const nav = $("#nav");
  addEventListener("scroll", () => nav.classList.toggle("scrolled", scrollY > 24), { passive: true });

  // Spotlight: um único listener atualiza as variáveis dos cartões da zona sob o ponteiro
  // (vizinhos também acendem levemente, como no Linear).
  $$(".spotlight-zone").forEach((zone) => {
    let raf = 0;
    zone.addEventListener("pointermove", (ev) => {
      if (raf) return;
      raf = requestAnimationFrame(() => {
        raf = 0;
        $$(".spot", zone).forEach((card) => {
          const r = card.getBoundingClientRect();
          card.style.setProperty("--mx", `${ev.clientX - r.left}px`);
          card.style.setProperty("--my", `${ev.clientY - r.top}px`);
        });
      });
    });
  });

  /* =================================================================
     CHAT — stateless no servidor; histórico salvo só neste navegador
     ================================================================= */
  const chat = $("#chat"), fab = $("#chatFab"), body = $("#chatBody");
  const form = $("#chatForm"), input = $("#chatText"), sendBtn = $("#chatSend"), micBtn = $("#chatMic");
  const statusEl = $("#chatStatus"), footEl = $("#chatFoot"), histList = $("#histList");
  const FOOT_DEFAULT = footEl.textContent;
  const ICON_RETRY = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12a9 9 0 11-3-6.7L21 8"/><path d="M21 3v5h-5"/></svg>';
  const ICON_X = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>';

  /* ---------- Armazenamento local das conversas ---------- */
  const STORE_KEY = "menevi_chats_v2";
  const MAX_CONVS = 30, MAX_MSGS = 80;
  const memoryStore = { currentId: null, convs: [] };   // usado se o localStorage estiver bloqueado
  let storageOk = true;
  function loadStore() {
    try {
      const raw = JSON.parse(localStorage.getItem(STORE_KEY) || "null");
      if (raw && Array.isArray(raw.convs)) {
        raw.convs = raw.convs.filter((c) => c && c.id && Array.isArray(c.messages))
          .map((c) => ({ ...c, messages: c.messages.filter((m) => m && (m.role === "user" || m.role === "assistant") && typeof m.content === "string") }));
        return raw;
      }
    } catch { storageOk = false; }
    return { currentId: null, convs: [] };
  }
  let db = loadStore();
  function saveStore() {
    db.convs.sort((a, b) => b.updatedAt - a.updatedAt);
    db.convs = db.convs.slice(0, MAX_CONVS);
    try { localStorage.setItem(STORE_KEY, JSON.stringify(db)); storageOk = true; }
    catch { storageOk = false; Object.assign(memoryStore, db); }
  }
  const findConv = (id) => db.convs.find((c) => c.id === id);
  const currentConv = () => findConv(db.currentId) || null;
  const newId = () => Date.now().toString(36) + Math.random().toString(36).slice(2, 6);
  function titleFrom(text) { const t = text.replace(/\s+/g, " ").trim(); return t.length > 48 ? t.slice(0, 46) + "…" : t; }

  /* ---------- Estado da interface ---------- */
  let busy = false, serverAwake = false, warmed = false;
  let pendingConvId = null;       // conversa aguardando resposta

  function warmUp() {
    if (warmed || CONFIG.API_URL.includes("SEU-APP")) return;
    warmed = true;
    fetch(`${CONFIG.API_URL}/health`, { cache: "no-store" }).then((r) => { if (r.ok) serverAwake = true; }).catch(() => { warmed = false; });
  }
  $$("[data-open-chat]").forEach((b) => {
    b.addEventListener("pointerenter", warmUp, { once: true });
    b.addEventListener("click", openChat);
  });

  function openChat() {
    warmUp();
    chat.classList.add("open");
    chat.setAttribute("aria-hidden", "false");
    fab.classList.add("hidden");
    renderConversation();
    if (matchMedia("(hover: hover)").matches) setTimeout(() => input.focus({ preventScroll: true }), 300);
  }
  function closeChat() {
    stopListening();
    chat.classList.remove("open", "history");
    chat.setAttribute("aria-hidden", "true");
    fab.classList.remove("hidden");
  }
  $("#chatClose").addEventListener("click", closeChat);
  addEventListener("keydown", (e) => {
    if (e.key !== "Escape" || !chat.classList.contains("open")) return;
    if (chat.classList.contains("history")) showHistory(false); else closeChat();
  });

  function setFoot(text, alert = false, ms = 0) {
    footEl.textContent = text; footEl.classList.toggle("alert", alert);
    clearTimeout(setFoot.t);
    if (ms) setFoot.t = setTimeout(() => setFoot(FOOT_DEFAULT), ms);
  }

  /* ---------- Renderização ---------- */
  function formatText(t) {
    return escapeHTML(t)
      .replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>")
      .replace(/(https:\/\/[^\s<]+[^\s<.,;:!?)])/g, '<a href="$1" target="_blank" rel="noopener">$1</a>')
      .replace(/\n/g, "<br>");
  }
  const scrollDown = () => requestAnimationFrame(() => { body.scrollTop = body.scrollHeight; });
  function addBubble(role, text, animate = true) {
    const el = document.createElement("div");
    el.className = `msg ${role === "user" ? "user" : role === "note" ? "note" : "bot"}`;
    if (!animate) el.style.animation = "none";
    el.innerHTML = formatText(text);
    body.appendChild(el);
    return el;
  }
  function addActions({ retry = false, whatsapp = true } = {}) {
    const wrap = document.createElement("div");
    wrap.className = "inline-actions";
    if (retry) {
      const b = document.createElement("button");
      b.type = "button"; b.className = "pill-btn neutral"; b.innerHTML = `${ICON_RETRY}Tentar de novo`;
      b.addEventListener("click", () => { wrap.remove(); requestReply(db.currentId); });
      wrap.appendChild(b);
    }
    if (whatsapp) {
      const a = document.createElement("a");
      a.className = "pill-btn"; a.target = "_blank"; a.rel = "noopener";
      a.href = waLink(CONFIG.MENSAGENS_WA.chat);
      a.innerHTML = `${ICON_WA}Falar no WhatsApp`;
      wrap.appendChild(a);
    }
    body.appendChild(wrap);
    scrollDown();
  }
  function showSuggestions() {
    const wrap = document.createElement("div");
    wrap.className = "suggestions";
    CONFIG.SUGESTOES.forEach((s, i) => {
      const b = document.createElement("button");
      b.type = "button"; b.className = "suggestion"; b.textContent = s;
      b.style.animationDelay = `${120 + i * 70}ms`;
      b.addEventListener("click", () => send(s));
      wrap.appendChild(b);
    });
    body.appendChild(wrap);
  }
  function renderConversation() {
    body.innerHTML = "";
    const conv = currentConv();
    addBubble("assistant", CONFIG.BOAS_VINDAS, !conv);
    if (!conv || !conv.messages.length) showSuggestions();
    else {
      conv.messages.forEach((m) => addBubble(m.role, m.content, false));
      // Última mensagem do cliente ficou sem resposta (erro ou página fechada)
      const last = conv.messages[conv.messages.length - 1];
      if (last.role === "user" && pendingConvId !== conv.id) addActions({ retry: true });
    }
    if (pendingConvId && pendingConvId === db.currentId) showTyping();
    if (avisoAtual) addBubble("note", `${AVISO_TITULOS[avisoAtual.tipo] || "Aviso"}: ${avisoAtual.texto}`, false);
    if (!storageOk) addBubble("note", "Seu navegador não permite salvar o histórico. A conversa some ao fechar a página.");
    updateHeaderButtons();
    scrollDown();
  }

  /* ---------- Digitando + aviso de servidor acordando ---------- */
  let typingEl = null, wakeTimer = 0;
  function showTyping() {
    hideTyping();
    typingEl = document.createElement("div");
    typingEl.className = "typing";
    typingEl.innerHTML = '<div class="dots"><i></i><i></i><i></i></div>';
    body.appendChild(typingEl);
    chat.classList.add("thinking");
    wakeTimer = setTimeout(() => {
      if (!typingEl) return;
      const note = document.createElement("div");
      note.className = "wake-note";
      note.textContent = "Estou iniciando o servidor, a primeira resposta pode levar até 50 segundos. Obrigado pela paciência! ☕";
      typingEl.appendChild(note);
      statusEl.textContent = "Iniciando…";
      scrollDown();
    }, serverAwake ? 9000 : 4000);
    scrollDown();
  }
  function hideTyping() {
    clearTimeout(wakeTimer);
    typingEl?.remove(); typingEl = null;
    chat.classList.remove("thinking");
    statusEl.textContent = "Online";
  }

  /* ---------- Envio ---------- */
  async function send(text) {
    text = (text || "").trim();
    if (!text || busy) return;
    stopListening();
    $(".suggestions", body)?.remove();
    $$(".inline-actions", body).forEach((el) => el.remove());

    let conv = currentConv();
    if (!conv) {
      conv = { id: newId(), title: titleFrom(text), createdAt: Date.now(), updatedAt: Date.now(), messages: [] };
      db.convs.unshift(conv); db.currentId = conv.id;
    }
    conv.messages.push({ role: "user", content: text });
    conv.messages = conv.messages.slice(-MAX_MSGS);
    conv.updatedAt = Date.now();
    saveStore();
    addBubble("user", text);
    scrollDown();
    requestReply(conv.id);
  }

  async function requestReply(convId) {
    const conv = findConv(convId);
    if (!conv || busy) return;
    busy = true; pendingConvId = convId;
    updateSendState(); updateHeaderButtons();
    if (db.currentId === convId) showTyping();

    const ctrl = new AbortController();
    const timeout = setTimeout(() => ctrl.abort(), 75000);
    let reply = "", handoff = false, failed = false, rate = false;
    try {
      if (CONFIG.API_URL.includes("SEU-APP")) throw new Error("API_URL não configurada");
      const res = await fetch(`${CONFIG.API_URL}/chat`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ messages: conv.messages.slice(-10), ...(avisoAtual ? { aviso: `${AVISO_TITULOS[avisoAtual.tipo] || "Aviso"}: ${avisoAtual.texto}` } : {}) }),
        signal: ctrl.signal
      });
      if (res.status === 429) { rate = true; throw new Error("rate"); }
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      const data = await res.json();
      serverAwake = true;
      reply = String(data.reply || "").trim();
      handoff = !!data.handoff;
      if (data.fallback || !reply) failed = true;   // servidor ok, mas a IA falhou
    } catch { failed = true; }
    finally { clearTimeout(timeout); }

    busy = false; pendingConvId = null;
    const stillHere = db.currentId === convId && chat.classList.contains("open");
    if (stillHere) hideTyping();

    if (!failed) {
      conv.messages.push({ role: "assistant", content: reply });
      conv.messages = conv.messages.slice(-MAX_MSGS);
      conv.updatedAt = Date.now();
      saveStore();
      if (stillHere) { addBubble("assistant", reply); if (handoff) addActions(); }
    } else if (stillHere) {
      addBubble("assistant", rate
        ? "Recebi muitas mensagens em pouco tempo. Aguarde um minutinho e tente de novo, ou fale direto no WhatsApp."
        : "Não consegui responder agora. Tente de novo em instantes ou fale direto com um atendente no WhatsApp.");
      addActions({ retry: true });
    }
    if (chat.classList.contains("history")) renderHistory();
    updateSendState(); updateHeaderButtons();
    scrollDown();
  }

  /* ---------- Campo de texto ---------- */
  function autoGrow() {
    input.style.height = "44px";
    const h = Math.min(input.scrollHeight + 2, 120);
    input.style.height = h + "px";
    input.style.overflowY = input.scrollHeight + 2 > 120 ? "auto" : "hidden";
  }
  function updateSendState() { sendBtn.disabled = busy || !input.value.trim(); }
  form.addEventListener("submit", (e) => { e.preventDefault(); if (busy) return; const t = input.value; input.value = ""; autoGrow(); updateSendState(); send(t); });
  input.addEventListener("keydown", (e) => { if (e.key === "Enter" && !e.shiftKey && !e.isComposing) { e.preventDefault(); form.requestSubmit(); } });
  input.addEventListener("input", () => { autoGrow(); updateSendState(); });

  /* ---------- Microfone (Web Speech API, pt-BR) ---------- */
  const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
  let rec = null, listening = false, baseText = "";
  if (SR) micBtn.hidden = false;   // navegadores sem suporte (ex.: Firefox) não mostram o botão
  function stopListening() { if (rec && listening) { try { rec.stop(); } catch {} } }
  function startListening() {
    if (busy) return;
    rec = new SR();
    rec.lang = "pt-BR"; rec.interimResults = true; rec.continuous = false; rec.maxAlternatives = 1;
    baseText = input.value.trim() ? input.value.trim() + " " : "";
    rec.onstart = () => { listening = true; micBtn.classList.add("on"); chat.classList.add("listening"); micBtn.setAttribute("aria-label", "Parar de ouvir"); setFoot("Ouvindo… fale sua dúvida"); input.placeholder = "Ouvindo…"; };
    rec.onresult = (e) => {
      let txt = "";
      for (let i = 0; i < e.results.length; i++) txt += e.results[i][0].transcript;
      input.value = (baseText + txt).slice(0, 800);
      autoGrow(); updateSendState();
    };
    rec.onerror = (e) => {
      const msgs = {
        "not-allowed": "Permita o uso do microfone nas configurações do navegador.",
        "service-not-allowed": "Permita o uso do microfone nas configurações do navegador.",
        "no-speech": "Não ouvi nada. Toque no microfone e tente de novo.",
        "audio-capture": "Nenhum microfone encontrado neste aparelho.",
        "network": "O reconhecimento de voz precisa de internet."
      };
      if (e.error !== "aborted") setFoot(msgs[e.error] || "Não consegui usar o microfone agora.", true, 5000);
    };
    rec.onend = () => {
      listening = false; micBtn.classList.remove("on"); chat.classList.remove("listening");
      micBtn.setAttribute("aria-label", "Falar pelo microfone"); input.placeholder = "Escreva sua dúvida…";
      if (!footEl.classList.contains("alert")) setFoot(input.value.trim() ? "Confira o texto e toque em enviar" : FOOT_DEFAULT, false, input.value.trim() ? 4000 : 0);
      input.focus({ preventScroll: true });
    };
    try { rec.start(); } catch { setFoot("Não consegui usar o microfone agora.", true, 4000); }
  }
  micBtn.addEventListener("click", () => (listening ? stopListening() : startListening()));

  /* ---------- Histórico ---------- */
  function relTime(ts) {
    const diff = Date.now() - ts, min = 60000, h = 60 * min, d = 24 * h;
    if (diff < min) return "agora";
    if (diff < h) return `há ${Math.floor(diff / min)} min`;
    if (diff < d) return `há ${Math.floor(diff / h)} h`;
    if (diff < 2 * d) return "ontem";
    return new Date(ts).toLocaleDateString("pt-BR", { day: "2-digit", month: "short" });
  }
  function showHistory(on) {
    stopListening();
    chat.classList.toggle("history", on);
    $("#btnHistory").classList.toggle("active", on);
    $("#btnHistory").setAttribute("aria-pressed", String(on));
    if (on) renderHistory(); else resetClearBtn();
  }
  function renderHistory() {
    const convs = [...db.convs].sort((a, b) => b.updatedAt - a.updatedAt);
    $("#histClear").disabled = !convs.length || busy;
    if (!convs.length) { histList.innerHTML = '<div class="hist-empty">Nenhuma conversa salva ainda.</div>'; return; }
    histList.innerHTML = convs.map((c, i) => `
      <div class="hist-item ${c.id === db.currentId ? "current" : ""}" style="animation-delay:${Math.min(i, 10) * 30}ms">
        <button class="hist-open" data-open="${c.id}" ${busy ? "disabled" : ""}>
          <strong>${escapeHTML(c.title || "Conversa")}</strong>
          <span>${relTime(c.updatedAt)} · ${c.messages.length} mensage${c.messages.length === 1 ? "m" : "ns"}</span>
        </button>
        <button class="hist-del" data-del="${c.id}" title="Apagar conversa" aria-label="Apagar conversa" ${busy && c.id === pendingConvId ? "disabled" : ""}>${ICON_X}</button>
      </div>`).join("");
  }
  // Exclusão em dois toques: o primeiro pede confirmação, o segundo apaga
  histList.addEventListener("click", (e) => {
    const open = e.target.closest("[data-open]");
    if (open && !busy) { db.currentId = open.dataset.open; saveStore(); showHistory(false); renderConversation(); return; }
    const del = e.target.closest("[data-del]");
    if (!del) return;
    if (!del.classList.contains("confirm")) {
      $$(".hist-del.confirm", histList).forEach(revertDel);
      del.classList.add("confirm"); del.textContent = "Apagar?";
      del.setAttribute("aria-label", "Confirmar exclusão");
      del._t = setTimeout(() => revertDel(del), 3500);
      return;
    }
    clearTimeout(del._t);
    const id = del.dataset.del;
    db.convs = db.convs.filter((c) => c.id !== id);
    if (db.currentId === id) db.currentId = null;
    saveStore(); renderHistory(); updateHeaderButtons();
    if (!db.currentId) renderConversation();
  });
  function revertDel(btn) { clearTimeout(btn._t); btn.classList.remove("confirm"); btn.innerHTML = ICON_X; btn.setAttribute("aria-label", "Apagar conversa"); }

  const clearBtn = $("#histClear");
  function resetClearBtn() { clearTimeout(clearBtn._t); clearBtn.classList.remove("confirm"); clearBtn.textContent = "Apagar tudo"; }
  clearBtn.addEventListener("click", () => {
    if (!clearBtn.classList.contains("confirm")) {
      clearBtn.classList.add("confirm"); clearBtn.textContent = "Toque de novo para apagar";
      clearBtn._t = setTimeout(resetClearBtn, 4000);
      return;
    }
    resetClearBtn();
    db = { currentId: null, convs: [] };
    saveStore(); renderHistory(); renderConversation(); updateHeaderButtons();
  });

  function startNew() {
    if (busy) return;
    db.currentId = null; saveStore();
    showHistory(false); renderConversation();
    input.value = ""; autoGrow(); updateSendState();
    if (matchMedia("(hover: hover)").matches) input.focus({ preventScroll: true });
  }
  $("#btnNew").addEventListener("click", startNew);
  $("#histNew").addEventListener("click", startNew);
  $("#btnHistory").addEventListener("click", () => showHistory(!chat.classList.contains("history")));
  $("#histBack").addEventListener("click", () => showHistory(false));
  function updateHeaderButtons() {
    const conv = currentConv();
    $("#btnNew").disabled = busy || !conv;
    $("#histNew").disabled = busy;
  }

  // Mantém várias abas abertas em sincronia
  addEventListener("storage", (e) => {
    if (e.key !== STORE_KEY || busy) return;
    db = loadStore();
    if (chat.classList.contains("open")) { chat.classList.contains("history") ? renderHistory() : renderConversation(); }
  });
  /* =================================================================
     PRÉ-CHECK — aparelho + ano + teste de internet -> mensagem pronta
     ================================================================= */
  const ICON_TV = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="5" width="20" height="13" rx="2"/><path d="M8 21h8M12 18v3"/></svg>';
  const ICON_BOX = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="7" width="14" height="10" rx="2"/><circle cx="12" cy="12" r="1.5"/></svg>';
  const ICON_PHONE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><rect x="7" y="2" width="10" height="20" rx="2.5"/><path d="M11 18h2"/></svg>';
  const ICON_WIFI = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M2 8.8a15 15 0 0120 0M5 12.5a10 10 0 0114 0M8.5 16a5 5 0 017 0"/><circle cx="12" cy="19.5" r="1"/></svg>';
  const ICON_CABLE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><rect x="7" y="3" width="10" height="8" rx="1.5"/><path d="M10 3v3M14 3v3M12 11v10"/></svg>';
  const ICON_4G = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M4 20v-3M9 20v-7M14 20v-11M19 20V5"/></svg>';

  const PC = {
    devices: [
      { id: "samsung", nome: "Smart TV Samsung", icon: ICON_TV, tv: true },
      { id: "lg", nome: "Smart TV LG", icon: ICON_TV, tv: true },
      { id: "philips", nome: "Smart TV Philips", icon: ICON_TV, tv: true },
      { id: "androidtv", nome: "Android TV", sub: "TCL, Sony, Xiaomi…", icon: ICON_TV, tv: true },
      { id: "outra_tv", nome: "Outra Smart TV", icon: ICON_TV, tv: true },
      { id: "tvbox", nome: "TV Box", icon: ICON_BOX },
      { id: "celular", nome: "Celular", sub: "Android ou iPhone", icon: ICON_PHONE }
    ],
    years: [
      { id: "ate2018", nome: "2018 ou antes" }, { id: "2019-21", nome: "2019 a 2021" },
      { id: "2022+", nome: "2022 ou mais nova" }, { id: "naosei", nome: "Não sei" }
    ],
    conns: [
      { id: "wifi", nome: "Wi-Fi", icon: ICON_WIFI }, { id: "cabo", nome: "Cabo de rede", icon: ICON_CABLE },
      { id: "dados", nome: "Dados móveis", icon: ICON_4G, onlyPhone: true }
    ]
  };
  const pc = $("#pc");
  let pcState = {}, pcStep = 1, pcAbort = null, pcLastFocus = null;

  function pcOpen() {
    pcLastFocus = document.activeElement;
    pcState = {}; pcGo(1);
    pc.classList.add("open"); pc.setAttribute("aria-hidden", "false");
    document.body.style.overflow = "hidden";
    setTimeout(() => $(".opt", pc)?.focus(), 300);
  }
  function pcClose() {
    pcAbort?.abort();
    pc.classList.remove("open"); pc.setAttribute("aria-hidden", "true");
    document.body.style.overflow = "";
    pcLastFocus?.focus?.();
  }
  $$("[data-precheck]").forEach((el) => el.addEventListener("click", (e) => { e.preventDefault(); pcOpen(); }));
  $("#pcClose").addEventListener("click", pcClose);
  pc.addEventListener("click", (e) => { if (e.target === pc) pcClose(); });
  addEventListener("keydown", (e) => { if (e.key === "Escape" && pc.classList.contains("open")) pcClose(); });
  $("#pcSkip").addEventListener("click", () => setTimeout(pcClose, 200));
  $("#pcBack").addEventListener("click", () => {
    pcAbort?.abort();
    const dev = PC.devices.find((d) => d.id === pcState.device);
    pcGo(pcStep === 3 && !dev?.tv ? 1 : pcStep === 4 ? 3 : pcStep - 1);
  });

  function optHTML(o, key) {
    return `<button type="button" class="opt ${pcState[key] === o.id ? "sel" : ""}" data-k="${key}" data-v="${o.id}">${o.icon || ""}<span>${escapeHTML(o.nome)}${o.sub ? `<small>${escapeHTML(o.sub)}</small>` : ""}</span></button>`;
  }
  function pcGo(n) {
    pcStep = n;
    $$(".step", pc).forEach((s) => s.classList.toggle("active", +s.dataset.step === n));
    $$("#pcProg i").forEach((i, idx) => i.classList.toggle("on", idx < n));
    $("#pcBack").hidden = n === 1;
    if (n === 1) $("#pcDevices").innerHTML = PC.devices.map((d) => optHTML(d, "device")).join("");
    if (n === 2) $("#pcYears").innerHTML = PC.years.map((y) => optHTML(y, "year")).join("");
    if (n === 3) {
      const isPhone = pcState.device === "celular";
      $("#pcNetHint").innerHTML = isPhone
        ? "Faça o teste na rede que você mais usa para assistir."
        : "Faça o teste com o celular conectado no <b>mesmo Wi-Fi da TV</b>, de preferência perto dela.";
      $("#pcConn").innerHTML = PC.conns.filter((c) => isPhone || !c.onlyPhone).map((c) => optHTML(c, "conn")).join("");
      $("#pcConn").hidden = false; $("#pcTestArea").hidden = true;
    }
    if (n === 4) pcResult();
  }
  pc.addEventListener("click", (e) => {
    const o = e.target.closest(".opt"); if (!o) return;
    pcState[o.dataset.k] = o.dataset.v;
    $$(`.opt[data-k="${o.dataset.k}"]`, pc).forEach((b) => b.classList.toggle("sel", b === o));
    setTimeout(() => {
      if (o.dataset.k === "device") pcGo(PC.devices.find((d) => d.id === pcState.device)?.tv ? 2 : 3);
      else if (o.dataset.k === "year") pcGo(3);
      else if (o.dataset.k === "conn") runSpeedTest();
    }, 180);
  });

  /* ---------- Teste de velocidade (baixa um arquivo do próprio site) ---------- */
  function setGauge(mbps) {
    const pct = Math.min(1, Math.log10(1 + mbps) / Math.log10(101));   // escala log até 100 Mbps
    $("#pcArc").style.strokeDashoffset = String(283 * (1 - pct));
    $("#pcArc").style.stroke = mbps >= 12 ? "#22C55E" : mbps >= 6 ? "#F59E0B" : "#F87171";
    $("#pcMbps").textContent = mbps >= 10 ? Math.round(mbps) : mbps.toFixed(1);
  }
  async function runSpeedTest() {
    $("#pcConn").hidden = true; $("#pcTestArea").hidden = false;
    setGauge(0);
    const stateEl = $("#pcState");
    pcAbort = new AbortController();
    const signal = pcAbort.signal;
    const url = CONFIG.SPEEDTEST_FILE;
    try {
      // 1) Latência e oscilação (5 requisições pequenas)
      stateEl.textContent = "Medindo estabilidade…";
      const pings = [];
      for (let i = 0; i < 5; i++) {
        const t0 = performance.now();
        const r = await fetch(`${url}?p=${Date.now()}${i}`, { headers: { Range: "bytes=0-1023" }, cache: "no-store", signal });
        if (!r.ok || !r.body) throw new Error("arquivo de teste ausente");
        // Lê só o primeiro pedaço e cancela (caso o servidor ignore o Range e mande o arquivo todo)
        const rd = r.body.getReader(); await rd.read(); rd.cancel().catch(() => {});
        pings.push(performance.now() - t0);
      }
      pings.shift();   // descarta a primeira (abre a conexão)
      const lat = pings.reduce((a, b) => a + b, 0) / pings.length;
      let jit = 0; for (let i = 1; i < pings.length; i++) jit += Math.abs(pings[i] - pings[i - 1]);
      jit = jit / Math.max(1, pings.length - 1);

      // 2) Download: 2 conexões em paralelo, até ~7 segundos
      stateEl.textContent = "Medindo velocidade…";
      let bytes = 0, done = false;
      const start = performance.now(), LIMIT = 7000;
      const tick = setInterval(() => { const s = (performance.now() - start) / 1000; if (s > 0.3) setGauge((bytes * 8) / s / 1e6); }, 150);
      const worker = async (n) => {
        while (!done && performance.now() - start < LIMIT) {
          const r = await fetch(`${url}?d=${Date.now()}${n}`, { cache: "no-store", signal });
          if (!r.ok || !r.body) throw new Error("falha no download");
          const reader = r.body.getReader();
          while (true) {
            const { done: end, value } = await reader.read();
            if (end) break;
            bytes += value.length;
            if (performance.now() - start > LIMIT) { done = true; reader.cancel().catch(() => {}); break; }
          }
        }
      };
      await Promise.all([worker(1), worker(2)]);
      clearInterval(tick);
      const secs = (performance.now() - start) / 1000;
      const mbps = (bytes * 8) / secs / 1e6;
      setGauge(mbps);
      pcState.mbps = mbps >= 10 ? Math.round(mbps) : Math.round(mbps * 10) / 10;
      pcState.jitter = Math.round(jit);
      pcState.latency = Math.round(lat);
      stateEl.textContent = "Concluído ✓";
      setTimeout(() => pcStep === 3 && pcGo(4), 700);
    } catch (err) {
      if (signal.aborted) return;
      pcState.mbps = null;
      stateEl.textContent = "Não consegui medir agora, mas tudo bem: seguimos sem o teste.";
      setTimeout(() => pcStep === 3 && pcGo(4), 1400);
    }
  }

  /* ---------- Resultado + mensagem ---------- */
  function pcVerdict() {
    const m = pcState.mbps, j = pcState.jitter ?? 0;
    if (m == null) return { cls: "mid", ico: "ℹ️", t: "Sem medição", d: "Tudo certo, o teste grátis vai mostrar na prática como fica na sua internet." };
    const tips = [];
    if (pcState.conn === "wifi") tips.push("Se der, use cabo de rede na TV", "Prefira a rede 5 GHz do roteador", "Deixe o roteador mais perto da TV");
    if (pcState.conn === "dados") tips.push("No Wi-Fi a reprodução costuma ser mais estável");
    tips.push("Evite downloads pesados enquanto assiste");
    if (m >= 20 && j < 40) return { cls: "good", ico: "✅", t: "Excelente para Full HD", d: "Sua conexão está ótima para assistir sem travar." };
    if (m >= 12) return { cls: "good", ico: "👍", t: "Boa para HD", d: j >= 40 ? "Velocidade boa, mas a conexão oscilou um pouco." : "Deve funcionar muito bem.", tips: j >= 40 ? tips.slice(0, 3) : [] };
    if (m >= 6) return { cls: "mid", ico: "⚠️", t: "Pode oscilar em HD", d: "Funciona, mas pode travar em horários de pico. Dicas:", tips };
    return { cls: "bad", ico: "📶", t: "Internet fraca para streaming", d: "Recomendo melhorar a conexão antes do teste:", tips };
  }
  function pcResult() {
    const dev = PC.devices.find((d) => d.id === pcState.device);
    const year = PC.years.find((y) => y.id === pcState.year);
    const conn = PC.conns.find((c) => c.id === pcState.conn);
    const v = pcVerdict();
    const net = pcState.mbps == null ? "não medida" : `${pcState.mbps} Mbps · ${pcState.jitter < 40 ? "estável" : "oscilando"}`;
    const aparelho = `${dev?.nome || "—"}${dev?.tv && year && year.id !== "naosei" ? ` (${year.nome})` : ""}`;
    $("#pcSummary").innerHTML = [
      ["Aparelho", aparelho], ["Conexão", conn?.nome || "—"], ["Internet", net]
    ].map(([k, val]) => `<div><span>${k}</span><b>${escapeHTML(val)}</b></div>`).join("");
    $("#pcVerdict").innerHTML = `<div class="verdict ${v.cls}"><span class="ico">${v.ico}</span><div><b>${escapeHTML(v.t)}</b>${escapeHTML(v.d)}${v.tips?.length ? `<ul>${v.tips.map((t) => `<li>${escapeHTML(t)}</li>`).join("")}</ul>` : ""}</div></div>`;
    const ref = [pcState.device, pcState.year || "-", pcState.conn || "-", pcState.mbps ?? "-"].join("·");
    const msg = `${CONFIG.MENSAGENS_WA.teste}\n\n📺 Aparelho: ${aparelho}\n📶 Internet: ${net} · ${conn?.nome || "—"}\nRef: ${ref}`;
    $("#pcSend").href = waLink(msg);
  }
  $("#pcSend").addEventListener("click", () => setTimeout(pcClose, 300));

  /* =================================================================
     AVISO DO OPERADOR — lido do status.json do repositório
     ================================================================= */
  let avisoAtual = null;
  const AVISO_TITULOS = { instabilidade: "Instabilidade no serviço", manutencao: "Manutenção programada", info: "Aviso", resolvido: "Tudo normalizado" };
  async function loadAviso() {
    try {
      const cached = JSON.parse(sessionStorage.getItem("menevi_aviso") || "null");
      let data;
      if (cached && Date.now() - cached.t < 120000) data = cached.d;
      else {
        const r = await fetch(CONFIG.STATUS_URL, { headers: { Accept: "application/vnd.github.raw+json" }, cache: "no-store" });
        data = r.ok ? await r.json() : null;
        try { sessionStorage.setItem("menevi_aviso", JSON.stringify({ t: Date.now(), d: data })); } catch {}
      }
      if (!data || !data.ativo || !(Date.parse(data.expira) > Date.now()) || typeof data.texto !== "string") return;
      avisoAtual = { id: String(data.id || ""), tipo: String(data.tipo || "info"), texto: data.texto.slice(0, 200), publicadoEm: data.publicadoEm };
      if (["instabilidade", "manutencao"].includes(avisoAtual.tipo)) {
        const eb = $(".hero .eyebrow");
        if (eb) eb.innerHTML = `<span class="pulse" style="background:#F59E0B"></span>${escapeHTML(AVISO_TITULOS[avisoAtual.tipo])}`;
      }
      let dismissed = null; try { dismissed = localStorage.getItem("menevi_aviso_fechado"); } catch {}
      if (dismissed === avisoAtual.id) return;
      const n = $("#notice");
      n.dataset.tipo = avisoAtual.tipo;
      $("#noticeTitle").textContent = AVISO_TITULOS[avisoAtual.tipo] || "Aviso";
      $("#noticeText").textContent = avisoAtual.texto;
      $("#noticeTime").textContent = avisoAtual.publicadoEm ? `Atualizado ${new Date(avisoAtual.publicadoEm).toLocaleTimeString("pt-BR", { hour: "2-digit", minute: "2-digit" })}` : "";
      setTimeout(() => n.classList.add("show"), 600);
    } catch { /* sem aviso: segue normal */ }
  }
  $("#noticeClose").addEventListener("click", () => {
    $("#notice").classList.remove("show");
    try { if (avisoAtual) localStorage.setItem("menevi_aviso_fechado", avisoAtual.id); } catch {}
  });
  (window.requestIdleCallback || ((f) => setTimeout(f, 800)))(loadAviso);

  </script>
</body>
</html>
