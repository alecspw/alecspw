Hi, I'm alecs, from Italy. I make software as small as I can get it, then I try to break it before somebody else does. Everything on this receipt is free, and most of it is open source. It prints again every day, and you can tap a line to open it.

<p><a href="https://github.com/alecspw?tab=repositories"><picture><source media="(max-width: 600px)" srcset="art/phone-receipt-top.svg"><img src="art/receipt-top.svg" alt="ALECS. Small, fast software that trusts no input." width="100%" align="top"></picture></a><a href="https://ringd.me"><picture><source media="(max-width: 600px)" srcset="art/phone-receipt-ringd.svg"><img src="art/receipt-ringd.svg" alt="1. ringd: 56 bytes per player" width="100%" align="top"></picture></a><a href="https://rideinstead.eu"><picture><source media="(max-width: 600px)" srcset="art/phone-receipt-rideinstead.svg"><img src="art/receipt-rideinstead.svg" alt="2. RideInstead: 668 KB" width="100%" align="top"></picture></a><a href="https://github.com/alecspw/imou-sd-jailbreak"><picture><source media="(max-width: 600px)" srcset="art/phone-receipt-imou.svg"><img src="art/receipt-imou.svg" alt="Imou camera: runs from RAM only" width="100%" align="top"></picture></a><a href="https://github.com/alecspw/tc100-security-fixes"><picture><source media="(max-width: 600px)" srcset="art/phone-receipt-tc100.svg"><img src="art/receipt-tc100.svg" alt="4. TC100 fixes: 12 patches" width="100%" align="top"></picture></a><a href="https://github.com/alecspw/ModernGym"><picture><source media="(max-width: 600px)" srcset="art/phone-receipt-moderngym.svg"><img src="art/receipt-moderngym.svg" alt="5. ModernGym: no telemetry" width="100%" align="top"></picture></a><a href="https://github.com/alecspw/morsel"><picture><source media="(max-width: 600px)" srcset="art/phone-receipt-morsel.svg"><img src="art/receipt-morsel.svg" alt="6. Morsel: all free" width="100%" align="top"></picture></a><a href="https://github.com/alecspw/alecspw/blob/main/print.py"><picture><source media="(max-width: 600px)" srcset="art/phone-receipt-printer.svg"><img src="art/receipt-printer.svg" alt="Total $0.00. A dot-matrix printer, printing this receipt." width="100%" align="top"></picture></a></p>

<a href="https://github.com/search?q=author%3Aalecspw+is%3Apr&type=pullrequests"><picture><source media="(max-width: 600px)" srcset="art/phone-stats.svg"><img src="art/stats.svg" alt="My public GitHub activity: contributions per day over the last six weeks, and pull requests" width="100%" align="top"></picture></a>

## [ringd](https://ringd.me)

<a href="https://ringd.me"><picture><source media="(max-width: 600px)" srcset="art/phone-ringd.svg"><img src="art/ringd.svg" alt="One ringd player used to take 256 bytes. Now it takes 56 and fits in one 64-byte cache line." width="100%" align="top"></picture></a>

Wordle, but for prices. Every day a receipt prints five real things and what they cost together, and you work out the price of each one. The printer at the top of this page is the one from the game.

The server is written in Odin and uses nothing outside Odin's standard library. A player used to take up 256 bytes of memory. I got that down to 56, and if I ever add one byte too many, it refuses to compile. The bounds checks stay on in release builds too.

No accounts, no ads, no trackers. The code is private for now, but [today's bill](https://ringd.me) is waiting.

## [RideInstead](https://rideinstead.eu)

<a href="https://rideinstead.eu"><picture><source media="(max-width: 600px)" srcset="art/phone-ride.svg"><img src="art/ride.svg" alt="A plane flies past, then a train pulls in. See the train before you book the flight." width="100%" align="top"></picture></a>

Look up a flight in Europe, and if there's a decent train between the same two cities, this browser extension tells you. You see how long it takes and roughly how much CO₂ you'd save. Then you book it, or close the popup and fly anyway.

It knows 2,640 routes between 280 cities and still fits in 668 KB. Your search is read on your own device and stays there.

[Get it for Chrome or Firefox](https://rideinstead.eu)

## [imou-sd-jailbreak](https://github.com/alecspw/imou-sd-jailbreak)

<a href="https://github.com/alecspw/imou-sd-jailbreak"><picture><source media="(max-width: 600px)" srcset="art/phone-camera.svg"><img src="art/camera.svg" alt="Everything loads from the card into RAM. Flash gets 0 bytes, and without the card the camera is stock again." width="100%" align="top"></picture></a>

This camera only wants to run programs signed by its maker. Mine runs whatever I put on the SD card.

The trick ends in 16 ARM instructions, written by hand. They look before they touch anything: if the kernel isn't exactly the one they expect, they do nothing. Nothing is ever written to the camera itself, so if you change your mind, you pull the card out and restart it.

## [tc100-security-fixes](https://github.com/alecspw/tc100-security-fixes)

<a href="https://github.com/alecspw/tc100-security-fixes"><picture><source media="(max-width: 600px)" srcset="art/phone-tc100.svg"><img src="art/tc100.svg" alt="Twelve holes in the TC100 camera hack, closed one by one. Three of them were critical." width="100%" align="top"></picture></a>

People install this camera hack to get control of their own camera. But a web page could end up running commands on it as root. I found twelve problems like that, some worse than others, and wrote a patch for each.

## Things I'd rather host myself

**[ModernGym](https://github.com/alecspw/ModernGym)** remembers what you lifted and plans what comes next. It works offline, which helps when the gym is in a basement. It's built on [openGym](https://github.com/DuarteSantos8/openGym) by Duarte Santos.

**[Morsel](https://github.com/alecspw/morsel)** does food, fasting and weight. There's no premium plan, because I don't want one either.

<p align="center">
  <img src="https://raw.githubusercontent.com/alecspw/ModernGym/HEAD/assets/screenshots/home-dark.png" alt="ModernGym home screen" width="24%">
  <img src="https://raw.githubusercontent.com/alecspw/ModernGym/HEAD/assets/screenshots/stats-dark.png" alt="ModernGym statistics" width="24%">
  <img src="https://raw.githubusercontent.com/alecspw/morsel/HEAD/docs/screenshots/02-diary.png" alt="Morsel food diary" width="24%">
  <img src="https://raw.githubusercontent.com/alecspw/morsel/HEAD/docs/screenshots/03-fasting.png" alt="Morsel fasting timer" width="24%">
</p>

<picture><source media="(max-width: 600px)" srcset="art/phone-end.svg"><img src="art/end.svg" alt="Thank you. No refunds, it was all free." width="100%" align="top"></picture>
