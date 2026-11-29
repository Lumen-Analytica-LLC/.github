<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/banner-light.svg">
  <img alt="Lumen Analytica. Operational digital twins. See your operation’s day before it happens." src="assets/banner-light.svg" width="100%">
</picture>

<br>

Lumen Analytica builds **operational digital twins**: working models of clinics, cold storage docks and warehouses that let operators test schedules, staffing and layouts before they change them, and know what those changes will do to waits, truck turns and costs.

This organization holds the engineering and applied research behind that work: the simulation, data platform and software that a twin is built on.

<br>

## Where waiting costs money

A patient waiting for a provider and a truck waiting for a dock door are the same problem: arrivals, limited capacity and a schedule. That shared shape is what our twins model.

- **Clinics and hospitals.** Waiting rooms, provider schedules, exam rooms and walk-ins.
- **Cold storage and 3PL.** Yard queues, dock doors, forklifts, pre-cooling and inspections.
- **Education.** Registration lines, financial aid and advising offices follow the same pattern. We are looking for campus partners for research and student analyst projects.

A dashboard tells you what happened. A twin shows you what would happen.

<br>

## How engineering builds a twin

Every engagement follows the same five stages. Each stage rests on an engineering discipline we deliver as a service today.

| Stage | Engineering discipline | Output |
|:--|:--|:--|
| **Assess** | Operations Research | Problem statement, measures that matter, data request |
| **Connect** | Data Platform | A clean, documented, access-controlled dataset the client owns |
| **Model** | Operations Research | A simulation calibrated by replaying real days until it matches |
| **Optimize** | Operations Research · Accounting Operations | Scenarios compared on the same simulated days, priced in dollars |
| **Operate** | Software Development | A browser-based twin kept current for re-planning |

Governance, Risk & Compliance runs across every stage: minimal, de-identified data, access controls and documentation.

<br>

## Engineering and research

We separate what we deliver today from what we are still investigating.

**Established capabilities**: delivered in client work

- **Discrete-event simulation and queueing models** of arrivals, queues and constrained resources
- **Optimization and scenario analysis**, comparing staffing, scheduling and layout rules on identical replayed days
- **Data platform engineering**: pipelines and warehouses that turn scattered exports into one reliable dataset
- **Browser-based twins and dashboards** that operating teams use directly
- **Costing and ROI**, so each recommendation carries a price

**Applied research**: internal work, not offered as products

- **Telemetry capture and replay.** Ingesting time-stamped event streams and replaying them deterministically, the groundwork for keeping a twin synchronized with a live operation.
- **Observable data platforms.** Separate control and data planes, with metrics, logs and alerting defined as explicit contracts.
- **Reproducible decision models.** Versioned optimization and simulation workflows whose results can be rerun and audited.
- **Synthetic operational data.** Realistic clinic and logistics datasets for testing models and analytics before client data is available.

<br>

## Repositories

| Domain | Repository | Description | Status |
|:--|:--|:--|:--|
| Digital Twins | [`lumenanalytica.github.io`](https://github.com/Lumen-Analytica-LLC/lumenanalytica.github.io) | Source for [lumenanalytica.io](https://lumenanalytica.io), including the [clinic](https://lumenanalytica.io/healthcare/demo/) and [cross-dock](https://lumenanalytica.io/cold-chain/demo/) demo twins: a deterministic, seeded discrete-event simulation engine in TypeScript | In production |
| Engineering Operations | [`.github`](https://github.com/Lumen-Analytica-LLC/.github) | This organization profile, brand assets and maintenance documentation | Maintained |

Most engineering work is private or client-specific. Repositories are published here when they are ready for outside use.

<br>

## Engineering principles

- **Calibrate before concluding.** A model earns trust by reproducing real days, not by looking plausible.
- **Compare fairly.** Every scenario replays the same day with the same arrivals, so the only difference is the change being tested.
- **Data the client owns.** Datasets are documented, checked against what staff see day to day, and handed over.
- **Privacy by default.** Collect the minimum, de-identify it, control access to it.
- **Observable, repeatable systems.** Platforms are deployed from version control and instrumented from the start.

<br>

## Contact

[Website](https://lumenanalytica.io) · [Our approach](https://lumenanalytica.io/approach/) · [Book a call](https://cal.com/lumenanalytica/consultation) · [insights@lumenanalytica.io](mailto:insights@lumenanalytica.io) · [X](https://x.com/LumenAnalytica) · [YouTube](https://www.youtube.com/@lumenanalytica/)

<sub>Lumen Analytica, LLC · McAllen, Texas · Rio Grande Valley &amp; South Texas</sub>
