/* THE COUNSEL SCHEDULE. One line per letter, in date order.
   Each letter lives at /counsel/<slug>, with its picture at /images/counsel/<slug>-post.jpg (1080x1350)
   and its link preview at /images/counsel/<slug>-og.jpg (1200x630).
   A new letter becomes "today's" at 5 a.m. Accra time on its date. /counsel always opens today's letter. */
window.LETTERS = [
  { date: "2026-11-21", slug: "value-in-challenges", title: "There is value in challenges" },
  { date: "2026-11-22", slug: "warfare-and-salvation", title: "We cannot separate warfare from salvation" },
  { date: "2026-11-23", slug: "one-anothers-strength", title: "We are one another’s strength" },
  { date: "2026-11-24", slug: "your-past-is-over", title: "Your past is over" },
  { date: "2026-11-25", slug: "do-your-words-build-others-up", title: "Do your words build others up?" },
  { date: "2026-11-26", slug: "remember-your-dream", title: "Remember your dream" },
  { date: "2026-11-27", slug: "let-go-of-offence", title: "Let go of offence" },
  { date: "2026-11-28", slug: "visit-jesus-in-his-word", title: "Visit Jesus in His Word" },
  { date: "2026-11-29", slug: "your-testimony-is-a-weapon", title: "Your testimony is a weapon" },
  { date: "2026-11-30", slug: "wait-for-gods-time", title: "Wait for God’s time" },
  { date: "2026-12-01", slug: "say-what-the-bible-says-about-you", title: "Say what the Bible says about you" },
  { date: "2026-12-02", slug: "plead-guilty-and-be-set-free", title: "Plead guilty and be set free" },
  { date: "2026-12-03", slug: "can-last-minute-faith-save-you", title: "Can last-minute faith save you?" },
  { date: "2026-12-04", slug: "put-your-faith-into-practice", title: "Put your faith into practice" },
  { date: "2026-12-05", slug: "where-is-your-treasure", title: "Where is your treasure?" },
  { date: "2026-12-06", slug: "keep-crying-out-in-faith", title: "Keep crying out in faith" },
  { date: "2026-12-07", slug: "is-your-heart-right-with-god", title: "Is your heart right with God?" },
  { date: "2026-12-08", slug: "dont-use-jesus-name-as-a-spell", title: "Don’t use Jesus’ name as a spell" },
  { date: "2026-12-09", slug: "the-best-place-you-can-ever-be", title: "The best place you can ever be" },
  { date: "2026-12-10", slug: "who-is-sailing-your-boat", title: "Who is sailing your boat?" },
  { date: "2026-12-11", slug: "dont-stop-at-the-miracle", title: "Don’t stop at the miracle" },
  { date: "2026-12-12", slug: "let-your-words-be-few", title: "Let your words be few" },
  { date: "2026-12-13", slug: "whole-counsel-or-bits-and-pieces", title: "Whole counsel or bits and pieces?" },
  { date: "2026-12-14", slug: "overcome-your-fear", title: "Overcome your fear" },
  { date: "2026-12-15", slug: "the-sermon-of-your-life", title: "The sermon of your life" },
  { date: "2026-12-16", slug: "the-most-precious-gift", title: "The most precious gift" },
  { date: "2026-12-17", slug: "the-person-god-created-you-to-be", title: "The person God created you to be" },
  { date: "2026-12-18", slug: "relationships-approved-by-god", title: "Relationships approved by God" },
  { date: "2026-12-19", slug: "by-gods-grace", title: "By God’s grace" },
  { date: "2026-12-20", slug: "courage-to-commit", title: "Courage to commit" },
  { date: "2026-12-21", slug: "choose-the-bright-colour-of-praise", title: "Choose the bright colour of praise" },
  { date: "2026-12-22", slug: "i-love-you-jesus", title: "I love You, Jesus" },
  { date: "2026-12-23", slug: "we-need-one-another", title: "We need one another" },
  { date: "2026-12-24", slug: "his-mission-should-be-your-mission", title: "His mission should be your mission" },
  { date: "2026-12-25", slug: "our-new-hope", title: "Our new hope" },
  { date: "2026-12-26", slug: "there-is-hope-for-you", title: "There is hope for you" },
  { date: "2026-12-27", slug: "nothing-happens-for-nothing", title: "Nothing happens for nothing" },
  { date: "2026-12-28", slug: "love-god-above-all", title: "Love God above all" },
  { date: "2026-12-29", slug: "walk-out-of-darkness", title: "Walk out of darkness" },
  { date: "2026-12-30", slug: "look-forward-to-jesus", title: "Look forward to Jesus" },
  { date: "2026-12-31", slug: "what-does-jesus-see-in-you", title: "Who does Jesus see in you?" },
  { date: "2027-01-01", slug: "leave-your-next-to-god", title: "Leave your next to God" },
  { date: "2027-01-02", slug: "dont-take-a-step-back", title: "Don’t take a step back" },
  { date: "2027-01-03", slug: "let-god-talk-to-you", title: "Let God talk to you" },
  { date: "2027-01-04", slug: "not-what-it-looks-like", title: "Not what it looks like" }
];
/* Today's letter: the latest one whose date has arrived (5 a.m. Accra time = 05:00 UTC). */
window.todaysLetter = function(){
  var today = new Date(Date.now() - 5*3600*1000).toISOString().slice(0,10), pick = null;
  (window.LETTERS||[]).forEach(function(l){ if(l.date <= today) pick = l; });
  return pick;
};

