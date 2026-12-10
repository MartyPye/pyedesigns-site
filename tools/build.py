import os, sys
OUT = sys.argv[1]
EMAIL = "support@pyedesigns.net"
LEGAL = "Pye Designs LLC"
COMPANY = "Pye Designs"
YEAR = "2026"
DOMAIN = "pyedesigns.net"

def page(path, title, desc, current, body):
    depth = path.count("/")
    root = "/" if path == "404.html" else ("../" if path else "")
    def nav(href, label, key):
        cur = ' aria-current="page"' if key == current else ""
        return f'<a href="{root}{href}"{cur}>{label}</a>'
    # Canonical links point search engines at the new domain while the old one forwards here.
    canonical = "" if path == "404.html" else f'<link rel="canonical" href="https://{DOMAIN}/{path + "/" if path else ""}">\n'
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{canonical}<link rel="icon" href="{root}favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{root}assets/apple-touch-icon.png">
<link rel="stylesheet" href="{root}assets/site.css">
</head>
<body>
<header class="site"><div class="wrap">
<a class="brand" href="{root}"><img src="{root}assets/mark.svg" alt=""><span>{COMPANY}</span></a>
<nav class="main" aria-label="Main">{nav("swingjournal/","SwingJournal","app")}{nav("about/","About","about")}{nav("support/","Support","support")}{nav("contact/","Contact","contact")}</nav>
</div></header>
<main><div class="wrap">
{body}
</div></main>
<footer class="site"><div class="wrap">
<div>&copy; {YEAR} {LEGAL}. All rights reserved.<br>Apps for iPhone and iPad.</div>
<nav aria-label="Footer"><a href="{root}swingjournal/">SwingJournal</a><a href="{root}about/">About</a><a href="{root}support/">Support</a><a href="{root}contact/">Contact</a><a href="{root}privacy/">Privacy policy</a><a href="mailto:{EMAIL}">{EMAIL}</a></nav>
</div></footer>
</body>
</html>
"""
    full = os.path.join(OUT, path, "index.html") if path else os.path.join(OUT, "index.html")
    if path.endswith(".html"):
        full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w").write(html)

DETAILS = f"""<div class="card">
<dl class="contact">
  <dt>Company</dt><dd>{LEGAL}</dd>
  <dt>Founder</dt><dd>Marty Pye</dd>
  <dt>Business</dt><dd>Software development and App Store publishing</dd>
  <dt>Products</dt><dd><a href="https://{DOMAIN}/swingjournal/">SwingJournal</a> for iPhone and iPad</dd>
  <dt>Email</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd>
  <dt>Website</dt><dd><a href="https://{DOMAIN}/">{DOMAIN}</a></dd>
</dl>
</div>"""

home = f"""
<div class="eyebrow">Software studio</div>
<h1>Small, focused software for the things you care about.</h1>
<p class="lede">We build niche apps for iPhone and iPad. Each one solves a single problem well and keeps your data yours.</p>

<div class="card product">
  <img src="assets/swingjournal-icon.png" alt="SwingJournal app icon">
  <div>
    <h2>SwingJournal</h2>
    <p>A private tennis journal for iPhone and iPad. Prep before you play, review after, and know every opponent.</p>
    <div class="actions"><a class="btn" href="swingjournal/">Learn more</a><a class="btn ghost" href="support/">Support</a></div>
  </div>
</div>

<h2>What we do</h2>
<div class="grid features">
  <div class="card"><h3>Native apps for Apple devices</h3><p>We design and build apps for iPhone and iPad in Swift and SwiftUI, using Apple's own frameworks and nothing else.</p></div>
  <div class="card"><h3>Private by default</h3><p>No accounts, no ads and no tracking. Your data stays on your devices and in your own iCloud, where we can't see it.</p></div>
  <div class="card"><h3>Focused on one job</h3><p>Each app solves one specific problem well, for people that general-purpose tools don't quite serve.</p></div>
</div>

<h2>About {COMPANY}</h2>
<div class="prose">
<p>{LEGAL} is an independent software company that publishes apps on the App Store. Our first app is SwingJournal, a private journal for competitive tennis players who want to remember what works against every opponent.</p>
<p><a href="about/">More about us</a></p>
</div>

