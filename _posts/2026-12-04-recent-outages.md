---
title: "Web Scale Authentication"
date: 2022-06-12
updated: 2023-01-19
tags: programming webscale it
description: "If you are not careful in your web design, a server can spend more time determining whether the user has access than performing the requested task."
---

![Microsoft 364 parody of Microsoft 365 logo](/images/Microsoft364.png){: .imgFloatRight}

For the week of Thanksgiving I generally prepare a special lecture for my Cybersecurity classes.
This year the students voted for a lecture regarding the recent outages.
Here is a summary:

* **November 12-13:** Microsoft Outlook failed taking with it Teams, Copilot and and other Microsoft 365 services.
* **November 13:** FAA grounded all domestic flights for four hours due to an air traffic control outage.
* **November 16:** Thousands of JPMorgan Chase customers were locked out of their online and mobile banking services.
* **November 16:** United Airlines crew members lost access to critical applications causing flights to be delayed 30 to 90 minutes.
* **November 17:** Many customer-facing Apple services were unavailable including iCloud, Apple Pay, the App Store, Apple Music and more.

In this same timeframe there were many other smaller or shorter outages.
Workday had an outage.
The US East region of Amazon Web Services had a partial outage.
Akamai had degraded service in Singapore and Japan.
The NSA reported a "temporary degradation" during scheduled maintenance of their internal NSANet.
Cloudflare reported localized network and service issues.

Some of these problems could be traced back to the bigger problems.
For example, Workday's problems were caused, in part, by the Microsoft outage.

## A Pattern to the Outages

![Microsoft 364 parody of Microsoft 365 logo](/images/NoEvidence.png){: .imgFloatLeft}

With so many US problems happening in such a short period of time, it was inevitable that people would speculate about cyberattack by foreign entities.
Notably, Ukraine successfully attacked the Kerch Strait Bridge in the middle of these other events.
Those speculating included my students and myself.
Having studied threats and knowing how frequently new vulnerabilities are found we considered it plausible that cyberattacks to be to blame.
Yet, in every case, spokespeople stated that there was no evidence that an outage was due to a malicious attack.

As I reviewed each of the five incidents, and the stated causes, I believed their explanations.
Or, at least, I found their explanations to be more likely than an undisclosed cyberattack.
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
At least in the case of security vulnerabilities, we have a statistic in the form of CVEs.
The rate of other quality problems such as bugs, performance problems and [poor user experience.](https://us.macmillan.com/books/9780374619336/enshittification/) is harder to graph.
Nevertheless, there is a general agreement that [software quality is poor and declining](https://saucelabs.com/resources/blog/software-is-everywhere).

So, we have been accumulating tech debt for quite a while.
Presumably, software developers and the companies that employ them expected to pay that debt off over time.
But then something happened in 2026, AI became good enough to discover software vulnerabilities without access to source code.
As of this writing, CVEs published in 2026 is [expected to exceed 125,000](https://cve.icu/) -- more than 2 1/2 times the already high count in 2025.
It's like AI called the loan.
The entire tech debt is due now.

## Difficult Decisions

Imagine you are a CTO.
AI has just identified 25 serious vulnerabilities in your software.
Do you urgently push updates with less caution and testing than usual?
Or do you wait and hope adversaries do not exploit them before your more cautious process completes?
I think that's exactly the kind of decision many facing technology managers these days.

Other authors agree:
*
*




