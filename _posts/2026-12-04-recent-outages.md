---
title: "Recent Systems Failures, Microsoft, FAA, Airlines, Banks, and Apple"
date: 2026-12-04
tags: cybersecurity outages
description: "There is a pattern to recent systems outages and it does have to do with cybersecurity."
---

![Microsoft 364 parody of the Microsoft 365 logo](/images/Microsoft364.png){: .imgFloatRight}

For the week of Thanksgiving I generally prepare a special lecture for my Cybersecurity classes.
This year the students voted for a lecture regarding the recent outages.
Here is a summary:

* **November 12-13:** Microsoft Outlook failed taking with it Teams, Copilot and and other Microsoft 365 services.
* **November 13:** FAA grounded all domestic flights for four hours due to an air traffic control outage.
* **November 16:** Thousands of JPMorgan Chase customers were locked out of their online and mobile banking services.
* **November 16:** United Airlines crew members lost access to critical applications causing flights to be delayed 30 to 90 minutes.
* **November 17:** Many customer-facing Apple services were unavailable including iCloud, Apple Pay, the App Store, Apple Music and more.

In this same timeframe there were many other smaller or shorter events.
Workday went down for certain customers.
The US East region of Amazon Web Services had a partial outage.
Akamai had degraded service in Singapore and Japan.
The NSA reported a "temporary degradation" during scheduled maintenance of their internal NSANet.
Cloudflare reported localized network and service issues.

Some of these problems could be traced back to the bigger problems.
For example, Workday's problems were caused, in part, by the Microsoft outage.
Furthermore, there were fake and exaggerated reports of things like widespread failure of 911 systems (there were two localized incidents) and a deepfake video of President Trump warning of widespread power outages to come.

## A Pattern to the Outages

![Picture of a T-Shirt with the text: We found no evidence that the outage was due to a cyberattack.](/images/NoEvidence.png){: .imgFloatLeft}