<h2>Company details</h2>
{DETAILS}
"""
page("", f"{COMPANY}", f"{COMPANY} makes small, focused, private apps for iPhone and iPad, including SwingJournal, a tennis journal.", "home", home)

feats = [
 ("Know every opponent", "Search a name and see your head-to-head, every match and score, their strengths, weaknesses and rating."),
 ("Prep before you play", "Plan A and Plan B, serve and return strategy, cue words and a warm-up, with what you already know about your opponent."),
 ("Review after", "How the plan worked, what went well, what to improve and the lessons to carry into the next match."),
 ("Structured practice", "Objectives, drills from your own library and a rating for each drill, so practice has a point."),
 ("Quick notes at the court", "Jot a note or record a voice memo between sets, then write the full review at home."),
 ("Private by design", "No account and no servers. Your journal stays on your devices and syncs through your own iCloud."),
]
fhtml = "".join(f'<div class="card"><h3>{t}</h3><p>{d}</p></div>' for t, d in feats)
app = f"""
<div class="hero-app">
  <img src="../assets/swingjournal-icon.png" alt="SwingJournal app icon">
  <div class="eyebrow">For iPhone and iPad</div>
  <h1>SwingJournal</h1>
  <p class="lede">Your private tennis journal. Players, matches and practices, with prep before and review after.</p>
  <span class="pill">Coming soon to the App Store</span>
</div>

<img class="banner" src="../assets/swingjournal-opponent.jpg" alt="SwingJournal on iPhone showing a player's head-to-head record and scouting notes" width="1600" height="1067">
<p class="small" style="margin-top:8px">Shown with sample data.</p>

<div class="grid features">{fhtml}</div>

<h2>How it works</h2>
<ol class="steps">
  <li><strong>Add the session ahead of time.</strong> Pick the players, date, venue, surface and format for a match or a practice.</li>
  <li><strong>Prep before you play.</strong> Write your game plan, with what you already know about your opponent right beside it.</li>
  <li><strong>Take quick notes at the court.</strong> Enter the score and a few thoughts while they're fresh.</li>
  <li><strong>Review at home.</strong> Note what worked, what to improve and the lesson to carry into the next match.</li>
</ol>


<h2>Pricing</h2>
<p class="muted">Every new journal starts with a free 14-day trial of everything. After that, keep using SwingJournal for free with up to 10 players and 5 sessions, or subscribe to SwingJournal Pro for no limits.</p>
<div class="grid prices">
  <div class="card"><div class="muted">Monthly</div><div class="price">$4.99</div><div class="small">per month</div></div>
  <div class="card"><div class="muted">Yearly</div><div class="price">$44.99</div><div class="small">per year, save 25%</div></div>
</div>
<p class="small" style="margin-top:14px">Subscriptions are billed through your Apple Account and renew automatically unless cancelled at least 24 hours before the end of the period. Manage or cancel them in Settings &gt; [your name] &gt; Subscriptions. Even without a subscription, you can always view, edit and export what you've already written. Available in the United States, in English. Requires iOS 18 or later.</p>

