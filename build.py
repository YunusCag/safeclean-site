#!/usr/bin/env python3
"""Writes the four pages from one header and footer. Run: python3 -I build.py"""
import pathlib
MAIL = "yunuscagliyan97@gmail.com"
UPDATED = "22 December 2026"
NAV = [("index.html", "Home"), ("support.html", "Support"), ("privacy.html", "Privacy"), ("terms.html", "Terms")]

def page(file, title, desc, body):
    cur = ' aria-current="page"'
    nav = "".join(f'<a href="{h}"{cur if h == file else ""}>{t}</a>' for h, t in NAV)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="icon.svg" type="image/svg+xml">
<link rel="stylesheet" href="style.css">
</head>
<body>
<header class="top">
<a class="brand" href="index.html"><img src="icon.svg" alt="" width="36" height="36">SafeClean</a>
<nav aria-label="Pages">{nav}</nav>
</header>
<main>
{body}
<footer>
<span>© 2026 Yunus Cagliyan</span>
<span><a href="privacy.html">Privacy Policy</a> · <a href="terms.html">Terms of Use</a> · <a href="support.html">Support</a></span>
</footer>
</main>
</body>
</html>
'''

home = '''<section class="hero">
<img src="icon.svg" alt="SafeClean app icon" width="112" height="112">
<h1>The safe photo cleaner. <em>Review first, delete once.</em></h1>
<p class="lead">SafeClean finds the photos and videos you probably don't need. You look at them, you choose, and you confirm once. No ads. No tracking.</p>
<span class="pill"><span class="dot" aria-hidden="true"></span>Coming soon for iPhone and Android</span>
</section>

<div class="grid">
<div class="card"><h3>Your photos stay on your phone</h3><p>Every scan runs on your device. SafeClean never uploads a photo, a video or anything about them.</p></div>
<div class="card"><h3>Nothing is deleted by surprise</h3><p>You add items to a delete pile and confirm it once. Your phone asks you again before anything goes.</p></div>
<div class="card"><h3>You can change your mind</h3><p>Deleted items go to your phone's own Recently Deleted album or trash, where they stay for 30 days.</p></div>
<div class="card"><h3>What matters is kept</h3><p>Favorites are never suggested. You can also protect whole albums, and photos where a face is found.</p></div>
</div>

<h2>What it finds</h2>
<ul class="chips">
<li><i style="background:#22C58B"></i>Similar photos</li>
<li><i style="background:#FF7A45"></i>Duplicates</li>
<li><i style="background:#3D8BFF"></i>Videos, largest first</li>
<li><i style="background:#FFC531"></i>Screenshots</li>
<li><i style="background:#A970FF"></i>Blurry and dark photos</li>
<li><i style="background:#2CC6E8"></i>Screen recordings</li>
<li><i style="background:#A6D930"></i>Chat photos</li>
</ul>

<h2>How it works</h2>
<ol class="steps">
<li><b>Scan</b><span>SafeClean looks through your library on your phone and groups what it finds.</span></li>
<li><b>Review</b><span>Open any photo full screen, compare the ones that look alike, or swipe through a short set.</span></li>
<li><b>Add to your delete pile</b><span>Nothing leaves your library yet. Take items out again whenever you like.</span></li>
<li><b>Confirm once</b><span>One confirmation from SafeClean, one from your phone. Then the pile is cleared.</span></li>
</ol>

<h2>Free and Pro</h2>
<div class="plain">
<p><strong>Free:</strong> scan, review and fill your delete pile as much as you like. Delete up to 50 items in your first clean, then 15 a day.</p>
<p><strong>Pro:</strong> delete without limits, make large videos smaller without deleting them, and let SafeClean pick the best shot in each group. Pay yearly, monthly or once. Prices are shown in the app before you buy.</p>
</div>

<h2>Questions?</h2>
<div class="plain"><p>Read the <a href="support.html">support page</a> or write to <a href="mailto:%s">%s</a>.</p></div>
''' % (MAIL, MAIL)

support = '''<article>
<h1>Support</h1>
<p class="meta">Answers to common questions. If yours is not here, write to <a href="mailto:%(m)s">%(m)s</a>. Please include your phone model and the app version (Settings, at the bottom).</p>

