# Shorts upload kit

Channel: **Facts That Sound Fake** (@azzadazza3469, called "FUN FACTS" in the headings below). See `CHANNEL_NOTES.md` for
channel settings, playlists and what is scheduled. FPV videos #09/#10 are retired.

Three vertical Shorts (1080x1920, 27–36 s) in `videos/`, with a spoken voiceover and original background music.
`make_shorts.py` rebuilds them; every number is computed in the script (credit-card loop checked
against the closed-form payoff formula).

Voice: Kokoro text-to-speech (Apache-2.0 licence, free for commercial use, runs offline), voice `af_heart`.
To rebuild: `pip install kokoro-onnx==0.4.9 soundfile pillow numpy`, download `kokoro-v1.0.onnx` and
`voices-v1.0.bin` from github.com/thewh1teagle/kokoro-onnx releases (model-files-v1.0) into `model/`,
then `python make_shorts.py`. Other voices: `VOICE=am_michael python make_shorts.py`; music only: `VOICE=none`.

Note: links in a Short's description are **not clickable** for most viewers. So put the links in your
channel profile (step 2) and say "link in my profile" in the description. Copy-paste below.

## One-time setup (about 10 minutes, only you can do this)
1. On your phone, open the YouTube app → tap your picture → **Create a channel**. Suggested name: **Money Math Daily**.
2. Go to **YouTube Studio → Customization → Basic info → Links** and add:
   - `Free money calculators` → https://userland121-hub.github.io/money-lab/tools/
   - `Debt payoff planner` → https://payhip.com/b/12pcv
   - `Budget + savings + debt bundle` → https://payhip.com/b/wJY79
3. Channel description (paste):
   > Short money math with real numbers. Debt, saving and everyday costs, worked out for you.
   > Free calculators and planners: link above.

## Each video
Upload on your phone (YouTube app → **+** → **Upload a video**) or at studio.youtube.com.
Choose **Not made for kids**. Under "Altered or synthetic content" choose **No**: that question is about realistic fake people, places or events.
These are charts with a computer narrator that doesn't imitate any real person.
Set them to publish on different days (one every 1–2 days) with **Schedule**.

### 1. `01-credit-card-minimum.mp4`
**Title:** Paying the minimum on $5,000 takes 19 years 😳 #shorts
**Description:**
```
$5,000 on a credit card at 24% interest:
• Minimum payments only: 19.5 years, $8,887 in interest
• Keep paying $150 a month: 4.7 years, $3,322 in interest
• Pay $250 a month: 2.2 years, $1,449 in interest

Assumes the minimum is interest + 1% of the balance (at least $25) and no new spending.
Your card's formula may differ, so check your statement.

Free payoff calculator + debt planner: link in my profile.
#creditcard #debtfree #personalfinance #moneytips
```

### 2. `02-five-dollars-a-day.mp4`
**Title:** What $5 a day turns into 💰 #shorts
**Description:**
```
Saving $5 a day ($152/month), invested at 7% a year:
• 10 years: $26,323 (you put in $18,250)
• 20 years: $79,224 (you put in $36,500)
• 30 years: $185,537 (you put in $54,750)
• 40 years: $399,190 (you put in $73,000)

7% is an example, not a promise. Investments can go down as well as up. Not financial advice.

Free compound interest calculator: link in my profile.
#saving #investing #compoundinterest #personalfinance
```

### 3. `03-twenty-dollar-subscription.mp4`
**Title:** Your $20 subscription isn't $20 #shorts
**Description:**
```
A $20/month subscription:
• 10 years: $2,400 paid (invested instead at 7%: $3,462)
• 20 years: $4,800 paid (invested: $10,419)
• 30 years: $7,200 paid (invested: $24,399)
3 forgotten subscriptions ($60/month) invested for 30 years: $73,198

7% is an example, not a promise. Not financial advice.

Free budget calculator + budget planner: link in my profile.
#budgeting #subscriptions #moneytips #personalfinance
```

### 4. `04-news-fed-rate-hike.mp4` (news: post this one FIRST, news goes stale fast)
**Title:** The Fed just raised rates again. Here's what it costs you #shorts
**Description:**
```
On Dec 9, 2026 the Federal Reserve raised its key rate by 0.25% to 4.00–4.25%, its 2nd hike this year.
Officials expect two more hikes in 2027.

What it means for you:
• Most credit cards have variable rates that follow the Fed: +$2.50 a year per $1,000 you owe, per hike
• $5,000 balance, 2 hikes done + 2 expected: about $50 a year more than last summer
• Savings accounts usually pay more after a hike, so check your rate

Sources: Federal Reserve, Bloomberg, Al Jazeera. Not financial advice.
Free debt payoff calculator: link in my profile.
#federalreserve #interestrates #creditcard #moneynews
```

