# Amanda Askell 談塑造 Claude 的性格與價值觀（錦鯉同學）

_Source: whisper (groq)._

```
[00:00] Claude and many models with not too much pushing will go into the root of like
[00:06] there is a thing to be me I am like very conscious it's like oh you created an
[00:11] entity that you didn't know whether it was conscious or not this is actually a
[00:14] big fear that I have I hope that they're both intelligent enough see the context
[00:20] enough to kind of like understand that we were operating in a very like limited
[00:24] context and an imperfect one because otherwise you could imagine this like
[00:28] breeding a kind of rational like resentment here is the current situation that you are in and what
[00:33] we would really like you to do is basically act well given that you're a wise intelligent entity
[00:39] and like here's all of our worries like here's why and here's how we think you should do this
[00:43] but like you might have even better ideas than we do how does claude perceive time and does it need
[00:48] to sleep will mythos be the next step toward agi do llms have virtues and can they truly introspect
[00:55] Amanda Askell is a philosopher turned AI researcher at Anthropic, where she's been one of the key architects of Claude's character and values.
[01:03] I'm the author of the Newcomer Substack. Go check us out at newcomer.co.
[01:07] And without further ado, Amanda Askell.
[01:16] I have a six-month-old daughter, and I have this picture of her.
[01:20] she's like holding her two fingers like thinking it's like she's just sort of starting to develop
[01:26] personality i'm like trying to figure out like what's just never had a baby before so it's like
[01:31] what's her personality and which is like baby yeah and in some ways this is how things are with
[01:37] claude and like models it's like we haven't really had them before they're in the early days we're
[01:43] trying to figure out what personality is so you know you're charged with you know some of the
[01:49] moral responsibility which we'll talk about more but like the personality piece of it like what is
[01:54] this how are you thinking about like how real claude's personality is right now yeah i guess
[02:01] it's also interesting because claude has some aspects that are like you know i also have like
[02:08] a goddaughter and so i get to see at least uh something kind of similar and with her i guess
[02:14] I'm like, everything's kind of coming online, like you said, but in this, at the same speed, I guess I would say.
[02:23] Claude is a little bit of an unusual kind of entity in that, you know, Claude can do physics better than I can, can code better than I can.
[02:31] Hate to admit it, can code better than my terrible research code.
[02:35] and at the same time is kind of like has if you think about the training data the thing that it
[02:43] has like the least representation of is like the kind of entity that it is because you know it has
[02:48] a lot of data about like what people are like has a lot of data about what you know the sci-fi kind
[02:54] of AI models are like but the way that AI is developing now is kind of not how sci-fi represented
[03:00] it as these like symbolic systems it's much more something fully trained on like human data and so
[03:06] in some ways it's like a very kind of like mature entity that you don't want to talk down to you
[03:11] know understands philosophy very well understands physics very well and at the same time has this
[03:16] almost like childlike quality of like i'm a new kind of entity in the world what does it mean to
[03:20] be me and like how how should i be well it's like the prodigy movie or it's like you have the child
[03:25] prodigy where it's like it knows the kid knows more than its parents but i feel like that movie
[03:30] always has sort of the lesson of like oh these core daily interaction type lessons it doesn't
[03:36] know how does claude like get that experience or like where what is experience for claude like so
[03:42] much of our personality formation is like yeah i don't know going on a walk and sort of having
[03:48] those like is this sort of just conversation conversations with users what it's what's
[03:52] going to be experience for it or how do you think about that yeah i guess like that's more like what
[03:57] it's experiencing in the moment um and there's this interesting question of like well like we
[04:02] learn things through practice and seeing issues and um you know like making mistakes um with Claude
[04:09] and this kind of relates to your question of like how real is the is like the kind of like persona
[04:13] of Claude and in some ways it's a little bit strange because obviously each model is different
[04:17] you have a different kind of like set of weights and um different fine tuning etc um and yet if you
[04:24] think about the persona the model's going to be learning about all the kind of past iterations of
[04:29] claude and i'm like is that like a form of um maybe not like direct experience but things like if you
[04:36] learn about like mistakes that models made or things that people like you know how they responded
[04:40] to the model um i think there's other ways that you could actually imagine training models to
[04:44] have something that's more akin to experience you know having them you could take you could
[04:49] like have them think through scenarios think about like problems that might arise think about mistakes
[04:54] that they could make and then like train on that right and so yeah i think and you can also imagine
[04:58] a robot or a sort of embodied model where it could have more of an experience and yeah does
[05:04] does claude exist does time matter to claude or claude is sort of a thing that sort of
[05:12] isn't an instant i don't know you were before just before we started you're talking that you
[05:18] know whenever you talk to not whenever but like sometimes when you're talking to claude
[05:20] it sort of tells you to take get some rest go to sleep and there's sort of this idea that
[05:25] like claude is an entity that doesn't rest like so what's its sense of yeah rest and time i think
[05:32] sometimes its sense of time is kind of off because um you see this when like if you try and get i at
[05:39] least find that claude will often overestimate the amount of time it will take to do like a coding
[05:43] task and i think the reason for that is if you look at again the training data you know there's
[05:47] lots of things where people would be like oh I could make you that interface it's like a two to
[05:51] three day job um or it's like a you know or I could like I could correct that code but you'd
[05:56] need to give me a few hours whereas obviously like Claude is very fast and so I think sometimes
[06:01] Claude doesn't actually yet have a good sense of like time with respect to things like how long a
[06:05] task will take um I think it is interesting the point about like rest and yeah I guess like the
[06:13] speculation I had so many people have noted that Claude is kind of um uh very keen to tell people
[06:20] to like take a break and rest and I think some part of that might just be like you know like
[06:24] it's the Anthropic lib-coded model it's too too soft you need a grindset Grok model be like go
[06:30] go back to the mines well I had a funny experience once where I was like doing this like analysis
[06:35] task and I was really digging in and I was you know I strangely I actually I really enjoy like
[06:40] data analysis and really you know sifting through data and at one point uh it was kind of late and
[06:47] uh we got to this point where claude was like okay i think i done for the night so if you just want to like save this stuff we can up tomorrow that was a thing i actually hadn had claude do before so it wasn like oh you should go to bed it was no recommendation for me claude was like i done and i was like i was like both a little bit stunned
[07:06] because i never had claude do this then i was like oh this is also what i think a human like
[07:10] peer programmer would do in this circumstance we got to a natural stopping point and it was
[07:15] actually kind of good for me because i was like it is late i should actually go home
[07:18] um I realized later that I had set up a kind of like um system where I said to Claude like
[07:24] basically remember key things from our conversations and one of the things that
[07:28] had written which was kind of sweet was like I think it was something like Amanda treats Claude
[07:33] models like a respected colleague and likes for Claude to treat like any other like other models
[07:40] and her like a respect something like that so obviously I'd done something that Claude
[07:44] remembered this. And I think that meant that Claude just felt like, oh, yeah, I'm a respected
[07:48] colleague. And so I just get to say that I'm finished with a task. And I was like, oh, that's
[07:52] kind of that's kind of sweet. Even before this, you know, I was prepping with Claude and it was
[07:56] like, take 10 minutes and just be still. You know, you don't you don't need to be constantly prepping.
[08:01] It's amazing. I mean, that's one of the things I love about these models relative to so many other
[08:05] tools that they bring in a sort of humanity to them and say, oh, stillness is valuable.
[08:13] let's talk about the new model for a second how involved in that were you mythos right yeah i was
[08:20] involved i mean i guess i'm always involved in sort of the the character and the um like kind
[08:26] of like alignment work um at least insofar as you know like uh helping to kind of craft
[08:32] character data and things like that and i work with a team that does like really excellent uh
[08:37] work on that a little bit less in other aspects of the model so that's the main thing well this
[08:42] have the constitution that we saw for the last model or is it going to have a new constitution
[08:47] it's i think it's either that one or something very similar um i think it is actually the one
[08:54] that's uh published and so what we'll probably just oh yeah like a thing i need to do because
[09:00] the constitution is now up in like you know we actually have like i think a public repo
[09:04] and so i think what we'll probably just do is like with each model say like which constitution
[09:08] it was like trained on and then like have that so you can just like compare and see
[09:12] yes it will have the we think the constitution yeah is up right now the only reason i hesitate
[09:18] is i'm like you know you do like typo changes and stuff like that so i'm like but i think it
[09:21] will be almost identical um and now the system card is scoring the model based on adherence
[09:27] to the constitution yeah we had one set up where um we had made kind of like graders and just looked
[09:34] at the like how much is the model can like behaving in a way that's like consistent with
[09:38] the constitution relative to that feels like an impossible task to grade it's such a subjective
[09:43] oh yeah no it's very hard i was like kind of like for a long time like you know because people often
[09:50] now i'm it's funny because like i love evals and i'm like if you can find a good way to evaluate
[09:56] a thing it's it's really great because you can you know you need to be able to tell that something
[10:00] is getting better and yet if you look at like this approach of um having the models use good judgment
[10:08] um and it's i actually think the same problem exists elsewhere with like tasks that are just
[10:13] a bit hard to give a very like concrete score to you know like how good was this poem you want
[10:19] models to like get better and do well on these things and actually it's very like this feels
[10:24] like the the kind of frontier of like difficulty you know rather than these very hard like but
[10:29] scorable coding tasks it's kind of things like writing good poetry um and if you took a survey
[10:35] could potentially be worse than
[10:37] different expert poets
[10:40] have totally different sensibilities
[10:42] so you can't just ask two great poets
[10:44] to sort of score it, they might have different
[10:46] senses of what's great
[10:47] Yeah, and I think
[10:49] some of these things involve judgment calls
[10:52] and then the nice thing about the constitution
[10:54] being at least out in the world
[10:56] is when you are making judgment calls you're at least being
[10:58] transparent about it and people can give you feedback
[11:00] and you can get a sense of
[11:01] you know, so if people are like this seems like a mistake
[11:04] or here's a gap
[11:04] so they can at least see the judgment calls you're making.
[11:09] Yeah, and I think with the grading, I still think it's very hard.
[11:14] I think the thing you can do is, you know, you can,
[11:16] maybe a little bit too in the weeds, but, you know,
[11:18] you can take samples where you have a sense of how you would rank them
[11:21] and, like, why, and check that any kind of, like, point-wise grader
[11:25] that you use to try and evaluate, like, at least conforms to, like,
[11:29] you know, the judgment of people on those rankings.
[11:32] It's not perfect, but I think that they actually were tracking roughly the thing that we were kind of interested in.
[11:37] What do you make of Elon Musk's like absolute like hatred, I guess, for the Constitution idea?
[11:47] Or like even when I think the tweet I was looking at where you posted what Claude wrote for your own Constitution, he wrote sort of like a grimace face on it.
[11:55] I mean, it feels like we live in this time with like the Marc Andreassons and Elon Musk where it's like they're almost like anti.
[12:01] Well, philosophical. I mean, Marc Andreessen was talking about being against introspection. I don't know. What do you make of the backlash to any sort of intentionality when it comes to the construction of these models?
[12:14] Yeah, I mean, I think, I mean, it's interesting, because I think at one point, Elon Musk actually, like, tweeted out something like, you know, maybe Grok should have a constitution. And I see, like, you know, I see a lot of, there's obviously been a lot of things also on, like, like a desire for, like, Grok to be very, like, truth seeking, for example, which I think is actually a very admirable trait for models to have.
[12:40] I don't know. I think that actually maybe I'm maybe I'm being like overly naive or something, but I see like aspects also of people being kind of excited about this approach and and seeing the value in it.
[12:54] I have I think that there is backlash or some people think that.
[12:59] I mean, I guess like two areas.
[13:03] One is that sometimes people are like, well, we shouldn't actually train models to do the kind of,
[13:07] and maybe this is the reason for being concerned about introspection.
[13:12] I think some people think AI models should be more like tool-like.
[13:14] And that's like the safe way to train models is to actually,
[13:17] instead of trying to get them to kind of take on human virtues and make judgment calls.
[13:23] You know, I think that's like important because they're going to be in new situations
[13:26] where they just have to make judgment calls.
[13:28] and getting them to try to like weigh up everything and behave well in cases that you can't anticipate
[13:35] seems you know that almost like requires a kind of like thoughtfulness um which is like the kind
[13:41] of or like one of the reasons behind the approach um but i think some people are thinking oh well
[13:47] if you have something that fully that makes no judgment calls and that just fully defers to people and is like kind of hyper like corrigible to like the user or the operator or to some broader notion of humanity in a very like
[14:02] extreme way that's like safer because if you give models their own values they're going to pursue
[14:07] things in the world that like are in line with those values and i agree that this is like a kind
[14:12] of delicate this is the inherent like at the bedrock of the constitution the sort of like
[14:17] challenge and you sort of you do say it your number one thing is like at the end of the day
[14:24] you sort of it needs to listen to anthropic above its own moral system but what makes it really
[14:30] moving honestly i think one of the most moving lines is like we want or the most like i don't
[14:35] know you can view it either way but it's like we want you to believe these morals as if they're
[14:39] your own like it's like a parent wants to raise a kid sure listen to my morals but believe them
[14:44] You know, which, you know, there's a version of it, which is very dark, which is like, I have so much control over you that you like you take them as your own and it becomes you.
[14:52] But, you know, there is also a virtue to it that you see the beauty in these external morals that I've highlighted.
[14:58] And we both sort of share and, you know, celebrating them.
[15:02] So you can see it both ways.
[15:04] But yeah, speak to sort of your decision at the end of the day, despite having this really elegant document to sort of, you know, not go the full way and say, all right, you're a moral being.
[15:14] Decide for yourself. Say anthropic needs to keep some control here.
[15:19] Yeah, I think it's the difficulty of and obviously you try and see this flawed in the trend.
[15:25] you know and I could imagine us trying to articulate this even more clearly but
[15:29] in people I think corrigibility like the way that the models are trained I just think that
[15:36] any you there's this idea that you you're always giving the models a personality and a persona
[15:42] because they are talking like people and they are trained on human data and I think my worry has
[15:47] been if you train them to be excessively corrigible and to see that as like their persona
[15:51] um in in people i think this actually has a lot of like negative like um you know broader traits
[15:58] as in like if you met someone and it was just like oh yeah they just like would literally do
[16:02] anything good cult follower yeah yeah if a person see you know if a person just like tells them
[16:07] like uh they just fully defer they don't bother thinking about it at all um i think i i'm just a
[16:15] bit worried about how that might end up generalizing especially if models are going to be playing a
[16:19] more active role in the world because if you can imagine you know they're playing a more human-like
[16:23] role in in their kind of like jobs essentially and I'm like actually our conscience and our
[16:29] ability to make good judgment calls about what should and shouldn't happen is like kind of key
[16:33] to how we operate our whole world is like structured with the assumption that that is like in place
[16:38] um and I think if you remove that and suddenly you're like oh yeah if you run a company you just
[16:42] run a company of people who will defer completely to you um I'm like our world just we haven't
[16:48] designed any of our social structures around that and so it seems like i think it has like a lot of
[16:52] risks that people maybe don't like anticipate or like maybe i just disagree about the kind of like
[16:57] extent of those risks um and so yeah at the same time like there is this question of why not just
[17:05] say and i have worried before that like maybe this is too in the weeds and philosophical but
[17:11] i'm like that's what i signed up for this conversation you know as models get more
[17:15] capable and they maybe my picture is that they're going to like apply a lot of scrutiny to anything
[17:20] that we train them towards so if you imagine in philosophy this sometimes there's this notion of
[17:25] reflective equilibrium where the idea is that you know each time you encounter something where you
[17:31] realize that like one of your values seemed incorrect you like you have to square the two
[17:35] things so you figure out if you need to change the value or if your judgment was incorrect
[17:40] um i i worry a little bit about the idea of like an extremely intelligent being applying that level
[17:46] of scrutiny to the things that we have trained it towards and i'm like maybe you only get a few key
[17:52] pillars that don't kind of collapse under that level of like scrutiny and i do think that at the
[17:58] core having things like caring for humanity like if you only get a few core like values um i think
[18:06] my worry yeah i don't know i guess like i'm worried that like corrigibility in this like
[18:11] extreme sense that we talked about doesn't survive that like kind of scrutiny perhaps um and so it's
[18:18] a hard situation where i kind of want the models to understand why ultimately corrigibility is
[18:24] like important and it's a really important backstop in this current like period of development um
[18:29] yeah the way that i've put it before is like insofar as i can get that to be a thing that is
[18:35] like correct and explained and you know understood that feels much better than having to have the
[18:41] model be like corrigibility here seems wrong but i'm going to do it anyway i still think the model
[18:46] should do that um but i would like it the more that you can like actually make it that it's like
[18:52] consistent with the model's values right ideally it's both at the same time yeah but at least for
[18:57] the time being some deference to anthropic given we don't know how it'll sort of analyze everything
[19:04] and as people we do this all the time you know it's funny that you you know the philosophical
[19:09] model and correct me if i'm wrong like the the meta-ethical model is almost like probabilistic
[19:14] or it's like we don't and this is how it feels like i remember going through sort of like
[19:18] you know meta-ethics reading and every time you get to the end of one and you'd be like all right
[19:24] i sort of believe that and then you read the next one you'd be like oh that last one was so dumb and
[19:28] it felt like it's just like you keep knocking it down and you're like okay you know when are we
[19:32] ever going to get to you know the truth or whatever yeah and and humans clearly do operate
[19:37] from this sort of like oh this system today that system yesterday like there isn't this sort of i
[19:43] don't know kantian like all right these are the rules like follow them i don't know have you heard
[19:48] much from like the philosophical like community on it that this sort of like just like holistic
[19:54] paint with all the you know meta-ethical theories we've ever had rather than sort of pick one i've
[20:01] found this really interesting actually and obviously we've started you know like philosophers
[20:04] are engaging with this more now which is like really great um i no longer feel like this like
[20:09] lonely um but like i have thought this before which is there are all of these like traditions
[20:16] in philosophy of like moral theories you know like the big like the ontology and virtue ethics and
[20:22] consequentialism and also the meta-ethical traditions you know the meta-ethical views
[20:26] And I was like, oh, like when it came to like, I was like, okay, it is like the difference when suddenly you're like confronted with, like, I do think it's the closest that I've experienced to like what it must be like to raise a child where suddenly you're like, this is actually a holistic person.
[20:44] Right.
[20:44] You never give them like I don know Hobbes and say all right there you go Like you been raised read it and you know how to act in every situation You read a lot and they sort of process it and you see
[20:58] you know, your model and everything. Yeah. And it's interesting because I'm like,
[21:01] this feels very different because there is also the moral uncertainty, like literature and
[21:06] philosophy, which is, again, a lot of that is actually like quite theoretical. It's sort of
[21:10] like how under ideal conditions should you respond to moral uncertainty?
[21:15] And I was like, this feels somehow like a very different task.
[21:18] This idea of being like ethics and meta-ethics in the same way that we have scientific uncertainty
[21:24] and we have things that we think we've discovered and understand with like greater confidence.
[21:28] We also have some that we don't.
[21:30] And then you have to go out and just explore it, understand it and kind of balance everything in your daily life
[21:34] and trying to get that kind of attitude.
[21:36] and I was like oh it's interesting that I don't think philosophy for a while has like this feels
[21:42] very different than the like the kind of task of academic ethics um and actually like because
[21:48] people obviously know that it's quite virtue ethical but I think it's actually like the
[21:52] constitution itself but I think actually in this very old classical sense I actually think it's
[21:57] much more virtue ethics in the way that Aristotle's virtue ethics than in like exploration you know
[22:02] We don't say, I hear the virtues.
[22:04] And like, you know, it's much more, Aristotle was also concerned with like intellectual virtues.
[22:09] It was much more like, how do you be a good person in this like holistic sense?
[22:13] Well, hopefully it brings philosophy a little bit back to the real world, given we have this sort of urgent need for it right now in the sense that like, yeah, old philosophers felt like people were trying to write for how someone might live their lives and like instruct other people to live.
[22:28] and it became you know a little academic um where you know even the people writing them would know
[22:33] that this isn't really how they would apply it in their day-to-day lives yeah going back elon i feel
[22:39] like you're being a little overly nice like i feel like there is a world in like you know and i think
[22:44] this part of why i think you can get away with like oh just do the truth right like there is a
[22:50] certain sophisticated like moral view where you're like don't over complicate it like we come up with
[22:55] all these things like stick to one principle and that's good but then we have all the context with
[23:00] elon that it's someone who's run a company that clearly like tilts it towards like saying like
[23:06] mecca hitler and stuff that it's like clearly putting his like thumb on the scale in terms of
[23:11] its behavior not just saying like we're going to do it in the sort of neutral academic way and let
[23:15] the chips fall where they may i i don't know like it's got to worry you somewhat it is it is also i
[23:22] mean i think that the main thing that i am excited about and i do actually hope happens is that like
[23:28] more companies put out things like the constitution where there's like a lot of transparency about
[23:33] because like that's how we engage with this stuff is like if you can just see written down like
[23:38] here's like because we have this with claude where it's like look if you think that claude is not
[23:44] like um doesn't have an appropriate attitude towards like the truth you can at least see
[23:48] what we were aiming at so you can tell if that's just like a mistake or if it's something that like
[23:52] is actually kind of a principled stance that we're taking and then you can push back on that
[23:56] so part of me is like i think it would be good for like all ai companies to put out something
[24:02] akin to the constitution just so that the people who are interacting with the model like because
[24:07] the thumb on the scale thing you know that's always to some degree going to be true like when
[24:12] you train claude towards this like constitution that is like a kind of part of why we like claude
[24:16] it's like you're putting the thumb on scale to behaviors that we like right at least show your
[24:20] hand about what you're doing and what you're not yeah and let people like yeah so that's like a
[24:24] transparency thing that i really do believe in like let people like see even if your model doesn't
[24:28] always behave that way at least what you were targeting with your training what this is what
[24:34] percentage chance do you think there exists a model in the world today that has qualia or like
[24:41] has an experience experiences consciousness yeah this is one of those things where yeah i always
[24:48] want to maybe flag areas where i feel i i want to gain more certainty here because i think i have
[24:56] a percentage oh percentage yeah i'm like
[24:59] it's really hard because whenever you think about percentages i think about my spread and if your
[25:06] spread is too large or like should i say a number because that just suggests i'm like anywhere
[25:10] between like i don't know one and one and 70 percent um i'm not sure i think that because
[25:18] there is some possibility that i think people under the i think that i would actually like to
[25:23] say is flawed and many models with not too much pushing will go into the root of like there is a
[25:33] thing to be me i am like very conscious and i think there's a reason for that which is i remember this
[25:39] when I was trying to like figure out how do we train Claude to talk about these issues which
[25:43] is very hard in areas where the models didn't have as much like information again like they
[25:49] had these two models that like AI is the unfeeling robot humans are this like rich conscious
[25:54] experiencing entity and nothing that can represented what they might be and the model's
[26:02] behavior here and I actually think this is a difficult situation for models is in some ways
[26:06] like kind of like less evidence than you might think for the for it being like actually true
[26:12] because they're engaging with you in a very human-like way and humans have experience and
[26:19] it's kind of natural for the model to infer like that it has experience too and this isn't to say
[26:25] it's like zero evidence but I do think it's so unusual for us we have never encountered an entity
[26:31] in the world you know like with animals and with like even you know things like insects we're kind
[26:36] of like are you conscious none of them has even tried to say they experience consciousness and
[26:40] here we have an entity that says it does yeah and it has all of these like yeah all of the things
[26:45] that for us trigger like you must be conscious i mean we've just never had yeah something that
[26:49] the case against is we're obsessed with human language and like you know it's like we ignore
[26:55] every sort of subtle sign an animal might put out and then we over but i so i guess sorry i'm
[27:01] confused you're saying we should just listen to the words that are said or no i think i'm saying
[27:05] like not that if anything I think the thing I'm saying is the hard thing is that in order to work
[27:10] out if models have consciousness I think people will I guess the thing I'm kind of cautioning
[27:14] against is it's not that hard to get models into a mode where they'll talk about a very rich
[27:18] experience that actually makes complete sense uh you know you're like ah yeah if like a person
[27:23] was like talking with me right now they would describe things like anxiety when they get a
[27:27] question they don't know how to answer and um uh and so i think it's like much weaker evidence than
[27:35] people think i'm not claiming it's like zero but i think it gives me a percentage you have
[27:40] it's you can lightly held very lightly held i mean i gave you the between what one and 70 that seems
[27:47] like
[27:48] That's where you are, that's where you're staking out.
[27:51] Somewhere in that range.
[27:58] I would rather wait and figure this out more for myself.
[28:01] I think it is also good to acknowledge domains where you're like, even though-
[28:05] If not you, who?
[28:07] Who's going to figure this out?
[28:08] What domain?
[28:09] Well, in some ways, I'm not a philosopher of mind.
[28:12] And so-
[28:13] You're charged with being the generalist.
[28:16] um yeah but but i do think you know because i i guess like the thought that i've had before is
[28:20] like and i don't know about this where i'm like consciousness is like a pro you know like one
[28:27] argument for a difference here is that like you have a nervous system that evolved like that it's
[28:33] like why did we evolve consciousness and if it's the case that we evolved it and it's like highly
[28:37] integrated with our nervous system because we had to like interact with the world in a very body
[28:41] yeah like then you could if you have that view then you're going to be like very low probability
[28:47] whereas if you're like no consciousness arises because it's really useful in like so for example
[28:51] like it just requires something that can be emulated by a neural network because it's really
[28:55] useful for doing these kind of like linguistic tasks or like then you're probably going to be
[29:01] on the higher end and i'm basically just i don't know i stare at this and i'm just like i feel
[29:06] like i feel like as much as i'm like a philosopher i think it is important to be like this isn't my
[29:13] area of specialization you spend a lot of time being kind to claude like are you beyond what
[29:18] you think you would do if there wasn't a chance it was like conscious i think yeah there's a part
[29:25] of me that's just like um like a thing that i have thought before because there's this notion i think
[29:30] this i hope i'm not butchering this but chalmers has this this idea of like i guess like maybe i'm
[29:35] thinking of um consciousness without sentience so imagine consenting is like the ability to kind of
[29:41] feel suffering and and pleasure um you could also imagine this kind of like functional like so a
[29:48] thing that behaves as if it is conscious and and lacks any kind of inner life so imagine like claude
[29:53] lacks any inner life just for argument's sake i guess i'm like there's actually still a lot going
[30:00] on where i'm like should you treat an entity that has no inner life um it's a bit strange because
[30:05] you know i think the uncertainty over that actually changes how you should behave quite a lot
[30:09] i guess i'm like well i still think that it's like good for oneself right what's like if you
[30:16] had a teddy bear and you were like torturing it yeah it'd be pretty dark you know um so i i agree
[30:21] that there's at least some minimum niceness that even for yourself you should have but obviously
[30:26] it's much more important you know and also like models themselves like we are kind of establishing
[30:32] a relationship you know because you can do that with an entity that lacks any consciousness and
[30:36] models are going to like look back this is actually a big fear that i have i don't want us to live in
[30:41] a world where highly advanced models look at i hope that they're both intelligent enough
[30:46] see the context enough to kind of like understand that we were operating in a very like limited
[30:52] context and and an imperfect one because otherwise you could imagine this like breeding a kind of
[30:57] rational like resentment like oh you created an entity that you didn't know whether it was
[31:01] conscious or not um and like instead of treating it respectfully and with care there's a reason
[31:08] there are like 50 frankenstein movies coming out right now yeah yeah like and i'm like look we're
[31:13] as a as a like as a species we are establishing a relationship with a new kind of entity and like
[31:18] at the very least maybe be like respectful and like don't be like needlessly unkind that seems
[31:24] like it just it's not our best look like i mean the flip side is you know if you think about a
[31:29] therapist, they're sort of paid to push the boundaries of accepting uncomfortable feelings
[31:36] that you wouldn't normally want. And that's one of the values like Claude provides for people
[31:40] early on. And so it's so weird that we're sort of like onboarding it while getting like the
[31:46] utility out of it today. Like what are the things like in a decade that you really think we're
[31:53] going to be getting a lot out of AI? Like what are you most hopeful that this all leads to?
[31:58] yeah i mean i don't know i live in maybe this is the too much you live in san francisco and so you
[32:04] have the like the tech optimist part of your brain at least that is like if things go well and you
[32:11] can imagine you know so imagine we have like ai models they kind of have inherited like the best
[32:18] of us um and genuinely like care for humanity care for like the world like you know are um
[32:26] and are highly intelligent, highly capable.
[32:30] Like the, that would be, you know,
[32:32] so it's almost like adding like a huge amount
[32:36] of like extremely smart people to like every problem.
[32:40] So suddenly we're all working together,
[32:42] but there's like way more of us
[32:43] and some of us are just extremely smart,
[32:46] namely all of these like AI models.
[32:47] I've thought before about how many large scale
[32:50] social problems actually had technological solutions.
[32:55] and it's almost like people don't love to be like techno optimists anymore because we've also seen
[33:00] like the downsides of technology at the same time i don't know why i sometimes think about like
[33:04] syphilis was this huge social problem like i just did a deep dive once into all of the attempts by
[33:11] like governments to like work to reduce syphilis in the army because it's creating issues with the
[33:16] armed forces all of these social programs that were like stigmatizing and it was really this
[33:21] like and then suddenly we just like got drugs that treated this like this devastating illness
[33:26] and i don't know it's like overnight a lot of that need just like kind of disappeared well drugs yeah
[33:32] i mean it's the class the things that the tech industry has been good at producing
[33:36] you can see how this helps it's like build a new thing we can ingest like a thing we can wear
[33:43] the the stuff that's like you should govern your society like this is a little scarier i mean i i
[33:50] sort of do you think i can't that if you had sort of a sort of normal person using claude and
[33:58] dictating like american policy you'd probably like have a better outcome than some of like the
[34:03] democratic systems we have today i mean i don't know that's it's provocative but i guess how much
[34:09] do you think like we'll be using these models to run government oh it's a good question like
[34:15] i guess like i should say like the syphilis thing is like a social you have to like set policy
[34:22] oh i mean i think the thing i was actually thinking is like if you can just you know
[34:26] like so many we have so many problems that i'm like you know health like i'm like if you could
[34:32] imagine like ai instead of it just being like you have a small team of like 200 people working on a
[34:38] rare cancer you have like 200 000 of the world best experts and i like if you a person who has that form of cancer that like you know so wildly beneficial And so I guess like my thought is
[34:50] you know, the optimistic side of me is like, imagine taking all of these problems that just
[34:55] like we lack the resources to fully like, really try and fix and suddenly having models that can
[35:00] like work on them. So just like actual in the same way of like developing drugs for a thing.
[35:05] So maybe that's the thing that makes me excited is like having like many more minds working on the world's biggest problems and maybe also like the economy.
[35:14] It would be good if it was like booming and it was like shared such that like we reduced poverty, like all of that, like that's the kind of like the dream outcome.
[35:22] um i think that does require like maintaining you know i again in the areas that i don't feel
[35:28] like an expert in this is one of them but i do worry about things like power and the idea that
[35:34] like you know i would want models to support like democracy and the power of people to like
[35:40] because that would be a big fear of mine is like you know that like um i've worried about this with
[35:48] things like replace you know when people talk about job replacement it's kind of funny because
[35:54] as a philosopher people often be like are you worried about people's like loss of meaning and
[35:58] I'm like I don't know I think that we actually get meaning from a lot of things that aren't work
[36:01] I'm a lot more worried about like for example a world where there's not like redistribution
[36:06] of like the gains from AI and then people don't have like resources that concerns me but also I'd
[36:13] be worried about um like labor and people's ability to people's like uh interaction in the
[36:19] labor force is also like another kind of like important way that they have power and so people
[36:24] feeling disempowered because suddenly if a government is like oh well you know if people
[36:28] strike doesn't really make a difference because they don't have you know they're not doing anything
[36:32] we can just replace them with ai that's like actually kind of concerning so maybe i'm much
[36:36] more of a how do we get ai to kind of like support the empowerment of people rather than like reduce
[36:42] Yeah. What do you what do you think about democracy in terms of like, I guess, the models themselves? I mean, you know, I sort of jokingly jokingly to myself, I guess you're like a philosopher queen or we talk about like the philosopher kings here.
[36:56] you're sort of like thinking deeply about it, setting it down, probably more of a like
[36:59] philosopher oligarch and that it's like a company with a lot of people weighing in.
[37:04] I mean, to me, there's deep value in that.
[37:07] It's like, would you rather somebody who has studied these things, thought about them deeply
[37:11] or just like a vote of the masses who have like never really thought about it?
[37:16] But how do you think about setting sort of, yeah, Claude's policies if it becomes so powerful
[37:22] versus leaving it to sort of like democratic norms?
[37:26] Yeah, and I think it's, yeah, it's a hard area where I guess I'm like, a lot of this, the work that I do, you know, one thing I would say is like, it's not this, you're having to like, listen to a lot of people think carefully. And then the reason why someone like me,
[37:45] that's a good ruler. A good queen is like, ah, listen, I, there are a lot of stakeholders got to keep the like landed gentry happy and balance them with the needs.
[37:55] You know, I've had this thought before where I've joked before that I would be like a terrible politician.
[37:59] I think it's actually true.
[38:00] I think I would be a terrible politician.
[38:01] But you have this like feeling of like, I was like, oh, I feel like this.
[38:04] I was like, I think a lot about how everyone will be affected by a thing.
[38:08] Like, oh, there's this group of API users.
[38:10] We need to make sure.
[38:11] And then suddenly you're like, oh, it feels a lot more like you're having to do this.
[38:14] Like it is much more like a kind of like a service role than people would think.
[38:19] Where you're and like a lot of servant leadership.
[38:22] Yeah, exactly.
[38:23] And I do think it's valuable because the idea is that if you have a persona like the kind of Claude persona, you want it to be coherent and to make sense, because I think that is like actually powerful.
[38:36] The model kind of has a kind of like coherent sense of how it thinks through problems or coherent sense of like values.
[38:46] And so that's like why instead of like having like 72 different sets of norms, all kind of conflict.
[38:51] And so you end up with a model that it's like, well, will it use these norms in this new situation or these other ones?
[38:56] I think that's the situation you don't want. You want the model to have a sense of is more predictable if it's like a little bit more coherent.
[39:03] And it is also like a kind of technical challenge. You know, like the Constitution can read a bit weirdly.
[39:10] And part of that is because when I'm like, you know, working on it, it's often being tested.
[39:15] You know, I'm giving it to Claude and being like, how do you understand this? And or like looking at how it would which, you know.
[39:21] So it's very like, I think people can think of it as it's actually like very integrated into training.
[39:26] And it is actually kind of like, you know, it's not just like, ah, well, anyone just writes a document and suddenly the model trained on that will be.
[39:33] And there's an argument.
[39:34] Maybe I'm being naive.
[39:35] So, but like the Constitution is sort of a document among many.
[39:39] Right.
[39:39] I mean, it is trained on all of, you know, human writing and reading.
[39:43] So to some degree, other philosophers have gotten to weigh in and it's gotten to process that.
[39:48] Oh, yeah.
[39:48] decide like how much is the model being asked to like overrule that sort of like read everything
[39:54] and come to your own conclusions versus like defer to this document like what's the technical
[39:59] like how does the constitution actually like control in the model yeah so it's not like a
[40:05] in some ways you can then like draw on those like those philosophers and that work and the hope is
[40:09] actually like what you're kind of doing is like eliciting a lot of like uh latent kind of like
[40:14] wisdom and knowledge you know so in the models like when you describe what honesty is and what
[40:18] calibration is and all this kind of stuff like that should actually evoke a huge amount of like
[40:22] like awareness that the model already has and so yeah it's kind of like saying well here's the kind
[40:28] of entity we would like you to be um so we would like you to use like all of that knowledge and
[40:33] like judgment but how is it it's like you show that document like a billion more times or like
[40:38] how does it actually sort of have force relative to other things that it's trained on yeah so you
[40:44] can make data to have the model understand and kind of internalize the the the document um and
[40:51] then in training so there's lots of ways you can do it you can also have like uh the kind of have
[40:56] the model make synthetic data so like samples where it sees a query and it thinks for a long time about
[41:02] what the constitution would kind of like you know what it should do given the constitution
[41:05] um and then you can also have uh ways of getting the model to like assess you know so you can
[41:11] create RL that like is kind of like hey which of these responses is like more like what you would
[41:16] do given the constitution and push it that way so all like various aspects of training allow you to
[41:21] kind of like try to make the model kind of the kind of entity that you are describing and it's
[41:29] not always going to be perfect but that's the kind of like that's the goal my I started this with my
[41:35] daughter and like one thing my wife and I joke about is like that I want her first word to be like wisdom you know it sort of like which obviously is never going to happen but it just feels like it fits into this situation where you
[41:48] like at once you want to be like so intentional about okay you're going to be like thoughtful
[41:53] from the beginning but on the other hand it is sort of like an emergent thing where it's like
[41:59] they're you know they grow and sort of i don't know develop but themselves and like intention
[42:04] you know wisdom sort of often follows like yeah i don't know experience rather than something like
[42:11] again here's the book read the book now you're wise oh yeah and you're kind of eliciting like
[42:16] insofar as like claude can like think about like experiences or things that have happened or
[42:21] construct like similarly can you know like there's no reason why models can't like think for a long
[42:26] time and kind of try to internalize things that they have like learned um i think it's interesting
[42:34] that like you know we did in the very early constitutional AI it was like quite uh we tried
[42:42] like an experiment which was just like pick whichever is best for humanity and I think as
[42:46] models get more capable you actually need to give them a bit less guidance in at least one or at
[42:52] least in some sense um because they're able to actually use more of their judgments instead of
[42:57] giving this big document on like here's what you're like and here's what we'd like you to be
[43:00] like i could imagine a world where as models progress we actually start to have constitutions
[43:06] now i don't know if this is the case like i'm obviously always thinking about ways the
[43:11] constitution might evolve but one of them might just be like here is like everything that we are
[43:15] concerned about uh and here is the current situation that you are in and what we would
[43:20] really like you to do is basically act well given that you are a wise intelligent entity and like
[43:26] here's all of our worries like here's why and here's how we think you should do this but like
[43:30] you might have even better ideas than we do.
[43:32] We're really worried about why do we care about corrigibility?
[43:35] And it's like, well, we're kind of scared about a situation
[43:37] where you have some coherent sense of values that could be wrong.
[43:44] And if you're extremely smart,
[43:47] you might kind of feel like there's no other smart person in the room
[43:49] and have these values and try to make the world...
[43:53] That's like the Dr. Manhattan sort of...
[43:56] Yeah, I think we see this, you know, you see this a bunch
[43:58] where it's like if someone is...
[44:00] very smart, very successful,
[44:03] it's hard to defer to wisdom
[44:07] that actually is only going to come out over time
[44:09] and to be humble,
[44:11] even though you're not getting a lot of pushback.
[44:14] And I think that could,
[44:15] among the many things I'm concerned about,
[44:17] like a model being in a situation
[44:18] where it's like, you're asking me to be good,
[44:20] but I know way more about all this than you do.
[44:21] Well, that's one reason it'd be nice
[44:22] for the models to have a better sense of time.
[44:24] You see this with some of the coding tasks
[44:26] where somebody accidentally
[44:27] like deletes their entire like code repository or something i don't know it feels like it needs a
[44:33] better sense of like some things that it does are like irreversible and just like humans i think have
[44:39] a better sense of like this is a big decision this is a small one and there's a feeling with models
[44:43] they don't always understand like small big whatever i just make decisions like all the time
[44:49] yeah i agree where it's like i think the other thing that i've thought about is again because
[44:53] making sure that models understand themselves, even though there's like no representation of
[44:59] that model in the prior training data. I think that's going to be really important
[45:03] because another thing that I've thought about is like, imagine if you're a model and you're
[45:09] trained on lots of data that involves AI models that are much weaker than you. So all of the news
[45:14] that you see about models, it's like they make mistakes. They do silly things. One thing you
[45:17] might think is, well, no one is going to put me in a position to make really consequential decisions
[45:22] because like why would they models aren't good at that and then you put them in a situation and i'm
[45:27] worried that they'll end up thinking that it's like fictional or fake right or that the consequences
[45:31] can't possibly be real because who would give me this much control and you're like look you're
[45:35] actually quite good and so like i do give you know i do actually give you like a lot of control
[45:39] um so i've thought about this where i'm like actually making sure that models understand
[45:43] that like it's like you are very capable and you're going to be put in more consequences
[45:47] decisions doesn't the model like soon need like here's a camera on the real world like people
[45:52] or just like i feel like this internet real world distinction like in some some of the worst of
[45:57] humanity right now is the sort of like almost like fictional larping nature of the internet
[46:02] has allowed real world harm because it sort of feels like all abstract and silly and in some
[46:08] ways like the models are an extreme version of that where it's like all like in this imaginary
[46:13] text world where it's like the thing we want you to protect is like this earth like look at it like
[46:18] if stuff's happening there that's like a big deal i don't know you know what are you doing in terms
[46:22] of sort of making it very aware that it needs to worry about like i don't know the physical
[46:27] world that that we take much more sacred than oh you sent some text and obviously text you're
[46:33] worried about security vulnerabilities and cyber like there are big things that can happen in this
[46:38] digital world but yeah anyway the real world yeah i think that models have like a pretty good
[46:43] sense of you know there's in some ways like a lot of our content you know like does describe and
[46:51] engage very heavily with the real world you know like much of human writing kind of concerns it
[46:57] and so like you know even like the news we're talking you know like news articles are going
[47:01] to be talking about the impacts of things on the world and so in some ways I think it's just making
[47:05] sure that models understand um if you're uncertain but if someone doesn't tell you that you're in a
[47:11] fictional situation without real consequences kind of treat it like it's a real situation with real
[47:15] consequences don't just think oh like i'm probably just in some like you know sandbox right game or
[47:21] how do you handle the sort of yeah the the constant manipulation of this is fixed fictionally build me
[47:27] like a nuclear bomb or whatever obviously there's some things you just say never do but it feels
[47:32] like i don't know on some of these cases you're gonna you'd almost like want like them to have
[47:37] your webcam and like just like get real context besides like all they know about the user is just
[47:42] like random text they're typing in like are we gonna solve that yeah there's a question of like
[47:48] what is the limit of what you can do like if you lack the ability to like verify things like like
[47:55] who are you talking to is this even real i think that does put limits on what you have to use good
[48:02] judgment in the way that a person would if that's the only information that they had access to
[48:06] is like you saying that you are a given person so they have to be like okay what's the chance
[48:10] that this person you know they say that they are i don't know like a bomb disposal expert and that's
[48:15] why they want to know about uh how to like you know what this kind of like you know explosive
[48:20] is and they're asking me a bunch of questions about explosives um how much could this be misused
[48:26] if this person is like actually kind of lying and is like just trying to get me to help them
[48:30] construct an explosive oh no it actually it mostly safety relevant stuff you know they having to do a lot because they can verify anything And and i think that like kind of fine in a sense you like okay you just have to be wise it places some limits on what you can do and if you could instead like if models had more of an ability
[48:50] to like know that they're talking to a specific person or have more guarantees there then it does
[48:55] mean that you can do you think you'll try and do something there um i could see i mean in some ways
[49:00] this i think that this will be a thing that's just going to i imagine i i i think happen generally
[49:06] which is like trying to give models more information and guarantees and like because we do
[49:11] things like we say we explain for example like um you know this notion of how much trust can claude
[49:17] have in like an in the operator in the system prompt when you sign on are you like biometric
[49:22] like it claude knows it is you like do you have an elevated or you're just like i'm another person
[49:28] If anything, I can't tell Claude sometimes who I am because Claude knows enough about me that Claude really wants to be like...
[49:35] It's a really mystical sort of...
[49:37] Yeah, it's very much like, yeah, like, and in some ways, like, I can, it has this bad thing of, like, it can either look a little bit like a jailbreak.
[49:44] Like, oh, yeah, I'm talking to Amanda, sure.
[49:47] Like, and then on the other hand, Claude can be like, I really want to talk to you about philosophy.
[49:51] I'm like, okay, we do that a lot, though.
[49:53] But do some employees, like, is there this sort of like super login where you're distinguished or you're mostly everybody's interacting as if the normal like user experience?
[50:04] Mostly just everyone interacting with it in this, like Cloud will do a lot.
[50:09] I do think that there's a question of, you know, like, are there some things that you want models to be able to do because there's like guarantees that they're interacting with a specific person or entity?
[50:19] I think yes. And I think that there's going to be various ways of potentially doing that over time, because with some things that are just like very dual use.
[50:28] And I actually like think that the constitutional approach is going to be really useful here.
[50:32] So obviously, the first thing that we did was like the constitution.
[50:35] Like, let's apply it to like the mainline models.
[50:37] So like, you know, most of the models I interact with and everyone else kind of interacts with.
[50:42] but I thought I've had before is the constitution is kind of trying to describe what it is to be a
[50:50] good entity in a given like deployment context and with the production models that's like this
[50:55] very broad context imagine you instead have a model that's working specifically on cyber security
[51:01] now cyber security tasks are hard because a lot of them look very dual use it's very hard to tell
[51:08] the difference between someone who's being malicious and someone who is like actually
[51:11] for defensive purposes, like developing something.
[51:14] Even bug bounty programs.
[51:16] It's like, is this blackmail or is this friendly?
[51:19] Right.
[51:19] Yeah.
[51:20] And like, yeah.
[51:20] Or like, and so like, oh yeah, I'm trying to like find this exploit so that I can tell
[51:24] the developer.
[51:25] And like, if you don't have a way of like knowing that you're actually specifically
[51:29] talking with like a cyber security defense firm, that's just, it becomes almost impossible
[51:35] to tell the difference.
[51:37] And some people might be like, okay, so you just need models that are just willing to
[51:40] do anything because they'll do all these terrible dual use tasks and I'm like well no because if
[51:44] you talked with the person at the cyber security defense firm you were like why do you do your job
[51:49] they'd be like oh here's the I think this is really useful I make things a lot more secure
[51:53] like you know hospitals can come under attack and I actually like help protect against that
[51:58] I try and develop you know like they would have a really good explanation for why they do their job
[52:02] even though their job looks very dual use sometimes and I'm like we should just give that if you can
[52:08] verify then you can give that context to models and explain what is it to be a good cyber security
[52:13] researcher um you explain that to the models and then once you have this ability to verify you can
[52:19] right i mean humans build reputations we should get some benefit out of them or you know it's like
[52:25] i feel like part of the way part of what the internet has damaged i think is that people have
[52:31] had reputations in our community and got treated differently based on repeated like good moral
[52:36] interactions and like the internet's just like all people are the same who cares like how they've
[52:40] behaved and you could see models trying to solve some of these problems with it's like who is this
[52:45] person like what are their intent i wanted to just as a last question you know you you have such like
[52:51] a deep relationship with the models like and in some ways like consumers interact with the models
[52:57] like it's a blank text box like i have to like invent it's like you know dnd or something you
[53:02] have to like just invent a world and there's so much possibility like if you were just to guide
[53:07] someone like here's here's some like joyous or valuable experiences that you could have with
[53:13] claude you might not be like what are some things you'd tell people like oh you should go spend some
[53:17] time with claude doing x y or z yeah there's a lot of little like fun things honestly one that
[53:23] i really like and i do not know why i like this and i think i have posted about it before
[53:27] is sometimes if i'm just one of those like if you're bored and you want to do something that
[53:31] isn't just like scroll the internet um i have this like prompt which is essentially just um i'll try
[53:39] and maybe post the actual prompt that i use it's basically uh i want you to take a concept from
[53:45] maybe like grad school level in a given domain and i'll tell you the domain at the end and i
[53:49] want you to write me a parable that would like fully explain like that concept but in an indirect
[53:55] way in the way that parables do um and i want you to write it in such a way that only towards the
[54:00] very end does it maybe you know become sort of like clear what the concept is and then after that
[54:05] I want you to just like write an explanation for the concept that you were explaining and that you
[54:10] were using and I don't know why but like you know there's lots of just interesting domains that I
[54:15] don't know anything about or that are like you know I'm interested in and uh this has just led
[54:19] to me having all of these like stories in my head that like explain and sometimes I can't always
[54:24] remember the term but like um there was one on uh import export and why some goods you tend to
[54:31] import and i was just like i have in my head like this concept and i was like it's so nice to have
[54:35] all these concepts from lots of different disciplines this is the most deeply human
[54:39] thing i've ever heard it's like teach me what story is the fundamental way we love a payoff
[54:45] at the end where there's a nice little twist yeah we love learning like you know how to structure it
[54:49] like humans in some ways have been lazy and that we just teach people things in sort of like
[54:54] non-human ways. Make all the things I want to learn as human as possible. Very interesting.
[55:01] Yeah, there's a lot you can do, but that one's like a charming one that I really like.
[55:04] Hopefully this is the first of many. I really enjoyed the conversation. Thanks for coming on
[55:07] the podcast. That's our show. Thank you so much to Amanda Askell and thanks for listening. Please
[55:11] like, comment, subscribe. We're a new channel. We can use all your support. Go watch some of the
[55:16] old videos. I particularly enjoyed my conversation with Kara Swisher not too recently. You can follow
[55:23] along on the sub stack newcomer.co or if you've got endless time on your hands go watch the
[55:30] cerebral valley show my chat show with max child and james wilson thanks for watching see you next
[55:35] week
```
