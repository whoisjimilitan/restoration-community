#!/usr/bin/env python3
"""Design lock for brotherjimi.com.

Run:  python3 verify.py          -> checks every locked file; exits 1 on ANY change.
      python3 verify.py --lock   -> (Jimi only) re-records the lock after an approved design change.

What is locked: the stylesheet, the front-end script, the fonts, the images, and every page's HTML.
What may change: assets/config.js (endpoints) and the content inside elements marked
data-slot="..." on /today (topic, date, question, subject, body, action), which the back end fills daily, and the daily
data file today/today.json (not locked).
"""
import hashlib, json, re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent / "site"
LOCK = pathlib.Path(__file__).resolve().parent / "design-lock.json"
FILES = [
    "assets/cities.js", "assets/letters.js",
    "assets/fonts/albert-sans-latin-wght-normal.woff2", "assets/fonts/libre-caslon-text-latin-400-italic.woff2", "assets/fonts/libre-caslon-text-latin-400-normal.woff2",
    "images/favicon.png", "images/apple-touch-icon.png", "images/favicon-2026-12.png", "images/apple-touch-icon-2026-12.png", "images/favicon-2026-12b.svg", "images/favicon-2026-12c.svg", "images/favicon-2026-12d.svg", "images/favicon-2026-12e.svg", "images/favicon-2026-12f.png", "images/favicon-2026-12g.svg",
    "favicon.ico", "apple-touch-icon.png", "apple-touch-icon-precomposed.png",
    "images/film/dust-edge.jpg", "images/film/jimi-face.jpg", "images/film/hero-wide.jpg", "images/film/hero-wide-2.jpg", "images/film/key-art-760.jpg", "images/film/key-art-1200.jpg", "images/film/key-art-760-2.jpg", "images/film/key-art-1200-2.jpg", "images/film/key-art-760-3.jpg", "images/film/key-art-1200-3.jpg", "images/film/key-art-760-4.jpg", "images/film/key-art-1200-4.jpg", "images/film/og-2.jpg", "images/film/og-3.jpg", "images/film/og-4.jpg", "images/film/og-5.jpg", "images/film/og-7.jpg", "images/film/og-accra-2.jpg", "images/film/og-partner.jpg", "images/film/og-weje-2026-12.jpg", "images/film/og-weje-2013-2026-12.jpg", "images/film/room-2015-1000.jpg", "images/film/room-2015-1600.jpg", "images/film/mother-1.jpg", "images/film/edge-1.jpg", "images/film/weje-2013.jpg", "images/film/trailer-poster.jpg", "images/film/trailer-poster-2.jpg", "images/film/trailer-poster-3.jpg", "images/film/trailer-poster-4.jpg", "images/film/trailer-poster-5.jpg", "images/film/weje-2013-mono.jpg", "images/film/room-2015-mono-1600.jpg", "images/film/room-2015-mono-1000.jpg", "images/film/torn-top.png", "images/film/torn-bottom.png", "images/film/torn-left.png", "images/film/torn-right.png", "images/film/weje-2013-look.jpg", "images/film/room-2015-look-1600.jpg", "images/film/room-2015-look-1000.jpg", "images/film/trailer-poster-10.jpg", "images/film/mother-and-jimi-calm-1000.jpg", "images/film/mother-and-jimi-calm-640.jpg", "images/film/trailer-poster-11.jpg",
    "images/counsel/counsel-og.jpg", "images/counsel/value-in-challenges-og.jpg", "images/counsel/value-in-challenges-post.jpg", "images/counsel/value-in-challenges-status.jpg",
    "images/counsel/warfare-and-salvation-og.jpg", "images/counsel/warfare-and-salvation-post.jpg", "images/counsel/warfare-and-salvation-status.jpg",
    "images/counsel/one-anothers-strength-og.jpg", "images/counsel/one-anothers-strength-post.jpg", "images/counsel/one-anothers-strength-status.jpg",
    "images/counsel/your-past-is-over-og.jpg", "images/counsel/your-past-is-over-post.jpg", "images/counsel/your-past-is-over-status.jpg",
    "images/counsel/do-your-words-build-others-up-og.jpg", "images/counsel/do-your-words-build-others-up-post.jpg", "images/counsel/do-your-words-build-others-up-status.jpg",
    "images/counsel/remember-your-dream-og.jpg", "images/counsel/remember-your-dream-post.jpg", "images/counsel/remember-your-dream-status.jpg",
    "images/counsel/let-go-of-offence-og.jpg", "images/counsel/let-go-of-offence-post.jpg", "images/counsel/let-go-of-offence-status.jpg",
    "images/counsel/visit-jesus-in-his-word-og.jpg", "images/counsel/visit-jesus-in-his-word-post.jpg", "images/counsel/visit-jesus-in-his-word-status.jpg",
    "images/counsel/your-testimony-is-a-weapon-og.jpg", "images/counsel/your-testimony-is-a-weapon-post.jpg", "images/counsel/your-testimony-is-a-weapon-status.jpg",
    "images/counsel/wait-for-gods-time-og.jpg", "images/counsel/wait-for-gods-time-post.jpg", "images/counsel/wait-for-gods-time-status.jpg",
    "images/counsel/can-last-minute-faith-save-you-og.jpg", "images/counsel/can-last-minute-faith-save-you-post.jpg", "images/counsel/can-last-minute-faith-save-you-status.jpg",
    "images/counsel/is-your-heart-right-with-god-og.jpg", "images/counsel/is-your-heart-right-with-god-post.jpg", "images/counsel/is-your-heart-right-with-god-status.jpg",
    "images/counsel/keep-crying-out-in-faith-og.jpg", "images/counsel/keep-crying-out-in-faith-post.jpg", "images/counsel/keep-crying-out-in-faith-status.jpg",
    "images/counsel/plead-guilty-and-be-set-free-og.jpg", "images/counsel/plead-guilty-and-be-set-free-post.jpg", "images/counsel/plead-guilty-and-be-set-free-status.jpg",
    "images/counsel/put-your-faith-into-practice-og.jpg", "images/counsel/put-your-faith-into-practice-post.jpg", "images/counsel/put-your-faith-into-practice-status.jpg",
    "images/counsel/say-what-the-bible-says-about-you-og.jpg", "images/counsel/say-what-the-bible-says-about-you-post.jpg", "images/counsel/say-what-the-bible-says-about-you-status.jpg",
    "images/counsel/where-is-your-treasure-og.jpg", "images/counsel/where-is-your-treasure-post.jpg", "images/counsel/where-is-your-treasure-status.jpg",
    "images/counsel/dont-use-jesus-name-as-a-spell-og.jpg", "images/counsel/dont-use-jesus-name-as-a-spell-post.jpg", "images/counsel/dont-use-jesus-name-as-a-spell-status.jpg",
    "images/counsel/the-best-place-you-can-ever-be-og.jpg", "images/counsel/the-best-place-you-can-ever-be-post.jpg", "images/counsel/the-best-place-you-can-ever-be-status.jpg",
    "images/counsel/who-is-sailing-your-boat-og.jpg", "images/counsel/who-is-sailing-your-boat-post.jpg", "images/counsel/who-is-sailing-your-boat-status.jpg",
    "images/counsel/accept-your-miracle-by-faith-og.jpg", "images/counsel/accept-your-miracle-by-faith-post.jpg", "images/counsel/accept-your-miracle-by-faith-status.jpg",
    "images/counsel/dont-stop-at-the-miracle-og.jpg", "images/counsel/dont-stop-at-the-miracle-post.jpg", "images/counsel/dont-stop-at-the-miracle-status.jpg",
    "images/counsel/let-your-words-be-few-og.jpg", "images/counsel/let-your-words-be-few-post.jpg", "images/counsel/let-your-words-be-few-status.jpg",
    "images/counsel/the-whole-counsel-of-god-og.jpg", "images/counsel/the-whole-counsel-of-god-post.jpg", "images/counsel/the-whole-counsel-of-god-status.jpg",
    "images/counsel/whole-counsel-or-bits-and-pieces-og.jpg", "images/counsel/whole-counsel-or-bits-and-pieces-post.jpg", "images/counsel/whole-counsel-or-bits-and-pieces-status.jpg",
    "images/counsel/overcome-your-fear-og.jpg", "images/counsel/overcome-your-fear-post.jpg", "images/counsel/overcome-your-fear-status.jpg",
    "images/counsel/the-sermon-of-your-life-og.jpg", "images/counsel/the-sermon-of-your-life-post.jpg", "images/counsel/the-sermon-of-your-life-status.jpg",
    "images/counsel/by-gods-grace-og.jpg", "images/counsel/by-gods-grace-post.jpg", "images/counsel/by-gods-grace-status.jpg",
    "images/counsel/choose-the-bright-colour-of-praise-og.jpg", "images/counsel/choose-the-bright-colour-of-praise-post.jpg", "images/counsel/choose-the-bright-colour-of-praise-status.jpg",
    "images/counsel/courage-to-commit-og.jpg", "images/counsel/courage-to-commit-post.jpg", "images/counsel/courage-to-commit-status.jpg",
    "images/counsel/his-mission-should-be-your-mission-og.jpg", "images/counsel/his-mission-should-be-your-mission-post.jpg", "images/counsel/his-mission-should-be-your-mission-status.jpg",
    "images/counsel/i-love-you-jesus-og.jpg", "images/counsel/i-love-you-jesus-post.jpg", "images/counsel/i-love-you-jesus-status.jpg",
    "images/counsel/leave-your-next-to-god-og.jpg", "images/counsel/leave-your-next-to-god-post.jpg", "images/counsel/leave-your-next-to-god-status.jpg",
    "images/counsel/look-forward-to-jesus-og.jpg", "images/counsel/look-forward-to-jesus-post.jpg", "images/counsel/look-forward-to-jesus-status.jpg",
    "images/counsel/love-god-above-all-og.jpg", "images/counsel/love-god-above-all-post.jpg", "images/counsel/love-god-above-all-status.jpg", "images/counsel/love-god-above-all-og-art.jpg", "images/counsel/love-god-above-all-art.jpg", "images/counsel/love-god-above-all-art-720.jpg",
    "images/counsel/nothing-happens-for-nothing-og.jpg", "images/counsel/nothing-happens-for-nothing-post.jpg", "images/counsel/nothing-happens-for-nothing-status.jpg",
    "images/counsel/our-new-hope-og.jpg", "images/counsel/our-new-hope-post.jpg", "images/counsel/our-new-hope-status.jpg", "images/counsel/our-new-hope-og-v2.jpg",
    "images/counsel/relationships-approved-by-god-og.jpg", "images/counsel/relationships-approved-by-god-post.jpg", "images/counsel/relationships-approved-by-god-status.jpg",
    "images/counsel/the-most-precious-gift-og.jpg", "images/counsel/the-most-precious-gift-post.jpg", "images/counsel/the-most-precious-gift-status.jpg",
    "images/counsel/the-person-god-created-you-to-be-og.jpg", "images/counsel/the-person-god-created-you-to-be-post.jpg", "images/counsel/the-person-god-created-you-to-be-status.jpg",
    "images/counsel/there-is-hope-for-you-og.jpg", "images/counsel/there-is-hope-for-you-post.jpg", "images/counsel/there-is-hope-for-you-status.jpg",
    "images/counsel/walk-out-of-darkness-og.jpg", "images/counsel/walk-out-of-darkness-post.jpg", "images/counsel/walk-out-of-darkness-status.jpg",
    "images/counsel/we-need-one-another-og.jpg", "images/counsel/we-need-one-another-post.jpg", "images/counsel/we-need-one-another-status.jpg",
    "images/counsel/what-does-jesus-see-in-you-og.jpg", "images/counsel/what-does-jesus-see-in-you-post.jpg", "images/counsel/what-does-jesus-see-in-you-status.jpg",
    "images/counsel/your-past-is-over-art.jpg", "images/counsel/your-past-is-over-art-720.jpg", "images/counsel/your-past-is-over-og-art.jpg",
    "images/counsel/your-testimony-is-a-weapon-art.jpg", "images/counsel/your-testimony-is-a-weapon-art-720.jpg", "images/counsel/your-testimony-is-a-weapon-og-art.jpg",
    "images/counsel/say-what-the-bible-says-about-you-art.jpg", "images/counsel/say-what-the-bible-says-about-you-art-720.jpg", "images/counsel/say-what-the-bible-says-about-you-og-art.jpg",
    "images/counsel/keep-crying-out-in-faith-art.jpg", "images/counsel/keep-crying-out-in-faith-art-720.jpg", "images/counsel/keep-crying-out-in-faith-og-art.jpg",
    "images/counsel/is-your-heart-right-with-god-art.jpg", "images/counsel/is-your-heart-right-with-god-art-720.jpg", "images/counsel/is-your-heart-right-with-god-og-art.jpg",
    "images/counsel/whole-counsel-or-bits-and-pieces-art.jpg", "images/counsel/whole-counsel-or-bits-and-pieces-art-720.jpg", "images/counsel/whole-counsel-or-bits-and-pieces-og-art.jpg",
    "images/counsel/courage-to-commit-art.jpg", "images/counsel/courage-to-commit-art-720.jpg", "images/counsel/courage-to-commit-og-art.jpg",
    "images/counsel/there-is-hope-for-you-art.jpg", "images/counsel/there-is-hope-for-you-art-720.jpg", "images/counsel/there-is-hope-for-you-og-art.jpg",
    "images/counsel/walk-out-of-darkness-art.jpg", "images/counsel/walk-out-of-darkness-art-720.jpg", "images/counsel/walk-out-of-darkness-og-art.jpg",
    "images/counsel/look-forward-to-jesus-art.jpg", "images/counsel/look-forward-to-jesus-art-720.jpg", "images/counsel/look-forward-to-jesus-og-art.jpg",
    "images/counsel/leave-your-next-to-god-art.jpg", "images/counsel/leave-your-next-to-god-art-720.jpg", "images/counsel/leave-your-next-to-god-og-art.jpg",
    "images/counsel/value-in-challenges-art.jpg", "images/counsel/value-in-challenges-art-720.jpg", "images/counsel/value-in-challenges-og-art.jpg",
    "images/counsel/one-anothers-strength-art.jpg", "images/counsel/one-anothers-strength-art-720.jpg", "images/counsel/one-anothers-strength-og-art.jpg",
    "images/counsel/remember-your-dream-art.jpg", "images/counsel/remember-your-dream-art-720.jpg", "images/counsel/remember-your-dream-og-art.jpg",
    "images/counsel/wait-for-gods-time-art.jpg", "images/counsel/wait-for-gods-time-art-720.jpg", "images/counsel/wait-for-gods-time-og-art.jpg",
    "images/counsel/can-last-minute-faith-save-you-art.jpg", "images/counsel/can-last-minute-faith-save-you-art-720.jpg", "images/counsel/can-last-minute-faith-save-you-og-art.jpg",
    "images/counsel/put-your-faith-into-practice-art.jpg", "images/counsel/put-your-faith-into-practice-art-720.jpg", "images/counsel/put-your-faith-into-practice-og-art.jpg",
    "images/counsel/where-is-your-treasure-art.jpg", "images/counsel/where-is-your-treasure-art-720.jpg", "images/counsel/where-is-your-treasure-og-art.jpg",
    "images/counsel/who-is-sailing-your-boat-art.jpg", "images/counsel/who-is-sailing-your-boat-art-720.jpg", "images/counsel/who-is-sailing-your-boat-og-art.jpg",
    "images/counsel/let-your-words-be-few-art.jpg", "images/counsel/let-your-words-be-few-art-720.jpg", "images/counsel/let-your-words-be-few-og-art.jpg",
    "images/counsel/overcome-your-fear-art.jpg", "images/counsel/overcome-your-fear-art-720.jpg", "images/counsel/overcome-your-fear-og-art.jpg",
    "images/counsel/warfare-and-salvation-art.jpg", "images/counsel/warfare-and-salvation-art-720.jpg", "images/counsel/warfare-and-salvation-og-art.jpg",
    "images/counsel/do-your-words-build-others-up-art.jpg", "images/counsel/do-your-words-build-others-up-art-720.jpg", "images/counsel/do-your-words-build-others-up-og-art.jpg",
    "images/counsel/let-go-of-offence-art.jpg", "images/counsel/let-go-of-offence-art-720.jpg", "images/counsel/let-go-of-offence-og-art.jpg",
    "images/counsel/visit-jesus-in-his-word-art.jpg", "images/counsel/visit-jesus-in-his-word-art-720.jpg", "images/counsel/visit-jesus-in-his-word-og-art.jpg",
    "images/counsel/plead-guilty-and-be-set-free-art.jpg", "images/counsel/plead-guilty-and-be-set-free-art-720.jpg", "images/counsel/plead-guilty-and-be-set-free-og-art.jpg",
    "images/counsel/dont-use-jesus-name-as-a-spell-art.jpg", "images/counsel/dont-use-jesus-name-as-a-spell-art-720.jpg", "images/counsel/dont-use-jesus-name-as-a-spell-og-art.jpg",
    "images/counsel/the-best-place-you-can-ever-be-art.jpg", "images/counsel/the-best-place-you-can-ever-be-art-720.jpg", "images/counsel/the-best-place-you-can-ever-be-og-art.jpg",
    "images/counsel/dont-stop-at-the-miracle-art.jpg", "images/counsel/dont-stop-at-the-miracle-art-720.jpg", "images/counsel/dont-stop-at-the-miracle-og-art.jpg",
    "images/counsel/the-sermon-of-your-life-art.jpg", "images/counsel/the-sermon-of-your-life-art-720.jpg", "images/counsel/the-sermon-of-your-life-og-art.jpg",
    "images/counsel/the-most-precious-gift-art.jpg", "images/counsel/the-most-precious-gift-art-720.jpg", "images/counsel/the-most-precious-gift-og-art.jpg",
    "images/counsel/the-person-god-created-you-to-be-art.jpg", "images/counsel/the-person-god-created-you-to-be-art-720.jpg", "images/counsel/the-person-god-created-you-to-be-og-art.jpg",
    "images/counsel/relationships-approved-by-god-art.jpg", "images/counsel/relationships-approved-by-god-art-720.jpg", "images/counsel/relationships-approved-by-god-og-art.jpg",
    "images/counsel/we-need-one-another-art.jpg", "images/counsel/we-need-one-another-art-720.jpg", "images/counsel/we-need-one-another-og-art.jpg",
    "images/counsel/his-mission-should-be-your-mission-art.jpg", "images/counsel/his-mission-should-be-your-mission-art-720.jpg", "images/counsel/his-mission-should-be-your-mission-og-art.jpg",
    "images/counsel/our-new-hope-art.jpg", "images/counsel/our-new-hope-art-720.jpg", "images/counsel/our-new-hope-og-art.jpg",
    "images/counsel/nothing-happens-for-nothing-art.jpg", "images/counsel/nothing-happens-for-nothing-art-720.jpg", "images/counsel/nothing-happens-for-nothing-og-art.jpg",
    "images/counsel/by-gods-grace-art.jpg", "images/counsel/by-gods-grace-art-720.jpg", "images/counsel/by-gods-grace-og-art.jpg",
    "images/counsel/choose-the-bright-colour-of-praise-art.jpg", "images/counsel/choose-the-bright-colour-of-praise-art-720.jpg", "images/counsel/choose-the-bright-colour-of-praise-og-art.jpg",
    "images/counsel/i-love-you-jesus-art.jpg", "images/counsel/i-love-you-jesus-art-720.jpg", "images/counsel/i-love-you-jesus-og-art.jpg",
    "images/counsel/what-does-jesus-see-in-you-art.jpg", "images/counsel/what-does-jesus-see-in-you-art-720.jpg", "images/counsel/what-does-jesus-see-in-you-og-art.jpg",
    "images/counsel/dont-take-a-step-back-og-art.jpg", "images/counsel/dont-take-a-step-back-art.jpg", "images/counsel/dont-take-a-step-back-art-720.jpg",
    "images/counsel/let-god-talk-to-you-og-art.jpg", "images/counsel/let-god-talk-to-you-art.jpg", "images/counsel/let-god-talk-to-you-art-720.jpg",
    "images/counsel/not-what-it-looks-like-og-art.jpg", "images/counsel/not-what-it-looks-like-art.jpg", "images/counsel/not-what-it-looks-like-art-720.jpg",
    "images/counsel/cleansing-before-comfort-og-art.jpg", "images/counsel/cleansing-before-comfort-art.jpg", "images/counsel/cleansing-before-comfort-art-720.jpg",
    "images/partner/listening-phone.jpg", "images/partner/listening-wide.jpg",
    "social/2026-12/2026-12-10-1.jpg", "social/2026-12/2026-12-10-2-ig.jpg", "social/2026-12/2026-12-10-2.jpg",
    "social/2026-12/2026-12-11-1.jpg", "social/2026-12/2026-12-11-2-ig.jpg", "social/2026-12/2026-12-11-2.jpg",
    "social/2026-12/2026-12-12-1.jpg", "social/2026-12/2026-12-12-2-ig.jpg", "social/2026-12/2026-12-12-2.jpg",
    "social/2026-12/2026-12-13-1.jpg", "social/2026-12/2026-12-13-2-ig.jpg", "social/2026-12/2026-12-13-2.jpg",
    "social/2026-12/2026-12-14-1.jpg", "social/2026-12/2026-12-14-2-ig.jpg", "social/2026-12/2026-12-14-2.jpg",
    "social/2026-12/2026-12-15-1.jpg", "social/2026-12/2026-12-15-2-ig.jpg", "social/2026-12/2026-12-15-2.jpg",
    "social/2026-12/2026-12-16-1.jpg", "social/2026-12/2026-12-16-2-ig.jpg", "social/2026-12/2026-12-16-2.jpg",
    "social/2026-12/2026-12-10-ig.mp4", "social/2026-12/2026-12-10.mp4",
    "social/2026-12/2026-12-11-ig.mp4", "social/2026-12/2026-12-11.mp4",
    "social/2026-12/2026-12-12-ig.mp4", "social/2026-12/2026-12-12.mp4",
    "social/2026-12/2026-12-13-ig.mp4", "social/2026-12/2026-12-13.mp4",
    "social/2026-12/2026-12-14-ig.mp4", "social/2026-12/2026-12-14.mp4",
    "social/2026-12/2026-12-15-ig.mp4", "social/2026-12/2026-12-15.mp4",
    "social/2026-12/2026-12-16-ig.mp4", "social/2026-12/2026-12-16.mp4",
    "social/2026-12/2026-12-15b-ig.mp4", "social/2026-12/2026-12-15b.mp4",
    "social/2026-12/2026-12-17-ig.mp4", "social/2026-12/2026-12-17.mp4",
    "social/2026-12/2026-12-18-ig.mp4", "social/2026-12/2026-12-18.mp4",
    "social/2026-12/2026-12-19-ig.mp4", "social/2026-12/2026-12-19.mp4",
    "social/2026-12/2026-12-20-ig.mp4", "social/2026-12/2026-12-20.mp4",
    "social/2026-12/2026-12-21-ig.mp4", "social/2026-12/2026-12-21.mp4",
    "social/2026-12/2026-12-22-ig.mp4", "social/2026-12/2026-12-22.mp4",
    "social/2026-12/2026-12-23-ig.mp4", "social/2026-12/2026-12-23.mp4",
    "social/2026-12/2026-12-24-ig.mp4", "social/2026-12/2026-12-24.mp4",
    "social/2026-12/2026-12-25-ig.mp4", "social/2026-12/2026-12-25.mp4",
    "social/2026-12/2026-12-10-v2-ig.mp4", "social/2026-12/2026-12-10-v2.mp4",
    "social/2026-12/2026-12-11-v2-ig.mp4", "social/2026-12/2026-12-11-v2.mp4",
    "social/2026-12/2026-12-12-v2-ig.mp4", "social/2026-12/2026-12-12-v2.mp4",
    "social/2026-12/2026-12-13-v2-ig.mp4", "social/2026-12/2026-12-13-v2.mp4",
    "social/2026-12/2026-12-14-v2-ig.mp4", "social/2026-12/2026-12-14-v2.mp4",
    "social/2026-12/2026-12-15-v2-ig.mp4", "social/2026-12/2026-12-15-v2.mp4",
    "social/2026-12/2026-12-16-v2-ig.mp4", "social/2026-12/2026-12-16-v2.mp4",
    "social/2026-12/2026-12-17-v2-ig.mp4", "social/2026-12/2026-12-17-v2.mp4",
    "social/2026-12/2026-12-18-v2-ig.mp4", "social/2026-12/2026-12-18-v2.mp4",
    "social/2026-12/2026-12-19-v2-ig.mp4", "social/2026-12/2026-12-19-v2.mp4",
    "social/2026-12/2026-12-20-v2-ig.mp4", "social/2026-12/2026-12-20-v2.mp4",
    "social/2026-12/2026-12-21-v2-ig.mp4", "social/2026-12/2026-12-21-v2.mp4",
    "social/2026-12/2026-12-22-v2-ig.mp4", "social/2026-12/2026-12-22-v2.mp4",
    "social/2026-12/2026-12-23-v2-ig.mp4", "social/2026-12/2026-12-23-v2.mp4",
    "social/2026-12/2026-12-24-v2-ig.mp4", "social/2026-12/2026-12-24-v2.mp4",
    "social/2026-12/2026-12-25-v2-ig.mp4", "social/2026-12/2026-12-25-v2.mp4",
    "social/2026-12/2026-12-12-v3-ig.mp4", "social/2026-12/2026-12-12-v3.mp4",
    "social/2026-12/2026-12-13-v3-ig.mp4", "social/2026-12/2026-12-13-v3.mp4",
    "social/2026-12/2026-12-15-v3-ig.mp4", "social/2026-12/2026-12-15-v3.mp4",
    "social/2026-12/2026-12-16-v3-ig.mp4", "social/2026-12/2026-12-16-v3.mp4",
    "social/2026-12/2026-12-20-v3-ig.mp4", "social/2026-12/2026-12-20-v3.mp4",
    "social/2026-12/img/2026-12-11-1.jpg", "social/2026-12/img/2026-12-11-2.jpg",
    "social/2026-12/img/2026-12-12-1.jpg", "social/2026-12/img/2026-12-12-2.jpg", "social/2026-12/img/2026-12-12-1b.jpg", "social/2026-12/img/2026-12-12-2b.jpg",
    "social/2026-12/img/2026-12-13-1.jpg", "social/2026-12/img/2026-12-13-2.jpg",
    "social/2026-12/img/2026-12-14-1.jpg", "social/2026-12/img/2026-12-14-2.jpg",
    "social/2026-12/img/2026-12-15-1.jpg", "social/2026-12/img/2026-12-15-2.jpg",
    "social/2026-12/img/2026-12-16-1.jpg", "social/2026-12/img/2026-12-16-2.jpg", "social/2026-12/img/2026-12-16-1b.jpg", "social/2026-12/img/2026-12-16-2b.jpg",
    "social/2026-12/img/2026-12-17-1.jpg", "social/2026-12/img/2026-12-17-2.jpg",
    "social/2026-12/img/2026-12-18-1.jpg", "social/2026-12/img/2026-12-18-2.jpg",
    "social/2026-12/img/2026-12-19-1.jpg", "social/2026-12/img/2026-12-19-2.jpg",
    "social/2026-12/img/2026-12-20-1.jpg", "social/2026-12/img/2026-12-20-2.jpg", "social/2026-12/img/2026-12-20-1b.jpg", "social/2026-12/img/2026-12-20-2b.jpg",
    "social/2026-12/img/2026-12-21-1.jpg", "social/2026-12/img/2026-12-21-2.jpg",
    "social/2026-12/img/2026-12-22-1.jpg", "social/2026-12/img/2026-12-22-2.jpg",
    "social/2026-12/img/2026-12-23-1.jpg", "social/2026-12/img/2026-12-23-2.jpg",
    "social/2026-12/img/2026-12-24-1.jpg", "social/2026-12/img/2026-12-24-2.jpg",
    "social/2026-12/img/2026-12-25-1.jpg", "social/2026-12/img/2026-12-25-2.jpg",
    "social/2026-12/img/2026-12-14-counsel-1b.jpg", "social/2026-12/img/2026-12-14-counsel-2.jpg", "social/2026-12/img/2026-12-14-counsel-3.jpg",
    "social/2026-12/img/end-ig.jpg", "social/2026-12/img/end.jpg",
    "index.html", "accra.html", "counsel.html", "counsel/letters.html", "counsel/value-in-challenges.html", "counsel/warfare-and-salvation.html", "counsel/one-anothers-strength.html", "counsel/your-past-is-over.html", "counsel/do-your-words-build-others-up.html", "counsel/dont-take-a-step-back.html", "counsel/let-god-talk-to-you.html", "counsel/not-what-it-looks-like.html", "counsel/cleansing-before-comfort.html", "counsel/remember-your-dream.html", "counsel/let-go-of-offence.html", "counsel/visit-jesus-in-his-word.html", "counsel/your-testimony-is-a-weapon.html", "counsel/wait-for-gods-time.html", "counsel/can-last-minute-faith-save-you.html", "counsel/is-your-heart-right-with-god.html", "counsel/keep-crying-out-in-faith.html", "counsel/plead-guilty-and-be-set-free.html", "counsel/put-your-faith-into-practice.html", "counsel/say-what-the-bible-says-about-you.html", "counsel/where-is-your-treasure.html", "counsel/dont-use-jesus-name-as-a-spell.html", "counsel/the-best-place-you-can-ever-be.html", "counsel/who-is-sailing-your-boat.html", "counsel/accept-your-miracle-by-faith.html", "counsel/dont-stop-at-the-miracle.html", "counsel/let-your-words-be-few.html", "counsel/the-whole-counsel-of-god.html", "counsel/whole-counsel-or-bits-and-pieces.html", "counsel/overcome-your-fear.html", "counsel/the-sermon-of-your-life.html", "counsel/by-gods-grace.html", "counsel/choose-the-bright-colour-of-praise.html", "counsel/courage-to-commit.html", "counsel/his-mission-should-be-your-mission.html", "counsel/i-love-you-jesus.html", "counsel/leave-your-next-to-god.html", "counsel/look-forward-to-jesus.html", "counsel/love-god-above-all.html", "counsel/nothing-happens-for-nothing.html", "counsel/more-than-a-christmas-story.html", "counsel/our-new-hope.html", "counsel/relationships-approved-by-god.html", "counsel/the-most-precious-gift.html", "counsel/the-person-god-created-you-to-be.html", "counsel/there-is-hope-for-you.html", "counsel/walk-out-of-darkness.html", "counsel/we-need-one-another.html", "counsel/what-does-jesus-see-in-you.html", "privacy.html", "give.html", "404.html", "robots.txt", "_redirects",
    "video/hero-loop.mp4", "video/hero-loop-2.mp4", "video/hero-loop-wide.mp4", "video/hero-loop-3.mp4", "video/hero-loop-wide-2.mp4", "video/hero-loop-4.mp4", "video/brother-jimi-trailer.mp4", "video/brother-jimi-trailer-2.mp4", "video/brother-jimi-trailer-4.mp4", "video/brother-jimi-trailer-5.mp4", "video/brother-jimi-trailer-10.mp4", "video/brother-jimi-trailer-11.mp4",
]
SLOT = re.compile(r'<(\w+)([^>]*?)\sdata-slot="(\w+)"([^>]*)>(.*?)</\1>', re.S)