### 5. `05-story-janitor-millionaire.mp4` (true story)
**Title:** The janitor who secretly had $8 million #shorts
**Description:**
```
Ronald Read pumped gas for about 25 years and was a janitor at J.C. Penney for 17 more.
When he died in 2014 at 92, his estate was worth almost $8 million, mostly in stocks he bought and held for decades.
He left $4.8 million to Brattleboro Memorial Hospital and $1.2 million to Brooks Memorial Library in Vermont.

Sources: NBC News, CNBC, Boston Globe, Time.
See what small amounts grow into: free calculator, link in my profile.
#truestory #investing #money #inspiration
```

### 6. `06-facts-sound-fake.mp4` (facts)
**Title:** 4 facts that sound fake (but it's just math) #shorts
**Description:**
```
1. Fold a 0.1 mm sheet of paper 42 times: 439,805 km thick, past the Moon (384,400 km away on average)
2. 1 million seconds = 11.6 days. 1 billion seconds = 31.7 years
3. 23 people in a room: 50.7% chance two share a birthday
4. There are about 8 × 10^67 ways to order a deck of 52 cards, more than the atoms on Earth

Which one broke your brain?
#facts #math #mindblown #didyouknow
```

### 7. `07-facts-animated.mp4` (animated version of #6: upload this one instead of #6)
Same title and description as #6. Built with `motion.py` (moving background, pop-in text, word-by-word captions,
progress bar, whooshes) via `facts_animated.py`.

### 8. `08-facts-host.mp4` (same facts video with the cartoon host "Max", male voice)
Same title and description as #6. Pick ONE of #6 / #7 / #8 to upload (or post #7 and #8 a week apart to compare).
Built with `python facts_animated.py --host`; the host is drawn in `host.py` (original character, lip-synced to the voice).

## FPV drone channel samples (male voice "am_michael"; Max hosts #10)
Best on a separate channel (e.g. "FPV in 30 Seconds"), not the money channel: YouTube shows a channel's videos to
people who liked its other videos, so mixing topics hurts both.

### 9. `09-fpv-controls.mp4`
**Title:** How FPV drone controls work (in 30 seconds) #shorts
**Description:**
```
Mode 2 controller (the most common layout):
• Left stick up/down: throttle (more lift)
• Left stick sideways: yaw (spin flat)
• Right stick forward/back: pitch (tip and fly forward/back)
• Right stick sideways: roll (tilt left/right)
Most FPV pilots fly acro mode: no auto-level, the drone holds the angle you leave it at. Learn in a simulator first.
#fpv #fpvdrone #drone #dronetips
```

### 10. `10-fpv-5-tips.mp4`
**Title:** 5 FPV tips before your first flight #shorts
**Description:**
```
1. Learn in a simulator: crashes cost $0
2. Props off when working on your drone indoors
3. Store LiPo batteries at storage charge (~3.8 V per cell) and never charge unattended
4. US: every recreational pilot takes the free FAA TRUST test; drones over 250 g must be registered
5. Flying with goggles? A visual observer must keep the drone in sight with their own eyes

US rules for recreational flying. Check faa.gov before you fly.
#fpv #fpvdrone #dronetips #beginner
```

### [FUN FACTS] 11. `11-space-facts.mp4`
**Title:** 4 space facts that sound fake 🤯 #shorts
**Description:**
```
1. Venus spins so slowly that one spin (243 Earth days) takes longer than one trip around the Sun (225 days)
2. Saturn is less dense than water (0.69 g/cm³), so in a big enough bathtub it would float
3. Sunlight takes about 8 minutes 19 seconds to reach Earth: you always see the Sun as it was 8 minutes ago
4. About 1.3 million Earths could fit inside the Sun

Figures: NASA planetary fact sheets.
Which one broke your brain? New fact every day.
#space #facts #science #didyouknow
```

### [FUN FACTS] 12. `12-animal-facts.mp4` (v2: reordered, replaces the first #12)
**Title:** Why do wombats poop CUBES? 🤯 #shorts
**Description:**
```
Their gut walls are stiffer in some spots and stretchier in others, which squeezes the poop into corners (Georgia Tech study, 2021).

1. Wombats poop cubes
2. Sea otters sometimes hold paws while they nap so they don't drift apart (more often they wrap themselves in kelp)
3. Flamingos are born grey and turn pink from the shrimp and algae they eat
4. An octopus has three hearts and blue blood (its blood uses copper, not iron)

Sources: National Geographic, PBS, Smithsonian, Live Science.
Which one broke your brain? New fact every day.
#animals #facts #nature #didyouknow
```