<div class="actions" style="margin-top:28px"><a class="btn" href="../support/">Get support</a><a class="btn ghost" href="../privacy/">Privacy policy</a></div>
"""
page("swingjournal", "SwingJournal, a private tennis journal", "SwingJournal is a private tennis journal for iPhone and iPad by Pye Designs: know every opponent, prep before you play and review after.", "app", app)

about = f"""
<div class="eyebrow">About</div>
<h1>A small studio making focused apps</h1>
<p class="lede">{LEGAL} designs, builds and publishes apps for iPhone and iPad. It was founded by Marty Pye.</p>
<div class="prose">
<h2>What we believe</h2>
<p>Good software does one thing well and stays out of your way. We'd rather make a small app that a group of people really relies on than a big one that tries to serve everyone.</p>
<p>We also think your data is yours. Our apps don't need an account, don't show ads and don't track you. What you write stays on your devices and in your own private iCloud.</p>
<h2>Our apps</h2>
<p><a href="../swingjournal/">SwingJournal</a> is a private tennis journal for players who compete: league, tournament, high school, college and junior players. It keeps every opponent's head-to-head and scouting notes in one place, with prep before each match and a review after. It is coming soon to the App Store.</p>
<h2>How we work</h2>
<p>Our apps are native, built with Apple's own frameworks, and follow Apple's design and privacy guidelines. Purchases are handled by Apple through the App Store, and we offer support by email for everything we publish.</p>
</div>
<h2>Company details</h2>
{DETAILS}
"""
page("about", f"About, {COMPANY}", f"About {LEGAL}, an independent software company making private, focused apps for iPhone and iPad.", "about", about)

contact = f"""
<div class="eyebrow">Contact</div>
<h1>Get in touch</h1>
<p class="lede">For support, questions about our apps, business enquiries or press, email us. A real person reads every message and replies, usually within two business days.</p>
<div class="actions" style="margin:8px 0 28px"><a class="btn" href="mailto:{EMAIL}">Email {EMAIL}</a><a class="btn ghost" href="../support/">Help with SwingJournal</a></div>
{DETAILS}
"""
page("contact", f"Contact, {COMPANY}", f"Contact {LEGAL}.", "contact", contact)

faqs = [
 ("Where is my journal stored?", "On your device, and in your own private iCloud if you're signed in, so it syncs between your iPhone and iPad. We can't see it."),
 ("How do I move my journal to a new iPhone?", "Sign in to the same Apple Account with iCloud turned on for SwingJournal. Your journal syncs down on its own."),
 ("How do I cancel my subscription?", "Open Settings on your iPhone, tap your name, then Subscriptions, and choose SwingJournal. Apple handles all billing."),
 ("I subscribed but the app still shows the free limits.", "In SwingJournal, go to Settings and tap Restore purchases. Make sure you're signed in with the Apple Account you used to subscribe."),
 ("Can I get my data out?", "Yes. In SwingJournal's Settings, choose Export as JSON or Export as CSV. Export always works, with or without a subscription."),
]
qhtml = "".join(f"<h3>{q}</h3><p class='muted'>{a}</p>" for q, a in faqs)
support = f"""
<div class="eyebrow">Support</div>
<h1>How can we help?</h1>
<p class="lede">Questions, bugs or ideas for SwingJournal? Email us and a real person will reply, usually within two business days.</p>
<div class="actions" style="margin:8px 0 8px"><a class="btn" href="mailto:{EMAIL}?subject=SwingJournal%20support">Email {EMAIL}</a></div>
<p class="small">It helps to include your device, iOS version and the app version (you can find it in SwingJournal's Settings).</p>

<h2>Common questions</h2>
<div class="card prose" style="max-width:none">{qhtml}</div>
"""
page("support", f"Support, {COMPANY}", f"Get help with SwingJournal and contact {COMPANY}.", "support", support)

privacy = f"""
<div class="prose">
<div class="eyebrow">Privacy policy</div>
<h1>Your data stays with you</h1>
<p class="small">Effective November 17, 2026</p>
<p>This policy covers SwingJournal, the tennis journal app made by {LEGAL} ("{COMPANY}", "we"), and this website. The short version: we don't collect anything.</p>

<h2>SwingJournal</h2>
<h3>What we collect</h3>
<p>Nothing. SwingJournal has no account, no server, no analytics and no advertising. {COMPANY} never receives your journal, your players, your notes or anything about how you use the app.</p>
<h3>Where your journal is stored</h3>
<p>Everything you enter (players, photos, matches, practices, notes, voice memos and reviews) is stored on your device. If you're signed in to iCloud, it's also kept in your own private iCloud database so it syncs to your other iPhone and iPad. Only your Apple Account can read that database; {COMPANY} can't. <a href="https://www.apple.com/legal/privacy/">Apple's privacy policy</a> covers iCloud.</p>
<p>If iCloud is off, your journal stays on that device only.</p>
<h3>Contacts and photos</h3>
<p>When you add a player from Contacts or link a contact, you pick one card in Apple's contact picker, and SwingJournal saves only that card's name, phone number and photo with the player. The app never reads the rest of your contacts and doesn't ask for Contacts access. Photos you choose for players are saved with your journal in the same way.</p>
<h3>Microphone and speech recognition</h3>
<p>If you record a voice memo, SwingJournal asks for the microphone. Recordings are saved with your journal as described above. Turning a memo into text happens on your device; the audio isn't sent anywhere to be transcribed.</p>
<h3>Notifications</h3>
<p>Review reminders are scheduled on your device. Nothing is sent to us to deliver them.</p>
<h3>Purchases</h3>
<p>Subscriptions are handled by Apple through the App Store. {COMPANY} doesn't see your payment details; the app only learns whether your subscription is active.</p>
<h3>Exports</h3>
<p>When you export your journal as JSON or CSV, the file goes wherever you choose to share or save it. That's up to you.</p>
<h3>Children</h3>
<p>SwingJournal is meant for players of all ages, including juniors, and collects no data from anyone.</p>
<h3>Deleting your data</h3>
<p>Delete players or sessions in the app, or delete the app. To remove the iCloud copy, go to Settings &gt; [your name] &gt; iCloud &gt; Manage Account Storage and delete SwingJournal's data.</p>

<h2>This website</h2>
<p>This website has no cookies, analytics, ads or forms. Like any web host, our hosting provider may keep standard server logs (such as IP address and browser type) for security and reliability. We don't use them to identify you. If you email us, we use your message and address only to reply.</p>

<h2>Changes and contact</h2>
<p>If this policy changes, the new version will be posted on this page with a new effective date. Questions: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</div>
"""
page("privacy", f"Privacy policy, {COMPANY}", f"Privacy policy for SwingJournal and the {COMPANY} website.", "privacy", privacy)

nf = """<div class="eyebrow">404</div><h1>Page not found</h1><p class="lede">That page doesn't exist. Try the <a href="/">home page</a>.</p>"""
page("404.html", f"Page not found, {COMPANY}", "Page not found.", "", nf)
open(os.path.join(OUT, "CNAME"), "w").write(DOMAIN + "\n")
