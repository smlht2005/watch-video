# 投資組合理論：風險、收益與資產配置課程（錦鯉同學轉載）

_Source: whisper (groq)._

```
[00:00] Let's start.
[00:01] So first of all, I hope you've been enjoying the class so far.
[00:07] And thank you for filling out the survey.
[00:10] So we got some very useful and interesting feedbacks.
[00:15] One of the feedbacks is my impression.
[00:18] I haven't got a chance to talk to my co-lecturers or colleagues
[00:23] yet.
[00:24] But I read some comments.
[00:26] you were saying that some of the problem sets are quite hard.
[00:30] The math part may be a bit more difficult than the lecture.
[00:35] So I'm thinking, so this is really the application lecture.
[00:40] And from now on, after three more lectures by Chunbong,
[00:44] that will be essentially the remainders of all applications.
[00:49] The original point of having this class
[00:51] is really to show you how math is applied,
[00:55] to show you those cases in different markets,
[00:58] different strategies, and in the real industry.
[01:02] So I'm trying to think, how do I give today's lecture
[01:06] with the right balance?
[01:07] This is after all the math class.
[01:09] Should I give you more math, or should I?
[01:11] You had enough math.
[01:12] It sounded like from the survey, you probably had enough math.
[01:16] So I probably want to focus a bit more on the application
[01:18] side.
[01:19] And from the survey, also, it seems like most of you
[01:22] enjoyed or wanted to listen to more on the application side.
[01:27] So anyway, as you've already learned from Peter's lecture,
[01:35] the so-called modern portfolio theory.
[01:38] And it's actually not that modern anymore,
[01:41] but we still call it modern portfolio theory.
[01:44] So you probably wonder, in the real world,
[01:46] how actually we use it.
[01:48] Do we follow those steps?
[01:50] Do we do those calculations?
[01:52] And so today, I'd like to share with you my experience on that,
[01:57] both in the past, a different area,
[02:00] and today, probably more focused on the buy side.
[02:05] Oh, come on in.
[02:06] Yeah.
[02:08] Actually, these are my colleagues from Harvard
[02:11] management.
[02:11] So they will be able to ask me really tough questions.
[02:18] So anyway, so how I'm going to start this class?
[02:23] You wonder why I handed out each of you a page.
[02:27] So does everyone have a blank page by now?
[02:31] Yeah.
[02:31] Actually, yep.
[02:35] Could you also pass through?
[02:37] Yeah.
[02:38] So I want every one of you use that blank page
[02:42] to construct a portfolio.
[02:45] So you say, well, I haven't done this before.
[02:47] That's fine.
[02:48] Do it totally from your intuition,
[02:51] from your knowledge base as of now.
[02:54] So what I want you to do is to write down,
[02:57] to break down the 100% of what you
[03:00] want to have in your portfolio.
[03:02] You said, give me choices.
[03:04] No, I'm not going to give you choices.
[03:06] You think about whatever you like to put out, wide open.
[03:10] And don't even ask me the goal or the criteria
[03:13] based on what you want to do.
[03:15] And so totally free thinking, but I want you to do it in five minutes.
[03:21] So don't overthink it and hand it back to me.
[03:25] So that's really the first part.
[03:27] I want to show you intuitively how you can construct a portfolio.
[03:33] So what does a portfolio mean?
[03:36] That I have to explain to you.
[03:38] Let's say for undergraduates here, so your parents give you some allowance.
[03:41] You manage to save $1,000 on the side.
[03:44] you decided to put into investments, buying stocks or whatever, or gambling, or buy lottery tickets, whatever you can do.
[03:55] Just break down in percentage.
[03:56] That could be $1,000, or you could be a portfolio manager, have $100 billion or whatever,
[04:03] or Dan and Safe, they raise some money, start a hedge fund, they may have $10,000 to start with.
[04:09] How do you want to use those money on day one?
[04:12] Just think about.
[04:14] So why are you filling out those pages?
[04:17] So please hand it back to me.
[04:19] It's your choice to put your name down or not.
[04:22] And then I will start to assemble those ideas
[04:28] and put it on the blackboard.
[04:29] And sometimes I may come back to ask you a question.
[04:32] Why do you want to put this?
[04:33] So that's OK.
[04:34] Don't feel embarrassed.
[04:35] We're not going to put you on the spot.
[04:37] But the idea is I want to use those examples to show you how
[04:44] we actually connect theory with practice.
[04:51] I remember when I was a college student,
[04:53] I learned a lot of different stuff.
[04:55] But I remember one lecture so well.
[04:57] One teacher told me one thing.
[04:59] I still remember vividly well, so I want to pass it on to you.
[05:03] So how do we learn something useful?
[05:06] You always start with observation.
[05:17] So that's kind of the physics side.
[05:18] You collect the data.
[05:20] You ask a lot of questions.
[05:23] Try to find patterns.
[05:25] Then what you do, you build models.
[05:31] You have a theory.
[05:32] You try to explain what is working, what's repeatable,
[05:35] What's not repeatable?
[05:37] So that's where the math comes in.
[05:41] You solve equations sometimes, but in economics,
[05:45] a lot of times, unlike physics, the repeatable patterns
[05:48] are not so obvious.
[05:50] So what you do after this?
[05:52] So you come back to observations again.
[05:57] you confirm your theory, verify your predictions,
[06:05] and find your error, then this feeds back to this rule.
[06:11] And a lot of times, the verification process
[06:14] is really about understanding special cases.
[06:19] That's why today I really want to illustrate the portfolio
[06:22] theory use a lot of special cases.
[06:24] And so can you start to hand back your portfolio construction by now?
[06:30] Okay, so just hand back whatever you have.
[06:34] Even have one thing on the paper, that's fine, or many things on the paper.
[06:39] Or you think as a portfolio manager, or you think as a trader, or you think simply as a student, or as yourself.
[06:50] All right, so I'm getting things back.
[06:52] I will start to write on the blackboard.
[06:55] And you can finish what you started.
[07:22] So,
[07:52] By the way, that's the only slide I'm going to use today.
[07:58] I'm not, because I realize if I show you a lot of slides, you
[08:02] probably can't keep up with me.
[08:03] So I'm going to write down everything, just take my time.
[08:06] And so hopefully you get a chance to think about questions
[08:08] as well.
[09:38] Ok, I think, is anyone finished? Anymore?
[09:54] Ok, great.
[10:07] You guys are awesome.
[10:08] Let me just have a quick look to see if I missed any.
[10:18] Wow, very interesting.
[10:20] So I have to say, some people have high conviction,
[10:25] 100% in one of those.
[10:32] I think I'm not going to reach the names, so don't worry.
[10:38] Ok, I'm just going to read the assets people put on.
[10:42] So, small cap equities, bonds, real estate, commodities, those were there.
[10:49] Quantitative strategies, selection strategies, deep value models,
[10:55] food, drug sector models, energy, consumers,
[11:01] S&P index, ETF fund, government bonds, top hedge funds.
[11:08] So natural resources, timberland, farmland, checking account, stocks, cash, corporate bonds, rare coins, lotteries, collectibles.
[11:35] That's very unique.
[11:38] And Apple stock, Google stock, gold, long-term saving annuities.
[11:55] So Yahoo, Morgan Stanley stocks, I like that.
[12:00] Okay.
[12:06] Family trust.
[12:10] Okay, I think that pretty much covered it.
[12:13] Okay, so I would say that list is more or less here.
[12:18] So, after you've done this, when you were doing this,
[12:22] what kind of questions came to your mind?
[12:26] Anyone wants to...
[12:27] Yeah, please.
[12:30] How do you do it?
[12:40] Really, what's the criteria?
[12:42] So before we answer that question,
[12:44] how do you do it?
[12:45] How do you group assets, or exposures, or strategies,
[12:50] or even people, like traders, together?
[12:53] Before we answer all those questions,
[12:55] we have to ask ourselves another question.
[12:58] What is the goal?
[12:59] What is the objective?
[13:00] So we understand what portfolio management is.
[13:03] So here in this class, we are not talking about how to come up with a specific winning strategy in trading or investments.
[13:12] But we are talking about how to put them together.
[13:15] So this is what portfolio management is about.
[13:17] So before we answer how, let's see why.
[13:20] Why we do it.
[13:21] Why do we want to have a portfolio?
[13:24] That's a very good point.
[13:26] So let's understand the goals of portfolio management.
[13:33] So before we understand goals of portfolio management,
[13:37] let's understand your situations, everyone's situation.
[13:48] So let's...
[13:56] So let's look at this chart.
[14:07] So I'm going to plot your spending as a function of your age.
[14:12] So when you are age 0 to age of 100,
[14:19] so everyone's spending pattern is different.
[14:21] So I'm not going to tell you this is the spending pattern.
[14:24] So obviously, when kids are young, they probably don't have a lot of hobbies or tuition, but they have some basic needs, so they spend.
[14:35] Then the spending really goes up.
[14:37] Now your parents have to pay your tuition, or you have to borrow loans, scholarships.
[14:42] And then you have, that's college.
[14:45] Then you're married, you have kids, you need to buy a house, buy a car, pay back student loans.
[14:51] You have a lot more spending.
[14:52] Then you go on vacation, you buy investments, you just have more spending coming up.
[14:59] But it goes to a certain point, it will taper down, right?
[15:04] So you're not going to keep going forever.
[15:06] So that's your spending curve.
[15:09] And the other curve you think about is what's your income?
[15:12] What's your earnings curve?
[15:14] You don't earn anything when you're just born.
[15:18] But you're earning, so this is spending.
[15:26] So let's call this 50.
[15:30] Your earning probably, typically, peaks around the age of 50.
[15:35] But it really depends.
[15:37] Then you probably go down, back up.
[15:40] So that's your earning.
[15:41] And do they always match well?
[15:48] They don't.
[15:50] So how do you make up the difference?
[15:52] You hope to have a fund, have an investment on the side,
[15:56] which can generate those cash flows to balance your earning versus your spending.
[16:04] So that's only one simple way to put it.
[16:07] So you've got to ask about your situation.
[16:10] What's your cash flow look like?
[16:12] So then, so you say, my objective is
[16:14] I'm going to retire at age of 50.
[16:17] Then after age of 50, I will live free.
[16:20] I travel around the world.
[16:21] Then I calculate how much money I need.
[16:23] So that's one situation.
[16:24] The other situation is I want to graduate
[16:26] and pay back all the student loan in one year.
[16:29] So that's probably another.
[16:31] And typically, people have to plan this out.
[16:34] And if I'm managing a university endowment,
[16:38] So I have to think about what the university's operating budget is like,
[16:44] how much money they need every year drawing from this fund.
[16:47] And then by maintaining, protecting the total fund for basically a perpetual purpose,
[16:54] ongoing, and keep growing it, you ask for more contributions,
[16:59] but at the same time generate more return.
[17:02] So if you're a pension fund, you have to think about what time frame
[17:07] A lot of the people, the workers, will retire.
[17:10] They will actually draw from the pension.
[17:12] And so every situation is very different.
[17:15] I mean, let me even expand it.
[17:17] So you think, oh, this is all about investment.
[17:19] No, no, no, this is not just about investment.
[17:22] So I was a trader for a long time at Morgan Stanley,
[17:27] and later on a trading manager.
[17:29] So when I had many traders working for me,
[17:33] the question I was facing is,
[17:35] How much money I need to allocate to each trader?
[17:38] Let them trade.
[17:39] How much risk do they take?
[17:41] So they always say, I have this winning strategy.
[17:43] I can make lots of money.
[17:44] Why don't you give me more limits?
[17:47] No, you're not going to have all the limits.
[17:49] You're not going to have all the capital we can give to you.
[17:53] So I'm going to explain.
[17:55] You have to diversify.
[17:56] At the same time, you have to compare the strategies
[18:00] with different parameters.
[18:01] liquidity, volatility, and many other parameters.
[18:07] And even you don't have, even you are not managing people.
[18:11] Let's say, I was giving this, so Dan saved Martin and Andrew,
[18:16] so they started a hedge fund together.
[18:18] So each of them had a great strategy.
[18:21] Dan has five Andrew has four so they all together have 30 strategies So they raised raise certain amount of money or they just pull together their savings But how do you decide which strategy to put more money
[18:36] So on day one.
[18:37] So those questions are very practical.
[18:39] So you understand your goals, then you're really
[18:43] a lot clearer on how much risk you can take.
[18:47] So let's come back to that.
[18:48] So what is risk?
[18:49] As Peter explained in his lecture,
[18:51] Risk is actually not very well defined.
[18:56] So in the modern portfolio theory,
[18:59] we typically talk about variance or standard deviation
[19:02] of return.
[19:04] So today, I'm going to start with that concept,
[19:07] but then try to expand it beyond that.
[19:09] So stay with that concept for now.
[19:11] Risk, we use standard deviation for now.
[19:17] So what are we trying to do?
[19:47] So this
[19:47] So this, you're familiar with this chart, right?
[19:51] So return versus standard deviation.
[19:53] Standard deviation is not going to go negative, so we stop at zero.
[19:57] But a return can go below zero.
[20:01] And I'm going to reveal one formula before I go into it.
[20:05] I think it's useful to reveal what previously you learned.
[20:09] So let's say you have, I'm going to also clarify the notation as well,
[20:13] so you don't get confused.
[20:17] So let's say, so Peter mentioned Harry Markowitz's Modern
[20:26] Portfolio Theory which won him the Nobel Prize in 1990, along
[20:31] with Sharp and a few others.
[20:33] So it's a very elegant piece of work and so, but today I will
[20:39] try to give you some special cases to help you understand
[20:42] that.
[20:43] So let's review one of the formulas here, which is really
[20:48] the definition.
[20:48] So let's say you have a portfolio.
[20:50] Let's call the expected return of the portfolio
[20:54] is R of p equal to the sum, a weighted sum,
[21:09] of all the expected returns of each asset.
[21:13] you basically linearly allocate them.
[21:16] Then the variance, let's just look at the variance.
[21:30] sigma p squared.
[21:45] So these are vectors.
[21:46] This is a matrix.
[21:48] The one in the sigma in the middle
[21:49] is the covariance matrix.
[21:51] That's all you need to know about mass at this point.
[21:55] So I want us to go through the exercise.
[21:58] on that piece of paper I just collected back
[22:00] to put your choice of investment on this chart.
[22:05] OK, so let's start with 1.
[22:08] So what is cash?
[22:10] Cash has no standard deviation.
[22:13] You hold cash, so it's going to be on this axis.
[22:17] It's positive return.
[22:19] So that's here.
[22:20] So let's call this cash.
[22:25] Where is, let me just think about another example.
[22:28] Where's lottery?
[22:29] So you buy your Powerball, right?
[22:34] So what's lottery for?
[22:37] Let's assume you put everything in lottery.
[22:43] So you're going to lose.
[22:44] So your expected value is very close to lose 100%.
[22:50] And your standard deviation is probably very close to 0.
[22:54] So you'll be here.
[22:56] So you're somewhere, oh, no, no, no.
[22:57] It's not exactly 0.
[22:59] So OK, fine.
[23:00] So maybe it's somewhere here.
[23:01] OK.
[23:02] So not 100%, but you still have a pretty small deviation
[23:06] from losing all the money.
[23:09] What is coin flipping?
[23:13] So let's say you decide to put all your money to gamble
[23:15] on the fair coin flip.
[23:18] Fair coin.
[23:18] 0.
[23:20] So expected return is 0.
[23:22] What is the standard deviation of that?
[23:25] 1.
[23:27] Good.
[23:28] So 100%.
[23:38] So we kind of got the three extreme cases covered.
[23:42] OK.
[23:43] So where is US government bond?
[23:49] So let's just call it five year note or 10 year bond.
[23:53] So it should return better than cash with some volatility.
[23:58] Let's call it here.
[24:04] What is investing in startup venture capital fund like?
[24:11] Pretty up there, right?
[24:13] So you probably get a very high return,
[24:16] but you can lose all your money.
[24:17] So probably somewhere here.
[24:20] VC.
[24:23] Buying stocks, let's call it somewhere here.
[24:30] Last application lecture, you heard about investing
[24:33] in commodities, trading gold, oil.
[24:36] So that has higher volatility, sometimes higher returns.
[24:42] So let's call this commodity.
[24:45] And the ETFs is typically lower than single stock volatility,
[24:51] because it's just like index funds, so here.
[24:55] Are there any other choices you'd
[24:57] like to put on this map?
[25:02] OK, so let me just look at what you came up with.
[25:08] Real estate, OK.
[25:10] Real estate, I would say probably somewhere around here.
[25:14] private equity probably somewhere here,
[25:26] or investing in hedge funds somewhere.
[25:28] So I think that's enough example to cover.
[25:33] So now let me turn the table around and ask you a question.
[25:38] Given this map, how would you like to pick your investments?
[25:45] So you learn about the portfolio theory.
[25:48] As a so-called rational investor,
[25:51] you try to maximize your return at the same time,
[25:55] minimize your standard deviation.
[26:00] I hesitate to use the term risk because, as I said,
[26:03] we need to better define it.
[26:05] But let's just say you try to minimize this
[26:08] or to maximize this, the vertical axis.
[26:12] So let's just say you try to find the highest possible
[26:16] return for that portfolio with the lowest
[26:20] possible standard deviation.
[26:22] So will you pick this one?
[26:25] Will you pick this one?
[26:28] So then eliminate those two.
[26:30] But for this, that's actually all possible.
[26:35] So then that's where we learned about the efficient frontier.
[26:44] So what is efficient frontier?
[26:46] It's really the possible combination
[26:50] of those investments you can push out to the boundary
[26:54] that you can no longer find another combination given
[26:59] the same standard deviation.
[27:02] You can find a higher return.
[27:03] So you reach the boundary.
[27:05] And same is true that for the same return,
[27:08] you can no longer minimize your standard deviation
[27:12] by finding another combination.
[27:15] So that's called efficient frontier.
[27:27] How do you find an efficient frontier?
[27:30] That's what essentially those work were done.
[27:33] and got them Nobel Prize, obviously.
[27:36] It more than that but you get the flavor from the previous lectures So what I going to do today is really reduce all these to the special case of two assets
[27:49] Then we can really derive a lot of intuition from that.
[28:06] So we have sigma R. We're going to ignore what's below this now.
[28:29] We don't want to be there.
[28:31] And we want to stay on the upright.
[28:33] Right.
[28:34] So let's consider one special case.
[28:37] So again, for that, let's write out for the two assets.
[28:41] So what is R of p?
[28:44] It's w1 R1 plus y minus w1 R2, right?
[28:51] Very simple math.
[28:53] And what is sigma p?
[28:56] So the standard deviation of the portfolio,
[28:59] or the variance of that which is a square,
[29:02] we know that's for the two-acid class special case.
[29:21] So let me give you further restriction, which
[29:27] Let's consider if R1 equal to R2.
[29:38] Again, here meaning expected return.
[29:41] I'm simplifying some of the notations.
[29:44] And sigma 1 equal to 0.
[29:51] And sigma 2 not equal to 0.
[29:54] What is rho?
[29:58] What is the correlation?
[30:00] Zero, right?
[30:04] Because you have no volatility on it.
[30:07] Okay.
[30:08] So what is...
[30:11] So what's that?
[30:14] It's really undefined.
[30:15] It's really undefined, yes.
[30:16] Yeah.
[30:17] Yeah.
[30:18] No covariance.
[30:19] There's no...
[30:20] Yeah, that's right.
[30:21] Okay, so let's look at this.
[30:23] So you have sigma 2 here.
[30:26] Sigma 1 is 0.
[30:30] And you have R1 equal to R2.
[30:35] What is R of p?
[30:39] It's R, right?
[30:43] Because the weighting doesn't matter.
[30:45] So you know it's going to be fall along this line.
[30:50] So here is when weight 1 equal to 0,
[30:54] so you weigh everything on the second asset.
[30:58] Here, you weigh the first asset 100%.
[31:03] So you have a possible combination
[31:05] along this line, along this flat line.
[31:08] So very simple, right?
[31:09] So I'd like to start with a really simple case.
[31:11] So what if sigma 1 also is not 0, but sigma 1 equal to sigma 2,
[31:26] and further I impose the correlation to be 0?
[31:32] What does this line look like?
[31:33] So I have sigma 2 equal to sigma 1.
[31:41] And R1 is still equal to R2, so Rp is still
[31:44] equal to R1 or R2, right?
[31:47] What does this line look like?
[31:59] So volatility is the same.
[32:01] Return is also the same of each of the asset class.
[32:04] You have two strategies or two instruments.
[32:08] They are zeroly correlated.
[32:11] How would you combine them?
[32:15] So you take the derivative of this variance
[32:20] regarding to the weight, and then you minimize that.
[32:24] So what you find is, so at this point,
[32:29] is r1 equal to 0 or, I'm sorry, w1 or w1 equal to 1.
[32:38] You're at this point.
[32:39] Right?
[32:40] Agree?
[32:40] So you choose either.
[32:41] You will be ended up the portfolio exposure
[32:44] in terms of return and variance will be right here.
[32:48] But what if you choose, so when you try
[32:51] to find the minimum variance, you actually end up,
[32:54] I'm not going to do the math.
[32:55] You can do it afterwards.
[32:56] You check by yourself.
[32:58] OK.
[32:58] will find at this point, that's when they are equally weighted,
[33:08] half and half.
[33:14] So you get square root of that.
[33:21] So you actually have a significant reduction
[33:25] of the variance of the portfolio.
[33:28] by choosing half and half, zeroly correlated portfolio.
[33:32] So what's that called?
[33:33] What's that benefit?
[33:34] Diversification, right?
[33:35] When you have less than perfectly correlated,
[33:38] positively correlated assets, you
[33:41] can actually achieve the same return
[33:44] by having a lower standard deviation.
[33:48] I'll say, OK, that's fairly straightforward.
[33:50] So let's look at a few more special cases.
[33:53] I want really to have you establish this intuition.
[34:00] So let's think about what if, in the same example,
[34:06] what if rho equals to 1, perfectly correlated?
[34:15] Then you can't, right?
[34:17] So you ended up just at this one point.
[34:21] Agree?
[34:22] OK, what if it's totally negatively correlated,
[34:31] perfectly negatively correlated?
[34:36] What's this line look like?
[34:49] Right?
[34:52] So if you weight everything to one side, you're going to still get this point.
[35:01] But if you weight half and half, you can achieve basically zero variance.
[35:09] I think you showed that last time.
[35:12] You learned that last time.
[35:13] Okay.
[35:14] And so let's look beyond those cases.
[35:17] So now let's look at R1 that's not equal to R2 anymore.
[35:41] Sigma 1 equal to 0.
[35:43] There's no volatility of the first asset.
[35:46] So that's cash.
[35:47] OK, so that's a riskless asset in the first one.
[35:51] So let's even call it R1 is less than R2.
[35:54] So that's the, right?
[35:56] You have the cash asset, then you have a non-cash asset.
[36:00] Rho equal to 0, 0 correlation.
[36:02] So let's look at what this line looks like.
[36:17] So R1, R2, sigma 2 here.
[36:29] When you weight asset 2 100%, you're going to get this point, right?
[36:39] When you weigh asset 1 100%, you're going to get this point.
[36:47] Right?
[36:49] So what's in the middle of your return?
[36:55] as a function of variance, can someone guess?
[37:04] Try again.
[37:08] Yeah, I know, I know.
[37:09] Thank you.
[37:10] Are there any other answers?
[37:17] Okay, this actually, let me just derive very quickly for you.
[37:21] Sigma 1 equals 0, rho equals 0.
[37:24] What's sigma p?
[37:25] Right?
[37:34] And sigma p is essentially proportional to sigma
[37:47] 2 with the weighting.
[37:51] OK.
[37:52] And what's R?
[37:57] R is a linear combination of R1 and R2.
[38:01] So it's still a linear.
[38:13] OK?
[38:14] So because in these cases, you actually, you essentially,
[38:20] you return is a linear function.
[38:24] And the slope, what is the slope of this?
[38:32] Let's wait on the slope so we can come back to this.
[38:35] Because this actually relates back
[38:37] to the so-called capital market line or capital allocation
[38:43] line.
[38:44] Because last time we talked about the efficient frontier.
[38:50] That's when we have no riskless assets in the portfolio.
[38:57] When you add on cash, then you actually can select, you can combine the cash into the
[39:05] portfolio by having a higher boundary, higher efficient frontier, and essentially higher
[39:15] a return with the same exposure.
[39:22] So let's look at a couple more cases, then I will tell you.
[39:27] So I think let's look at, so R1 is less than R2.
[39:36] And volatilities are not 0.
[39:40] Also, sigma 1 is less than sigma 2.
[39:44] But it has a negative correlation of 1.
[40:00] So you have asset 1, asset 2.
[40:04] And as we know, when you pick half and half,
[40:07] this goes to 0.
[40:10] So this is a quadratic function.
[40:12] You can verify and approve it later.
[40:15] And what if when rho equal to 0, and actually,
[40:31] sigma 1 should be here.
[40:34] So when rho equal to 0, this no longer goes to,
[40:39] the variance can no longer be minimized to 0.
[40:45] So this is your efficient frontier, this part.
[40:55] I think that's enough examples of two assets
[40:58] for the efficient frontier.
[41:00] So you get the idea.
[41:01] So then what if we have three assets?
[41:04] So let me just touch upon that very quickly.
[41:06] If you have one more asset here, essentially you
[41:10] can solve the same equations.
[41:12] And when the special case, you can verify afterwards.
[41:20] All the volatilities are equal, and the zero correlation
[41:24] among the assets.
[41:26] You're going to be able to minimize sigma p equal to 1
[41:32] over the square root of 3 of sigma 1.
[41:35] OK.
[41:39] So it seems pretty neat, right?
[41:40] The math is not hard and straightforward,
[41:44] but it gives you the idea how to answer your question,
[41:48] how to select them when you start with two.
[41:52] So why two assets are so important?
[41:55] What's the implication in practice?
[41:58] It's actually a very popular combination.
[42:03] A lot of the asset managers, they simply benchmark
[42:06] to bonds versus equity.
[42:09] And one famous combination is really 60-40.
[42:13] They call it 60-40 combination, 60% in equity, 40 in bonds.
[42:17] And even nowadays, any fund manager,
[42:20] you have that people still ask you
[42:22] to compare your performance with that combination.
[42:25] So the two asset examples seem to be quite easy and simple.
[42:30] But actually, it's a very important one to compare.
[42:37] And that will lead me to get into the risk parity
[42:41] discussion.
[42:42] But before I get to risk parity discussion,
[42:45] I want to reveal the concept of beta and the Sharpe ratio.
[43:30] So that's your portfolio return.
[43:57] This is your benchmark return of m, expected return.
[44:01] This is the RF, is the risk-free return.
[44:06] So essentially, your cash return.
[44:08] And the alpha is what you can generate additionally.
[44:12] So let's even not to worry about this small other terms,
[44:17] or not necessarily small, but for the simplicity,
[44:20] I'll just reveal that.
[44:22] So that's your beta.
[44:24] What is your Sharpe ratio?
[44:46] OK.
[44:47] And you can, so sometimes Sharpe ratio is also called risk
[44:54] weighted return or risk adjusted return.
[45:02] And how many of you have heard Kelly's formula?
[45:08] So Kelly's formula basically gives you that when you have,
[45:12] let's say, in the gambling example,
[45:16] you know your winning probability is p.
[45:27] So this basically tells you how much to size up,
[45:31] how much you want to bet on.
[45:33] So it's a very simple formula.
[45:39] So if you have a winning probability of 50-50,
[45:44] How much you bet on?
[45:47] Nothing.
[45:49] So if you have P equal to 100%, you bet 100% of your position.
[45:55] If you have a winning probability of negative 100%
[45:59] so what does it mean?
[46:01] That means your 100 probability of losing it What do you do You bet the other way around You bet the other side So when p equal to negative I sorry actually what I said
[46:14] when p equal to 0, your losing probability becomes 100%.
[46:19] So you bet 100% the other way.
[46:23] So that I leave to you to think about.
[46:26] That's when you have discrete outcome case.
[46:31] But when you construct a portfolio,
[46:32] This leads to the next question is,
[46:36] in addition to the efficient frontier discussion,
[46:40] is that really all about asset allocation?
[46:42] Is that how we calculate our weights of each asset
[46:46] or strategy to choose from?
[46:49] The answer is no, right?
[46:50] So let's look at a 60-40 portfolio example.
[47:02] So again, two assets, stock.
[47:16] Stock has, let's say, 60%, 40% bonds.
[47:32] So on this
[47:59] So typically, stock volatility is higher than the bonds,
[48:04] and the expected return is also higher.
[48:08] So your 60-40 combination is likely
[48:10] far on the higher return and the higher standard deviation
[48:16] part of the efficient frontier.
[48:20] So the question was, so that's typically
[48:22] people do before 2000.
[48:24] A real asset manager, the easiest way, or the passive way
[48:28] just to allocate 60-40.
[48:31] But after 2000, what happened was,
[48:36] after the equity market peaked and the bond had a huge rally,
[48:41] as first Greenspan cut interest rate,
[48:46] and before the Y2K, year 2000.
[48:52] You think it's kind of funny.
[48:53] At that time, everybody worried about the year 2000 coming up.
[48:57] all the computers going to stop working,
[49:00] because all the software were not
[49:03] prepared for crossing this millennium event.
[49:06] So they had to cut the interest rate for this event.
[49:09] But actually, nothing happened.
[49:11] So everything was OK.
[49:12] But then left the market with plenty of cash,
[49:15] and also after the tech bubble bursted.
[49:18] So that was a good portfolio.
[49:20] But then, obviously, in 2008, when the equity market crashed,
[49:26] the bond market, the government bond, high-grade market,
[49:28] had a huge rally.
[49:30] And so that made people question that is this 60-40 allocation
[49:38] of asset simply by the market value the optimal way of doing
[49:43] it, even though you're falling on the efficient frontier?
[49:47] But how do you compare different points?
[49:50] Is that simple choice of your objectives, your situation,
[49:54] Or there's actually other ways to optimize it.
[49:59] So that's where the risk parity concept was really,
[50:04] the concept has been around, but the term was really coined
[50:08] in 2005, so quite recently, by a guy named Edward Chan.
[50:13] He basically said, OK, instead of allocating 60-40 based
[50:19] on market value, why shouldn't we consider allocating risk?
[50:23] instead of targeting return, targeting asset amount,
[50:28] let's think about a case where we
[50:29] can have equal weighting of risk between the two assets.
[50:34] So risk parity really means equal risk weighting,
[50:38] rather than equal market exposure.
[50:41] And then the further step he took was he said, OK,
[50:49] so this actually is equal risk.
[50:51] So you have lower return and a lower risk,
[50:56] a lower standard deviation.
[50:57] But sometimes, you will really want a higher return.
[51:00] How do you satisfy both?
[51:03] Higher return and lower risk.
[51:07] Is there a free lunch?
[51:09] So he was thinking.
[51:11] So there is, actually.
[51:14] It's not quite free, but it's the closest thing.
[51:17] You've probably heard this phrase many times.
[51:19] The closest thing in investment of free lunch is diversification.
[51:28] And so he's using a leverage here as well.
[51:32] But let me talk a bit more about diversification, give you a couple more examples.
[51:39] That phrase about the free lunch and diversification was actually from, is that from Markowitz?
[51:47] will give him that term.
[51:50] OK, but anyway, so let me give you another simple example.
[51:55] OK, so let's consider two assets, A and B. In year one,
[52:06] A goes up to basically doubles.
[52:11] And year two goes down 50%.
[52:16] So where does it end up?
[52:30] So start with 100%.
[52:32] It goes up to 200%.
[52:36] Then you go down 50% on the new base.
[52:41] So it returns nothing.
[52:43] It comes back.
[52:44] So asset B in year one loses 50%, then doubles up 100%
[52:53] in the year two.
[52:54] So asset B, it basically goes down to 50%,
[53:02] and it goes back up to 100%.
[53:07] So that's when you look at them independently.
[53:11] But what if you had a 50-50 weight of the two assets?
[53:15] So someone is quick on math can tell me what does it change?
[53:21] So A goes up like that.
[53:23] B goes down like that.
[53:25] Now you have a 50-50, A and B. So let's look at magic.
[53:30] So in year one, A, you have only 50%.
[53:37] percent, so it goes up 100%.
[53:44] So that's up 50% on the total basis.
[53:49] B, you also weight 50%, but it goes down 50%.
[53:57] So you have lost 25%.
[54:01] So at the end of the year one, you actually,
[54:04] So this is a combined 50-50 portfolio, year one and year
[54:10] two.
[54:11] So you start with 100.
[54:13] You're up to 1.25 at this point.
[54:20] So at the end of year one, you rebalance.
[54:24] So you have to come back to 50-50.
[54:26] So what do you do?
[54:28] So this becomes 75.
[54:33] So you no longer have the 50-50 weight equal.
[54:37] So you have to sell A to come back to 50
[54:40] and use the money to buy B. So you have a new 50-50% weight
[54:47] asset.
[54:49] Again, you can figure out the math.
[54:51] But what happens in the following year,
[54:55] when you have this move, this comes back 50%.
[54:59] This goes up 100%.
[55:01] you'll return another 25% positively
[55:07] without volatility.
[55:11] So you have a straight line.
[55:12] You can keep this two year.
[55:16] So that so diversification benefit And in the 60 bond market that really the idea people think about how to combine them
[55:28] And so let me talk a little bit about risk parity and how you
[55:33] actually achieve them.
[55:37] I tried to leave plenty of time for questions.
[55:41] So that's the return, and let's forget about these.
[55:49] So let's leave cash here.
[55:57] Okay.
[55:57] So the previous example I gave you, when you have two assets,
[56:03] One is cash, all one.
[56:12] The other is not.
[56:15] The other has a volatility, sigma 2.
[56:19] You have this point, right?
[56:22] And I said, what's in between is a straight line.
[56:26] That's your asset allocation, different combination.
[56:30] Did it occur to you, why can't we go beyond this point?
[56:40] So this point is when we weight w2 equal to 1, w1 equal to 0.
[56:48] That's when you weight everything into this asset 2.
[56:53] But what if you go beyond that?
[56:54] What does that mean?
[56:56] So let's say, can we have w1 equal to minus 1, w2 equal to plus 2?
[57:05] So they still add up to 100%.
[57:09] But what's negative 1 mean?
[57:12] Borrow.
[57:13] Borrow, right?
[57:14] So you went short cash 100%.
[57:19] You borrow money.
[57:20] borrowed 100% of cash, then put into to buy equity
[57:25] or whatever risky assets here.
[57:27] So you have plus 2, minus 1.
[57:30] What does the return look like when you do this?
[57:33] So Rp equal to W1 R1 plus W2 R2.
[57:42] 2.
[57:46] So minus R1 plus 2R2.
[57:51] That's your return.
[57:53] It's this point here.
[57:55] What's your variance look like, or standard deviation
[58:00] look like?
[58:03] As we did before, right?
[58:05] So sigma p simply equal to W2 sigma 2.
[58:10] So in this case, it's 2 sigma 2.
[58:13] So you're two times more risky, two times as risky
[58:19] as the asset 2.
[58:24] So this introduces the concept of leverage.
[58:28] Whenever you go short, you introduce leverage.
[58:31] You actually, on your balance sheet,
[58:34] you have two times of asset 2.
[58:37] you also short one of the other instrument.
[58:41] So that's your liability.
[58:43] So your net is still 1.
[58:47] So what this risk parity says is, OK,
[58:53] so we can target on the equal risk weighting, which
[58:57] will give you somewhere around, let's call it 25% bonds,
[59:06] 25% equity, 75% of fixed income.
[59:11] Or in other words, 25% of stocks, 75% of bonds.
[59:16] So you have lower return, but if you leverage it up,
[59:22] you actually have higher return, higher expected return,
[59:30] given the same amount of standard deviation
[59:35] you achieve by leveraging up.
[59:37] Obviously, you leverage up.
[59:39] There's other implications of that.
[59:42] We haven't talked about the liquidity risk,
[59:44] but that's a different topic.
[59:48] So what's your Sharpe ratio look like for risk parity portfolio?
[60:05] All right.
[60:35] So you essentially maximize the Sharpe ratio or risk adjusted return by achieving the risk
[60:48] parity portfolio.
[60:50] So 60-40 is here, you actually maximize that and this leverage matter, when you leverage
[61:01] the Sharpe ratio change or not?
[61:13] So let's look at that straight line, this example.
[61:17] OK.
[61:18] So we said Sharpe ratio equal to, right?
[61:39] So rp, what is sigma p?
[61:49] 2 sigma 2, right?
[61:51] When you leverage up.
[61:56] So this equals to r2 minus r1 divided by sigma 2.
[62:09] So that's the same as you at this point.
[62:13] So that's essentially the slope of the whole line.
[62:17] It doesn't change.
[62:19] So now you can see the connection between the slope of this curve and the Sharpe ratio
[62:27] and how that links back to beta.
[62:30] So let me ask you another question.
[62:33] When the portfolio has higher standard deviation of sigma p,
[62:40] will beta to a specific asset increase or decrease?
[62:48] So what's the relationship intuitively between beta?
[62:52] So let's say, look at the 60-40 example.
[62:55] Your portfolio, you have stocks, you have bonds in it.
[63:00] So I'm asking you, what is really
[63:01] the beta of this 60-40 portfolio to the equity market?
[63:06] When equity market becomes, when the portfolio becomes
[63:10] more volatile, is your beta increasing or decreasing?
[63:19] So you can derive that.
[63:21] I'm going to tell you the result,
[63:23] but I'm not going to do the math here.
[63:26] So beta equals to, in this special case,
[63:38] is sigma p over sigma 2.
[63:44] All right, so much for all these.
[63:47] I mean, it sounds like everything is nicely solved.
[63:51] And so coming back to the real world,
[63:53] Let me bring you back.
[63:54] OK.
[63:56] So are we all set for portfolio management?
[63:59] We can program, make a robot to do this.
[64:01] Why do we need all these guys working
[64:03] on the portfolio management?
[64:08] So why do we need anybody to manage a hedge fund?
[64:16] You can just give money, right?
[64:18] So why do you need anybody to put together?
[64:21] Anyone heard about the London Millennium Bridge?
[64:27] So it was bridge built around that time
[64:30] and thought it had the latest technology and would really perfectly absorb You know you heard about soldiers marching across the bridge and across the bridge
[64:44] When everybody's walking in sync, your force gets
[64:47] synchronized, then the bridge was not designed to take that,
[64:51] synchronize the force, so the bridge collapsed in the past.
[64:55] So when they designed this, they took all that into account.
[64:59] But what they hadn't taken into account
[65:03] was the support of that is actually
[65:06] so they allow the horizontal move to take that tension away.
[65:13] But the problem is when everybody sees more people
[65:16] walking in sync, then the whole bridge starts to swell.
[65:23] Then the only way to keep a balance for you
[65:25] standing on the bridge is to walk in sync with other people.
[65:31] So that's a survival instinct.
[65:34] And so I got this.
[65:35] I mean, that's actually my friend, the Fidelity,
[65:37] Ren Chen.
[65:38] Dr. Ren Chen brought this up to me.
[65:40] He said, oh, you're doing, how do you
[65:42] think about the portfolio risk?
[65:46] This is what happened in the financial market in 2008.
[65:50] When you think you've got everything figured out,
[65:53] you have the optimal strategy.
[65:56] When everybody starts to implement
[65:58] the same optimal strategy for your own as individual,
[66:03] the whole system is actually not optimized.
[66:07] It's actually in danger.
[66:10] OK, so you can try, you can look at, I mean,
[66:13] there's actually a book written on this as well.
[66:16] But the phenomena here is nothing new.
[66:21] But when he did this, what's that mean?
[66:26] When he actually raised that thing on the plate
[66:29] and put it on the Coke cans, what happened?
[66:33] Why is that so significant?
[66:38] They are connected now.
[66:40] They are connected.
[66:41] So they are interconnected.
[66:43] Before they are individuals.
[66:45] Now they are connected.
[66:47] And why did I show you the London Bridge and this
[66:52] at the same time?
[66:53] What's this to do with portfolio management?
[66:56] What's this to do with portfolio management?
[66:58] For me, people who are trading,
[67:02] if they have the same strategy, they're
[67:04] going to affect each other.
[67:05] They become connected in that way.
[67:06] Right.
[67:07] If as an individual, you're doing a different strategy,
[67:10] if everybody has been doing something different,
[67:11] you can maximize in this way.
[67:16] Very well said.
[67:17] So if you're looking for this stationary best way of
[67:22] optimizing your portfolio, chances are everybody else is
[67:27] going to figure out the same thing.
[67:28] And eventually, you end up in this situation that you
[67:30] actually get killed.
[67:33] So that's the thing, the last thing.
[67:38] What you learn today, what you walk away with this today, is
[67:42] If not, what I want you to know that all the problems are solved.
[67:52] So you say, oh, the problem is solved.
[67:54] Nobel Prize were given.
[67:56] So let's just program them.
[67:58] No.
[68:00] You actually, it's a dynamic situation.
[68:02] You have to.
[68:03] So that makes the problem interesting.
[68:05] As a younger generation, you're coming to the field.
[68:07] The excitement is there are still a lot of interesting problems
[68:11] out there unsolved.
[68:12] You can beat the others already in the field.
[68:16] And so that's one takeaway.
[68:20] And what are the takeaways, you think,
[68:22] by listening to all these?
[68:30] Diversification is a free lunch.
[68:33] Diversification is a free lunch.
[68:34] So not so free in the end.
[68:36] It's free to a certain extent, but it's something.
[68:40] It's better than not diversified.
[68:43] It depends on how you do it.
[68:44] But there is a way you can optimize.
[68:47] And so I want to leave it with you.
[68:51] I actually want to finish a few minutes earlier so that you
[68:53] can ask me questions.
[68:55] You can ask.
[68:55] It's probably better to have this open discussion.
[68:59] And so I want you to walk away to really keep in mind is,
[69:05] in the field of finance, and particularly
[69:09] in the quantitative finance, it's not mechanical.
[69:14] It's not like solving physics problems.
[69:17] It's not like you get everything figured out.
[69:19] It becomes predictable.
[69:21] So the level of predictability is actually very much linked
[69:27] to a lot of other things.
[69:29] Physics, you solve Newton's equations.
[69:31] You have a controlled environment.
[69:33] And you know what you're getting in the outcome.
[69:35] But here, when you participate in the market,
[69:39] you are changing the market.
[69:41] You're adding on other factors into it.
[69:44] So think more from a broader scope point of view,
[69:49] rather than just solve the mathematics.
[69:52] That's why I come back to the original.
[69:54] If you walk away from this lecture,
[69:57] you'll remember what I said at the very beginning.
[69:59] Solving problems is about observe, collecting data,
[70:04] building models, then verify and observe again.
[70:08] So with that, I end right here.
[70:10] So questions?
[70:16] Just a quick question.
[70:17] So does this have anything to do with, like, it kind of
[70:20] sounds like game theory.
[70:21] I'm not exactly too sure, because you have a huge
[70:23] population, and you have no stable equilibrium.
[70:28] Does it have anything to do with game theory by any chance?
[70:31] It has a lot to do with game theory, but not
[70:33] only to game theory.
[70:35] So game theory, you have a pretty well-defined set
[70:39] of rules.
[70:40] Then two people play chess against each other.
[70:43] That's where a computer actually can become smarter.
[70:47] So in this market situation, you have so many people
[70:51] participating without clearly defined rules.
[70:56] There are some rules, but not always clearly defined.
[71:00] And so it's much more complex game theory, but it's part of it.
[71:10] Dan?
[71:11] Can you talk maybe about why some of the risk parity
[71:13] portfolios did so poorly in May and June
[71:15] when rates started to rise, and what their portfolio
[71:18] tells them to do that?
[71:19] Good question.
[71:20] So as you can see here, what the risk parity approach does
[71:27] is essentially to weight more on the lower volatility asset.
[71:33] In this case, the question is, how do you know which asset
[71:37] has low volatility?
[71:38] So you look at historical data, which you conclude bonds
[71:44] have the lower volatility, so you overweight bonds.
[71:46] That's the essence of them.
[71:48] So then when bonds start to sell off after Bernanke,
[71:53] Fed Chairman Bernanke said he's going
[71:54] to taper quantitative easing.
[71:57] So from a very low high yield, a very low yield level,
[72:03] the yield went much higher.
[72:04] Interest rates went higher.
[72:05] Bonds got sold off.
[72:07] So this portfolio did poorly.
[72:10] So now the question is, does that prove risk parity approach
[72:16] wrong, or does it prove right?
[72:19] Does the financial crisis of 2008
[72:22] prove the risk parity approach a superior approach,
[72:26] Or does the June-May experience prove this as a less favored
[72:32] approach?
[72:33] What does it tell us?
[72:36] Think about it.
[72:37] So it really is inconclusive.
[72:40] So you observe, you extrapolate from your historical data.
[72:45] But what you are really doing is you
[72:50] try to forecast volatility, forecast return,
[72:54] forecast correlation, all based on historical data.
[73:01] A lot of people use that example.
[73:02] It's like driving by looking at the rear view mirror.
[73:07] That's the only thing you look at.
[73:09] You don't know what's going to happen in front of you.
[73:13] You have another question?
[73:14] Given all this new information,
[73:16] do you find that people are still playing similar games,
[73:19] like strategically, with work-for-your-money?
[73:24] Very much true.
[73:26] Why?
[73:27] So you said people should be smaller than that.
[73:31] It's very difficult to discover new asset classes.
[73:35] It's also very difficult to invent new strategies
[73:39] in which you have a better winning probability.
[73:42] The other risk, the other very interesting phenomenon
[73:45] is most of the traders and the portfolio managers,
[73:49] the investors, they are very, very,
```
