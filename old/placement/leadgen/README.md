# leadgen — automate the finding, not the selling

Answers the question "can a form or an automated system get me a client".

## The short answer

**Automating discovery and drafting: yes, and it works.**
**Automating the send: possible, and it will cost you more than it earns.**
**Automating the reply: no. That is the client.**

This tool does the first. It has no send path at all, by design.

## What is actually automated

| stage | automated? | why |
|---|---|---|
| Find candidate agencies | **yes** | a search engine does this better than a person |
| Verify the site loads | **yes** | HTTP status is a fact, not an opinion |
| Pull the real email + phone | **yes** | includes Cloudflare-protected addresses |
| Detect what they sell | **yes** | Laravel shop vs WordPress shop is a different pitch |
| Write a personal draft | **yes** | one file per lead, hook taken from their own page |
| Read and delete the bad ones | no | 30 seconds each, and this is where judgement lives |
| Send the email | **deliberately no** | see below |
| Reply, call, quote, close | no | this is the entire job |

## Why there is no send button

Three reasons, in order of how expensive they are.

**1. A blocked mailbox costs more than the leads.** Gmail throttles or blocks
addresses that send near-identical mail to strangers. Once your address is
flagged, you also lose the ability to email the clients who *did* reply, and
recovery takes weeks. You cannot buy that back.

**2. Volume is the thing that makes it spam.** Twenty personalised emails from a
real human address is normal business. Two hundred identical ones is spam, gets
reported, and trains the filter against you permanently. The whole advantage of
being a solo engineer is that your mail does not look like a mail merge.

**3. Reply rate collapses with volume.** Personalised 1:1 mail at 20/week
converts in the 10–20% range. Bulk mail at 200/week converts under 1% and gets
you blocked. The arithmetic favours small and human, which is convenient,
because that is also the honest thing to do.

## The form-lead version, specifically

Posting a "get a quote" form on your own site only works after strangers already
visit your site. A solo developer with no traffic gets roughly zero submissions,
so it is a solution that requires the problem to be solved first.

Submitting *their* contact form automatically, at scale, is the worse version:
most forms go to a queue nobody reads, many are protected by reCAPTCHA, and
automated submission is exactly the behaviour that gets an IP blocked.

**Use the form as a fallback when there is no email address. Never as the plan.**

## Usage

```bash
cd placement/leadgen

python leadgen.py find --cities "Patna,Indore" --out raw.json
python leadgen.py enrich --in raw.json --out leads.json
python leadgen.py draft --in leads.json --out-dir drafts --min-score 40 \
    --exclude "filliptechnologies.com,redntechnologies.com"
python leadgen.py export --in leads.json --out leads.csv
```

`find` hits DuckDuckGo's HTML endpoint 1.5s apart. `enrich` fetches every site,
then tries `/contact`, `/contact-us`, `/about` if the homepage has no address.
`draft` writes one `.eml` per lead plus a `REVIEW.md` table.

Nothing in any file has been sent.

## What the scoring means

| signal | points | reason |
|---|---|---|
| markets Laravel | +25 | the stack the user has three years in |
| markets PHP | +15 | adjacent, same pitch |
| markets Python/Django/FastAPI | +15 | the newer direction |
| WordPress and nothing else | −15 | theme shops rarely subcontract backend work |
| email found | +20 | without one there is no lead |
| phone found | +10 | Patna leads can be called or visited |
| contact page found | +10 | someone answers |
| site mentions the search city | +10 | checkable, and visitable |
| site does not load | −40 | dead |

Threshold of 40 for drafting. Below that it is not a lead yet.

## The two filters that matter

**Scripts are stripped before tech detection.** Analytics bundles contain the
strings "ai" and "react" on almost every page, so a naive keyword search makes
every site look like a perfect AI match. `visible_text()` removes `<script>` and
`<style>` first. There is a test for this.

**The city must appear on the site.** The search query says "Patna", but search
engines return Hyderabad agencies for Patna queries. Asserting the query city
produces "you run a shop out of Patna" sent to a Hyderabad firm, which is the
fastest way to be read as a mass mail. `city_verified` is set only when the
page's own text contains the city, and the hook omits it otherwise.

## Volume and timing

| day | action |
|---|---|
| 0 | 7 emails, Patna first, because they can be visited |
| 1 | 8 emails, Laravel/PHP shops |
| 2 | rest |
| 4 | one-line follow-up in the same thread |
| 11 | one-line close-the-loop |
| then | stop. Re-contact in 3 months. |

Roughly 10–20% reply, so 20 emails is 2–4 replies and about one paid task. The
task recurs, which is the point.

## Rules that are not technical

- **No bought lists.** Scraped directories are years stale and often contain
  other people's addresses.
- **No mass CC/BCC.** It is the single clearest spam signal.
- **One ask per email.** "Do you have a small paid task?" Not "can I send my CV".
- **Never claim work you did not do.** The draft says 3+ years Laravel, which is
  true. It does not claim client testimonials, because there are none yet.
- **Do not contact your current employer's clients.** Their book is theirs.
- **Do not attach the gym ERP.** It is Givni's IP.

## Tests

```bash
python -m pytest test_leadgen.py -q
```

19 tests, no network. Covers script stripping, Cloudflare decoding, `[at]`/`[dot]`
deobfuscation, placeholder-email and placeholder-phone rejection, spaced Indian
phone formats, listicle detection, unverified-city suppression, company-named
mailbox greetings, score ordering, and draft rendering.

## Known limits

- DuckDuckGo returns about ten results per query, so one query per city yields a
  thin list. Run three or four service queries per city.
- Sites built entirely in JavaScript return a shell with no email in the HTML.
  Those need a browser, and they are usually the agencies with a marketing team
  rather than a backlog.
- `mailto:` addresses on a contact page may be a shared inbox that nobody reads.
  The follow-up on day 4 is what separates the two cases.