<details><summary>Where do deleted photos go?</summary><p>On iPhone they go to the Recently Deleted album in Photos. On Android they go to the trash. Both keep them for 30 days, then remove them for good.</p></details>
<details><summary>I deleted items but my storage did not change. Why?</summary><p>Space is freed only when Recently Deleted (iPhone) or the trash (Android) is emptied. On iPhone, open the Recently Deleted album in Photos, tap Select, then Delete All. On Android, open SafeClean, go to the Delete pile tab and open Recently trashed.</p></details>
<details><summary>Can I get a deleted photo back?</summary><p>Yes, for 30 days. On iPhone, open the Recently Deleted album in Photos and recover it. On Android, open Recently trashed in SafeClean and restore it. After 30 days your phone removes it and SafeClean cannot bring it back.</p></details>
<details><summary>If I use iCloud Photos, what happens on my other devices?</summary><p>Deleting a photo on your iPhone also removes it from your other devices that use the same iCloud Photos library. SafeClean reminds you of this before you confirm.</p></details>
<details><summary>Why does SafeClean see only some of my photos?</summary><p>You gave it access to selected photos only. To scan everything, allow access to all photos in your phone's settings for SafeClean.</p></details>
<details><summary>Does SafeClean upload my photos?</summary><p>No. Scanning, grouping and face detection all run on your phone. Read the <a href="privacy.html">Privacy Policy</a> for the details.</p></details>
<details><summary>How do I cancel my subscription?</summary><p>On iPhone: Settings, your name, Subscriptions, SafeClean. On Android: Google Play, your profile, Payments and subscriptions, Subscriptions, SafeClean. You can also open this from Settings in SafeClean. Cancel at least a day before the renewal date so the next period is not charged.</p></details>
<details><summary>I bought Pro but the app shows Free.</summary><p>Open Settings in SafeClean and tap Restore purchase. Make sure the phone uses the same Apple Account or Google account you bought with. If it still shows Free, write to us.</p></details>
<details><summary>How do I get a refund?</summary><p>Purchases are handled by Apple and Google, so refunds are too. On iPhone use reportaproblem.apple.com. On Android ask in Google Play, under your order history.</p></details>
</article>
''' % {"m": MAIL}

privacy = '''<article>
<h1>Privacy Policy</h1>
<p class="meta">Last updated: %(d)s</p>

<div class="summary">
<p><strong>In short:</strong> your photos and videos never leave your phone.</p>
<p>SafeClean has no accounts, no ads and no analytics or tracking tools.</p>
<p>The only service it talks to is RevenueCat, to check purchases.</p>
</div>

<h2>Who we are</h2>
<p>SafeClean is made by Yunus Cagliyan, an independent developer ("we", "us"). You can reach us at <a href="mailto:%(m)s">%(m)s</a>.</p>

<h2>Photos and videos</h2>
<p>SafeClean asks for access to your photo library so it can find similar photos, duplicates, large videos, screenshots and other items you may want to delete. All of this work happens on your phone.</p>
<ul>
<li>We never upload, copy or share your photos, videos, their file names, their locations or anything worked out from them.</li>
<li>If you turn on "Keep photos with people", SafeClean checks on your phone whether a photo contains a face. It only notes that a face is there. It does not recognise who the person is, and nothing about it leaves your phone.</li>
<li>Scan results, your delete pile and your settings are stored only on your phone, and are not included in device backups. They are removed when you uninstall the app. On iPhone, one small marker stays in the Keychain after uninstalling: it only records that the free first clean was used.</li>
</ul>

<h2>Purchases</h2>
<p>Payments are handled by Apple (App Store) or Google (Google Play). We never see your name, your email address or your payment details.</p>
<p>To check whether you have SafeClean Pro, the app uses <a href="https://www.revenuecat.com/privacy">RevenueCat</a>. RevenueCat receives a random identifier created for your copy of the app, your purchase history for SafeClean (product, dates, price, store and country of the store account), and basic technical details such as app version, operating system version and device model. Like any internet service, it also sees your IP address when the app connects. We use this only to turn Pro on and off and to keep purchase records.</p>

<h2>What we do not do</h2>
<ul>
<li>No advertising and no advertising identifier.</li>
<li>No analytics or tracking tools from us or anyone else.</li>
<li>No selling or sharing of personal data.</li>
<li>No account, sign-in or contact list.</li>
</ul>

<h2>Reports from the stores</h2>
<p>Apple and Google may show us summary numbers such as downloads, sales and crash reports, if you have agreed on your device to share them with developers. These reports do not identify you.</p>

<h2>When you write to us</h2>
<p>If you send us an email, we receive your address and whatever you write. We use it only to answer you, and you can ask us to delete the conversation.</p>

<h2>This website</h2>
<p>This site is hosted on GitHub Pages. It sets no cookies of ours and has no analytics. GitHub may log technical details such as your IP address; see <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub's privacy statement</a>.</p>

<h2>Children</h2>
<p>SafeClean is not directed at children under 13, and we do not knowingly collect personal data from them.</p>

<h2>Your choices and rights</h2>
<p>You can remove SafeClean's access to your photos at any time in your phone's settings, and uninstalling the app removes its data from your phone. Depending on where you live, you may have rights to see, correct or delete personal data held about you. The only such data connected to SafeClean is the purchase record at RevenueCat and any emails you sent us. Write to <a href="mailto:%(m)s">%(m)s</a> and we will help.</p>

