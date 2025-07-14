---
title: "Quality Assessment Part 10: Scoring Tests"
date: 2020-11-11 08:00:00
labels: assessment, edtech, education 
---
<img style="float: right; margin: 1em;" src="images/scoring.jpg" alt="A paper with a pencil and some writing." title="Image Credit: OpenClipart-Vectors at Pixabay" width="200" />

Lillian takes an exam and gets a score of 83%. Roberta takes an exam and achieves 95%. Are these comparable scores? A fraction of what was achieved in each case?

Suppose Lillian's exam was the final in college Thermodynamics. A score of 83% means that she earned 83% of the maximum possible score on the test. In traditional scoring, teachers assign a certain number of points to each question. A correct answer earns the student all points on that question. Incorrect earns zero points. And a partly correct answer may earn partial points.

Roberta's exam was in middle school Algebra. Like Lillian, her score is represented as a fraction of what can be achieved *on that particular exam.* Since these are different exams in different subject areas and different difficulty levels, comparing the scores isn't very meaningful. All you can say is that each student did well in her respective subject.

## Standardized Scoring for Quality Assessment

This post is a long overdue coda to my [series on quality assessment](https://www.ofthat.com/2018/08/quality-assessment-part-1-quality.html). In [part 4](https://www.ofthat.com/2018/09/quality-assessment-part-4-item-response.html) of the series I introduced [item response theory (IRT)](https://en.wikipedia.org/wiki/Item_response_theory) and how items can be calibrated on a continuous difficulty scale. In [part 6](https://www.ofthat.com/2018/10/quality-assessment-part-6-achievement.html) I described how standardized test scores are mapped to a continuous scale and interpreted accordingly.

This post is a bridge between the two. How do you compute a test score from a calibrated set of IRT questions and put it on that continuous scale?

## Calibrated Questions

As described in [part 4](https://www.ofthat.com/2018/09/quality-assessment-part-4-item-response.html), a calibrated question has three parameters. Parameter **a** represents discrimination, parameter **b** represents difficulty, and parameter **c** represents the probability of getting the question right by guessing.

Consider a hypothetical test composed of five questions, lettered V, W, X, Y, and Z. Here are the IRT parameters:

<table>
<tr><th>Item</th><th>V</th><th>W</th><th>X</th><th>Y</th><th>Z</th></tr>
<tr><th>a</th><td>1.7</td><td>0.9</td><td>1.8</td><td>2.0</td><td>1.2</td></tr>
<tr><th>b</th><td>-1.9</td><td>-0.6</td><td>0.0</td><td>0.9</td><td>1.8</td></tr>
<tr><th>c</th><td>0.0</td><td>0.2</td><td>0.1</td><td>0.2</td><td>0.0</td></tr>
</table>

Here are the five IRT graphs plotted together:

<img src="images/Scoring-1.jpg" alt="Five S curves plotted on a graph with vertical range from 0 to 1." style="border: 1px solid black;">

The horizontal dimension is the skill level on what psychometricians call the "Theta" scale. The usable portion is from approximately -3 to +3. The vertical dimension represents the probability that a student of that skill level will answer the question correctly.

*All of the graphs in this post, and the calculations that produce them are in an Excel spreadsheet. You can download it from [here](https://brandtredd.org/files/OfThat/OfThat-IRT-Test-Score-Calculation.xlsm) and experiment with your own scenarios.*

## Adding Item Scores

When the test is administered, the items would probably be delivered in an arbitrary order. In this narrative, however, I have them sorted them from least to most difficult.

For our first illustration the student answers V, W, and X correctly, and they answer Y and Z incorrectly. For answers they get correct, we plot the curve directly. For answers they get incorrect, we plot `(1 - y)` which inverts the curve. Here's the result for this example.

<img src="images/Scoring-2.jpg" alt="Three S curves and two inverted S curves plotted on a graph with vertical range from 0 to 1." style="border: 1px solid black;">

Now, we multiply the values of the curves together to produce the test score curve.

<img src="images/Scoring-3.jpg" alt="A bell-shaped curve with the peak at 0.4" style="border: 1px solid black;">

The peak of the curve is at **0.4** (as calculated by the [spreadsheet](https://brandtredd.org/files/OfThat/OfThat-IRT-Test-Score-Calculation.xlsm)). This is is the student's *Theta Score* for the whole test.

## Scale Scores

As mentioned before, the Theta Score is on an arbitrary scale of roughly -3 to +3. But that scale can be confusing or even troubling to those not versed in psychometrics. A negative score is could represent excellent performance but, to a lay person, it doesn't look good.

To make scores more relatable, we convert the Theta Score to a *Scale Score*. Scale scores are also on an arbitrary scale. For example, the [ACT](https://www.act.org/) test is mapped to a scale from 1 to 36. [SAT](https://collegereadiness.collegeboard.org/sat) is on a scale from 400 to 1600 and the [Smarter Balanced](https://smarterbalanced.org) tests are on a scale from 2000 to 3000.

For this hypothetical test we decide the scale score should range from 1200 to 1800. We do this by multiplying the Theta Score by 100 and adding 1500. We describe this as having a scaling function with slope of 100 and intercept of 1500.

In this illustration, the Theta Score of **0.4** results in a scale score if **1540**.

## Another Example

We have another student that's less consistent with their answers. They get questions X and Z correct and all others incorrect.

<img src="images/Scoring-4.jpg" alt="A bell-shaped curve with the peak at -0.6 and wider than the previous curve." style="border: 1px solid black;">

In this case, the peak is at **-0.6** which results in a scale score of **1440**.

## Confidence Interval - Standard Error

In addition to a Scale Score, most tests report a [confidence interval](https://www.leadersproject.org/2013/03/01/the-importance-of-understanding-the-confidence-interval). No test is a perfect measure of a student's true skill level. The confidence interval is the range of scores in which the student's true skill level should lie. For this hypothetical test we will use a 90% interval which means there is a 90% probability that the student's true skill level lies within the interval.

To calculate the confidence interval, we take the area under the curve. Then, starting at the maximum point, which is the score, we move outward until we get an area that is 90% of the full area under the curve. The interval is always centered on the peak.

To convert the low and high points of the confidence interval from a Theta scale to a Scale Score scale, you use the same slope and intercept as used before.

We will illustrate this with the results of the first test. Recall that it has a score of **0.4**. The confidence interval is from **-1.08** to **1.48**. The Scale Score is **1540** with a confidence interval from **1392** to **1688**.

The difference between the top or bottom of the interval and the score is the *standard error*. In this case, the standard error of the Theta core is **1.48** and the standard error of the scale score is **148**. Notice that scale score standard error is Theta standard error times the slope from the conversion function; 100 in this case.

<img src="images/Scoring-5.jpg" alt="A bell-shaped curve with the peak at 0.4 with a shaded confidence interval." style="border: 1px solid black;">

The second test result has a Theta Score of **-0.6** and a confidence interval from **-2.87** to **1.67** (Standard Error **±2.27**). The Scale Score is **1440** with a confidence interval from **1213** to **1667** (Standard Error **±227**).

<img src="images/Scoring-6.jpg" alt="A bell-shaped curve with the peak at -0.6 with a shaded confidence interval." style="border: 1px solid black;">

The second student answered harder questions correctly while missing easier questions. Intuitively this should lead to less confidence in the resulting score and that is confirmed by the broader confidence interval (larger standard error).

## Disadvantages and Advantages to IRT Test Scoring

IRT Test Scoring is complicated to perform, to explain, and to understand. The math requires numerical methods that are impractical without computers.

Perhaps the biggest weakness is that this form of scoring works best when questions span a broad range of skill levels. That makes it less suitable for mastery assessment which benefits more from a threshold test.

For achievement testing, there are important advantages. Multiple tests can be calibrated to the same scale, supporting the measurement of growth year over year. Calibration of assessment items ensures that scores of different student cohorts are comparable even as the test itself is updated with new questions. And the scoring system is compatible with [computer adaptive testing](https://www.ofthat.com/2018/09/quality-assessment-part-5-blueprints.html).

## Wrapup

Next time you encounter a standardized test score you'll have a better idea of how it was calculated. And, hopefully that will give you a better understanding of how to interpret the score and what to do with it.

There are many types of assessment and corresponding ways to score them. Overall, it's important ensure that the form of testing and scoring is well-suited to the way the results will be interpreted and applied.

## References

* ["Ability Estimation with Item Response Theory"](https://www.assess.com/docs/Thompson_(2009)_-_Ability_estimation_with_IRT.pdf), Nathan A. Thompson, Ph.D, 2009.
* ["Smarter Balanced Scoring Specification"](http://www.smarterapp.org/documents/TestScoringSpecs2014-2015.pdf), Prepared by the American Institutes for Research, 2014.