/* The coming city encounter, linked in every letter's footer. Change this one line for the next city.
   After the "until" date the link reads "City Encounters" and still opens the city page. */
window.NEXT_ENCOUNTER = { label: "Accra, 11 December", href: "/accra", until: "2026-12-11" };

/* The needs on the All letters page, in order. Each letter sits under the one need it speaks to most.
   A new letter is added under its need when its week is built; a new need is added here if none fits. */
window.NEEDS = [
  { name: "When you are afraid", slugs: ["leave-your-next-to-god", "overcome-your-fear", "who-is-sailing-your-boat", "is-your-heart-right-with-god"] },
  { name: "When life is hard", slugs: ["not-what-it-looks-like", "dont-take-a-step-back", "walk-out-of-darkness", "there-is-hope-for-you", "choose-the-bright-colour-of-praise", "the-person-god-created-you-to-be", "value-in-challenges", "remember-your-dream", "say-what-the-bible-says-about-you", "warfare-and-salvation"] },
  { name: "When God seems silent", slugs: ["nothing-happens-for-nothing", "keep-crying-out-in-faith", "wait-for-gods-time"] },
  { name: "When you can’t let go of the past", slugs: ["look-forward-to-jesus", "your-past-is-over", "plead-guilty-and-be-set-free"] },
  { name: "When someone has hurt you", slugs: ["relationships-approved-by-god", "let-go-of-offence", "do-your-words-build-others-up", "one-anothers-strength"] },
  { name: "When you feel far from God", slugs: ["let-god-talk-to-you", "love-god-above-all", "our-new-hope", "i-love-you-jesus", "courage-to-commit", "the-most-precious-gift", "visit-jesus-in-his-word", "can-last-minute-faith-save-you", "dont-use-jesus-name-as-a-spell", "let-your-words-be-few", "whole-counsel-or-bits-and-pieces"] },
  { name: "When you need a miracle", slugs: ["dont-stop-at-the-miracle", "the-best-place-you-can-ever-be", "your-testimony-is-a-weapon"] },
  { name: "On ordinary days", slugs: ["what-does-jesus-see-in-you", "his-mission-should-be-your-mission", "we-need-one-another", "by-gods-grace", "the-sermon-of-your-life", "put-your-faith-into-practice", "where-is-your-treasure"] }
];
