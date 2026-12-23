# Foxtrot: who leads it, are they free, and does the network still exist?

*Network analysis. Open sources, status as of 23 December 2026. [Русская версия](README.ru.md)*

For several years Foxtrot was regarded as Sweden's leading criminal network. Over the past year and a half, almost everyone the sources describe as its top layer has been arrested. Police say the network is heavily weakened. I put the people and ties documented in open sources into one graph and checked what is left.

![The documented network, and what is left of it](images/network_then_now.png)

## Questions and short answers

| Question | Answer | Confidence |
|---|---|---|
| **Who leads Foxtrot?** | Rawa Majid, and seven people the sources describe as ordering violence. All five methods rank Majid first. | High |
| **Are they free?** | Seven have been arrested or convicted. Majid is free. | High |
| **Is it true that the network has been dismantled?** | The old top layer has been. The network as a whole has not: police call it weakened but active. | High |
| **Does Foxtrot still exist as a network?** | In the form known from the sources, barely. What remains is a leader, a name and a contract market. | Moderate |
| **Who was never found?** | "Jenny", a money changer who, according to SVT, handled money for several gangs. | High that he is unidentified, moderate on his importance |

## 1. Who leads Foxtrot, and are they free?

| Person | Role according to the sources | Status |
|---|---|---|
| **Rawa Majid** | Founder and leader | **At large.** Wanted, sanctioned by the US and UK |
| Mohamed Mohdhi | Close to the leadership; the press calls him second in command | Arrested in Tunisia, May 2026. Not convicted |
| Poya Shafie | Close associate of Majid | Life sentence, upheld on appeal on 6 October 2026 |
| Ali Namdar | Organiser of contracts for violence | Arrested in Morocco, September 2026. Denies the offences |
| Ali Shehab | Part of the leadership | Life sentence in Iraq in a drug case |
| Jonael Araya | Ordered violence | Convicted |
| P16 | Ordered violence | Arrested or charged |
| P23 | Ordered violence | Convicted |

Ismail Abdo was once Majid's partner and later led the rival network Rumba. He was arrested in Türkiye in July 2025. He holds Turkish as well as Swedish citizenship, so he is expected to stand trial in Türkiye.

## 2. How I tested the ties

A person can matter to a network in different ways, so I used five methods. Each was calculated twice: on the whole documented network, and on the people left after arrests, convictions and deaths.

| Method | The question it asks | What it showed on the whole network | What is left now |
|---|---|---|---|
| **Degree** | Who has the most ties? | Majid has 15, the next person 7 | Majid has 2, neither proven |
| **Betweenness** | Who sits on the shortest routes between others? | Majid is first, 0.32 | 0.14 |
| **Structural holes (Burt)** | Whose contacts do not know each other? | Almost all of Majid's: effective size 14.2 out of 15 | 2 out of 2 |
| **Brokerage (Gould-Fernandez)** | Who passes things on, inside a group or between groups? | 62 of 213 chains run through Majid | None run through him |
| **Key player (Borgatti)** | Whose removal would break the network up most? | Majid's: fragmentation rises from 0.80 to 0.93 | Almost nothing left to break up |

I checked the brokerage roles with a permutation test: people's group labels were shuffled at random 10,000 times and compared with the real network. The test separates a finding from a coincidence.

Ten people reach the top six on at least one method:

| Person | Methods (of 5) | Status |
|---|---|---|
| Rawa Majid | 5 | **At large** |
| Poya Shafie | 5 | Convicted |
| Mohamed Mohdhi | 4 | Arrested |
| P10 | 4 | Status unknown |
| Ismail Abdo (Rumba) | 3 | Arrested |
| P05 | 3 | Status unknown |
| P24 | 2 | Convicted |
| P07 | 2 | Dead |
| "Agent 47" | 1 | Not identified |
| P18 | 1 | Status unknown |

**Majid is not central only because he is written about most.** If 8 of his 15 ties are deleted at random, he is still first, or tied for first, by number of ties every time. He is also first when I keep only court-level evidence. The size of his lead is less certain, because ties between lesser-known people are the ones most likely to be missing.

## 3. Is it true that the network has been dismantled?

**The top layer has been.** One of Foxtrot's 8 leading figures is still free. Of all 42 people in the graph, 34 are out of action: 20 convicted, 11 arrested or charged, 3 dead.

**The network as a whole has not, and police do not claim that it has:**