def normalise(path: str, data: bytes) -> bytes:
    if not path.endswith(".html"):
        return data
    text = data.decode("utf-8")
    def blank(m):
        tag, pre, name, post, _inner = m.groups()
        attrs = (pre + post)
        attrs = re.sub(r'\sdata-wa="[^"]*"', ' data-wa=""', attrs)
        attrs = re.sub(r'\s(data-topic|href)="[^"]*"', r' \1=""', attrs)
        return f'<{tag}{attrs} data-slot="{name}"></{tag}>'
    text = SLOT.sub(blank, text)
    text = re.sub(r'(<a[^>]*?)\sdata-wa="[^"]*"([^>]*data-slot="share")', r'\1 data-wa=""\2', text)
    text = re.sub(r'\s(data-env|data-len)="[^"]*"', r' \1=""', text)  # the welcome voice note (tools/set-welcome-voice.py)
    return text.encode("utf-8")

def digest(path: str) -> str:
    return hashlib.sha256(normalise(path, (ROOT / path).read_bytes())).hexdigest()

def main():
    if "--lock" in sys.argv:
        LOCK.write_text(json.dumps({p: digest(p) for p in FILES}, indent=2) + "\n")
        print(f"Locked {len(FILES)} files.")
        return
    lock = json.loads(LOCK.read_text())
    failed = []
    for p in FILES:
        if not (ROOT / p).exists():
            failed.append(f"MISSING  {p}")
        elif digest(p) != lock.get(p):
            failed.append(f"CHANGED  {p}")
    if failed:
        print("DESIGN LOCK FAILED. These files no longer match the approved design:")
        print("\n".join("  " + f for f in failed))
        print("\nUndo these changes. Design changes need Jimi's approval and a new lock.")
        sys.exit(1)
    print(f"Design lock OK: all {len(FILES)} files match the approved design.")

if __name__ == "__main__":
    main()