### [FUN FACTS] 13. `13-lyrebird.mp4`
**Title:** This bird can copy a CHAINSAW 🤯 #shorts
**Description:**
```
The superb lyrebird from Australia is one of the best copycats on Earth.
- Lyrebirds have copied chainsaws, but the known chainsaw birds lived in zoos. Wild ones mostly copy other birds.
- They also copy car engines and barking dogs
- Up to 80% of the song is copied sounds
- To show off, the male dances on a dirt mound and flips his tail over his head

Sources: Australian Museum, The Conversation ("Lyrebirds mimicking chainsaws: fact or lie?"), Cornell Lab of Ornithology.
Which bird should I do next? New fact every day.
#birds #animals #facts #australia
```

### [FUN FACTS] 14. `14-animal-defences.mp4`
**Title:** This beetle makes toads PUKE 🤯 4 animal defences #shorts
**Playlist:** Animal Facts That Sound Fake
**Description:**
```
1. Bombardier beetles spray hot chemicals inside a toad's stomach, and the toad often throws them back up, alive (Kobe University study, 2018)
2. Horned lizards squirt blood from their eyes to scare off coyotes and dogs
3. A hagfish can fill a shark's gills with slime in under a second
4. Sea cucumbers shoot out parts of their guts to escape, then grow them back

Sources: National Geographic, Smithsonian, National Park Service, PBS NOVA.
Which one would you pick? New fact every day.
#animals #facts #nature #didyouknow
```

