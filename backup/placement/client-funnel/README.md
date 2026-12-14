# Client funnel on your own domain + server + WhatsApp + socials

You already own every asset this needs. The job is to point all of them at ONE
page, then make WhatsApp the only "buy" action. No form, no email, no signup —
one tap to WhatsApp is 5–10x more replies than any contact form in India.

```
Google / Instagram / Facebook / LinkedIn / WhatsApp status / Truelancer
                              │
                              ▼
        yourdomain.com  (index.html — the offer + proof + demo)
                              │
                              ▼
        WhatsApp tap → 1:1 conversation → demo → 50% advance
```

---

## 1. Deploy the page (30 minutes, you have the server)

Replace `91XXXXXXXXXX` (3 places) with your WhatsApp number, and add your
domain where needed. Then pick one:

**Option A — plain server (nginx), simplest:**
```bash
scp index.html user@yourserver:/var/www/clients/index.html
# nginx site:
server {
    server_name yourdomain.com www.yourdomain.com;
    root /var/www/clients;
    index index.html;
    location / { try_files $uri $uri/ =404; }
    # SSL:
    # sudo certbot --nginx -d yourdomain.com -d www.yourdomain.com
}
```

**Option B — nginx in Docker (if you already run Docker):**
```bash
docker run -d --name clients -p 8081:80 \
  -v /var/www/clients:/usr/share/nginx/html:ro nginx:alpine
```

**Option C — Cloudflare Pages / Netlify (free, no server needed):** drag the
folder in. Keep the server for the demo app below.

**Then:** DNS A record → your server IP, run `certbot` for HTTPS. HTTPS is not
optional — WhatsApp tap-through from an insecure site gets warnings.

### Add the live demo at /demo/
The Sampark AI page (`09-projects/sampark-ai/static/demo.html`) is your best
sales asset. Two options:
- Point the "Demo kholen" button at a live URL where `uvicorn app.main:app`
  runs behind nginx (recommended: `location /demo/` proxy to port 8000)
- Or record a 2-minute video and link that instead (faster, zero server work)

Either way: **the demo must work on mobile.** Test it on your own phone before
sending the link to anyone.

---

## 2. WhatsApp Business — the actual closing tool

Install **WhatsApp Business** (free, separate app, your same number).

| Setting | Text |
|---|---|
| Business name | Raushan Kumar — Web & AI Developer |
| Category | Software Company / Web Designer |
| Description | Websites 3 din me, WhatsApp AI receptionist, bug fixes. Patna se, poore India me kaam. |
| Address | Patna, Bihar (no street needed) |
| Catalog | 3 items: Business Website ₹8,000 · AI Receptionist ₹12,000 + ₹4,000/mo · Bug Fix ₹500 se |
| Greeting message | "Namaste! Website, AI receptionist ya kisi bug ke liye message kariye — 1 ghante me reply karunga." |
| Away message | "Abhi offline hoon. Aapka message mil gaya — subah 9 baje tak reply kar dunga." |
| Quick replies | `/rate` `/demo` `/portfolio` `/advance` — pre-written answers |
| Labels | `new` `demo-sent` `quote` `won` `lost` — same stages as `leads.csv` |

**Status = your free ad slot.** Post 1 status daily: today's work (one screenshot
of a page you built), a customer question + answer, or a before/after. Status
appears to everyone who has your number — in Patna that's your entire warm network.
24 hours, zero cost, and it's the highest-conversion channel you own.

**Rule:** never mass-broadcast to strangers. 1:1 only. Broadcast lists only to
people who asked you to.

---

## 3. Instagram — local discovery + proof

| Item | Content |
|---|---|
| Handle | something like `raushan.builds` (not a personal name) |
| Bio | "Websites 3 din me · WhatsApp AI receptionist · Patna, kaam poore India me · DM for demo 👇" |
| Link | your domain (works with the page above) |
| Highlights | `Websites` `AI Demo` `Reviews` `Rates` |
| First 9 posts | 3 finished pages, 3 "customer question → AI answer" screenshots, 3 behind-the-scenes (deploy, code, fixes) |

Formula that works for local service accounts: **Reel = problem + 15-second
screen recording of the fix.** "Patna ke gym owners — aapke customer raat 9 baje
fees poochte hain, jawab kaun deta hai?" → show Sampark AI replying. That single
reel is reusable as your ad, your status, your LinkedIn post, and your Twitch…
sorry, Truelancer portfolio link.

Local hashtags: `#patna #patnabihar #patnabusiness #bihar #patnastartup`
plus niche: `#gympatna #coachingpatna #patnarealestate`.

DM outreach: 10/day to local business accounts with no website in bio:
> "Aapka page dekha, kaam bahut accha hai — par website nahi hai to Google pe
> log nahi aate. Main banata hoon, 3 din me. Free demo bhej doon?"

---

## 4. Facebook — where Patna business owners actually are

- **Groups to join:** Patna Business, Bihar Entrepreneurs, Patna Buy Sell,
  "Website Design India", "Digital Marketing India"
- **Marketplace:** list your service as a "Service" ad — free, and locals
  genuinely browse it
- **Page:** create a business page, cross-post everything from Instagram
- Answer every "website chahiye" / "developer chahiye" post within the hour.
  First reply wins more often than the best reply.

---

## 5. LinkedIn — for ₹15k+ clients, not local ones

- Headline: `Backend Developer (Laravel, Python) — Websites, WhatsApp AI Automation | 3 yrs experience`
- About: 4 lines — what you build, who you build for, one number (delivery in
  3 days), how to reach you.
- Featured: your domain link + the retrieval-lab repo + Sampark AI repo.
- Post 2x/week from the Sunday batch. Comment on 5 local business/agency posts
  daily — comments get seen more than posts by strangers.

---

## 6. Google Business Profile — free local leads (most people skip this)

Create a profile: **"Raushan Kumar — Website & AI Development, Patna"**, category
"Website designer", service area Patna + Bihar, link your domain, add photos of
work. It costs nothing and puts you in Maps when someone searches "website
developer near me". This is the same channel you're using to *find* clients —
be on both sides of it.

---

## 7. The 7-day launch

| Day | Do |
|---|---|
| 1 | Fix the number in `index.html`, deploy, HTTPS live, demo link works on mobile |
| 2 | WhatsApp Business profile + catalog + labels + quick replies; post first status |
| 3 | Create Instagram + Facebook page; first 3 posts; Google Business Profile submitted |
| 4 | Join 5 Facebook groups; answer 3 "need website" posts; 10 Instagram DMs |
| 5 | 10 Google Maps leads (no website) → WhatsApp script from `marketing-automation/` |
| 6 | First Sunday content batch (1 piece → 4 channels); schedule the week |
| 7 | Review: visits (server logs), WhatsApp messages, replies, demos, quotes |

---

## 8. Measure only three numbers

1. **WhatsApp messages received per week** (the funnel works or it doesn't)
2. **Demos sent** (your offer is clear or it isn't)
3. **Closed deals** (your pricing/trust is right or it isn't)

Visits and likes are vanity. If messages are low with decent visits, the offer
text is the problem. If messages are high but demos don't close, price or proof
is the problem.

---

## What not to do

- Don't put a contact form instead of WhatsApp. In India, forms die.
- Don't run paid ads before 5 organic clients. You'll burn ₹5,000 learning
  what 50 free WhatsApp messages would have taught you.
- Don't build a "company" site with 12 pages. One page, one action, one price.
- Don't change the number in only one place — grep for `91XXXXXXXXXX` and
  replace all of them, or half your CTAs will go nowhere.
