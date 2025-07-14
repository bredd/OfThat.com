---
title: "Quality Assessment Part 6: Achievement Levels and Standard Setting"
date: 2018-10-05 13:00
labels: education; edtech; assessment
---
<img style="float: right; margin: 5;" src="images/Mountains.jpg" alt="Two mountains, one with a flag on top." width="250" />

*This is part 6 of a series on building high-quality assessments.*

* *Part 1: [Quality Factors](https://www.ofthat.com/2018/08/quality-assessment-part-1-quality.html)*
* *Part 2: [Standards and Content Specifications](https://www.ofthat.com/2018/08/quality-assessment-part-2-standards-and.html)*
* *Part 3: [Items and Item Specifications](https://www.ofthat.com/2018/08/quality-assessment-part-3-items-and.html)*
* *Part 4: [Item Response Theory, Field Testing, and Metadata](https://www.ofthat.com/2018/09/quality-assessment-part-4-item-response.html)*
* *Part 5: [Blueprints and Computerized-Adaptive Testing](https://www.ofthat.com/2018/09/quality-assessment-part-5-blueprints.html)*

If you have a child in U.S. public school, chances are that they took a state achievement test this past spring and sometime this summer you received a report on how they performed on that test. That report probably looks something like [this sample of a California Student Score Report](http://testscoreguide.org/ca/sample/). It shows that "Matthew" achieved a score of 2503 in English Language Arts/Literacy and 2530 in Mathematics. Both scores are described as "Standard Met (Level 3)". Notably, in prior years Matthew was in the "Standard Nearly Met" category so his performance has improved.

The [California School Dashboard](https://www.caschooldashboard.org) offers reports of school performance according to multiple factors. For example, the [Detailed Report for Castle View Elementary](https://www.caschooldashboard.org/#/Details/33672156032569/3/DetailedReport) includes a graph of "Assessment Performance Results: Distance from Level 3".

<img style="margin: 5;" src="images/LakeMatthews.jpg" alt="Line graph showing performance of Lake Matthews Elementary on the English and Math tests for 2015, 2016, and 2017. In all three years, they score between 14 and 21 points above proficiency in math and between 22 and 40 points above proficiency in English." width="450" />

To prepare this graph, they take the average difference between students' scale scores and the Level 3 standard for proficiency in the grade in which they were tested. For each grade and subject, California and Smarter Balanced use four *achievement levels*, each assigned to a range of scores. Here are the achievement levels for 5th grade Math ([see this page](http://www.smarterbalanced.org/assessments/scores/) for all ranges).

<table style="font-size: 0.80em;"><tr><th>Level</th><th>Range</th><th>Descriptor</th></tr><tr><td>Level 1</td><td>Less than 2455</td><td>Standard Not Met</td></tr><tr><td>Level 2</td><td>2455 to 2527</td><td>Standard Nearly Met</td></tr><tr><td>Level 3</td><td>2528 to 2578</td><td>Standard Met</td></tr><tr><td>Level 4</td><td>Greater than 2578</td><td>Standard Exceeded</td></tr></table>

So, for Matthew and his fellow 5th graders, the Math standard for proficiency, or "Level 3" score, is 2528. Students at Lake Matthews Elementary, on average, exceeded the Math standard by 14.4 points on the 2017 tests.

Clearly, there are serious consequences associated with the assignment of scores to achievement levels. A difference of 10-20 points can make the difference between a school, or student, meeting or failing to meet the standard. Changes in proficiency rates can affect allocation of federal [Title 1](https://www2.ed.gov/policy/elsec/leg/esea02/pg1.html) funds, the careers of school staff, and even the [value of homes](https://www.sfgate.com/education/article/BAY-AREA-NEW-MEANING-TO-API-SCORES-HOME-2567517.php) in local neighborhoods.

More importantly to me, achievement levels must be carefully set if they are to provide reliable guidance to students, parents, and educators.

## Standard Setting

[Standard Setting](https://en.wikipedia.org/wiki/Standard-setting_study) is the process of assigning test score ranges to achievement levels. A score value that separates one achievement level from another is called a *cut score*. The most important cut score is the one that distinguishes between *proficient* (meeting the standard) and *not proficient* (not meeting the standard). For the California Math test, and for Smarter Balanced, that's the "Level 3" score but different tests may have different achievement levels.

When Smarter Balanced [performed its standard setting exercise in October of 2014](https://portal.smarterbalanced.org/library/en/achievement-level-setting-overview.pdf), it used the [Bookmark Method](https://en.wikipedia.org/wiki/Standard-setting_study#Item-centered_studies). Smarter Balanced had conducted a field test that previous spring (described in [Part 4 of this series](https://www.ofthat.com/2018/09/quality-assessment-part-4-item-response.html)). From those field test results, they calculated a difficulty level for each test item and converted that into a scale score. For each grade, a selection of approximately 70 items were sorted from easiest to most difficult. This sorted list of items is called an Ordered Item Booklet (OIB) though, in the Smarter Balanced case, the items were presented online. A panel of experts, composed mostly of teachers, went through the OIB starting at the beginning (easiest item), and set a bookmark at the item they believed represented proficiency for that grade. A proficient student should be able to answer all preceding items correctly but might have trouble with the items that follow the bookmark.

There were multiple iterations of this process on each grade, and then the correlation from grade-to-grade was also reviewed. Panelists were given statistics on how many students in the field tests would be considered proficient at each proposed skill level. Following multiple review passes the group settled on the recommended cut scores for each grade. The [Smarter Balanced Standard Setting Report](https://portal.smarterbalanced.org/library/en/standard-setting-observation-and-report.pdf) describes the process in great detail.

## Data Form

For each subject and grade, the standard setting process results in *cut scores* representing the division between achievement levels. The cut scores for Grade 5 math, from table above, are 2455, 2528, and 2579. Psychometricians also calculate the Highest Obtainable Scale Score (HOSS) and Lowest Obtainable Scale Score (LOSS) for the test.

I am not aware of any existing data format standard for achievement levels. Smarter Balanced publishes its *achievement levels* and *cut scores* [on its web site](http://www.smarterbalanced.org/assessments/scores/). The Smarter Balanced [test administration package](http://www.smarterapp.org/documents/AdministrationTestPackageFormat.pdf) format includes cut scores, and HOSS and LOSS; but not achievement level descriptors.

A data dictionary for publishing achievement levels would include the following elements:

<table style="font-size: 0.80em;"><tr><th>Element</th><th>Definition</th></tr><tr><td>Cut Score</td><td>The lowest *scale score* included in a particular achievement level.</td></tr><tr><td>LOSS</td><td>The lowest obtainable *scale score* that a student can achieve on the test.</td></tr><tr><td>HOSS</td><td>The highest obtainable *scale score* that a student can achieve on the test.</td></tr><tr><td>Achievement Level Descriptor</td><td>A description of what an achievement level means. For example, "Met Standard" or "Exceeded Standard".</td></tr></table>

## Quality Factors

The stakes are high for standard setting. Reliable cut scores for achievement levels ensure that students, parents, teachers, administrators, and policy makers receive appropriate guidance for high-stakes decisions. If the cut scores are wrong - many decisions may be ill informed. Quality is achieved by following a good process:

* Begin with a foundation of [high quality achievement standards](https://www.ofthat.com/2018/08/quality-assessment-part-2-standards-and.html), [test items](https://www.ofthat.com/2018/08/quality-assessment-part-3-items-and.html) that accurately measure the standards, and a reliable [field test](https://www.ofthat.com/2018/09/quality-assessment-part-4-item-response.html).
* Form a standard-setting panel composed of experts and grade-level teachers.
* Ensure that the panelists are familiar with the [achievement standards](https://www.ofthat.com/2018/08/quality-assessment-part-2-standards-and.html) that the assessment targets.
* Inform the panel with statistics regarding actual student performance on the test items.
* Follow a proven [standard-setting process](https://en.wikipedia.org/wiki/Standard-setting_study).
* Publish the achievement levels and cut scores in convenient human-readable and machine-readable forms.

## Wrapup

Student achievement rates affect policies at state and national levels, direct budgets, impact staffing decisions, influence real estate values, and much more. Setting achievement level cut scores too high may set unreasonable expectations for students. Setting them too low may offer an inappropriate sense of complacency. Regardless, achievement levels are set on a scale calibrated to achievement standards. If the standards for the skills to be learned are not well-designed, or if the tests don't really measure the standards, then no amount of work on the achievement level cut scores can compensate.