### [FUN FACTS] 15. `15-math-a.mp4`
**Title:** 4 facts that sound fake (but it's just math) Part 2 #shorts
**Playlist:** Math Facts That Sound Fake
**Description:**
```
1. 111,111,111 × 111,111,111 = 12,345,678,987,654,321
2. 10! seconds (10×9×8×...×1 = 3,628,800 s) is exactly 6 weeks (6 × 7 × 86,400)
3. 1 trillion seconds ≈ 31,700 years (1,000,000,000,000 ÷ 31,557,600 seconds in a year)
4. 1 cent doubled every day: day 10 = $5.12, day 20 = $5,242.88, day 30 = $5,368,709.12 (assumes day 1 = 1 cent)

Every number recalculated.
Which one broke your brain?
#math #facts #didyouknow #shorts
```

### [FUN FACTS] 16. `16-math-b.mp4`
**Title:** 4 number facts that sound fake (but it's just math) #shorts
**Playlist:** Math Facts That Sound Fake
**Description:**
```
1. 142857 × 2, 3, 4, 5 or 6 gives the same digits in the same order, just rotated. × 7 = 999,999
2. 0.999... repeating = exactly 1 (1/3 = 0.333..., and 3 × 1/3 = 1)
3. A googol (1 followed by 100 zeros) is bigger than the number of atoms in the observable universe (about 10^80)
4. Monty Hall: 3 doors, 1 car. If the host knows where the car is and always opens a goat door, switching wins 2 times out of 3

Every number recalculated.
Which one broke your brain?
#math #facts #didyouknow #shorts
```

### [FUN FACTS] 17. `17-math-c.mp4`
**Title:** 4 size facts that sound fake (but it's just math) #shorts
**Playlist:** Math Facts That Sound Fake
**Description:**
```
1. About 30 Earths fit in the gap between Earth and the Moon (384,400 km ÷ 12,742 km = 30.2)
2. A billion $1 bills stacked up would be about 109 km tall (0.0043 inches each), past the 100 km line where space is usually said to begin
3. Add 1 metre to a rope around Earth's equator and it sits about 16 cm off the ground all the way round (1 ÷ 2π = 0.159 m)
4. Doubling rice on a chessboard (1, 2, 4, 8...) totals 2^64 − 1 = 18,446,744,073,709,551,615 grains: about 18.4 quintillion

Sources: NASA planetary fact sheets, US Bureau of Engraving and Printing. Maths recalculated.
Which one broke your brain?
#math #facts #space #shorts
```

### [FUN FACTS] 18. `18-animal-test.mp4`
**Title:** 4 animal facts that sound fake (but they're real) #shorts
**Playlist:** Animal Facts That Sound Fake
**Description:**
```
1. Koala fingerprints are almost impossible to tell apart from human ones under a microscope (University of Adelaide, 1996)
2. Tardigrades survived the vacuum of space on the European Space Agency's FOTON-M3 mission in 2007
3. A peacock mantis shrimp's club hits about 23 metres per second (over 80 km/h) (Nature, 2004)
4. Greenland sharks live for centuries. The largest studied was about 390 years old (range 272-512). Even at 272 years, it was born before the USA existed (Science, 2016)

Sources: PBS NOVA, Live Science, ESA, National Geographic, UC Berkeley, Science.
Which one broke your brain?
#animals #facts #nature #shorts
```

### [FUN FACTS] 19. `19-space-survive.mp4` ("would you survive" format test)
**Title:** Would you survive in space without a suit? (second by second) #shorts
**Playlist:** Space Facts That Sound Fake
**Description:**
```
Second 1: you don't explode. Your skin holds you together, and your blood doesn't boil inside you.
Second 5: moisture on your tongue starts to bubble and boil, without getting hot.
Around second 15: no oxygen reaches your brain, and you black out (sources say 10-15 seconds).
Second 90: people and animals pulled back in within about 90 seconds have usually recovered.

Timings are approximate and vary between sources.
Sources: Live Science, Space.com, NPR, IFLScience, NASA experts quoted by Nature World News.
How long do you think you'd last?
#space #facts #science #shorts
```

### [FUN FACTS] 20. `20-space-story.mp4` (longer story version, ~72 s)
**Title:** What happens if you go to space WITHOUT a suit? (second by second) #shorts
**Playlist:** Space Facts That Sound Fake
**Description:**
```
Second 1: you don't explode. Your skin is tough enough to hold you together.
Rule 1: breathe out. Holding your breath could tear your lungs as the air inside expands.
Second 5: the spit on your tongue boils, but it isn't hot. With almost no air pressure, water boils at body temperature.
You can't be heard screaming: sound needs air.
You don't freeze quickly: with no air around you, heat leaves your body slowly.
Your body swells as water under your skin turns to vapour.
Around second 15: no oxygen reaches your brain and you black out (sources say 10-15 seconds).
Pulled back in within about 90 seconds, you'd most likely recover. In tests, dogs survived up to 90 seconds; 2 minutes or more was often deadly.

Timings are approximate and vary between sources.
Sources: Scientific American, Space.com, Live Science, NPR, Aerospaceweb.
How long would you last?
#space #facts #science #shorts
```

### [FUN FACTS] 21. `21-math-d.mp4`
**Title:** Pizza, light and a puzzle cube: 4 facts that sound fake (but it's just math) #shorts
**Playlist:** Math Facts That Sound Fake
**Description:**
```
1. One 18-inch pizza has more pizza than two 12-inch pizzas: π × 9² = 254 sq in vs 2 × π × 6² = 226 sq in
2. 12,345,679 (no 8) × 9 = 111,111,111 (and × 81 = 999,999,999)
3. Light could go around the Earth about 7.5 times in one second (299,792 km/s ÷ 40,075 km)
4. A Rubik's Cube can be mixed up 43,252,003,274,489,856,000 ways (8! × 3^7 × 12! × 2^11 ÷ 2). Only one is solved.

Assumptions: round pizzas of the same thickness; speed of light in a vacuum, skimming the equator; a standard 3x3 cube.
Every number recalculated.
Which one broke your brain?
#math #facts #didyouknow #shorts
```

### [FUN FACTS] 22. `22-math-e.mp4`
**Title:** Lottery, luck and infinity: 4 facts that sound fake (but it's just math) #shorts
**Playlist:** Math Facts That Sound Fake
**Description:**
```
1. Powerball jackpot odds are 1 in 292,201,338 (5 numbers from 69, then 1 from 26). One ticket a week, you'd expect a jackpot about once every 5.6 million years.
2. A one-in-a-million chance happens to about 8,200 people on Earth (8.2 billion ÷ 1,000,000)
3. There are exactly as many even numbers as whole numbers: pair every number n with 2n and nothing is left over
4. $100 at 10% a year for 50 years grows to $11,739 (100 × 1.1^50). Without compounding: $600.

Assumptions: current Powerball rules; world population about 8.2 billion (UN estimate); 10% is an example, not advice.
Every number recalculated.
Which one broke your brain?
#math #facts #didyouknow #shorts
```

## After a week
Write down each video's views and "swiped away vs. viewed" percentage (Studio → Analytics) in
`tracking/`. Make more of whichever topic did best.