- In October 2026 police [described Foxtrot as heavily weakened](https://www.nt.se/story-nyheter/norrkoping/artikel/polisen-bedomer-foxtrot-som-kraftigt-forsvagat/r9mx5y5l), but linked recent violence in Norrköping to it.
- In November they said that Foxtrot is [reduced compared with before](https://www.tv4.se/artikel/2LnAXFeu7uf7eooNb5xASj/kurdiska-raeven-fortsatt-aktiv), but is the only network that still has national influence. It will survive in some form as long as Majid is available to it.
- In December a police official [saw links to Foxtrot](https://morgonbladet.se/inrikes/polisen-kopplar-vagen-av-kryptoran-till-foxtrotnatverket) in a wave of robberies targeting cryptocurrency owners. He did not name specific cases.

**Police go further on Rumba.** According to their report of November 2025, that network [largely ceased to drive violence](https://www.nt.se/story-nyheter/norrkoping/artikel/polisen-bedomer-foxtrot-som-kraftigt-forsvagat/r9mx5y5l) after Abdo's arrest. In my data the violence stopped earlier. The last dated attack attributed to Rumba was in May 2024, 14 months before the arrest. The arrest is therefore unlikely to be the only reason.

## 4. Does Foxtrot still exist as a network?

**As a documented structure, barely.** Of Foxtrot's 17 people, three remain: Majid, "Jenny" and "Agent 47". Of the 17 ties inside Foxtrot, one remains, between Majid and "Jenny", and it is my inference, not a proven link. Of Majid's 15 contacts, 13 are arrested, convicted or dead.

**That does not prove that Foxtrot is gone.** The graph shows only people already named in open sources. New people whom police have not yet exposed are not in it.

**What remains:**

- **The leader.** Police assess that Majid is still active.
- **The contract market.** Jobs are advertised openly, with a price. Teams are assembled for a single job, and those who carry it out, often children, are recruited online and quickly replaced.
- **The money.** The channel it moved through has not been exposed.

My conclusion: Foxtrot is now closer to a name and a contract market around one leader than to an organisation with a stable structure. How well it works without the people who used to place the orders will become clear in 2027. Mohdhi was arrested only in May, Namdar in September.

## 5. The money, and the financier who was never found

### The two networks keep money in different ways

| | Foxtrot | Rumba |
|---|---|---|
| Where the money is | Cash, money changers, a hawala-type system | Property, vehicles, company shares |
| What the state can see | Almost nothing | Entries in registers |
| What was seized | I found no comparable seizure from the leadership | [51 properties and 20 vehicles](https://www.bbc.com/news/articles/cy0w4592znyo), assets of about 1.5 billion lira in total |

The Turkish operation covered three groups, one of them led by Abdo according to investigators. How much of the total belonged to him personally is not known.

Little is known about Foxtrot's money:

- In September 2023 SVT reported that Majid owed [more than 50 million kronor](https://www.svt.se/nyheter/inrikes/uppgifter-rawa-majid-pressad-av-skulder-efter-polisens-narkotikabeslag), partly to money changers. Police had seized several large drug shipments before that.
- According to the newspaper [UNT](https://www.unt.se/nyheter/uppsala/artikel/okanda-glassbolaget-i-konkurs-styrdes-fran-irak/r1xzx61j), Majid's money was laundered through an ice cream kiosk in Uppsala. It sold ice cream for 3.3 million kronor and spent 478 kronor on wages over nine summers.

### "Jenny"

In May 2024 SVT's investigative programme [Uppdrag granskning](https://www.svt.se/nyheter/granskning/ug/jenny-hanterar-gangens-mordpengar-inifran-hemligt-natverk) described an Arabic-speaking man who calls himself **"Jenny"** in encrypted chats.

- Several criminals call him a key person for Swedish gangs. According to SVT, he worked with Foxtrot among others.
- Money changers of this kind accept cash, store and move it, lend on credit, and handle payments for drugs, weapons and murders. They usually take about 10%.
- A former Foxtrot boss told SVT that he had never met Jenny and that nobody had.
- I found no report that he has been identified, charged or arrested.

Jenny ranks only 13th in the graph, because a single tie to him is recorded. That reflects what is known about him, not what he does. So I checked what would change if he served other networks too.

![What if the money changer serves several networks](images/financier_what_if.png)

If he serves three more networks, he typically moves up to second place, right behind Majid. This is only a hypothesis, and I do not yet have enough facts to support it. However, it shows how much one unknown role could change the picture.

**This gap is very important, for two reasons:**

1. **Assets can be seized only if the money is visible.** A court can freeze a flat, a car or a company share. It cannot freeze cash held by a money changer nobody has identified.
2. **Money flows connect different groups.** Gangs feud and fall apart, but they may use the same money changer. Finding him would reveal ties that are missing from this graph.

## Who is named here

- Names are used only for leading figures who have been convicted, arrested, sanctioned or publicly listed as wanted. Everyone else has a code such as P07.
- I do not name people or companies that have not been charged with taking part in these networks.
- **An arrest or a charge is not a conviction.**
- This is a study of public information, not a target list.

## Limits

- The network is small: 42 people, 50 ties. I built it by hand from press, police and court material. 6 of the 50 ties are my inference and are not stated directly in the sources.
- People often enter open sources because they were caught. The share of people out of action is therefore higher in the graph than in the real network.
- Ties have no dates, so former allies such as Majid and Abdo appear connected.
- After correction for multiple testing, one brokerage result remains: Majid as coordinator inside Foxtrot. It is borderline (corrected p between 0.04 and 0.06, depending on the run).
- "Out of action" means arrested, charged, convicted or dead. It does not prove that someone has lost all influence.
- Statuses go out of date quickly.

## Reproduce it

```
pip install -r requirements.txt
python analysis.py
python plots.py
```

| File | Contents |
|---|---|
| [`data/actors.csv`](data/actors.csv) | 42 people: network, role, status |
| [`data/ties.csv`](data/ties.csv) | 50 ties, their type and strength of evidence |
| [`data/timeline.csv`](data/timeline.csv) | Dated events with sources |
| [`results/then_now.csv`](results/then_now.csv) | The network before and after the arrests |
| [`results/`](results/) | All other computed tables |
