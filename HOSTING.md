# HOSTING.md — Panellog, what each service costs per month

Checked 15 Dec 2026, 11:22 (+08), from the providers' own pricing pages (render.com/pricing, developers.cloudflare.com Workers and Pages pricing). Prices are USD per month and can change; re-check before any switch. Nothing has been switched, added or paid for. Every cost below needs the owner's approval first, per Part 4 and Part 1.

## 1. What Panellog runs on today

| Service | Plan | Monthly cost | Sleeps or expires? |
| --- | --- | --- | --- |
| Render static site `panellog` (serves index.html, sw.js, manifest.webmanifest) | Hobby workspace, static site | **$0.00** | No. Render bills static sites as "always free to deploy" on a CDN; static sites are not compute services, so there is no idle spin-down and no cold start |
| GitHub repository (source of truth, public) | Free | **$0.00** | No |
| Database | none | **$0.00** | Not applicable: all data lives in the phone or browser (IndexedDB) |
| AI inference | none | **$0.00** | Not applicable once models run on the device via onnxruntime-web |

Total today: **$0.00 per month.** Render's Hobby plan includes 5 GB of bandwidth; a single-page app of about 180 KB plus model files would need a very large number of visits to approach that, and the static-site CDN does not meter per-request like a server.

The Part 4 concern about free hosts that idle applies to Render's free **web services**, which spin down after inactivity. Panellog does not use one: it is a static site, so there is nothing to wake.

## 2. What it would cost if the online half is ever added

The guide asks for optional sync, backup and sharing links, which needs a server and a database. Cheapest always-on options found today:

| Service | Provider and plan | Monthly cost | Notes |
| --- | --- | --- | --- |
| API server (sync, backup, share links) | Render Web Service, 0.5 CPU / 512 MB | **$7.00** | Always on; the free tier is the one that idles, so it is not an option under Part 4 |
| Managed Postgres | Render Postgres, 0.1 CPU / 256 MB | **$6.00** | Paid tier, no pause and no expiry; the free tier is excluded by Part 4 |
| Both together | Render | **$13.00** | Plus $0.30/GB per month for storage beyond the included size, and $0.25/GB per month for SSD on the service if needed |
| Alternative API host | Cloudflare Workers Paid | **$5.00** minimum per account | Includes Workers, KV and D1 usage allowances; static asset requests stay free and unlimited on both free and paid plans |
| Static hosting alternative | Cloudflare Pages | **$0.00** | Static requests free and unlimited; useful only if Render ever stops being free, not a reason to move today |
| Custom domain | any registrar | **$10–15 per year, roughly $1 per month** | Optional; the onrender.com address is free and already live |

Recommended if the owner ever approves spending: stay at **$0** while everything runs on the device, and if sync is wanted, start with the Render pair at **$13.00 per month** because the account and the deploy pipeline already exist. Cloudflare at $5.00 plus D1 is cheaper but means moving the site and the DNS, which is a bigger change than the saving justifies today.

## 3. Health checks and monitoring (Part 4)

- A health-check endpoint needs a server; there is none today. For the static site the honest check is a plain HTTP fetch of the live URL that expects 200 and the expected page size, which is what my live tests already do on every deploy.
- If a server is added, it gets `/health` returning build id and time, and an uptime monitor with an alert. Cost: the monitor is free at the free tiers of most uptime services; the server cost is the line above.
- Rate limits and caching matter only once there is an API; static hosting is cached by the CDN already.

## 4. Decision needed from the owner

1. Approve or reject the **$13.00 per month** Render server plus database, which is only needed for sync, backup and share links. Until then Panellog stays free and local-only.
2. Approve or reject a **custom domain** (about $1 per month equivalent), which also fixes cookies between the site and a future API as Part 4 describes.
3. Nothing will be bought, switched or upgraded before that answer. If the answer is no, the product stays a $0 static PWA and the online half is listed as not built.
