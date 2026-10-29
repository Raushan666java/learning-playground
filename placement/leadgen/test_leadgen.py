"""Tests for leadgen.py. No network: every case is a fixed HTML string."""

import leadgen as L


def test_visible_text_drops_scripts_so_analytics_cannot_fake_a_tech_match():
    html = '<html><head><script src="gtag.js">var ai = "openai";</script></head><body>We build Laravel apps.</body></html>'
    assert "ai" not in L.visible_text(html).lower()
    assert L.detect_tech(html) == ["laravel"]


def test_extract_emails_reads_mailto_and_plain_text():
    html = '<a href="mailto:Info@ExampleShop.COM">mail</a> or write to sales@shop.in'
    assert L.extract_emails(html) == ["info@exampleshop.com", "sales@shop.in"]


def test_extract_emails_drops_placeholders_and_filenames():
    html = """
      you@company.com  name@example.com  logo@2x.png  btn@3x.jpg
      8c3a1@sentry.wixpress.com  real@agency.co.in
    """
    assert L.extract_emails(html) == ["real@agency.co.in"]


def test_extract_emails_decodes_cloudflare_protection():
    # "info@patnaweb.in" xor 0x4a, the way Cloudflare emits it
    plain = "info@patnaweb.in"
    key = 0x4A
    encoded = format(key, "02x") + "".join(format(ord(c) ^ key, "02x") for c in plain)
    html = f'<a href="/cdn-cgi/l/email-protection#{encoded}">email</a>'
    assert L.extract_emails(html) == [plain]


def test_extract_emails_decodes_human_obfuscation():
    assert L.extract_emails("<p>hello [at] spiderlab [dot] in</p>") == ["hello@spiderlab.in"]


def test_extract_phones_normalises_and_rejects_placeholders():
    html = "<p>Call +91 96011 56736 or 9999999999 or 9876543210</p>"
    assert L.extract_phones(html) == ["+919601156736"]


def test_extract_phones_ignores_numbers_inside_scripts():
    html = "<script>var order=9876543211;</script><p>+91 70131 96804</p>"
    assert L.extract_phones(html) == ["+917013196804"]


def test_detect_tech_is_word_bounded():
    # "php" must not match inside a longer token like "phpmailer" prose
    assert L.detect_tech("We do Laravel and Vue.") == ["laravel"]
    assert L.detect_tech("We build WordPress sites") == ["wordpress"]


def test_score_prefers_the_users_existing_stack():
    laravel_shop = {"tech": ["laravel", "php"], "email": "a@b.in", "phone": "+91960", "status": 200}
    wordpress_shop = {"tech": ["wordpress"], "email": "a@b.in", "phone": "+91960", "status": 200}
    assert L.score(laravel_shop) > L.score(wordpress_shop)


def test_score_punishes_dead_sites_even_with_an_email():
    dead = {"tech": ["laravel", "php"], "email": "a@b.in", "phone": "+91960", "status": 0}
    assert L.score(dead) < 40


def test_score_is_bounded():
    perfect = {
        "tech": ["laravel", "php", "python", "fastapi"],
        "email": "a@b.in", "phone": "+91960", "contact_url": "https://x.in/contact",
        "city": "Patna", "status": 200,
    }
    assert 0 <= L.score(perfect) <= 100


def test_hook_for_uses_the_stack_the_agency_actually_markets():
    assert "Laravel" in L.hook_for({"tech": ["laravel"], "city": "Ahmedabad"})
    assert "Python" in L.hook_for({"tech": ["django"], "city": "Pune"})


def test_hook_does_not_name_a_city_the_page_never_mentioned():
    """The city comes from the search query, so it is only usable once the page
    itself confirms it. Otherwise a Hyderabad agency gets told it is in Patna."""
    guessed = L.hook_for({"tech": ["laravel"], "city": "Patna", "city_verified": False})
    verified = L.hook_for({"tech": ["laravel"], "city": "Patna", "city_verified": True})
    assert "Patna" not in guessed
    assert "Patna" in verified


def test_lead_defaults_are_serialisable_through_asdict():
    import dataclasses
    row = dataclasses.asdict(L.Lead(host="x.in", url="https://x.in"))
    assert set(row) == set(L.Lead.__dataclass_fields__)
    assert row["city_verified"] is False


def test_listicle_titles_are_recognised_so_directories_do_not_become_leads():
    assert L.LISTICLE.search("Top 10 Web Development Companies in Patna (2026)")
    assert L.LISTICLE.search("Best 8 Software Companies in Indore")
    assert not L.LISTICLE.search("Fillip Technologies — Software Development Company in Patna")


def test_greeting_never_says_hi_info():
    assert L.greeting_for("info@shop.in") == "there"
    assert L.greeting_for("sales@shop.in") == "there"
    assert L.greeting_for("ravi.sharma@shop.in") == "Ravi Sharma"


def test_greeting_falls_back_when_the_local_part_is_the_company_name():
    """A company-named mailbox must not become a person's name in the greeting."""
    assert L.greeting_for("digitalinfinityddis@digitalinfinityddis.com") == "there"
    assert L.greeting_for("webhouseindia@webhouseindia.com") == "there"
    assert L.greeting_for("priya@spiderlab.in") == "Priya"


def test_render_draft_has_no_unfilled_placeholders_and_never_says_hi_info():
    lead = L.Lead(host="x.in", url="https://x.in", email="info@x.in", score=70, hook="you build Laravel work for clients out of Patna")
    text = L.render_draft(lead)
    assert "{" not in text and "}" not in text
    assert "Hi there," in text
    assert "you build Laravel work for clients out of Patna" in text
    assert "To: info@x.in" in text


def test_render_draft_marks_a_missing_email_rather_than_leaving_it_blank():
    lead = L.Lead(host="x.in", url="https://x.in", score=10)
    assert "<no email found>" in L.render_draft(lead)


def test_title_is_cleaned_and_unescaped():
    assert L.title_of("<title>  A &amp; B   Developers </title>") == "A & B Developers"
