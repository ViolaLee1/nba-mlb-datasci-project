# Final Project Video - Speaker Script

Deck: `FinalProject_Slides.pptx` (11 slides). Total: ~530 words = about 4 minutes at a relaxed pace. Practice with a timer; if you are over 5 minutes, trim slides 3 and 10 first. Speak slowly - the script looks short on paper but reads long out loud.

| Slide | Speaker | Time |
|---|---|---|
| 1-2 | Connor | ~1:20 |
| 3-4 | Kevin | ~1:10 |
| 5-6 | Viola | ~1:00 |
| 7-8 | Tanuj | ~1:00 |
| 9-10 | Ritu | ~0:55 |
| 11 | Connor | ~0:15 |

## Slide 1 - Title (Connor)

Hi everyone, we are Group 105. I am Connor, and with me are Kevin, Viola, Tanuj, and Ritu. Our project asks a question every sports fan has wondered: when a team starts the season red-hot, does it actually last?

## Slide 2 - The Question (Connor)

Teams that tear out of the gate can be genuinely great - or just lucky. We wanted to know how much an early lead actually reveals. We compared baseball and basketball because they sit at opposite extremes: the MLB season is 162 games, the NBA just 82, and baseball results are famously noisier. This matters for anyone making projections - fans, analysts, and front offices all lean on early standings.

## Slide 3 - Our Data (Kevin)

We used official league data - the MLB Stats API and the NBA Stats API - covering ten seasons: 2014 through 2019, and 2022 through 2025, skipping the COVID-shortened years. That is over 24,000 MLB games and 12,300 NBA games, and every row is one team in one game. Along the way we cleaned up duplicate suspended games, corrupted stat columns, and team name changes.

## Slide 4 - How We Measured It (Kevin)

Our method has three parts. First, we split every team's season into the first quarter - the first 25 percent of games - and the rest. Second, we flagged every early top-eight team and checked whether they fell below their league's median for the remainder of the season. Third, we standardized scoring margins so runs and points can be compared fairly, then ran bootstrap tests, a cross-validated regression, and a pooled regression model.

## Slide 5 - Finding 1 (Viola)

Here is our first finding: early records really do predict late records, but far better in the NBA. The correlation between early and late winning percentage is 0.71 in the NBA versus 0.51 in the MLB. In basketball, an early lead explains roughly half the variance in how a team finishes.

## Slide 6 - Finding 2 (Viola)

Second, we measured collapses directly. Of the eighty early top-eight team-seasons in each league, 22.5 percent of MLB teams fell below their league's median by the end, versus 18.75 percent in the NBA. The gap favors the NBA, exactly as our hypothesis predicted - but it is small, and our bootstrap confidence interval includes zero.

## Slide 7 - Finding 3 (Tanuj)

So is the NBA advantage real? We tested it season by season, and the answer is yes. The NBA correlation was higher in nine of ten seasons, and bootstrapping those season-level differences gives a 95 percent confidence interval from 0.099 to 0.305 - which excludes zero and our regression backs this up. That is our strongest statistical result.

## Slide 8 - Finding 4 (Tanuj)

We also built prediction models, validated on seasons the model never saw. Early performance predicts late performance about twice as well in the NBA - explaining about half the variance versus a quarter in baseball. Adding scoring margin helps a little in both leagues, but the league gap is the real story. A pooled regression confirms the gap is significant: NBA teams keep about 61 percent of their early edge over .500, compared with 42 percent in the MLB.

## Slide 9 - Take-Home Message (Ritu)

So what should you take away? If your NBA team is off to a hot start, believe it - early standings there carry real information. If your baseball team is red-hot in April, stay humble: MLB teams keep less than half of their early edge. And the deeper lesson is that 21 informative games beat 41 noisy ones.

## Slide 10 - Limitations (Ritu)

Some honest caveats: we had no data on schedule strength, injuries, rest, or trade-deadline moves. Ten seasons limits our precision, and dominant teams appear repeatedly in our top-eight samples. And these are descriptive associations, not causal claims.

## Slide 11 - Close (Connor)

That is our project - hot starts hold in the NBA, and in baseball they are worth a healthy dose of skepticism. Thank you - we are happy to take questions.