<h2>Changes</h2>
<p>If this policy changes, we will post the new version here and change the date at the top. If a change affects how your data is handled, the app will say so.</p>
</article>
''' % {"m": MAIL, "d": UPDATED}

terms = '''<article>
<h1>Terms of Use</h1>
<p class="meta">Last updated: %(d)s</p>

<div class="summary">
<p><strong>In short:</strong> SafeClean suggests, you decide. Please look at what is in your delete pile before you confirm.</p>
<p>Subscriptions renew until you cancel them in your App Store or Google Play account.</p>
</div>

<h2>1. About these terms</h2>
<p>These terms are an agreement between you and Yunus Cagliyan ("we", "us") for the SafeClean app. By using the app you agree to them. If you do not agree, please do not use the app.</p>

<h2>2. Using the app</h2>
<p>We give you a personal, non-transferable licence to use SafeClean on devices you own or control, under these terms and the rules of the store you got it from. You may not copy, resell or reverse engineer the app, except where the law allows it.</p>

<h2>3. Deleting is your decision</h2>
<ul>
<li>SafeClean suggests items based on what it finds on your phone. Its suggestions can be wrong: two photos may look alike but matter to you for different reasons, and a face can be missed.</li>
<li>Nothing is deleted until you confirm your delete pile and your phone's own confirmation.</li>
<li>Deleted items go to your phone's Recently Deleted album (iPhone) or trash (Android) and can be recovered there for 30 days. After that they are gone and we cannot restore them.</li>
<li>If you use iCloud Photos or another sync service, deleting on your phone can also delete on your other devices.</li>
<li>We recommend keeping a backup of photos and videos that matter to you.</li>
</ul>

<h2>4. Free plan and SafeClean Pro</h2>
<p>The free plan lets you scan and review without limits and delete a limited number of items: up to 50 in your first clean, then 15 a day. SafeClean Pro removes the limit and adds extra features. We may change what each plan includes in a later version.</p>

<h2>5. Purchases and subscriptions</h2>
<ul>
<li>Pro is sold as a yearly subscription, a monthly subscription or a one-time purchase. The price is shown in the app before you buy and is charged to your App Store or Google Play account.</li>
<li>Subscriptions renew automatically for the same period unless you cancel at least 24 hours before the current period ends.</li>
<li>If a free trial is offered, you are charged when it ends unless you cancel before then.</li>
<li>You manage and cancel subscriptions in your App Store or Google Play account settings. Deleting the app does not cancel a subscription.</li>
<li>Refunds are decided by Apple or Google under their own rules.</li>
<li>The one-time purchase gives you Pro for as long as SafeClean is offered on that store account.</li>
</ul>

<h2>6. No warranty</h2>
<p>We work to keep SafeClean accurate and reliable, but it is provided "as is", without promises that it will be free of errors, find every unwanted item, or free a particular amount of space.</p>

<h2>7. Limits of our responsibility</h2>
<p>As far as the law allows, we are not responsible for lost photos, videos or other data, or for indirect losses, that result from using the app. Where our responsibility cannot be excluded, it is limited to the amount you paid for SafeClean in the 12 months before the claim. Nothing in these terms takes away rights that consumer law gives you where you live.</p>

<h2>8. Apple and Google</h2>
<p>These terms are between you and us, not Apple or Google. They are not responsible for the app or its support. If you got SafeClean from the App Store, Apple's standard Licensed Application End User License Agreement also applies where these terms say nothing.</p>

<h2>9. Changes and ending</h2>
<p>We may update these terms; the new version will be posted here with a new date. You can stop using SafeClean at any time by uninstalling it. We may stop offering the app or a feature; purchases you already made are then handled under the store's rules.</p>

<h2>10. Law</h2>
<p>These terms are governed by the laws of the Republic of Türkiye, without affecting the protections of the consumer law of the country you live in.</p>

<h2>11. Contact</h2>
<p><a href="mailto:%(m)s">%(m)s</a></p>
</article>
''' % {"m": MAIL, "d": UPDATED}

out = pathlib.Path(__file__).parent
(out / "index.html").write_text(page("index.html", "SafeClean: the safe photo cleaner", "SafeClean finds photos and videos you may not need. You review first and delete once. No ads. No tracking.", home))
(out / "support.html").write_text(page("support.html", "Support · SafeClean", "Answers to common questions about SafeClean, and how to reach us.", support))
(out / "privacy.html").write_text(page("privacy.html", "Privacy Policy · SafeClean", "How SafeClean handles your data: your photos never leave your phone.", privacy))
(out / "terms.html").write_text(page("terms.html", "Terms of Use · SafeClean", "The terms for using SafeClean and SafeClean Pro.", terms))
