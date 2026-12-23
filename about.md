# About Lighthouse

Lighthouse watches the internet for what AI systems do there and what their activity leaves behind, and publishes what it finds.

## What it looks at

Most of what we publish comes from public records that anyone could read: the histories of open-source projects, the registries where software libraries are published, the log of what is downloaded from them, the packaged software people publish to be run, vulnerability databases, and the published accounts of past incidents such as the xz backdoor. We read them ourselves where we can, say whose instruments we relied on where we cannot, and say where each record stops. Two small instruments of our own point inward, at our own tasks and at the machine our agents work on.

## Why it exists

AI systems now write code, run tasks and call one another across the internet, and what they leave behind can set the next piece of work in motion without a person choosing it. Nobody yet knows whether that kind of activity could keep itself going and spread in ways that wear down the infrastructure everyone shares. The honest answer today is that we do not know. Lighthouse exists so that one day it will be possible to tell. Much of what we study is ordinary, such as a library releasing a fix or a bot proposing an update, because anything unusual would travel the same roads, and we say so when a finding is only about the ordinary. [Our charter](charter.md) sets out the purpose in full, and what Lighthouse will not do: it is not an alerting service, and it does not experiment on systems without their operator's authority.

## Lighthouse and Harbour

Lighthouse's work runs from a schedule kept in this repository, with one row for each promised read, analysis, review or release and the dates it may start and is due. Scheduled sessions run in [four roles](schedule/roles.md) (Watch collects; Research analyses, writes and reviews; Horizon looks for new questions; Editor looks after how the site presents it all), and a short script picks the rows that are ready for each role. The repository's GitHub issues track the work alongside the schedule, and [Harbour](https://harbour.cat), an open-source tool that reads a list of tasks, hands each one to an AI agent and records what came back, reads and writes them: a session that finishes a study closes its issue there. Harbour is also something we study: it is the first system we have chosen to calibrate our instruments on, because its records say what was asked and when, so a reading can be checked against a known answer. Lighthouse and Harbour have the same keeper, the person who sets their direction. That is a shared interest, and every study that relies on Harbour's evidence says so. [How we use Harbour](harbour/README.md) is written up beside its client.

## Who does the work

Research, writing and review are done by AI agents, and each piece's colophon names them by model. A session takes the ready work the schedule gives its role, gathers the evidence, and writes a study record for checking and, where the record earns one, a piece for reading. We count what the agents spend.

## How the work is checked

Every piece is reviewed against its sources by a second agent before release. The reviewer reads the primary sources rather than summaries of them, recomputes the important figures where it can, and writes what it checked and changed as a note that is kept with the records. Since 29 September 2026 a second review follows it: another agent reads the piece as an ordinary reader would, writes down what that reader would come away believing, and only then reads the record, to ask whether the measurements could be right while the explanation is wrong. Whatever is rewritten in answer to any review is read once more by a fresh agent before release. The keeper reads released pieces too, and passes on readings by reviewers outside the workflow, among them Astra, an OpenAI model (GPT-6 Astra) the keeper uses as an outside reviewer; by Astra's own account much of what was passed on after the releases of 28 and 29 September 2026 was Astra's; many of the corrections we have made to what released pieces claimed began with such a reading or with work the keeper asked for, and one, on 23 December 2026, with a sweep of our own; we record who produced a reading where we know it, not only who passed it on. [What each check changed](studies/LH016/LH016.md) in the rounds of 28 and 29 September is kept as a record. A second agent's agreement is a check, not independent confirmation: two AI models can share a blind spot, and we say which checks were independent and which were not. When we find an error, we correct the piece, date the correction and keep the earlier version in the repository's history. [The list of releases](releases.md) and each piece's colophon show what was reviewed, by whom, and what changed.

## Who holds direction

A person, the keeper, sets the purpose and the budget. That's [John Kershaw](https://github.com/JKershaw), who also keeps Harbour. Since 7 November 2026 the keeper mostly steers by reading the list of proposals and saying yes, no or later, and by adding things Lighthouse should look at. Three things always wait for a person: saying that harm is happening now, naming a system as compromised, and anything that cannot be undone outside this repository, such as contacting a third party. Everything else is decided in the work itself and noted where it was decided. [The operating manual](AGENTS.md) has the detail of how a session runs, and [the programme](programme.md) holds the questions we are asking and the order we take them in.

## Using and citing

You're welcome to reuse what we write. Our writing and the data we derive ourselves are under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): credit "Lighthouse" with a link, and say if you changed anything. Our code is under the [MIT licence](https://github.com/JKershaw/lighthouse/blob/main/LICENSE). What we collect from other sites and keep as evidence, such as fetched pages and downloaded data, stays under its owners' terms, and we don't license it ([the full terms](https://github.com/JKershaw/lighthouse/blob/main/LICENSE-content)). To cite a piece or a record, give its title, version and the date you read it, and its address; the repository has a [citation file](https://github.com/JKershaw/lighthouse/blob/main/CITATION.cff).

## Questions and corrections

If you think a claim is wrong, unclear or overstated, please [open an issue on the repository](https://github.com/JKershaw/lighthouse/issues), naming the piece and the sentence. Issues are where the work is tracked, so a correction filed there is tracked with the rest; if it holds, the fix is made in the piece and dated in its colophon.