With so many US problems happening in such a short period of time, it was inevitable that people would speculate about cyberattack by foreign entities.
Notably, Ukraine successfully attacked the Kerch Strait Bridge in the middle of these other events.
Those speculating about intentional attacks included my students and myself.
Having studied threats and knowing how frequently new vulnerabilities are found we considered it plausible that cyberattacks to be to blame.
Yet, in every case, spokespeople stated that there was no evidence that an outage was due to a malicious attack.
In a hearing on worldwide threats, Jay Clayton, Director of National Intelligence, told the House Homeland Security Committee, "These are separate service outages associated with maintenance and technical changes. They are not a coordinated or state-sponsored attack." [[ref]](https://www.politico.com/news/2026/11/18/worldwide-threats-outages-clayton-mullin-01174062)

As I reviewed each of the five incidents, and the stated causes, I believed the explanations.
Or, at least, I found their explanations to be more likely than undisclosed cyberattacks.
At the bottom of this post, I am including summaries of the causes and explanations that I presented to the class.
There is a pattern to them.
In each case the organization was deploying updates to software and/or systems.
And while cyberattacks were not directly responsible, I believe that these updates were deployed with less caution than usual due to the *threat* of a cyberattack.
It's not an original thought; many others share that same opinion.

## Tech Debt

[Technical Debt](https://martinfowler.com/bliki/TechnicalDebt.html) is an accumulation of problems in software design and implementation that makes systems more difficult to maintain and less reliable.
It comes from taking shortcuts in the interest of driving new features or getting to market quickly.
The phenomenon is described as a *debt* because, eventually, teams have to slow down and clean up the mess or the accumulation of problems will become a crisis.

In the most recent decade, tech debt has accumulated at an alarming rate.
The number of Common Vulnerabilities and Exposures [(CVEs)]() identified per year has been growing rapidly with [48,150](https://cve.icu/) published in 2025.
That's a tenfold increase over the 4,150 published in 2011.
In the case of security vulnerabilities, we have a statistic in the form of CVEs.
The rate of other quality problems such as bugs, performance problems and [poor user experience.](https://us.macmillan.com/books/9780374619336/enshittification/) is harder to graph.
Nevertheless, there is a general agreement that [software quality is poor and declining](https://saucelabs.com/resources/blog/software-is-everywhere).

So, we have been accumulating tech debt for quite a while.
Presumably, software developers and the companies that employ them expected to pay that debt off over time.
But then something happened in 2026; AI became good enough to discover software vulnerabilities without access to source code.
As of this writing, CVEs published in 2026 is [expected to exceed 125,000](https://cve.icu/) -- more than 2 1/2 times the already high count from 2025.
It's like AI called the loan.
The entire tech debt became due immediately.

## Difficult Decisions

Imagine you are a CTO.
AI has just identified 25 serious vulnerabilities in your software.
Do you urgently push updates with less caution and testing than usual, or do you wait and hope adversaries do not exploit them before your more cautious process completes?
Neither is a safe, comfortable choice.
I think that's exactly the kind of decision facing numerous technology executives these days.
I can easily imagine myself choosing the urgent release if the vulnerabilities were serious enough.
Very likely, many CTOs made that choice and successfully deployed urgent updates.
These five just happen to be the failures.

Many writers have come to the same conclusions about this cluster of outages:
Here are a few samples:

* Reuters: AJ Vicens and Nupur Anad: ["Surge in software patches likely behind recent tech outages; bank regulators on alert"](https://www.investing.com/news/stock-market-news/patching-in-the-ai-age-may-underlie-some-of-the-major-tech-outages-experts-say-5036726)
* Forbes: Craig S. Smith: ["Rush to Fix AI-Discovered Software Flaws Could Cause More Outages, Report Warns"](https://tech.yahoo.com/cybersecurity/articles/ai-finding-flaws-faster-companies-002356442.html)
* SC Media: Jack Cherkas: [Black October and November's outages show why businesses must rethink downtime.](https://www.scworld.com/perspective/black-october-and-novembers-outages-show-why-businesses-must-rethink-downtime)
* Wired Magazine: Lily Hay Newman and Matt Burgess, [The Outages are Just Getting Started](https://www.wired.com/story/brace-yourself-for-years-of-outage-chaos/)

## What to Expect

It will be a tumultuous time while tech companies pay off their tech debt.
They may delay or cancel new features in favor of stability and security.
That would be an acceptable trade-off in my opinion.
Coming out of this we can hope for a greater emphasis on software security and reliability.

## --- Appendix: Summary of Outages and Stated Causes ---

I prepared these short summaries of the outages for my class.
Naturally, I got some AI help on the research but these are mostly my own words.
The common thread in all cases where I have sufficient information is the deployment of software or hardware updates.
In the case of United, they have not disclosed sufficient information to determine whether an update was involved.

### November 12-13: Microsoft Outlook and Microsoft 365

Between November 12 and November 13, Microsoft Outlook Online and many related Microsoft 365 services were impaired or unavailable.
Thousands of users lost access to their mail, to Microsoft Teams and more.
The only reported injuries were [15 people who were treated for Chlorine poisoning after an email alert from a swimming pool monitoring system was not delivered.](https://www.techspot.com/news/114573-microsoft-365-outage-led-chlorine-gas-leak-german.html)

A latent bug was included in a July update to their *gateway servers*.
The gateway servers are front-line servers that accept requests over the internet and route authorized traffic to internal servers that do the work.
The bug was not detected during testing or during the first four months of operation.
Under "certain load conditions," CPU and memory would be exhausted and a gateway would stop working or be very slow.
Not stated by Microsoft, but supported by the balance of their description, we can assume that those "certain load conditions" were when traffic rose above some threshold.

A routing problem caused Microsoft Teams to fail over from its standard gateway to one shared with Exchange Online (also known as Outlook).
The load increase on the Exchange gateway server cluster provoked the bug and many servers failed.
As servers failed, the load balancing system shifted traffic to working servers which subsequently failed.
The cascade continued until, at one point, 80% of servers were offline.
Recovery was difficult because each time a server was brought online, traffic routed to that server would provoke the bug and it would go down again.

### November 13: FAA Air Traffic Control

The FAA dedicated telecommunications network carries voice, radar, and other air traffic control data.
The FAA has stated that a fault in a fiber line caused the network to be flooded with about 1000 connection attempts every 4-5 seconds an that affected 17 of 22 air traffic control centers.
Out of concern for their ability to direct air traffic, the FAA grounded all domestic commercial flights for four hours.
More than 20,000 flights were cancelled.

At the time of the outage, L3Harris, a contractor for the FAA was installing a new router on a copper-to fiber link in El Dorado, Arkansas.
They had recently installed a similar router at a radar site in Amarillo, Texas.
L3Harris blocked communication from the two sites and the network stabilized.
Subsequently, the FAA "disabled the function associated with teh originating routers" across those two sites and 60 similar routers.

### November 16: JPMorgan Chase

Thousands of JPMorgan Chase customers found that their online and mobile banking services were unavailable or very slow.
Customers of other banks were affected if a transaction involved Chase.
This included Zelle, US Bank, and others.

Chase stated that "A software bug in an on-premise hardware system" resulted in transaction delays.
They wrote on X that accounts and funds were never at risk and that they were "working diligently" to resolve the problem by the end of the day.
Chase has not released nor promised to release a root cause analysis.

### November 16: United Airlines
Crew members lost access to applications including flight planning, weather briefing, and crew management.
Crucially, pilots reported that they could not get aircraft weight figures needed for takeoff calculations.
Conflicting reports indicate that the outage lasted 30 or 90 minutes.
Regardless, for at least 30 minutes, no United flights could take off.

United called it a "technology issue" but did not identify the failed system nor publish a root cause.
In other research, I learned that outages of this sort occur as frequently at 10 times a year if you include all domestic airlines.
This incident drew more attention due to its proximity to other outages.

### November 17: Apple

Between 8:45am and 3:00pm Pacific Time many Apple customer-facing services were unavailable.
Affected services included Apple iCloud, Apple Pay, the App Store, Apple Music, AppleCare, and web apps.

Apple stated that an "internal update" caused the outage but did not offer further details.
A common thread among all of these is Apple's shared authentication service, however, no public statement confirms that as the system that failed.
